# PRE-O1　11 pxの同一PNGを復号時に2倍拡大した結果

2026-12-14。**同じ1枚でのコード完全一致は等倍0/6回、2倍6/6回。** 11 pxの合成文を一度だけ描画し、同じPNGの先頭から等倍と縦横2倍の線形補間を交互に6回ずつ実行した。OCR後の文字置換は行っていない。

|復号後の画像|認識した語|コード・全文一致|反復OCR中央値 ms|反復合計中央値 ms|
|---|---|---|---|---|
|560×80|ERR48213|各0/6|1.548|2.359|
|1120×160|ERR-48213|各6/6|4.992|5.812|

中央値は各条件の2〜6回目。合計はPNGの復号・拡大とOCRの時間で、2倍時に3.453 ms増えた。実画像や他の文字列への一般化は未検証。

[初回の記録](RESULTS.md)と原版 measure-ocr.ps1（BF9CCDF4）、readings.csv（7EA4D0F8）は変更していない。原版から11 pxだけを選び、復号の比較条件を追加した [compare-ocr.ps1](compare-ocr.ps1)（EE9ADBE9）で今回の[測定値](comparison.csv)（6F54640B）を得た。

```powershell
& .\Final\.poc\ocr\compare-ocr.ps1 | ConvertTo-Csv -NoTypeInformation
```
