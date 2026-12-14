"""申告文の意味検索、語彙との統合、受付情報による再順位付けを比較する。"""

import json
import math
import os
import re
import sys
import unicodedata
from collections import Counter
from difflib import SequenceMatcher
from pathlib import Path
from time import perf_counter_ns

import torch
from transformers import AutoModel, AutoTokenizer


BASE = Path(__file__).resolve().parents[4]
MODEL = BASE / "Week-5" / "Day23" / "_day23" / "models" / "minilm"


def tokens(text):
    """表記を正規化して単語に分割する。

    INPUT: text (str) は原文。
    OUTPUT: 正規化した単語のリスト (list[str])。
    """

    # 大文字小文字、全半角、句読点やハイフンの差を吸収する。
    normalized = unicodedata.normalize("NFKC", text).casefold()
    return re.findall(r"[^\W_]+", normalized)


def allowed(doc):
    """資料の閲覧範囲と観測時刻を確認する。

    INPUT: doc (dict) は一資料。
    OUTPUT: desk が分20で参照できる場合だけ True (bool)。
    """

    # 権限または時刻を確認できない場合は利用しない。
    return doc.get("role") == "desk" and doc.get("minute", math.inf) <= 20


def lexical_index(docs):
    """許可資料から BM25 の転置索引を作る。

    INPUT: docs (dict) は ID から単語列への対応。
    OUTPUT: 単語ごとに資料別の寄与を保持する辞書 (dict)。
    """
    freq = {key: Counter(words) for key, words in docs.items()}
    df = Counter(word for counts in freq.values() for word in counts)
    n = len(docs)
    avg = sum(map(len, docs.values())) / n or 1
    index = {word: {} for word in df}

    # 各資料で出現する単語の頻度と資料長から寄与を事前計算する。
    for key, counts in freq.items():
        norm = 1.2 * (0.25 + 0.75 * len(docs[key]) / avg)
        for word, count in counts.items():
            idf = math.log(1 + (n - df[word] + 0.5) / (df[word] + 0.5))
            index[word][key] = idf * 2.2 * count / (count + norm)

    # 検索時に質問内の単語の寄与だけを合算するための索引を返す。
    return index


def fuse(query, index, dense):
    """BM25 と意味検索の順位を RRF で統合する。

    INPUT: query (str) は申告文、index (dict) は転置索引、
    dense (list[str]) は意味検索順の資料 ID。
    OUTPUT: 統合後の順位順の資料 ID (list[str])。
    """
    scores = Counter()

    # 一致語のない資料に語彙順位による加点をしない。
    for word in tokens(query):
        scores.update(index.get(word, {}))
    lex = sorted(scores, key=lambda key: (-scores[key], key))
    merged = Counter()

    # 両方式の1始まりの順位から逆数を足す。
    for source in (dense, lex):
        for rank, key in enumerate(source, 1):
            merged[key] += 1 / (60 + rank)

    # 同点の順序を ID で固定する。
    return sorted(merged, key=lambda key: (-merged[key], key))


def affinity(value, words, fuzzy):
    """資料中の製品名またはコードとの一致度を求める。

    INPUT: value (str または None) は受付値、words (list[str]) は資料、
    fuzzy (bool) は製品名の軽微な表記差を許すか。
    OUTPUT: 一致度 (float)。情報がなければ 0。
    """
    target = "".join(tokens(value or ""))

    # 値がなければ無加点にする。
    if not target:
        return 0.0
    best = 0.0

    # 分割表記を含む最大4語の候補を照合し、コードは完全一致に限る。
    for i in range(len(words)):
        candidate = ""
        for word in words[i:i + 4]:
            candidate += word
            if target == candidate:
                return 1.0
            if len(candidate) > len(target) + 1:
                break
            if (fuzzy and len(target) >= 5
                    and len(candidate) >= len(target) - 1):
                ratio = SequenceMatcher(None, target, candidate).ratio()
                if ratio >= 0.8:
                    best = max(best, ratio * 0.5)

    # 類似製品の過大評価を避けるため部分一致の得点を抑える。
    return best


def rerank(case, candidates, docs, similarity):
    """統合候補に受付値との整合と意味の近さを反映する。

    INPUT: case (dict) は受付情報、candidates (list[str]) は統合順位、
    docs (dict) は単語列、similarity (dict) は資料別コサイン類似度。
    OUTPUT: 再順位付け後の資料 ID (list[str])。
    """
    product, code = case.get("product"), case.get("code")

    # 受付値が両方なければ統合順位を維持する。
    if not product and not code:
        return candidates[:20]
    scores = {}

    # 上位20件に限定し、手順の適用可否は決定しない。
    for rank, key in enumerate(candidates[:20], 1):
        scores[key] = (
            2 * affinity(product, docs[key], True)
            + 1.5 * affinity(code, docs[key], False)
            + 0.5 * similarity[key] + 1 / (rank + 1)
        )

    # 得点が同じ場合は元の統合順位を維持する。
    return sorted(scores, key=scores.get, reverse=True)


@torch.inference_mode()
def search(cases, documents):
    """ローカルモデルで三方式の上位5件と処理時間を得る。

    INPUT: cases (dict) は案件、documents (dict) は資料。
    OUTPUT: 案件ごとの方式別 top と ns の辞書。
    """
    docs = {k: d["text"] for k, d in documents.items() if allowed(d)}
    keys = sorted(docs)

    # 許可資料がなければ検索せず空の候補を返す。
    if not keys:
        return {k: {m: dict(top=[], ns=0) for m in "BCD"} for k in cases}
    words = {k: tokens(docs[k]) for k in keys}
    index = lexical_index(words)
    torch.set_num_threads(4)
    torch.manual_seed(0)
    tokenizer = AutoTokenizer.from_pretrained(MODEL, local_files_only=True)
    model = AutoModel.from_pretrained(
        MODEL, local_files_only=True, dtype=torch.float32
    ).eval()

    def embed(texts):
        """文を正規化済みのベクトルに変換する。

        INPUT: texts (list[str]) は資料または申告文。
        OUTPUT: 文数×384 の torch.Tensor (float32)。
        """
        batch = tokenizer(texts, padding=True, truncation=True,
                          max_length=256, return_tensors="pt")
        hidden = model(**batch).last_hidden_state
        mask = batch.attention_mask.unsqueeze(-1)

        # パディング以外を平均し、内積がコサイン類似度になるようにする。
        pooled = (hidden * mask).sum(1) / mask.sum(1)
        return torch.nn.functional.normalize(pooled)

    matrix = embed([docs[k] for k in keys])
    results = {}

    # 申告文だけで B と C を検索し、D だけが製品とコードを参照する。
    for key, case in cases.items():
        query = case["query"]
        start = perf_counter_ns()
        similarity = dict(zip(keys, (matrix @ embed([query])[0]).tolist()))
        dense = sorted(keys, key=similarity.get, reverse=True)
        dense_ns = perf_counter_ns() - start
        fused = fuse(query, index, dense)
        fused_ns = perf_counter_ns() - start
        ranked = rerank(case, fused, words, similarity)
        rank_ns = perf_counter_ns() - start
        results[key] = {}

        # 各方式の出力前にも閲覧範囲と時点を再検査する。
        for mode, order, ns in [
            ("B", dense, dense_ns), ("C", fused, fused_ns),
            ("D", ranked, rank_ns),
        ]:
            top = [k for k in order[:5] if allowed(documents[k])]
            results[key][mode] = dict(top=top, ns=ns)

    # 評価側へ ID と累積時間だけを返す。
    return results


def main():
    """案件ファイルと資料ファイルを読み検索結果を保存する。

    INPUT: なし。コマンドラインで案件、資料、保存先を順に指定。
    OUTPUT: None。結果を JSON に保存。既存なら FileExistsError。
    """
    cases, docs, output = map(Path, sys.argv[1:])
    result = search(
        json.loads(cases.read_bytes()), json.loads(docs.read_bytes())
    )

    # 既存の計測記録を上書きしない。
    with output.open("x", encoding="utf8") as stream:
        json.dump(result, stream, indent=2)


if __name__ == "__main__":
    os.environ["HF_HUB_OFFLINE"] = "1"
    main()
