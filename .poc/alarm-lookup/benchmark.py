"""公開アラームから同種別の直近候補を取り出す時間を比較する。"""

import csv
import io
import platform
import sqlite3
import tarfile
from bisect import bisect_left, bisect_right
from collections import defaultdict
from contextlib import closing
from math import ceil
from pathlib import Path
from time import perf_counter_ns


SOURCE = Path(__file__).resolve().parents[2] / "data/raw/alarm"
NAME = "25V_474N_Microwave"
SQL = (
    "SELECT line FROM alarms WHERE alarm_id = ? "
    "AND start_timestamp BETWEEN ? - 30 AND ?"
)
INDEX = "CREATE INDEX by_kind_time ON alarms(alarm_id, start_timestamp)"


def lookup(db, key):
    """同種別の直近30原単位に該当するCSV行番号を取得する。

    INPUT:
        db (sqlite3.Connection): 公開アラームを格納したメモリDB。
        key (tuple[int, int]): 種別と基準時刻。
    OUTPUT:
        list[tuple[int]]: 両端を含む候補の行番号。順序は問わない。
    """
    kind, stamp = key

    # 計測対象に全行の取得を含め、照合用の並べ替えは呼出側で行う。
    return db.execute(SQL, (kind, stamp, stamp)).fetchall()


def main():
    """同じ入力と検索条件で索引の有無を比較する。

    INPUT:
        なし。公開アーカイブ内のAlarm.csvを読み取る。
    OUTPUT:
        None: 実行計画、構築時間、照合件数と検索時間を表示する。
    """
    with tarfile.open(SOURCE / f"{NAME}.tar.gz", "r:gz") as archive:
        stream = archive.extractfile(f"{NAME}/Alarm.csv")
        reader = csv.DictReader(io.TextIOWrapper(stream, encoding="utf-8"))

        # 同時刻・同種別でもヘッダーを含むCSV行番号で識別する。
        rows = [
            (
                reader.line_num,
                int(row["alarm_id"]),
                int(row["start_timestamp"]),
            )
            for row in reader
        ]
    assert len(rows) == 48_572
    times = defaultdict(list)

    # 種別ごとの時刻列を作り、全候補窓から最多の窓を探す。
    for _, kind, stamp in rows:
        times[kind].append(stamp)
    counts = {}
    for kind, stamps in times.items():
        stamps.sort()
        for stamp in stamps:
            counts[kind, stamp] = bisect_right(stamps, stamp) - bisect_left(
                stamps, stamp - 30
            )
    peak = max(counts, key=counts.get)
    keys = sorted(counts, key=lambda key: (key[1], key[0]))
    keys.remove(peak)
    sample = [keys[i * (len(keys) - 1) // 149] for i in range(150)]
    expected = {}

    # SQLとは独立に元の入力行を走査し、対象行を元の行番号順に残す。
    for kind, stamp in sample + [peak]:
        expected[kind, stamp] = [
            (line,)
            for line, k, t in rows
            if k == kind and 0 <= stamp - t <= 30
        ]
    print(platform.python_version(), sqlite3.sqlite_version)
    print("windows", len(counts), "peak", peak, counts[peak])
    print("sample rows", sum(counts[key] for key in sample))
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute(
            "CREATE TABLE alarms(line INTEGER PRIMARY KEY, "
            "alarm_id INTEGER, start_timestamp INTEGER)"
        )
        db.executemany("INSERT INTO alarms VALUES (?, ?, ?)", rows)
        db.commit()

        # 同じ表で全件走査を測定した後、索引だけを追加する。
        for indexed in (False, True):
            if indexed:
                start = perf_counter_ns()
                db.execute(INDEX)
                print("index ms", (perf_counter_ns() - start) / 1e6)
            plan = db.execute("EXPLAIN QUERY PLAN " + SQL, (0, 0, 0))
            print(plan.fetchone()[3])

            # 各条件を1回ずつウォームアップし、行番号と重複数を照合する。
            for key, target in expected.items():
                assert sorted(lookup(db, key)) == target
                assert len(target) == counts[key]
            print("verified", len(expected))

            # 分散標本は各1回、最多窓は同じ条件で150回計る。
            for name, batch in (("spread", sample), ("peak", [peak] * 150)):
                durations = []
                for key in batch:
                    start = perf_counter_ns()
                    result = lookup(db, key)
                    durations.append(perf_counter_ns() - start)
                    assert sorted(result) == expected[key]
                    del result
                durations.sort()

                # 小さい順に並べ、累積割合が指定値に達する最初の値を示す。
                for p in (50, 95):
                    rank = ceil(len(batch) * p / 100)
                    print(name, f"P{p} ms", durations[rank - 1] / 1e6)


if __name__ == "__main__":
    main()
