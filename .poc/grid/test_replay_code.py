"""誤記の事後分析で順位を再現し、別の入力を混ぜないことを確認する。"""

from types import SimpleNamespace

import pytest

from replay_code import replay


def test_replay():
    """正値と誤値の入替えおよび再現失敗時の停止を検査する。

    INPUT: なし。
    OUTPUT: None。元順位と誤記の扱いが異なれば試験が失敗する。
    """
    def fake_order(case, pool, words, similarity):
        """受付値と同じIDを先頭にするテスト用の順位を作る。

        INPUT: case (dict) はコード、pool (list) は候補、words (dict)
        は単語、similarity (dict) は類似度。
        OUTPUT: list に並べ替えたIDを返す。
        """
        assert set(case) == {"code"} and words == {"a": ["a"], "b": ["b"]}
        assert similarity == {"a": 0.1, "b": 0.2}
        return sorted(pool, key=lambda k: k != case["code"])

    stub = SimpleNamespace(tokens=str.split, allowed=lambda d: True,
                           rerank=fake_order)
    row = dict(rank="custom", meta="code", qid="q", search="sum",
               pool=["b", "a"], top=["a", "b"])
    queries = {"q": dict(product="ignored", code="a", wrong_code="b")}
    docs = {k: dict(text=k) for k in ("a", "b")}
    scores = {"q": dict(dense={"a": 0.1, "b": 0.2})}
    result = replay([row], queries, docs, scores, stub)
    assert result["sum"]["q"]["wrong_code"] == ["b", "a"]
    with pytest.raises(ValueError):
        replay([dict(row, top=[])], queries, docs, scores, stub)
