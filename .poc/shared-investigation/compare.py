"""合成した申告列で個別照合 A と共通照合の再利用 B を比較する。"""

import gc
import json
import sys
import tracemalloc
from hashlib import sha256
from pathlib import Path
from statistics import median
from time import get_clock_info, perf_counter_ns


ROOT = Path(__file__).resolve().parent
REPEATS = 1000


def lookup(evidence, key):
    """指定時点で閲覧できる根拠を入力順に取り出す。

    INPUT
        evidence (list): 各版の完全な証拠一覧。
        key (tuple): 依存先、時間帯、版、閲覧範囲の順の照合条件。
    OUTPUT
        list: 条件が一致した根拠の参照番号。該当なしなら空リスト。
    """
    dep, window, version, scope = key

    # 同じ依存先・時間帯・版から公開分と指定範囲の参照番号を返す。
    return [
        ref
        for target, period, revision, access, ref in evidence
        if (
            target == dep and period == window and revision == version
            and access in ("public", scope)
        )
    ]


def evaluate(case, shared):
    """再送を除き各申告の帰属をその時点の証拠で判定する。

    INPUT
        case (dict): 単一事例の証拠 evidence と申告列 events。
        shared (bool): True の場合だけ共通照合の結果を再利用する。
    OUTPUT
        dict: 判定と根拠の列、照合・再利用・版変更時の再照合・個別判定数。
    """
    cache = {} if shared else None
    seen = set()
    versions = {}
    outputs = []
    scans = reused = rescans = 0

    # 同じ案件でも新しい配信なら、変更後の条件で個別に判定する。
    for delivery, _, dep, window, version, scope, conflict in case["events"]:

        # 再送は数に含めず、経路不明は共通照合せずに記録する。
        if delivery in seen:
            outputs.append(["replay", []])
            continue
        seen.add(delivery)
        if dep is None:
            outputs.append(["unknown", []])
            continue

        # B では空の照合結果も含めて、全条件が同じときだけ使い回す。
        key = dep, window, version, scope
        group = dep, window
        if shared and key in cache:
            refs = cache[key]
            reused += 1
        else:
            refs = lookup(case["evidence"], key)
            scans += 1

            # 同じ依存先・時間帯の直前の版から切り替わった照合を数える。
            if group in versions and versions[group] != version:
                rescans += 1
            if shared:
                cache[key] = refs
        versions[group] = version

        # 矛盾があれば別件、根拠がなければ保留し、候補だけ根拠を添える。
        if conflict:
            outputs.append(["separate", []])
        elif not refs:
            outputs.append(["hold", []])
        else:
            outputs.append(["candidate", refs])

    # 再送を除いた配信数を個別判定数とし、経路不明も含めて返す。
    return {
        "outputs": outputs,
        "scans": scans,
        "reused": reused,
        "version_rescans": rescans,
        "individual": len(seen),
    }


def verify(cases, expected):
    """手作業で確定した正解と両案の全出力を計測前に照合する。

    INPUT
        cases (dict): 事例名ごとの証拠と申告列。
        expected (dict): 各事例で期待する判定と根拠の列。
    OUTPUT
        dict: 事例別・案別の照合済み結果。未定義・不一致なら ValueError。
    """
    checks = {}

    # 事例の欠落や空の正解列があれば計測を中止する。
    if cases.keys() != {"vpn", "app"} or cases.keys() != expected.keys():
        raise ValueError("Missing or unexpected scenario")
    for name, case in cases.items():
        if not expected[name] or len(expected[name]) != len(case["events"]):
            raise ValueError(f"{name}: missing or extra answers")
        checks[name] = {}

        # 状態と参照番号を入力順に照合し、不一致の位置を通知する。
        for mode in "AB":
            result = evaluate(case, mode == "B")
            pairs = zip(result["outputs"], expected[name], strict=True)
            for index, (actual, answer) in enumerate(pairs, 1):
                if actual != answer:
                    raise ValueError(f"{name}/{mode}: mismatch at {index}")
            checks[name][mode] = result

    # 計測後の再確認と記録に使う結果を返す。
    return checks


def measure(case, checks):
    """検証後の初回と反復を計時し、別の実行でピークメモリを測る。

    INPUT
        case (dict): 計測する証拠と申告列。
        checks (dict): 両案の検証済み結果。
    OUTPUT
        tuple: 案別集計 summary (dict) と反復時間 samples (dict) の順。
        計測中の判定や件数が変わった場合は ValueError。
    """
    summary = {"A": {}, "B": {}}
    samples = {"A": [], "B": []}

    # 初回を分離し、反復では各案が先行する回数を等しくする。
    for iteration in range(REPEATS + 1):
        order = "BA" if iteration and iteration % 2 == 0 else "AB"
        for mode in order:
            shared = mode == "B"
            start = perf_counter_ns()
            result = evaluate(case, shared)
            elapsed = perf_counter_ns() - start

            # 正解との再照合と結果の解放は計時外で行う。
            if result != checks[mode]:
                raise ValueError(f"{mode}: result changed at {iteration}")
            del result
            if iteration == 0:
                summary[mode]["initial_ns"] = elapsed
            else:
                samples[mode].append(elapsed)

    # 反復時間の中央値と、小さい順で全体の95%に達する値を求める。
    for mode, times in samples.items():
        summary[mode]["median_ns"] = median(times)
        summary[mode]["p95_ns"] = sorted(times)[REPEATS * 95 // 100 - 1]

        # 両案とも回収後に追跡を開始し、入力を除いた割当量を測る。
        gc.collect()
        tracemalloc.start()
        try:
            result = evaluate(case, mode == "B")
            _, peak = tracemalloc.get_traced_memory()
        finally:
            tracemalloc.stop()
        if result != checks[mode]:
            raise ValueError(f"{mode}: result changed during memory check")
        summary[mode]["peak_bytes"] = peak
        del result

    # 再集計できるよう案別集計と計測順の生データを返す。
    return summary, samples


def main():
    """入力と実装の版を固定し、各事例の全件と先頭だけを比較する。

    INPUT
        引数なし。同じフォルダの cases.json と expected.json を読む。
    OUTPUT
        None: results.json に照合結果と集計、samples.json に反復時間を保存。
        正解不備や結果の不一致では ValueError。既存記録があれば FileExistsError。
    """
    results_path = ROOT / "results.json"
    samples_path = ROOT / "samples.json"

    # 過去の測定結果を誤って上書きしないよう計測前に確認する。
    if results_path.exists() or samples_path.exists():
        raise FileExistsError("Measurement files already exist")
    files = {
        name: (ROOT / name).read_bytes()
        for name in ("cases.json", "expected.json", "compare.py")
    }
    cases = json.loads(files["cases.json"])
    expected = json.loads(files["expected.json"])
    checks = verify(cases, expected)

    # 先頭だけの入力と正解も計測に先立って切り出し、両案を検証する。
    first_cases = {
        name: {**case, "events": case["events"][:1]}
        for name, case in cases.items()
    }
    first_checks = verify(
        first_cases, {name: rows[:1] for name, rows in expected.items()}
    )
    results = {
        "sha256": {k: sha256(v).hexdigest() for k, v in files.items()},
        "python": sys.version,
        "platform": sys.platform,
        "clock_resolution_s": get_clock_info("perf_counter").resolution,
        "repeats_per_mode": REPEATS,
        "order": "initial AB, then AB/BA alternating",
        "checks": checks,
        "timings": {},
    }
    samples = {}

    # 各事例の全件と先頭だけを、準備時間を含めずに別々に測る。
    for name, case in cases.items():
        timings = results["timings"][name] = {}
        raw = samples[name] = {}
        timings["full"], raw["full"] = measure(case, checks[name])
        timings["first"], raw["first"] = measure(
            first_cases[name], first_checks[name]
        )

    # 検算用の反復時間を保存し、そのハッシュを集計結果に残す。
    data = json.dumps(samples).encode("utf-8")
    samples_path.write_bytes(data)
    results["sha256"]["samples.json"] = sha256(data).hexdigest()
    results_path.write_text(json.dumps(results, indent=2), encoding="utf-8")


if __name__ == "__main__":
    main()
