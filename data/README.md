# 検証データの復元

Gitには取得元と検証値を記録した [sources.tsv](sources.tsv) だけを収録する。4ソース計10ファイル、合計61,434,335バイト。各配布元の利用条件を確認し、必要な場合だけ取得する。

| 配布元 | 保存先（data/raw 配下） | 版と形式 |
|---|---|---|
| [Huawei PCIC アラーム](https://github.com/gcastle-hub/dataset/tree/a737709ede58db24f3025783c51a9448572640cf/alarm) | alarm | a737709e の tar.gz 3件 |
| [Loghub](https://zenodo.org/records/8196385) | loghub | レコード8196385の Apache・Linux・SSH 各 tar.gz |
| [Customer Support Tickets](https://huggingface.co/datasets/Tobi-Bueck/customer-support-tickets/tree/ddf1c81a5475992c4fa6752bf1e8b4e31f07bbeb) | tickets | ddf1c81a の CSV 3件 |
| [UCI Incident Management](https://archive.ics.uci.edu/dataset/498/incident+management+process+enriched+event+log) | uci | ID 498 の ZIP を incident.zip として保存 |

## Windowsでの一括取得

リポジトリ直下で次のブロックをPowerShellに貼り付ける。Python 3の標準ライブラリを使う。既存ファイルは通信せず検証し、未取得分だけをダウンロードする。サイズとSHA-256が一致したものを未加工で保存する。展開は不要。

```powershell
@'
import csv
import hashlib
from pathlib import Path
from urllib.request import Request, urlopen

root = Path("data/raw").resolve()
with Path("data/sources.tsv").open(encoding="utf-8") as manifest:
    rows = list(csv.DictReader(manifest, delimiter="\t"))
for row in rows:
    path = (root / row["path"]).resolve()
    if root not in path.parents:
        raise SystemExit("Invalid path")
    exists = path.exists()
    if exists:
        content = path.read_bytes()
    else:
        headers = {"User-Agent": "IncidentCopilot-repro/1.0"}
        request = Request(row["url"], headers=headers)
        with urlopen(request, timeout=120) as response:
            content = response.read(int(row["bytes"]) + 1)
    if (len(content) != int(row["bytes"])
            or hashlib.sha256(content).hexdigest() != row["sha256"]):
        raise SystemExit("Mismatch: " + row["path"])
    if not exists:
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as target:
            target.write(content)
    print("OK", row["path"])
'@ | python -B -
```

全10行に `OK` が出れば完了。途中で通信に失敗した場合は再実行できる。手動取得の場合も一覧のURLから同じ相対パスに保存し、上の手順で照合する。`Mismatch` の場合は既存ファイルを退避し、配布元と対象版を確認する。ハッシュを書き換えて通さない。
