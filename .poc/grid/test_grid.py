"""検索の採点、正解件数、権限、固定した条件の回帰試験。"""

import itertools
import math

import pytest

import grid_score as grid
from compare_runs import check_samples


def inputs():
    """実際の正解表を参照せず、件数だけを合わせる。

    INPUT: なし。
    OUTPUT: (queries, docs, gold) の順に3個の dict を返す。
    """
    queries = {i: dict(query=str(i), product="a", code="b",
                       wrong_product="c", wrong_code="d") for i in range(56)}
    docs = {k: dict(role="desk", minute=20) for k in range(20)}
    groups = itertools.product(grid.DOMAINS, ("link", "exclude", "hold"))
    gold = {}

    # 各領域の組に4問を割り当て、代表48問を用意する。
    for domain, decision in groups:
        for _ in range(4):
            gold[len(gold)] = dict(
                domain=domain, decision=decision, prior=1,
                relevant=[1, 2], current=[2],
            )

    # 過去例がなくても正解資料がある場合を4問含める。
    for i in range(48, 56):
        gold[i] = dict(domain="extra", decision="extra", prior=None,
                       relevant=[2] if i < 52 else [], current=[])
    return queries, docs, gold


def test_summary():
    """過去例、資料回収、完全取得、現行手順の分母を検証する。

    INPUT: なし。
    OUTPUT: None。分母や正解の扱いが違えば AssertionError。
    """
    queries, docs, gold = inputs()
    allowed = grid.validate(queries, docs, gold)
    items = {k: grid.measure([2], [2], v) for k, v in gold.items()}
    result = grid.summary(items, gold)
    assert (len(allowed), result["positive"], result["all_questions"],
            result["current_questions"]) == (20, 52, 56, 48)
    assert result["recall"] == 28 / 52 and not result["pass_search"]
    assert result["complete"] == 4 and result["prior"] == 0
    assert result["no_gold_with_hits"] == 4 and not result["lost_current"]


def test_miss_stage_and_gain():
    """途中で落ちた現行手順と元候補にない手順を分ける。

    INPUT: なし。
    OUTPUT: None。漏れた段階または順位得点が違えば AssertionError。
    """
    label = dict(prior=1, current=[2], relevant=[1, 2, 3])
    record = grid.measure([9, 1], [9, 1, 2], label)
    assert record["outside"] == [3] and record["dropped"] == [2]
    assert record["lost_current"] == [2] and record["rr"] == 0.5
    gain = 1 / math.log2(3)
    assert record["ndcg"] == pytest.approx(gain / (1 + gain + 0.5))


@pytest.mark.parametrize("change", ["future", "private", "leak", "missing"])
def test_invalid_inputs(change):
    """閲覧対象の違反、答えの混入、母数不足を採点前に止める。

    INPUT: change (str) は壊す条件。
    OUTPUT: None。異常を見逃した場合は試験が失敗する。
    """
    queries, docs, gold = inputs()
    docs[21] = dict(role="desk", minute=20)
    if change == "future":
        docs[1]["minute"] = 21
    elif change == "private":
        docs[1]["role"] = "other"
    elif change == "leak":
        queries[0]["decision"] = "link"
    else:
        del gold[0]
    with pytest.raises(ValueError):
        grid.validate(queries, docs, gold)


def test_collect():
    """全60条件に対し、正常な空順位と不正な出力を区別する。

    INPUT: なし。
    OUTPUT: None。出力検査が不正なら試験が失敗する。
    """
    label = {1: dict(relevant=[1], current=[], prior=1)}
    scores = {1: dict(bm25={1: 0}, dense={1: 0.2})}
    rows = []

    # 語彙だけは一致なし、その他は許可された全資料が候補になる。
    for s, m, r in itertools.product(grid.SEARCH, grid.META, grid.RANK):
        pool = [] if s == "bm25" else [1]
        rows.append(dict(qid=1, search=s, meta=m, rank=r, pool=pool,
                         top=pool))
    result = grid.collect(rows, label, {1}, scores)
    assert len(result) == 60 and result["bm25/both/keep"][1]["recall"] == 0

    # 欠落、同一条件の重複、権限外の候補、順位重複を順に作る。
    for invalid in (rows[1:], rows + rows[:1],
                    [dict(rows[0], pool=[2], top=[2])] + rows[1:],
                    [dict(rows[0], pool=[1, 1], top=[1, 1])] + rows[1:]):
        with pytest.raises(ValueError):
            grid.collect(invalid, label, {1}, scores)

    # 全方式で同じ件数を落としても成立しないことを確認する。
    with pytest.raises(ValueError):
        grid.collect([dict(r, pool=[], top=[]) for r in rows], label,
                     {1}, scores)
    with pytest.raises(ValueError):
        grid.collect(rows, label, {1}, {})
    with pytest.raises(ValueError):
        grid.collect(rows, label, {1, 2}, scores)


def test_paired():
    """全代表問で同じ差がある場合に正しい区間を返す。

    INPUT: なし。
    OUTPUT: None。追加問が混入した場合は AssertionError。
    """
    gold = inputs()[-1]
    first = {k: dict(recall=0) for k in gold}
    second = {k: dict(recall=int(k < 48)) for k in gold}
    result = grid.paired(first, second, gold)
    assert result["improved"] == 48 and result["adjusted"] == [1, 1]


def test_measurement_order():
    """計時順序と切上げ順位を合成した測定値で確認する。

    INPUT: なし。
    OUTPUT: None。順序違反を見逃すか集計が違えば試験が失敗する。
    """
    rows = []
    for cell in grid.CELLS:
        search, meta, rank = cell.split("/")
        rows.append(dict(qid="x", search=search, meta=meta, rank=rank,
                         ns=2000000))
    result = check_samples(rows, 1, ["x"], 0)
    assert result["latency_ms"][grid.CELLS[0]][95] == 2
    with pytest.raises(ValueError):
        check_samples(rows, 1, ["x"], 1)
