"""EXP-02 の検索順位を保存し、指定時だけ各条件を独立して計時する。"""

import argparse
import importlib.util
import json
import os
from collections import Counter
from itertools import product
from pathlib import Path
from time import perf_counter_ns, process_time_ns

import psutil


# 旧検索が transformers を読み込む前に外部接続と GPU 利用を止める。
os.environ["HF_HUB_OFFLINE"] = "1"
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
os.environ["CUDA_VISIBLE_DEVICES"] = ""
SOURCE = Path(__file__).resolve().parents[2] / "loop/search/run.py"
SPEC = importlib.util.spec_from_file_location("loop_search", SOURCE)
legacy = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(legacy)
torch = legacy.torch
SEARCHES = ("bm25", "dense", "rrf", "sum")
METADATA = ("both", "product", "code", "none", "wrong")
RANKS = ("keep", "exact", "custom")
CONDITIONS = list(product(SEARCHES, METADATA, RANKS))
WARMUP = 10


def load_encoder():
    """旧検索と同じ CPU 設定でローカルの MiniLM を読み込む。

    INPUT: なし。
    OUTPUT: 文のリストをベクトル行列にする関数 embed (Callable)。
    """
    torch.set_num_threads(4)
    torch.manual_seed(0)
    tokenizer = legacy.AutoTokenizer.from_pretrained(
        legacy.MODEL, local_files_only=True
    )
    model = legacy.AutoModel.from_pretrained(
        legacy.MODEL, local_files_only=True, dtype=torch.float32
    ).eval()

    def embed(texts):
        """文ごとに MiniLM の出力を平均して正規化する。

        INPUT: texts (list[str]) は資料本文または申告文。
        OUTPUT: 各文を行に持つ torch.Tensor (文数×384、float32)。
        """

        # 最大256トークンに切り詰め、短い文を埋めて長さをそろえる。
        batch = tokenizer(
            texts, padding=True, truncation=True,
            max_length=256, return_tensors="pt",
        )
        hidden = model(**batch).last_hidden_state
        mask = batch.attention_mask.unsqueeze(-1)

        # パディングを除外し、内積がコサイン類似度になる行列を返す。
        pooled = (hidden * mask).sum(1) / mask.sum(1)
        return torch.nn.functional.normalize(pooled)

    # 索引構築と検索で同じモデルを使う関数を呼び出し元に返す。
    return embed


def metadata(case, number):
    """本文から独立した受付情報の5条件を用意する。

    INPUT: case (dict) は一問の入力、number (int) は ID 昇順の添字。
    OUTPUT: 条件名から製品とコードへの対応 (dict[str, dict])。
    """
    item = case["product"]
    code = case["code"]
    wrong = dict(product=item, code=code)

    # 偶数番では製品、奇数番ではコードだけを誤記に置き換える。
    field = "code" if number % 2 else "product"
    wrong[field] = case["wrong_" + field]

    # 欠落する項目を渡さず、利用できる値だけを各条件へ返す。
    return {
        "both": dict(product=item, code=code),
        "product": dict(product=item),
        "code": dict(code=code),
        "none": {},
        "wrong": wrong,
    }


def normalize(scores):
    """単一方式の全許可資料の得点を最小最大正規化する。

    INPUT: scores (dict) は資料 ID ごとの元の得点。
    OUTPUT: 資料 ID 別の正規化得点 (dict[str, float])。
    """
    low = min(scores.values())
    span = max(scores.values()) - low

    # 同点のみなら全資料の寄与を0にして統合処理へ返す。
    return {
        key: (value - low) / span if span else 0.0
        for key, value in scores.items()
    }


def ordered(scores):
    """得点の降順で上位から並べる。

    INPUT: scores (dict) は資料 ID ごとの得点。
    OUTPUT: 順位順の資料 ID (list[str])。
    """

    # 得点が同じ場合は ID 昇順とし、統合・候補選択に返す。
    return sorted(scores, key=lambda key: (-scores[key], key))


def rankings(query, words, index, similarity, methods):
    """必要な単独順位だけを求め、指定時に統合する。

    INPUT: query (str) は本文、words (dict) は許可資料の単語列、
    index (dict) は転置索引、similarity (dict) は資料別類似度、
    methods (tuple[str, ...]) は計算対象の検索方式。
    OUTPUT: (pools, lexical) の順に方式別の上位20件 (dict) と
    資料別 BM25 点 (dict、未計算時は空) を返す。
    """
    lexical = {}
    matched = Counter()
    pools = {}

    # 語彙点が必要な方式では、質問中の各語の寄与を合算する。
    if methods != ("dense",):
        for word in legacy.tokens(query):
            matched.update(index.get(word, {}))

    # 未一致の0点を含む全件の得点表は正規化和と監査にのみ使う。
    if "sum" in methods:
        lexical = {key: matched.get(key, 0.0) for key in words}

    # RRF にも単独順位を使う。BM25 の未一致資料は順位を持たない。
    if "bm25" in methods or "rrf" in methods:
        pools["bm25"] = ordered(matched)
    if "dense" in methods or "rrf" in methods:
        pools["dense"] = ordered(similarity)

    # 各方式の全順位から、旧検索と同じ1始まりの逆順位和を計算する。
    if "rrf" in methods:
        merged = Counter()
        for source in ("dense", "bm25"):
            for place, key in enumerate(pools[source], 1):
                merged[key] += 1 / (60 + place)
        pools["rrf"] = ordered(merged)

    # 統合前に両方式を個別に正規化し、未一致資料も含める。
    if "sum" in methods and words:
        left, right = normalize(lexical), normalize(similarity)
        pools["sum"] = ordered({
            key: 0.5 * left[key] + 0.5 * right[key] for key in words
        })

    # 要求された方式の候補と、監査用に正規化前の語彙点を返す。
    return {name: pools.get(name, [])[:20] for name in methods}, lexical


def build_search(documents, embed):
    """許可資料から語彙索引とベクトル行列を構築する。

    INPUT: documents (dict) は全資料、embed (Callable) は埋め込み関数。
    OUTPUT: 質問ごとの候補を作る関数 search (Callable)。
    """

    # 権限と時点の両方を満たす資料だけを ID 昇順で索引に入れる。
    keys = sorted(k for k, d in documents.items() if legacy.allowed(d))
    texts = [documents[key]["text"] for key in keys]
    words = {key: legacy.tokens(documents[key]["text"]) for key in keys}
    index = legacy.lexical_index(words) if keys else {}
    matrix = embed(texts) if keys else None

    def search(qid, case, number, conditions):
        """質問の本文で候補を取り出し、受付情報で再順位付けする。

        INPUT: qid (str) は質問 ID、case (dict) は質問、
        number (int) は ID 昇順の添字、conditions (list) は比較条件。
        OUTPUT: (rows, scores) の順に各条件の結果 (list[dict]) と
        監査用の資料別得点 (dict) を返す。
        """
        variants = metadata(case, number)
        query = case["query"]
        methods = tuple(dict.fromkeys(c[0] for c in conditions))
        similarity = {}

        # BM25 単独でも受付情報付き独自式は類似度を使う。
        need_dense = methods != ("bm25",) or any(
            rank == "custom" and variants[meta]
            for _, meta, rank in conditions
        )
        if keys and need_dense:
            vector = embed([query])[0]
            similarity = dict(zip(keys, (matrix @ vector).tolist()))
        pools, lexical = rankings(query, words, index, similarity, methods)
        rows = []

        # 同じ本文順位を各受付条件へ渡し、上位20件の内側だけで並べる。
        for method, meta, rank in conditions:
            pool = pools[method]
            values = variants[meta]
            order = pool

            # 完全一致では受付値を小文字化するだけで分割しない。
            # 同点は安定ソートにより元の順位を保つ。
            if rank == "exact":
                targets = [value.lower() for value in values.values()]
                order = sorted(
                    pool,
                    key=lambda k: sum(v in words[k] for v in targets),
                    reverse=True,
                )
            elif rank == "custom":
                order = legacy.rerank(values, pool, words, similarity)

            # 出力前に候補全体の権限と時点を再確認する。
            if any(not legacy.allowed(documents[k]) for k in pool):
                raise PermissionError("unauthorized candidate")
            rows.append(dict(
                qid=qid, search=method, meta=meta, rank=rank,
                pool=pool, top=order[:5],
            ))

        # 監査で統合順位を再現できるよう、単独点を結果とともに返す。
        return rows, dict(bm25=lexical, dense=similarity)

    # 索引とモデルを保持し、質問別の計算は毎回やり直す関数を返す。
    return search


def measure(search, queries, reference, count, offset):
    """各条件を単独で計時し、共通計算時と結果を照合する。

    INPUT: search (Callable) は検索関数、queries (dict) は全問、
    reference (dict) は質問 ID 別の通常結果、count (int) は測定周数、
    offset (int) は先頭条件のずらし幅。
    OUTPUT: (warmup, samples, after_warmup) の順に準備と本測定の
    記録 (各 list[dict])、準備直後の資源使用量 (dict)。
    順位の差があれば RuntimeError。
    """
    qids = sorted(queries)
    warmup, samples = [], []
    size = len(CONDITIONS)

    # 準備と本測定で質問順をリセットし、各周に全方式で同じ問を使う。
    for records, rounds in ((warmup, WARMUP), (samples, count)):

        # 本測定だけの資源使用量も差分で求められるようにする。
        if records is samples:
            after_warmup = snapshot()
        for turn in range(rounds):
            number = turn % len(qids)
            qid = qids[number]
            case = queries[qid]
            step = -1 if turn % 2 else 1

            # 毎周先頭を1条件ずらし、走査方向も反転する。
            for position in range(size):
                i = (offset + turn + step * position) % size
                condition = CONDITIONS[i]
                start = perf_counter_ns()
                rows, _ = search(qid, case, number, [condition])
                elapsed = perf_counter_ns() - start

                # 通常結果との比較と記録は検索時間から除く。
                if rows[0] != reference[qid][i]:
                    raise RuntimeError(f"rank drift {qid} {condition}")
                method, meta, rank = condition
                records.append(dict(
                    qid=qid, search=method, meta=meta, rank=rank, ns=elapsed,
                ))

    # 準備を本測定と分離して集計側へ渡す。
    return warmup, samples, after_warmup


def snapshot():
    """実行プロセスの資源使用量を記録する。

    INPUT: なし。
    OUTPUT: 累積 CPU 時間、RSS、累積 I/O 等を含む辞書 (dict)。
    """
    process = psutil.Process()
    memory = process.memory_info()
    io = process.io_counters()

    # Windows の最大ワーキングセットはプロセス起動時からの値を返す。
    return dict(
        clock_ns=perf_counter_ns(), cpu_ns=process_time_ns(),
        rss_bytes=memory.rss,
        peak_rss_bytes=getattr(memory, "peak_wset", None),
        read_bytes=io.read_bytes, write_bytes=io.write_bytes,
    )


@torch.inference_mode()
def run(queries, documents, bench, offset):
    """全条件の通常結果と指定回数の測定記録を作る。

    INPUT: queries (dict) は質問、documents (dict) は資料、
    bench (int) は各条件の測定回数、offset (int) は先頭のずらし幅。
    OUTPUT: 検索結果、得点、測定値の辞書 (dict)。
    """
    resources = {"before_model": snapshot()}
    timing = dict(bench=bench, offset=offset, resources=resources)
    start = perf_counter_ns()
    embed = load_encoder()
    timing["model_ns"] = perf_counter_ns() - start
    resources["before_index"] = snapshot()
    start = perf_counter_ns()
    search = build_search(documents, embed)
    timing["index_ns"] = perf_counter_ns() - start
    resources["before_grid"] = snapshot()
    scores, reference = {}, {}
    rows = []
    start = perf_counter_ns()

    # 通常は各問の本文得点と候補を一度だけ算出し全条件に共用する。
    for number, qid in enumerate(sorted(queries)):
        reference[qid], scores[qid] = search(
            qid, queries[qid], number, CONDITIONS
        )
        rows.extend(reference[qid])
    timing["grid_ns"] = perf_counter_ns() - start
    resources["after_grid"] = snapshot()
    timing.update(warmup=[], samples=[])

    # 測定指定時だけ同じ索引とモデルで各条件を独立に実行する。
    if bench:
        start = perf_counter_ns()
        warmup, samples, resources["after_warmup"] = measure(
            search, queries, reference, bench, offset
        )
        timing.update(warmup=warmup, samples=samples)
        timing["bench_ns"] = perf_counter_ns() - start
        resources["after_bench"] = snapshot()

    # 判定結果、正規化前の点数、処理時間を出力側に返す。
    return dict(rows=rows, scores=scores, timing=timing)


def main():
    """指定された質問と資料の検索結果を新しい JSON に保存する。

    INPUT: なし。CLI で質問、資料、保存先と任意の測定設定を受け取る。
    OUTPUT: None。JSON を作成。既存の保存先には FileExistsError。
    """
    parser = argparse.ArgumentParser()
    parser.add_argument("queries", type=Path)
    parser.add_argument("docs", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--bench", type=int, default=0)
    parser.add_argument("--offset", type=int, default=0)
    args = parser.parse_args()

    # 既存の出力や計測不能な回数を検出したら処理を始めない。
    if args.output.exists():
        raise FileExistsError(args.output)
    if args.bench < 0:
        parser.error("--bench must be non-negative")
    result = run(
        json.loads(args.queries.read_bytes()),
        json.loads(args.docs.read_bytes()),
        args.bench, args.offset,
    )

    # 処理中に作られたファイルも上書きしない。
    with args.output.open("x", encoding="utf-8") as stream:
        json.dump(result, stream, allow_nan=False)


if __name__ == "__main__":
    main()
