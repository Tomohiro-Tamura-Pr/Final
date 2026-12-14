"""自作資料と固定ベクトルだけで EXP-02 の検索と計時手順を確かめる。"""

from unittest.mock import Mock

import pytest

import run_grid as grid


CASE = dict(
    query="alpha", product="FluxOS", code="C9",
    wrong_product="FluxOn", wrong_code="C8",
)


def document(text, role="desk", minute=20):
    """試験用の小さな資料を作る。

    INPUT: text (str) は本文、role (str) は権限、minute (int) は時刻。
    OUTPUT: 検索に渡す一資料 (dict)。
    """

    # 境界時刻と許可ロールを既定値にした資料を返す。
    return dict(text=text, role=role, minute=minute)


def embed(texts):
    """モデルの代わりに単位ベクトルを返す。

    INPUT: texts (list[str]) は本文リスト。
    OUTPUT: 文数×2 の torch.Tensor (float32)。
    """

    # alpha と同方向または直交する各行を作って検索側に返す。
    return grid.torch.tensor([
        [1.0, 0.0] if text == "alpha" else [0.0, 1.0]
        for text in texts
    ])


def test_grid_permissions_and_legacy_rrf(monkeypatch):
    """認可資料だけで旧 RRF と同じ候補を全条件に供給する。

    INPUT: monkeypatch (pytest.MonkeyPatch) でモデル読込を置き換える。
    OUTPUT: None。条件数、認可、語彙点、旧方式との一致を検査する。
    """
    encoder = Mock(side_effect=embed)
    monkeypatch.setattr(grid, "load_encoder", lambda: encoder)
    docs = {
        "z": document("alpha"),
        "a": document("other"),
        "b": document("alpha", minute=21),
        "c": document("alpha", role="ops"),
    }
    result = grid.run({"q": CASE}, docs, 0, 0)
    rows = result["rows"]
    scores = result["scores"]["q"]
    words = {"a": ["other"], "z": ["alpha"]}
    expected = grid.legacy.fuse(
        "alpha", grid.legacy.lexical_index(words), ["z", "a"]
    )
    assert len({(r["search"], r["meta"], r["rank"]) for r in rows}) == 60
    assert encoder.call_count == 2
    assert encoder.call_args_list[0].args == (["other", "alpha"],)
    assert scores["dense"] == {"a": 0.0, "z": 1.0}
    assert scores["bm25"]["a"] == 0 < scores["bm25"]["z"]
    assert all(
        row["pool"] == (["z"] if row["search"] == "bm25" else expected)
        for row in rows
    )
    assert all(row["top"] == row["pool"] for row in rows)


def test_normalization_and_missing_matches():
    """未一致資料、全同点、ID 順、逆順位の同点を検査する。

    INPUT: なし。
    OUTPUT: None。各方式の候補と得点を検査する。
    """
    words = {"z": ["alpha", "alpha"], "a": ["alpha", "beta"]}
    index = grid.legacy.lexical_index(words)
    dense = {"z": -0.8, "a": -0.1}
    pools, _ = grid.rankings("alpha", words, index, dense, grid.SEARCHES)
    assert pools["sum"] == pools["rrf"] == ["a", "z"]
    pools, scores = grid.rankings(
        "missing", words, index, {"z": 0.1, "a": 0.1}, grid.SEARCHES
    )
    assert scores == {"a": 0.0, "z": 0.0} and not pools["bm25"]
    assert pools["sum"] == pools["dense"] == pools["rrf"] == ["a", "z"]
    assert grid.normalize(dense) == {"a": 1.0, "z": 0.0}
    assert grid.normalize({"z": 0.2, "a": 0.2}) == {"z": 0, "a": 0}


def test_rank_scope_and_variants():
    """完全一致と独自式の差、誤記の交替と候補範囲を確認する。

    INPUT: なし。
    OUTPUT: None。各方式の先頭順位と20件の候補を検査する。
    """
    docs = {f"d{i:02}": document("other") for i in range(21)}
    docs["d01"] = document("FluxOSx C90")
    docs["d02"] = document("Flux OS C-9")
    docs["d03"] = document("fluxos")
    docs["d04"] = document("C9")
    docs["d20"] = document("FluxOS C9")
    search = grid.build_search(docs, embed)
    rows, _ = search("q", CASE, 0, grid.CONDITIONS)
    tops = {
        (r["meta"], r["rank"]): r["top"]
        for r in rows if r["search"] == "dense"
    }
    assert all(len(r["pool"]) <= 20 and "d20" not in r["top"] for r in rows)
    assert tops["both", "exact"][:2] == ["d03", "d04"]
    assert tops["both", "custom"][0] == "d02"
    assert tops["none", "custom"] == tops["both", "keep"]
    assert tops["wrong", "exact"] == tops["code", "exact"]
    assert grid.metadata(CASE, 1)["wrong"] == dict(product="FluxOS", code="C8")


def test_isolated_measurements(monkeypatch):
    """各条件を再計算し、周回別に反転・循環することを確認する。

    INPUT: monkeypatch (pytest.MonkeyPatch) でモデル読込を置き換える。
    OUTPUT: None。呼出数、記録数、先頭条件、質問順を検査する。
    """
    encoder = Mock(side_effect=embed)
    monkeypatch.setattr(grid, "load_encoder", lambda: encoder)
    timing = grid.run(
        {"b": CASE, "a": CASE}, {"d": document("alpha")}, 2, 20
    )["timing"]
    samples = timing["samples"]
    assert len(samples) == 120 and len(timing["warmup"]) == 600

    # 索引1回、通常2問に加え、各周で意味検索を要する45＋4条件。
    assert encoder.call_count == 1 + 2 + 12 * 49
    assert [row["qid"] for row in samples] == ["a"] * 60 + ["b"] * 60
    assert [
        (samples[i]["search"], samples[i]["meta"], samples[i]["rank"])
        for i in (0, 1, 60, 61)
    ] == [grid.CONDITIONS[i] for i in (20, 21, 21, 20)]
    assert all(row["ns"] >= 0 for row in samples)


def test_empty_index_and_drift():
    """認可資料なしの空順位と比較不一致時の停止を確認する。

    INPUT: なし。
    OUTPUT: None。空順位と RuntimeError を検査する。
    """
    search = grid.build_search({"d": document("alpha", minute=21)}, embed)
    rows, _ = search("q", CASE, 0, grid.CONDITIONS)
    assert all(not row["pool"] and not row["top"] for row in rows)
    rows[0]["top"] = ["changed"]
    with pytest.raises(RuntimeError, match="rank drift"):
        grid.measure(search, {"q": CASE}, {"q": rows}, 1, 0)


def test_output_protection(monkeypatch):
    """既存ファイルの上書きを拒む。

    INPUT: monkeypatch (pytest.MonkeyPatch) は CLI 引数を置換する。
    OUTPUT: None。読み込み前の FileExistsError を検査する。
    """
    monkeypatch.setattr("sys.argv", ["run_grid.py", "q", "d", __file__])
    with pytest.raises(FileExistsError):
        grid.main()
