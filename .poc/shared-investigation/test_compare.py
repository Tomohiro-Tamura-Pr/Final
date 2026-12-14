"""共通調査の再利用と計測前の中止条件を固定した合成例で検証する。"""

import json
import unittest

from compare import ROOT, verify


class ComparisonTest(unittest.TestCase):
    """手書き正解と各案の結果および処理回数を照合する。

    INPUT
        methodName (str): unittest が指定するテスト名。
    OUTPUT
        ComparisonTest: 各テスト用の独立したインスタンス。
    """

    def setUp(self):
        """テストごとに入力と正解を読み直す。

        INPUT
            self (ComparisonTest): 実行対象のテスト。
        OUTPUT
            None: self.cases に入力、self.expected に正解を設定する。
        """
        self.cases = json.loads((ROOT / "cases.json").read_bytes())
        self.expected = json.loads((ROOT / "expected.json").read_bytes())

    def test_outputs_and_counts(self):
        """両案の判定と根拠を全件確認し、処理数を手計算と照合する。

        INPUT
            self (ComparisonTest): 合成例と正解を持つテスト。
        OUTPUT
            None: 正解と処理数の不一致をテストの失敗として報告する。
        """
        checks = verify(self.cases, self.expected)

        # 各案の照合、再利用、版変更、再送を除く個別判定の順に比べる。
        counts = {
            "vpn": {"A": (14, 0, 2, 15), "B": (7, 7, 2, 15)},
            "app": {"A": (14, 0, 3, 15), "B": (9, 5, 3, 15)},
        }
        for name, modes in checks.items():
            for mode, result in modes.items():
                with self.subTest(case=name, mode=mode):
                    self.assertEqual(result["outputs"], self.expected[name])
                    actual = (
                        result["scans"], result["reused"],
                        result["version_rescans"], result["individual"],
                    )
                    self.assertEqual(actual, counts[name][mode])

    def test_missing_answer(self):
        """正解が一つでも欠けると計測に進めないことを確かめる。

        INPUT
            self (ComparisonTest): 合成例と正解を持つテスト。
        OUTPUT
            None: 欠落を検出しなければテストの失敗として報告する。
        """
        self.expected["app"].pop()
        with self.assertRaisesRegex(ValueError, "missing or extra answers"):
            verify(self.cases, self.expected)

    def test_scope_mismatch(self):
        """公開分と運用担当向け情報の混同で中止することを確かめる。

        INPUT
            self (ComparisonTest): 合成例と正解を持つテスト。
        OUTPUT
            None: 不一致を検出しなければテストの失敗として報告する。
        """

        # 公開範囲で照合する6番目の正解に閲覧範囲外の根拠を混ぜる。
        self.expected["app"][5][1].append("POOL-33")
        with self.assertRaisesRegex(ValueError, "app/A: mismatch at 6"):
            verify(self.cases, self.expected)
