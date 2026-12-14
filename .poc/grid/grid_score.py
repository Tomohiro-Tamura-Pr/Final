"""EXP-02 の入力・順位を検査し、固定した分母で比較する。"""

import hashlib
import itertools
import json
import math
import random
import statistics
import sys
from collections import Counter, defaultdict
from pathlib import Path


ROOT = Path(__file__).resolve().parent
OLD = ROOT.parent / "loop"
SEARCH = ("bm25", "dense", "rrf", "sum")
META = ("both", "product", "code", "none", "wrong")
RANK = ("keep", "exact", "custom")
DOMAINS = ("network", "database", "identity", "application")
CELLS = tuple("/".join(v) for v in itertools.product(SEARCH, META, RANK))
CONTRASTS = (
    ("rrf/none/keep", "sum/none/keep"),
    ("rrf/both/exact", "rrf/both/custom"),
    ("rrf/both/custom", "rrf/wrong/custom"),
)


def unique(pairs):
    """JSON 内の同名キーの上書きを検出する。

    INPUT: pairs (list) は名前と値の対。
    OUTPUT: dict を返す。同名があれば ValueError。
    """
    data = dict(pairs)

    # 同じ問の上書きや重複した資料定義を拒否する。
    if len(data) != len(pairs):
        raise ValueError("duplicate key")
    return data


def read(path):
    """UTF-8 の記録を重複キーの検出付きで読む。

    INPUT: path (str または Path) は grid からの相対パスか絶対パス。
    OUTPUT: JSON の辞書またはリスト。重複キーは ValueError。
    """
    return json.loads((ROOT / path).read_bytes(), object_pairs_hook=unique)


def save(path, data):
    """同名の記録を変更せずに保存する。

    INPUT: path (str) は保存先、data (dict) は集計または版情報。
    OUTPUT: None。UTF-8 で新規作成し、既存なら FileExistsError。
    """
    with (ROOT / path).open("x", encoding="utf-8") as stream:
        json.dump(data, stream, ensure_ascii=False, allow_nan=False,
                  sort_keys=True, indent=2)


def inventory():
    """固定する入力と依存ファイルのハッシュを求める。

    INPUT: なし。
    OUTPUT: dict[str, str] として相対パスごとの SHA-256 を返す。
    """
    paths = [
        "protocol.md", "grid_score.py", "test_grid.py", "compare_runs.py",
        "labels.json", "environment.json",
        "../loop/search/run.py", "../loop/search/README.md",
        "../../docs/POC_VALIDATION.md", "../../docs/POC_SCORECARD.md",
        "../../docs/ACCEPTANCE.md", "../loop/lock.json",
    ]

    # 旧検証と同じ重み・トークナイザーの版を照合する。
    for name, expected in read(OLD / "lock.json").items():
        if "/minilm/" in name:
            path = OLD / name
            if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
                raise ValueError(name)
            paths.append("../loop/" + name)

    # 追加の実装と事実資料も含め、欠落や差し替えを検出する。
    for folder in ("data", "engine"):
        for path in sorted((ROOT / folder).rglob("*")):
            if path.is_file() and path.suffix in (".py", ".json", ".md"):
                paths.append(path.relative_to(ROOT).as_posix())
    return {p: hashlib.sha256((ROOT / p).read_bytes()).hexdigest()
            for p in paths}


def validate(queries, docs, gold):
    """実行前に正解件数と資料の権限を検算する。

    INPUT: queries, docs, gold (各dict) は申告、資料、正解表。
    OUTPUT: set で閲覧可能IDを返す。条件不一致は ValueError。
    """
    visible = {k for k, d in docs.items()
               if d["role"] == "desk" and d["minute"] <= 20}
    if set(queries) != set(gold) or len(queries) != 56 or len(visible) < 20:
        raise ValueError("input population")
    targets = Counter()
    extra = Counter()

    # 本文と受付値以外の正解情報が検索入力にあれば停止する。
    fields = {"query", "product", "code", "wrong_product", "wrong_code"}
    for key, q in queries.items():
        if set(q) != fields or not all(
            isinstance(v, str) and v.strip() for v in q.values()
        ):
            raise ValueError(key)
        for name in ("product", "code"):
            if q[name].casefold() == q["wrong_" + name].casefold():
                raise ValueError(key)
        label = gold[key]
        ids = set(label["relevant"])
        current = set(label["current"])
        if (len(ids) != len(label["relevant"]) or len(ids) > 5
                or not current <= ids <= visible):
            raise ValueError(key)

        # 追加質問は過去例がなくても正解KBがあるかを分ける。
        if label["decision"] == "extra" and label["prior"] is None:
            extra[bool(ids)] += 1
        elif label["prior"] in ids:
            targets[label["domain"], label["decision"]] += 1
        else:
            raise ValueError(key)
    expected = {(d, s): 4 for d in DOMAINS
                for s in ("link", "exclude", "hold")}
    if targets != expected or extra != {True: 4, False: 4}:
        raise ValueError("strata")
    return visible


def measure(top, pool, label):
    """正解の位置と欠落段階を一問ごとに記録する。

    INPUT: top, pool (各list) は上位5件と元候補、label (dict) は正解。
    OUTPUT: dict に正解の回収、順位指標、漏れた資料IDを格納する。
    """
    ids = set(label["relevant"])
    places = [i for i, k in enumerate(top, 1) if k in ids]
    ideal = sum(1 / math.log2(i + 2) for i in range(len(ids)))
    gain = sum(1 / math.log2(i + 1) for i in places)

    # 正解資料なしでは順位指標を未定義とし、候補の返却は別記する。
    return dict(
        prior=label["prior"] in top,
        recall=len(places) / len(ids) if ids else None,
        rr=(1 / places[0] if places else 0) if ids else None,
        ndcg=gain / ideal if ids else None,
        outside=sorted(ids.difference(pool)),
        dropped=sorted(ids.intersection(pool).difference(top)),
        lost_current=sorted(set(label["current"]).difference(top)),
        returned=len(top),
    )


def pool_sizes(scores, gold, visible):
    """本文得点の対象を照合し、候補の必要数を求める。

    INPUT: scores, gold (各dict) は全得点と正解、visible (set) は許可ID。
    OUTPUT: dict に質問・方式別の必要数を返す。欠落や漏えいは ValueError。
    """
    if set(scores) != set(gold):
        raise ValueError("score population")
    sizes = {}

    # 語彙検索だけは単語が一致しない問で候補が空でも正常とする。
    for q, points in scores.items():
        if set(points) != {"bm25", "dense"}:
            raise ValueError(q)
        for vector in points.values():
            if set(vector) != visible or not all(
                math.isfinite(v) for v in vector.values()
            ):
                raise ValueError("invalid document scores")
        matched = sum(x > 0 for x in points["bm25"].values())
        for mode in SEARCH:
            size = matched if mode == "bm25" else len(visible)
            sizes[q, mode] = min(size, 20)
    return sizes


def collect(rows, gold, visible, scores):
    """比較条件と各問の欠落・権限違反・候補変更を検出する。

    INPUT: rows (list) は全出力、gold (dict) は正解、visible (set) は許可ID、
    scores (dict) は質問ごとの全資料の語彙点と意味類似度。
    OUTPUT: dict に条件別の問別採点を返す。不整合なら ValueError。
    """
    sizes = pool_sizes(scores, gold, visible)
    results = defaultdict(dict)
    pools = {}
    tied = {}

    # 同じ本文で作った候補群が受付値などで変わらないことを確認する。
    for row in rows:
        q, mode = row["qid"], row["search"]
        cell = "/".join((mode, row["meta"], row["rank"]))
        top, pool = row["top"], row["pool"]
        if (cell not in CELLS or q not in gold or q in results[cell]
                or len(pool) != sizes[q, mode] or len(set(pool)) != len(pool)
                or len(top) != min(5, len(pool)) or len(set(top)) != len(top)
                or not set(top) <= set(pool) <= visible
                or pools.setdefault((q, mode), pool) != pool):
            raise ValueError((cell, q))
        if row["rank"] == "keep" or row["meta"] == "none":
            if top != pool[:5]:
                raise ValueError("changed baseline")

        # 上位20件の順が同じなら、同条件の出力も同じであることを検査。
        key = (q, tuple(pool), row["rank"], row["meta"])
        if tied.setdefault(key, top) != top:
            raise ValueError("inconsistent result")
        results[cell][q] = measure(top, pool, gold[q])
    if set(results) != set(CELLS) or len(rows) != len(CELLS) * len(gold):
        raise ValueError("missing cell or question")
    return dict(results)


def summary(items, gold):
    """固定した分母で各方式を集計する。

    INPUT: items, gold (各dict) は一条件の問別採点、正解。
    OUTPUT: dict に全問と資料あり、現行手順、領域別の集計を返す。
    """
    valid = [r for r in items.values() if r["recall"] is not None]
    means = {m: statistics.mean(r[m] for r in valid)
             for m in ("recall", "rr", "ndcg")}
    hit = sum(r["prior"] for r in items.values())
    procedures = [k for k in items if gold[k]["current"]]
    lost = [k for k in procedures if items[k]["lost_current"]]
    domains = {}

    # 領域ごとの親12件だけを用いて、追加8問とは別に比較する。
    for d in DOMAINS:
        domains[d] = statistics.mean(
            items[k]["recall"] for k, g in gold.items()
            if g["domain"] == d and g["decision"] != "extra"
        )
    return dict(
        **means, prior=hit, all_questions=len(items), positive=len(valid),
        pass_search=means["recall"] >= 0.70 and hit / len(items) >= 0.70,
        complete=sum(r["recall"] == 1 for r in valid),
        outside=sum(len(r["outside"]) for r in valid),
        dropped=sum(len(r["dropped"]) for r in valid),
        current_questions=len(procedures), lost_current=sorted(lost),
        no_gold_with_hits=sum(bool(r["returned"]) for r in items.values()
                              if r["recall"] is None),
        domains=domains,
    )


def paired(first, second, gold):
    """親障害単位の再標本化で二方式の再現率の差を求める。

    INPUT: first, second, gold (各dict) は前後の採点と正解。
    OUTPUT: dict に後者から前者を引いた差、改善数、区間を返す。
    """
    changes = [second[k]["recall"] - first[k]["recall"]
               for k in sorted(gold) if gold[k]["decision"] != "extra"]
    rng = random.Random(4302)
    n = len(changes)

    # 各標本の親を対のまま復元抽出し、昇順の分位点を読む。
    values = sorted(sum(rng.choices(changes, k=n)) / n for _ in range(20000))
    bounds = statistics.quantiles(values, n=120, method="inclusive")
    return dict(
        parents=n, delta=statistics.mean(changes),
        improved=sum(v > 0 for v in changes), tied=changes.count(0),
        worse=sum(v < 0 for v in changes),
        ci95=[bounds[2], bounds[-3]],
        adjusted=[bounds[0], bounds[-1]],
    )


def main():
    """入力を事前固定するか、固定版の順位だけを採点する。

    INPUT: 引数なし。CLI で freeze または順位ファイルと保存先を受け取る。
    OUTPUT: None。版一覧または採点を新規保存。不一致時は ValueError。
    """
    names = ("queries", "docs", "gold")
    inputs = [read("data/" + k + ".json") for k in names]
    visible = validate(*inputs)
    gold = inputs[-1]
    hashes = inventory()
    if sys.argv[1:] == ["freeze"]:
        save("lock.json", hashes)
        return

    # 検証後の編集を検出したら採点を中断し、試行を混ぜない。
    if hashes != read("lock.json"):
        raise ValueError("changed files")
    source, target = sys.argv[1:]
    output = read(source)
    results = collect(output["rows"], gold, visible, output["scores"])
    totals = {c: summary(rows, gold) for c, rows in results.items()}
    contrasts = {a + " -> " + b: paired(results[a], results[b], gold)
                 for a, b in CONTRASTS}
    save(target, dict(summary=totals, contrasts=contrasts, detail=results))


if __name__ == "__main__":
    main()
