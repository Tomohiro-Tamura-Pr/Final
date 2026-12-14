"""凍結済みの候補からコード単独の誤記の影響を調べる事後分析。"""

import hashlib
import importlib.util

from grid_score import OLD, ROOT, inventory, measure, read, save, summary


def replay(rows, queries, docs, scores, legacy):
    """同一の上位20件で、受付コードだけを正値から誤値に変える。

    INPUT: rows (list) は元の出力、queries, docs, scores (各dict) は
    申告、検索資料、保存済みの得点。legacy (module) は旧検索実装。
    OUTPUT: dict に元順位と変更後の上位5件を保存。再現不一致は ValueError。
    """
    words = {k: legacy.tokens(d["text"]) for k, d in docs.items()
             if legacy.allowed(d)}
    paired = {}

    # 既存の正しいコードのみの順位を先に再現し、他の入力を固定する。
    for r in rows:
        if r["rank"] != "custom" or r["meta"] != "code":
            continue
        q, method = r["qid"], r["search"]
        rankings = {}
        for field in ("code", "wrong_code"):
            code = {"code": queries[q][field]}
            ranked = legacy.rerank(
                code, r["pool"], words, scores[q]["dense"]
            )
            rankings[field] = ranked[:5]
        if rankings["code"] != r["top"]:
            raise ValueError((method, q))
        rankings["pool"] = r["pool"]
        paired.setdefault(method, {})[q] = rankings
    return paired


def main():
    """元試験の版を照合し、追加条件だけを別ファイルに集計する。

    INPUT: なし。grid直下の凍結データとrun1.jsonを使用する。
    OUTPUT: None。誤記の影響をcode_sensitivity.jsonへ新規保存する。
    版、問数、順位が不一致の場合は ValueError。
    """
    expected = (
        "0cf87ef13cfcc5f6e042eab91b24b551"
        "b753a17cd4fa37ff5d061944258125bb"
    )
    actual = hashlib.sha256((ROOT / "run1.json").read_bytes()).hexdigest()
    if actual != expected or inventory() != read("lock.json"):
        raise ValueError("changed evidence")
    spec = importlib.util.spec_from_file_location(
        "old_search", OLD / "search/run.py"
    )
    legacy = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(legacy)
    record = read("run1.json")
    pairs = replay(record["rows"], read("data/queries.json"),
                   read("data/docs.json"), record["scores"], legacy)

    # 両条件の全順位を得てから正解を読み、同じ親と資料で採点する。
    gold = read("data/gold.json")
    if len(pairs) != 4 or any(set(c) != set(gold) for c in pairs.values()):
        raise ValueError("incomplete pairs")
    results = {}
    for method, rows in pairs.items():
        results[method] = {}
        for field in ("code", "wrong_code"):
            grades = {q: measure(row[field], row["pool"], gold[q])
                      for q, row in rows.items()}
            results[method][field] = summary(grades, gold)
    save("code_sensitivity.json", dict(results=results, pairs=pairs))


if __name__ == "__main__":
    main()
