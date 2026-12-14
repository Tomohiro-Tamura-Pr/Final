# EXP-02 を別環境と Surface で照合する

各端末で同じコミットを使用する。クローン直後の Final 直下から PowerShell で実行し、端末の別名とコミットSHAを記録する。元の数値は[結果表](matrix.csv)、実行条件は[事前登録](protocol.md)、対象は[開発用56問](README.md)。このデータを未知の評価群として再利用しない。

## 1　モデルなしで3周の保存結果を再採点する

Python 標準ライブラリだけを使用する。既存の仮想環境、追加パッケージ、GPU、モデル取得は不要。参照環境は Python 3.14.10。共有した固定18ファイルのSHA-256、3周の順位と本文得点の一致、保存済みの順位から再計算した問別採点と全60条件の集計を確認する。モデル10ファイル、検索の再実行、計時、区間推定、事後検算の再実行はこの手順に含まない。

```powershell
$ErrorActionPreference = 'Stop'
git rev-parse HEAD
if ($LASTEXITCODE) { throw 'commit' }
Push-Location .poc/grid
try {
@'
import hashlib
from pathlib import Path

import grid_score as g

if not __debug__:
    raise RuntimeError("Turn off Python optimization")
lock = g.read("lock.json")
files = [p for p in lock if "/minilm/" not in p]
assert len(files) == 18
for p in files:
    assert hashlib.sha256(Path(p).read_bytes()).hexdigest() == lock[p], p
gold = g.read("data/gold.json")
visible = g.validate(g.read("data/queries.json"), g.read("data/docs.json"), gold)
first = g.read("run1.json")
for i in (1, 2, 3):
    run = g.read(f"run{i}.json")
    saved = g.read(f"score{i}.json")
    assert len(run["rows"]) == 3360
    assert run["rows"] == first["rows"] and run["scores"] == first["scores"]
    grades = g.collect(run["rows"], gold, visible, run["scores"])
    totals = {k: g.summary(v, gold) for k, v in grades.items()}
    assert grades == saved["detail"] and totals == saved["summary"]
    assert len(totals) == 60
    print("OK", i, len(run["rows"]), sum(t["pass_search"] for t in totals.values()))
for k in ("rrf/both/keep", "rrf/both/custom", "sum/code/custom"):
    t = totals[k]
    print(k, round(t["recall"] * 100, 2), t["prior"], 52-len(t["lost_current"]))
'@ | python -B -X utf8 -
    if ($LASTEXITCODE) { throw 'check failed' }
} finally {
    Pop-Location
}
```

各周で `OK 周番号 3360 36` が出る。続く3行の列は平均Recall@5（%）、過去例の取得問数（全56問）、現行手順の取得問数（全52問）。異なる場合はコミット、作業ツリーの変更、Pythonの版とエラーを先に確認する。

```text
rrf/both/keep 92.95 46 46
rrf/both/custom 73.4 34 39
sum/code/custom 96.15 45 51
```

## 2　同じモデルがある Windows 環境で検索を再実行する場合

Windows 上の PowerShell を使う。固定版は[ピークメモリの取得](engine/run_grid.py#L298)と[集計](compare_runs.py#L62)に Windows の `peak_wset` を使用する。その他のOSでは手順1の保存結果の再採点までとする。旧検索の README は固定版の一部で、旧実験自体の再実行に必要なファイルは含まない。

[環境記録](environment.json)と照合し、torch、transformers、psutil などを利用できる Python を有効にする。クローンした Final の親フォルダーに `Week-5/Day23/_day23/models/minilm/` が必要。[固定版](lock.json)にある MiniLM 10ファイルは別管理。未配置・不一致ならここで止め、手順1のみを実施済みと記録する。端末ごとにOS、CPU、RAM、電源設定、パッケージ版、開始・終了UTCも控える。

元の結果を残すため、同じ親フォルダーに一意の名前で実行用コピーを展開する。次の操作は書込み可能な親フォルダーと一時フォルダーが必要。作業先には記録済みの検索出力を含めない。

```powershell
$ErrorActionPreference = 'Stop'
$rev = git rev-parse --verify HEAD
if ($LASTEXITCODE) { throw 'commit' }
$work = Join-Path (Split-Path (Get-Location).Path -Parent) ("grid-" + [guid]::NewGuid())
$zip = Join-Path $env:TEMP ("grid-" + [guid]::NewGuid().ToString() + ".zip")
$paths = @('docs/ACCEPTANCE.md','docs/POC_VALIDATION.md','docs/POC_SCORECARD.md',
    '.poc/loop/lock.json','.poc/loop/search/run.py','.poc/loop/search/README.md',
    '.poc/grid/data','.poc/grid/engine','.poc/grid/grid_score.py',
    '.poc/grid/compare_runs.py','.poc/grid/test_grid.py','.poc/grid/protocol.md',
    '.poc/grid/environment.json','.poc/grid/labels.json','.poc/grid/lock.json')
git archive --format=zip --output=$zip $rev -- $paths
if ($LASTEXITCODE) { throw 'archive' }
Expand-Archive -LiteralPath $zip -DestinationPath $work
$original = (Resolve-Path .poc/grid).Path
Set-Location (Join-Path $work '.poc/grid')
$py = (Get-Command python -CommandType Application | Select-Object -First 1).Source
& $py -B -c "from grid_score import inventory,read; import sys; sys.exit(int(inventory()!=read('lock.json')))"
if ($LASTEXITCODE) { throw 'inventory' }
Write-Output "$rev $work"
```

同じ PowerShell セッションで実行用コピーに移動したまま、固定28ファイルすべての照合に成功した場合だけ以下を実行する。

```powershell
$env:HF_HUB_OFFLINE = '1'
$env:TRANSFORMERS_OFFLINE = '1'
$env:HF_HUB_DISABLE_TELEMETRY = '1'
foreach ($i in 1..3) {
    $offset = 20 * ($i - 1)
    & $py -B -X utf8 engine/run_grid.py data/queries.json data/docs.json "run$i.json" --bench 100 --offset $offset
    if ($LASTEXITCODE) { throw 'search' }
    & $py -B -X utf8 grid_score.py "run$i.json" "score$i.json"
    if ($LASTEXITCODE) { throw 'score' }
}
& $py -B compare_runs.py
if ($LASTEXITCODE) { throw 'repeatability' }
& $py -B -c "from grid_score import read; from pathlib import Path; import sys; p=Path(sys.argv[1]); a=read(p/'run1.json'); b=read('run1.json'); print('rows', a['rows']==b['rows'], 'scores', a['scores']==b['scores'], 'grades', read(p/'score1.json')==read('score1.json'))" $original
```

`compare_runs.py` はその端末内の3周を検査する。最後の行は元端末との候補・順位、本文得点、採点の完全一致をそれぞれ表示する。False が出た項目は不一致として、問IDと条件ごとに差を調べる。小数の差と順位・採点の差を分ける。生の run ファイルは時間や資源使用量を含むためファイル全体の一致を求めない。検索p95は端末別・周別の `reproduction.json` で比べる。今回の事後検算は元の run1.json 専用であり、このコピーで再実行しない。
