"""VPN申告の判定を事前に定めた2条件の期待値と照合する。"""

import json
from pathlib import Path

import pytest

from correlation import classify


@pytest.mark.parametrize(
    "case, expected",
    [
        ("1", {"A": "調査候補", "B": "調査候補", "C": "調査対象外"}),
        ("2", {"A": "調査候補", "B": "未判定", "C": "調査対象外"}),
    ],
)
def test_correlation(case: str, expected: dict[str, str]) -> None:
    """条件ごとに判定の根拠を表示し、全申告の判定を照合する。

    INPUT
        case（str）: 検証する条件の番号。
        expected（dict[str, str]）: 申告IDごとの期待値。
    OUTPUT
        None。条件・申告・期待・実際・根拠・差分を標準出力に書く。
        判定が一致しない場合は AssertionError が発生する。
    """
    source = Path(__file__).with_name("input.json")
    data = json.loads(source.read_text(encoding="utf-8"))
    actual = {}

    # 各申告の経路を順に取り出し、発報との関係を判定してから期待値と比べる。
    for ticket, route in data["routes"][case].items():
        status, reason = classify(
            data["alarm"],
            data["reported_at"],
            data["routes_observed_at"],
            route,
        )
        actual[ticket] = status
        target = expected[ticket]
        diff = "なし" if status == target else "あり"
        print(f"|{case}|{ticket}|{target}|{status}|{reason}|{diff}|")

    assert actual == expected
