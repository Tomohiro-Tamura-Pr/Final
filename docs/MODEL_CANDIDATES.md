# Incident Copilot モデル比較候補

2026-12-14　DEC-042　[検証計画の段階0](POC_VALIDATION.md#L17)の候補台帳。モデル名は各行の一次資料で確認した。生成11、埋め込み8、疎検索・多ベクトル検索2、再順位付け6の計27件。並び順は識別用。比較の問いは仮説であり、採用・実行の決定を含まない。

**0.6Bの3モデルの役割**　G01は根拠を読み回答を作る。E05は申告と資料を検索用ベクトルに変換する。R04は取得済みの候補に関連度を付ける。別々の重みを使い、他の2つを導入せずに1つずつ比較できる。3つを同時に常駐させる前提は置かない。

## 生成・調査先選択

EXP-01で証拠の解釈を比較する。EXP-03の補助分類、EXP-04の呼び分け、EXP-05の調査先選択は[各実験の開始条件](POC_VALIDATION.md#L54)を満たした場合に別々に評価する。

|ID|モデルIDと提供元資料|利用条件の区分|この案件で確かめること|
|---|---|---|---|
|G01|[`Qwen/Qwen3-0.6B`](https://huggingface.co/Qwen/Qwen3-0.6B)|Apache-2.0|追加候補。小型モデルで別障害の反証と手順保留を維持できるか。思考の有無を分ける。|
|G02|[`Qwen/Qwen2.5-0.5B-Instruct`](https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct)|Apache-2.0|旧比較。関連に偏った判断と出力不備を同じ入力で再点検する。|
|G03|[`HuggingFaceTB/SmolLM2-360M-Instruct`](https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct)|Apache-2.0|旧比較。より小さい別系列で誤統合と応答時間を比べる。|
|G04|[`google/gemma-3-1b-it`](https://huggingface.co/google/gemma-3-1b-it)|Gemma規約|別系列の小型対照。条件付きの復旧案と正しい保留を比べる。利用条件の確認が必要。|
|G05|[`HuggingFaceTB/SmolLM2-1.7B-Instruct`](https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct)|Apache-2.0|G03との系列内比較とG06との同規模比較で、複数の反証を扱えるか調べる。|
|G06|[`Qwen/Qwen3-1.7B`](https://huggingface.co/Qwen/Qwen3-1.7B)|Apache-2.0|G01と同系列で規模を上げ、重大な誤りの減少とピークメモリの差を見る。|
|G07|[`Qwen/Qwen3.5-4B`](https://huggingface.co/Qwen/Qwen3.5-4B)|Apache-2.0|従来案。大きなモデルを実行可能な環境で、テキストだけを同じ条件で比較。|
|G08|[`Qwen/Qwen3.5-9B`](https://huggingface.co/Qwen/Qwen3.5-9B)|Apache-2.0|従来案。G07に残る重要な誤りの解消と追加費用を比較。別世代との規模差だけに帰因しない。|
|G09|[`gpt-5.4-nano-2026-03-17`](https://developers.openai.com/api/docs/models/gpt-5.4-nano)|API|大量処理の候補。低優先度への誤分類、定型抽出、根拠IDの正しさを測る。|
|G10|[`gpt-5.4-mini-2026-03-17`](https://developers.openai.com/api/docs/models/gpt-5.4-mini)|API|G09と同じ証拠で根本原因・反証の正答差、訂正量、正答当たり費用を測る。|
|G11|[`gemini-3.6-flash`](https://aistudio.google.com/docs/models/gemini-3.6-flash)|API|従来案の別事業者対照。障害時の動作、根拠の過不足、時間、費用を同条件で比較。|

## 検索・埋め込み

EXP-02で正解資料の回収を比較する。E系の比較では同じ原文・分割・権限に対してモデルごとに索引を作り直す。S系は検索方式も変わるため、E系のモデル交換とは別表にする。

|ID|モデルIDと提供元資料|利用条件の区分|この案件で確かめること|
|---|---|---|---|
|E01|[`sentence-transformers/all-MiniLM-L6-v2`](https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2)|Apache-2.0|旧比較。CPU・384次元の基準。製品名の欠落や似た症状での検索漏れを追う。|
|E02|[`intfloat/multilingual-e5-small`](https://huggingface.co/intfloat/multilingual-e5-small)|MIT|多言語の小型対照。申告と資料の表記・言語が異なる場合を別集計する。|
|E03|[`BAAI/bge-small-en-v1.5`](https://huggingface.co/BAAI/bge-small-en-v1.5)|MIT|英語の小型対照。短い障害申告から正しい過去事例を得られるか。|
|E04|[`BAAI/bge-m3`](https://huggingface.co/BAAI/bge-m3)|MIT|同じ重みで密・疎・複数ベクトルの検索を分け、組み合わせによる回収と索引サイズを比較。|
|E05|[`Qwen/Qwen3-Embedding-0.6B`](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B)|Apache-2.0|従来案。G01とは独立に、コード欠落時のRecallとCPU時間をE01〜03と比較。|
|E06|[`Qwen/Qwen3-Embedding-4B`](https://huggingface.co/Qwen/Qwen3-Embedding-4B)|Apache-2.0|E05が落とす現行の手順や事例を追加取得できるか。再索引時間と容量を併記。|
|E07|[`Qwen/Qwen3-Embedding-8B`](https://huggingface.co/Qwen/Qwen3-Embedding-8B)|Apache-2.0|E06でも重大な取りこぼしが残る場合の追加候補。大規模環境での費用と比較。|
|E08|[`text-embedding-3-small`](https://developers.openai.com/api/docs/models/text-embedding-3-small)|API|外部埋め込み対照。初回と差分の索引費、質問ごとの通信遅延と縮退を測る。|
|S01|[`naver/splade-cocondenser-ensembledistil`](https://huggingface.co/naver/splade-cocondenser-ensembledistil)|CC BY-NC-SA 4.0|学習型の疎検索。BM25との差を調べる文献比較枠。非商用条件があるため顧客利用の権利を確認できるまで実行・採用の対象外。|
|S02|[`colbert-ir/colbertv2.0`](https://huggingface.co/colbert-ir/colbertv2.0)|MIT|語ごとの照合で類似製品を区別できるか。単一ベクトルとの差と索引容量を測る。|

## 再順位付け

EXP-02では同一の候補20件、同じ閲覧権と受付情報を使い、上位5件を保存する。順位維持、完全一致、独自スコア式の3対照を残す。再順位付けによる検索上の関連度と、実際に手順を適用できるかは別に判定する。

|ID|モデルIDと提供元資料|利用条件の区分|この案件で確かめること|
|---|---|---|---|
|R01|[`cross-encoder/ms-marco-MiniLM-L6-v2`](https://huggingface.co/cross-encoder/ms-marco-MiniLM-L6-v2)|Apache-2.0|英語の質問と資料を一緒に評価する対照。受付情報を欠くときの改善とCPU時間を測る。|
|R02|[`BAAI/bge-reranker-base`](https://huggingface.co/BAAI/bge-reranker-base)|MIT|R01と同じ上位20件で、現行手順と類似する別製品の順位を比較。|
|R03|[`BAAI/bge-reranker-v2-m3`](https://huggingface.co/BAAI/bge-reranker-v2-m3)|Apache-2.0|多言語・表記差のある候補を同じ資料集合で比較。|
|R04|[`Qwen/Qwen3-Reranker-0.6B`](https://huggingface.co/Qwen/Qwen3-Reranker-0.6B)|Apache-2.0|指示と質問・資料の組を評価。G01・E05から独立して入れ替え、取りこぼしと遅延を測る。|
|R05|[`rerank-v5.0-fast`](https://docs.cohere.com/docs/rerank-overview)|API|Cohereの外部再順位付け。許可済み資料20件の送信費・遅延・失敗率を含める。|
|R06|[`rerank-v5.0-pro`](https://docs.cohere.com/docs/rerank-overview)|API|R05からの追加費用に対し、重要な手順の脱落を減らせるか比較。|

## 最初に切り分ける比較

|比較|固定するもの|変更するものと判定|
|---|---|---|
|生成だけの差|定型表示と同じ保護済み証拠、時系列、手順の版、出力契約、生成上限|G01、G02、G03に同じ問題を1件ずつ渡す。別件除外、証拠不足の保留、根拠のある原因、手順、JSON不備を別集計。既存12問は回帰専用。G04以降は実行環境と許諾を確認した別枠|
|G01の思考設定|重み・精度・入力・総生成トークン上限・制限時間・端末|[公式の切替方法](https://huggingface.co/Qwen/Qwen3-0.6B)に従い `enable_thinking=False` と `True` を別条件にする。最終回答だけを採点し、推論分を含む時間・資源・打切りを集計。最終回答の欠落は失敗。モードを保証できない実装は分ける|
|検索だけの差|生成停止、同じBM25・統合式、順位付け後処理なし|E01、E02、E03、E05を差し替える。E02の接頭辞、E05の指示・プーリング等は各配布仕様と設定を保存。全モデル共通の誤った前処理で比較しない|
|再順位付けだけの差|同一の候補と正解、質問、受付情報|3対照とR01・R04を比較。製品情報が誤った時の現行手順の脱落、正解なしでの誤採用、CPU時間を分ける。誤採用はEXP-06の回答側で判定|
|系列間の組み合わせ|同じ権限・時点、観測証拠、統合式と採点器|E01／E05 × 完全一致／R01／R04 × 定型／G01／G02 の18構成案。取得可能な条件を事前登録し、同一系列だけが有利か、安価な構成でも同じ判断ができるかを比較。未実施の組み合わせを明示する|

**初回60条件との関係**　[初回実行票](POC_VALIDATION.md#L69)は既存のE01と規則を使う。上記の新モデル比較は別の実行票で追加する。新しい回答モデルに置き換えても、検索に失敗した案件と取得後の解釈を誤った案件を分ける。Codexの既存セッションは参考記録で、APIモデルの実測値に置き換えない。

## 実行前に固定する情報

- 旧比較済みはG02・G03の固定証拠による回答とE01の検索。その他は今回の候補。新しい組み合わせは全て未測定。既存モデルのみの指示を維持し、モデルの取得・外部送信・課金には個別の許可が必要。
- ローカル候補はリポジトリのrevision、重みと設定のSHA-256、ライセンスと依存物、推論ライブラリの版、量子化・精度、チャットテンプレート、最大長、スレッド数、同時実行数を固定する。実メモリは重み、索引、推論時のキャッシュを含めて測る。収まらない条件は実行不能と記録し、量子化版の測定を混ぜない。
- APIは契約・保持・処理地域・許可データ、利用可否、単価と確認日、予算上限、要求したIDと応答で確認できた版を登録する。モデルの自動転送や版変更があれば別条件。価格不明は未算定とする。
- 配布元のライセンス表記は調査の入口。重み・コード・事業利用・再配布条件を採用前に確認する。実行や再配布の権利を確認できないものは候補台帳に理由を残す。追加・除外はIDを再利用せず、日付・理由・影響する比較を残す。
