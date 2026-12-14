# Enterprise ITSM Incident Copilot

障害対応で担当者が分散した情報を照合し、復旧方法を判断する作業を支援する。相関・検索・回答等の限定検証を実施し、検索の初回60条件を3周検証済み。統合アプリは未実装。

**技術選定**　[PoC・検証計画](docs/POC_VALIDATION.md) · [具体的な候補27モデル](docs/MODEL_CANDIDATES.md) · [Qwen3-0.6Bを含む比較条件](docs/MODEL_CANDIDATES.md#L55)

[推論を呼ぶ条件](docs/INFERENCE.md) · [比較する業務と技術](docs/EXPERIMENTS.md) · [別PCでの版の照合と実行手順](docs/EXPERIMENTS.md#gitで別pcに渡す設計)

**EXP-02のダブルチェック**　[Surface・別環境での照合手順](.poc/grid/CROSS_CHECK.md) · [検証結果と独立監査](.poc/grid/README.md) · [全60条件](.poc/grid/matrix.csv) · [DEC-043](docs/DECISION_LOG.md#L262)

今回の共有には合成56問、検索資料、正解、比較処理、3周分の順位・得点・採点・計時と事後検算を含む。旧検証からは依存する `.poc/loop/lock.json` と `.poc/loop/search/` の `run.py`、`README.md` だけを収録した。その他のローカル検証、モデル本体、外部データ、配布PDFは含めない。

## 別のPCで再開する

```powershell
git clone https://github.com/Tomohiro-Tamura-Pr/Final.git
Set-Location Final
```

1. [引き継ぎ](HANDOFF.md)冒頭で進捗を確認する。Codexではこのフォルダーを開き、[末尾の開始プロンプト](HANDOFF.md#新規チャット用の開始プロンプト)を新規チャットに貼り付ける。[作業規約](AGENTS.md)の共通規約は単独クローン用に[控え](docs/COMMON_RULES.md)を収録した。
2. 要件照合時は、配布元から正規に入手した英語原本を直下に `AI-Powered_Enterprise_ITSM_Incident_Copilot.pdf` として置く。下記でSHA-256を確認する。日本語参考版、研修教材、利用明細は別管理。原本がない場合は要件の再照合を保留する。
3. 公開データの分析を再現する場合は[取得手順](data/README.md)を実行する。外部データやPDFを指すローカルリンクは配置後に使える。過去の記録中の `Final/` はクローン先のルートを表す。

```powershell
Get-FileHash .\AI-Powered_Enterprise_ITSM_Incident_Copilot.pdf -Algorithm SHA256
# BCF77E3009FF92523BBCE6955EC552F9A3E96F399365FE33BBF4F8C72023274B
```

## 単独検証を再現する場合

検証時の環境はWindows、Python 3.14.10、pytest 9.2.0。次のコマンドはリポジトリ直下から実行する。仮想環境とテスト用のpytestが既にあればセットアップを省略できる。ここではPyTorch等を必要とする検索エンジンのテストを除く。EXP-02の再採点と検索の再実行は[照合手順](.poc/grid/CROSS_CHECK.md)を参照。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install pytest==9.2.0
.\.venv\Scripts\python.exe -B -m pytest --disable-plugin-autoload -q -p no:cacheprovider .poc --ignore=.poc/grid/engine
```

- [共通調査の比較](.poc/shared-investigation/README.md#検証記録と再現方法)は別に標準ライブラリのテスト3件がある。共有版に必要なファイルがあるか確認し、既存の計測記録を上書きしない。
- VPNの2条件とアラーム検索の境界試験の計3件は外部データ不要。入力例とOCRの測定記録はこのプロジェクトの合成例と測定結果。
- SQLiteの計測にはアラームの474台版が必要。復元後に `python -B .poc/alarm-lookup/benchmark.py` を実行し、151条件の一致を確認する。処理時間は端末によって変わる。
- OCRはWindowsの英語認識環境で [初回測定](.poc/ocr/RESULTS.md) と [拡大比較](.poc/ocr/COMPARISON.md) を参照する。リポジトリ直下でのパスは `.\.poc\ocr\measure-ocr.ps1` と `.\.poc\ocr\compare-ocr.ps1`。

## 判断の根拠

[業務課題・費用](docs/BUSINESS.md) · [要件](docs/REQUIREMENTS.md) · [受入条件](docs/ACCEPTANCE.md) · [進行計画](docs/PLAN.md) · [本番設計](docs/PRODUCTION.md) · [試作設計](docs/PROTOTYPE.md) · [検証結果](docs/PRECHECK.md) · [決定記録](docs/DECISION_LOG.md)
