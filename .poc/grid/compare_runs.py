"""3回の順位照合と各プロセスの検索時間を独立に集計する。"""

import math
from collections import Counter, defaultdict

from grid_score import CELLS, inventory, read, save


def check_samples(records, count, qids, offset):
    """測定順と同じ問の使用を検査する。

    INPUT: records (list) は全測定、count (int) は反復数、
    qids (list) は昇順の質問ID、offset (int) は開始位置。
    OUTPUT: dict に各条件の時間と先頭回数を返す。不整合は ValueError。
    """
    timings = defaultdict(list)
    heads = Counter()
    if len(records) != count * len(CELLS):
        raise ValueError("sample size")

    # 毎周の開始条件と反転方向を実際の順序と照合する。
    for i, record in enumerate(records):
        turn, position = divmod(i, len(CELLS))
        step = 1 if turn % 2 == 0 else -1
        index = (offset + turn + position * step) % len(CELLS)
        cell = "/".join(record[k] for k in ("search", "meta", "rank"))
        if (cell != CELLS[index] or record["ns"] <= 0
                or record["qid"] != qids[turn % len(qids)]):
            raise ValueError((turn, position))
        timings[cell].append(record["ns"])
        if position == 0:
            heads[cell] += 1

    # 昇順の切上げ順位で求めた各時間をミリ秒単位にそろえる。
    table = {}
    for cell, times in timings.items():
        ordered = sorted(times)
        table[cell] = {p: ordered[math.ceil(count * p / 100) - 1] / 1e6
                       for p in (50, 95, 100)}
    return dict(latency_ms=table, heads=heads)


def check_process(output, offset, qids):
    """各プロセスで準備と測定、CPU時間とメモリを別に集計する。

    INPUT: output (dict) は検索出力、offset (int) は開始位置、
    qids (list) は昇順の質問ID。
    OUTPUT: dict に当該プロセスの計測を返す。条件違いは ValueError。
    """
    t = output["timing"]
    if t["bench"] != 100 or t["offset"] != offset:
        raise ValueError("benchmark configuration")
    check_samples(t["warmup"], 10, qids, offset)
    report = check_samples(t["samples"], 100, qids, offset)
    start = t["resources"]["after_warmup"]
    end = t["resources"]["after_bench"]
    report.update(
        model_s=t["model_ns"] / 1e9,
        index_s=t["index_ns"] / 1e9,
        total_s=(end["clock_ns"] - start["clock_ns"]) / 1e9,
        cpu_s=(end["cpu_ns"] - start["cpu_ns"]) / 1e9,
        peak_mib=end["peak_rss_bytes"] / 2**20,
    )
    return report


def main():
    """3組の出力を比較して同じ質問の重複計上を防ぐ。

    INPUT: なし。grid直下の run1〜3 と score1〜3 を使用する。
    OUTPUT: None。比較結果を reproduction.json に新規保存する。
    版や順位、集計、順番が違えば ValueError。
    """
    if read("lock.json") != inventory():
        raise ValueError("file drift")
    qids = sorted(read("data/queries.json"))
    initial = read("run1.json")
    score = read("score1.json")
    counts = Counter()
    reports = []

    # 方式ごとの順位、本文得点、採点が全プロセスで一致するか検査。
    for i, offset in enumerate((0, 20, 40), 1):
        output = read(f"run{i}.json")
        if (initial["rows"] != output["rows"]
                or initial["scores"] != output["scores"]
                or score != read(f"score{i}.json")):
            raise ValueError(f"nonidentical results for run {i}")
        report = check_process(output, offset, qids)
        counts.update(report["heads"])
        reports.append(report)
    if counts != Counter({key: 5 for key in CELLS}):
        raise ValueError("unbalanced order")
    save("reproduction.json", dict(runs=reports, matched=True))


if __name__ == "__main__":
    main()
