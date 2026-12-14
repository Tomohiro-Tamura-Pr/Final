"""30原単位の窓の両端と対象外の記録を確認する。"""

import sqlite3
from contextlib import closing

from benchmark import INDEX, lookup


def test_lookup():
    """索引の有無にかかわらず同時刻の候補を全件保持する。

    INPUT:
        なし。メモリ内で境界時刻、未来、別種別の例を用意する。
    OUTPUT:
        None: 取得した行番号が期待値と異なると検証に失敗する。
    """
    with closing(sqlite3.connect(":memory:")) as db:
        db.execute(
            "CREATE TABLE alarms(line INTEGER PRIMARY KEY, "
            "alarm_id INTEGER, start_timestamp INTEGER)"
        )
        db.execute(
            "INSERT INTO alarms VALUES (1,1,69),(2,1,70),(3,1,100),"
            "(4,1,100),(5,1,101),(6,2,100)"
        )

        # 同じ入力で開始・終了の両端を含め、別種別と窓外を除く。
        for indexed in (False, True):
            if indexed:
                db.execute(INDEX)
            assert sorted(lookup(db, (1, 100))) == [(2,), (3,), (4,)]
            assert lookup(db, (1, 68)) == []
