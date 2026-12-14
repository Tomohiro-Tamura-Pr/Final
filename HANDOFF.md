# Final の引き継ぎ

## 現在地と再開手順（2026-12-14）

- GRID-A（DEC-043、圧縮2回）。Lead FDEが「検証を進めてください」と指示。DEC-041〜042の初回EXP-02を既存端末・既存モデルで実行。新規開発群のみ。外部送信、課金、取得、全量生成、製品変更、Gate 3、公開は含めない。
- GRID-A完了。[検証結果](.poc/grid/README.md) B438A416、固定版2B89D037、一覧F9AC6C5B、再現35037D62、事後検算DA48A5FE。60条件×56問×3周で順位・得点・採点一致。RRF順位維持は平均Recall@5 92.95%、現行手順46/52。両項目正解の独自式は73.40%、39/52。事前監査で2点修正、結果と事後検算は独立照合済み。旧式の採用は保留。次は新規チャットで、現行手順の脱落、廃止版の混入と根拠不足時の回答保留を判断。進行中の処理・有効な委任なし。この56問は開発用、選抜・封印群への転用不可。
- MIG-03（圧縮2回）。Lead FDEの指示によりDEC-043の検証結果と別環境・Surfaceでの照合手順をGitHubで共有。旧検証の依存3ファイル以外の未共有分、モデル、個別明細、配布資料、外部データを除く。検証の続きは新規チャットへ。
- MOD-A（DEC-042、圧縮1回）。[候補台帳](docs/MODEL_CANDIDATES.md)に生成用Qwen3-0.6Bを含む27モデルを登録し、[計画](docs/POC_VALIDATION.md)に反映。GitHub共有は設計と関連記録に限定。追加実験のパスはローカル資料。初回60条件は維持。取得・課金・実験・採用保留。
- VAL-A（DEC-041、圧縮1回）。[技術選定のためのPoC・検証計画案](docs/POC_VALIDATION.md)の初版監査後の版8C85D983を作成。VAL-Qの指摘（業務比較、負荷、検索分母、選抜群と実験条件）を修正し再照合済み。既存評価票の閾値を維持し、旧群は回帰用。候補・対照の登録、正解分割、単体・組み合わせ・反復・再構築を経て判断する。既存モデルのみの制約を維持。実験・採用・Gate 3は保留。
- Astra（SEL-02、圧縮1回）。保存済みの問別結果（`.poc/loop/search.scores.json`）の再集計で、正解あり12問のRecall@5はB→Cが改善3・同率8・悪化1（VPNの現行手順）、C→Dが改善3・同率9。全12問に受付製品名とコードがあり、Dで初めて両方を参照。再順位付け方式単独の優位性、固定追加照会に対するEの優位性、顧客環境の費用対効果は未立証。Eは比較基準。採点条件の変更・追加実験・採用なし。
- Astra（SEL-01、圧縮1回）。Lead FDEが[DEC-026](docs/DECISION_LOG.md#L154)・031・035を再確認。顧客向けの技術選定では、研修での利用歴と端末への導入状況を採用根拠から外す。試作と本番で、顧客要件、より単純な代案との比較、得失、未検証条件を示す。方式の実測と個別製品の優位性を区別する。技術採用なし。
- Astra（SUM-01、同一チャットで圧縮1回）。DEC-040までの検証済みの技術・構成、精度と評価点を整理。追加実験・技術採用なし。
- LOOP-A（DEC-040、圧縮0回）。固定比較と監査（`.poc/loop/README.md`） 56DB35DE、lock 9975D80F。A・E・F各12/12、B〜D各1/12。Eを次の基準候補、Fは本番の専門間連携として設計。追加検証は今回の未調整群を開発側へ移し、新規の親障害を使う。実API未検証、Gate 3・外部送信・全量生成・製品変更・課金保留。
- CX-A（圧縮0回）。[Codex参考照合](docs/DECISION_LOG.md#cx-acodexの参考回答と縮退の範囲) は同じ固定抜粋12問で全問一致。CX-Q監査済み。個別正解非開示、一括提示。縮退時に代替生成の指定なし。実API、未知例、停止復帰は未検証。技術採用・送信・課金保留。
- ALL-A（DEC-039、圧縮0回）。既存モデル予備評価（`.poc/evidence/README.md`） と EXP-07（`.poc/reuse7/README.md`）。01・02予備、03・06部分、07計測済み、08は再実施なし。00利用者試行なし、04・05条件未達。2モデルとも全12件で関連と出力。API方式は提案。候補取得・通信・課金・製品変更・全量生成・Gate 3は保留。
- EXP-A8（DEC-038）評価方針承認、実行はEXP-08のみ。結果（`.poc/automatic-correlation/README.md`） 01F89789。A 0、B 1、C 10、D 12例正答。EXP-Q8で事前の配信順の偏りを修正・再照合し、結果監査で必須修正なし。Dの独立プール条件の適用可否と次のEXP-02は判断待ち。モデル取得・本体変更・公開なし。Gate 3保留。圧縮0回。
- MIG-02。Lead FDEの指示でDEC-028と同じ範囲のGitHub共有を更新。DEC-038までの資料とCMP-A1の合成入力・正解・比較処理・テスト・測定記録を含む。配布PDF、外部データ、個別の利用明細は除外。共有時点ではEXP-08とGate 3は保留。
- SPEC-A3（DEC-038）。[PoCの実施順と評価票](docs/POC_SCORECARD.md) 131931F0、[比較計画](docs/EXPERIMENTS.md) 49F2F467、PLAN 32BEE297、DEC 1DAA475D。全9項目。独立監査で採点時刻と手順の入出力を修正・再確認。当時の判断対象は評価案と初回EXP-08だけの実行。未整理の合成記録12例×4方式を端末内で比較し、自動相関の誤りと証拠不足を分ける。推論・モデル取得・外部通信・本体変更なし。提案時点で実験未着手、方式未採用。Astraは同一チャットで圧縮2回を確認。移行後は新規チャットで0回から開始。
- POC-A2（DEC-037）。[推論を呼ぶ条件](docs/INFERENCE.md)と[検証パターン](docs/EXPERIMENTS.md)を整理。当初の次候補はEXP-01（反証の有無を表す正解ラベルを伏せ、同じ証拠で定型処理とモデルを比較）。EXP-07（再利用可能率と更新頻度）は別途。別PC共有は対象コミットに必要なファイルが含まれることを確認してから。追加実験と公開は未承認。
- CMP-13（DEC-035）。技術は未採用。[機能別比較と組み合わせの検証](docs/PLAN.md#機能別の比較と組み合わせの検証)を先行。DEC-036の[初回比較](.poc/shared-investigation/README.md#実測結果)完了。照合28→16回、個別判断30回維持、先頭1件は優劣未判定。ピークメモリ増。適用範囲を広げる検証は未実施。
- G3-13。Gate 2-A通過後の[判断順](docs/PLAN.md#step-13の判断順)。[技術案](docs/ADR.md) 8C4C587F、[作業計画](docs/WORKPLAN.md) B432C9C7、[費用仮説](docs/COST.md) 56ACCC5E。入力・例題の選択は保留。変更時は設計差分を再確認。Gate 3で初回W01〜04と実行範囲を判断する。試作31〜58人時に教材と独立監査等を含めず、期限内完了は未確定。
- TECH-07（DEC-033、方針承認済み）。[実演の全体像](docs/PLAN.md#実演で見せる全体像)と[本番技術の質疑案](docs/PLAN.md#本番では何を使うか)を分離。候補は本番限定。製品・構成の採用、性能、費用は未確定。DEC-032の試作範囲を維持。
- DEMO-06（DEC-032）。[試作の周辺機能と実証範囲](docs/PLAN.md#試作で動かす範囲と発表で示す証拠)を原本p.2〜3・5〜7と照合。外部監視・SSOは模擬可。CI/CDの阻止、権限制御、追跡・監査、障害復旧、負荷は実証が必要。ログ表示の兼用は提案。実装・実証は未着手。
- FUNC-05（⑤）。[機能とエージェントの役割案](docs/PLAN.md#業務に必要な機能とエージェントの役割案)をEngineeringと照合。試作の単一LLMは比較の基準案。本番の専門連携とA2Aプロトコルの採否を区別。構成確定・追加実験は保留。
- DEC-031。全担当は顧客課題を軸に提案の必要性と代案を検証する。実演シナリオに賛同あり。業務効果は未実測。
- ROLE-04（④）。Businessと[導入前後の役割分担案](docs/BUSINESS.md#導入前後の役割分担案)を原本6例で整理。初動の自動化、例外の判断、特権操作の承認、個別の解決確認を区別。[業務比較表](docs/BUSINESS.md#導入前後の業務比較とプロトタイプの範囲)に試作の予定範囲を併記。個別の試作方式はGate 3で判断。
- LOAD-03（③）。Businessと[業務負荷と重複作業](docs/BUSINESS.md#業務負荷と重複作業の見分け方)を原本6例で整理。現場の頻度・工数・削減幅は未測定。
- DEC-030（ASIS-03）。[目的別の集約方針](docs/BUSINESS.md#通知調査作業インシデントの集約)を承認。共通調査、親への関連付け、解決確認後の承認付き一括終了を区別する。一括終了の試作採用は未定。
- DEC-029（ASIS-01・02）。[現状業務図](docs/BUSINESS.md#現状業務とvpnの申告例)は原本p.1に沿って整理済み。サービスデスクと技術者を中心に、[技術者の照合例](docs/BUSINESS.md#vpnの申告を調べる技術者の判断)を申告の範囲・原因候補・担当の3点で整理済み。組織構成や担当順は仮定しない。組織構成の実態は未確認。
- VPNは一例。[発報単位・分類・組織別の振り分け](docs/BUSINESS.md#アラートの単位と担当チームの判断)を区別する。顧客の組織図・業務分掌は未確認。原本6例に照らし、[担当と受け渡し](docs/BUSINESS.md#担当と受け渡し)を確認する。開発側はAstraが必要に応じてBusiness・Engineeringと連携し、重要成果物はAssuranceが独立監査する。
- DEC-034。Gate 2-A通過。Step 13案を提示。Gate 3は未通過。B（VPN一例2条件）はDEC-027により先行実施済み。[OCR・SQLiteを含む検証記録](docs/PRECHECK.md)を参照。以下の古い未着手・未承認表記は各記録時点の状態。
- 顧客の情報収集・照合の負担と復旧判断を優先する。削減率、予算、モデル採用、REL01の教材受領は未確定。Step 13確定、本体実装、全量生成、課金、提出は保留。12/16に通し確認を目指し、12/18までに発表する。
- 別端末では[セットアップ](README.md)を確認し、末尾の開始プロンプトで新規チャットを開始する。旧担当の委任は終了。過去のハッシュは当時の版を示す。公開版の業務資料からは個人の利用量を除いた。

## これまでの経緯（時系列）

2026-12-14。Step 4完了（[DEC-009](docs/DECISION_LOG.md#dec-009顧客の根本課題と優先順位)）。P1・P2を最優先、P3は並行改善、P4も改善対象、P5は常に必須。[Step 5の進め方](docs/DECISION_LOG.md#dec-010業務kpiの根拠を4段階で検討する)は承認済み。5-Aの4事例を確認。5-B集計完了。5-Cの実験設計は[業務資料](docs/BUSINESS.md#step-5-c手作業とcopilot利用時の比較実験)に記録済み。実測は試作後。[DEC-011](docs/DECISION_LOG.md#dec-011暫定kpiを承認し短縮率は保留する)でStep 5完了。3指標と評価条件を承認、短縮率は保留。Step 6は投資前提を整理済み。[6-A](docs/BUSINESS.md#step-6-a現状の対応費用と停止損失)の仮説整理完了。金額未算定。6-B事前調査で外部費用と処理量の制約を整理。1分は仮説。共通調査の再利用と並列処理の成立条件は未実測。DEC-013で地域限定を撤回。原本p.1〜4と指定4ソースを6例に沿って照合済み。顧客要件と観測事実は課題資料・指定データで裏付け、会話上の仮説や外部事例と分ける。実工数、停止損失、全360件の帰属は未確認。データ生成は保留。システム設計・実装は未着手。
顧客名・本社・担当拠点・設備所有は未確認。500人は同時利用目標、実人員は未確認。予算・製品は未定。Step 6で[投資判断](TRAINING_CONTEXT.md#顧客の成功と投資判断を組み込んだ進め方)の条件を整理し、必要改善幅の数値化はStep 11〜13で行う。

P1の検討メモ（Astra・未採用）。[JANOG58 上岡氏の資料 p.31、39〜48、52](https://www.janog.gr.jp/meeting/janog58/wp-content/uploads/2026/05/janog58-pr-auto-nw-monitoring-HonaiUeoka.pdf#page=42)を参照。再送の排除、同じリンクでの調査の二重起動防止、CMDB依存関係に基づく親障害の識別を分ける。474台版（7fc2e6c7）のID 1各行の前後30原単位で、同じIDが出た隣接機器は0台1,749件、1台1,863件、複数1,885件。ポート不明時は候補に留める。Step 5では別件の誤統合、同一障害の分割、二重起動を別々に確認する案。製品選定・実装なし。

P1の決定 [DEC-007](docs/DECISION_LOG.md#dec-007障害前のトポロジをデモに使い収集基盤の実装は対象外とする)。LLDP収集基盤は実装対象外。本番図に平常時の収集・保存経路を示し、試作では障害前の両端ポートを示す合成データを使う。CMDB生成・相関分析は対象。Prometheusは候補。データ未生成。

P1の追加検討（未採用）。ユーザー案は製品内でルール処理と生成AIの調査を組み合わせ、将来はA2Aで領域を追加すること。Astra案は初動の相関処理を外部AIから独立させ、調査結果の形式を共通化。A2A接続は未検証。

2026-12-14　DEC-014で再割当時の人的な状況把握を含む比較ケースを承認。基本5分＋再割当ごと3分で在籍244人の試算。実人員・削減可能人数は未確認。

2026-12-14　DEC-016承認。6-A・6-Bは整理済み。6-Cの投資判断条件と6-Dの費用算定・計測計画を整理済み。許容回収期間は未確定。試作の本人実働とCodex利用費は継続記録。本番の工数・費用はStep 11〜13で積み上げ、Step 16〜17で再評価。予算額は未確定。

2026-12-14　PLAN-17、DEC-017で[進行計画とGate 0〜6](docs/REFERENCE.md#プロジェクト全体の進め方)を更新。Step 10は概略計画、12で試作設計を独立確認、13で詳細作業分解、14で反復実装。DEC-018でGate 0通過。REV-0で振り返り済み。Step 7未着手。原本p.2の審査側配布教材は受領状況未確認。

REV-0（2026-12-14）。Step 9までに担当交代後の状況把握と探索・照合を分離計測する案を提示。UCI 6294E29Aで最大再割当回数が正の11,369案件中、欠損を除くassigned_toが複数の案件は2,486件。再割当なしでも372件。DEC-014は仮定例に限定。補助計測の扱いはDEC-020を参照。

2026-12-14　DEC-020、REV-1完了。R1〜R7を反映し、Business・Assuranceとも必須修正なし。BUSINESS 6A54B523、NETWORK_EVIDENCE E09C8766、DEC FF2BDF1C。Gate 0維持。次回は指示を確認してからStep 7へ進む。

2026-12-14　Step 7の[要件対応表](docs/REQUIREMENTS.md)を作成。原本7ページ、105 ID、採点6項目を照合。REL01の教材はFinal内に見当たらず受領状況を照会中。Step 8未着手。

2026-12-14　DEC-021。Step 8では顧客の業務改善を先に検討する。採点照合は保留。要件対応表の冒頭にP1〜P5と関連IDを整理済み。

2026-12-14　[Step 8 提供範囲案](docs/REQUIREMENTS.md#step-8提供範囲案)作成。Lead FDEの指示により顧客要望書として本番の価値を先に整理し、試作で示す範囲を分離。Q02中心の実演はAstra案。Step 9未着手。

2026-12-14　[Step 9 受入条件案](docs/ACCEPTANCE.md)作成。業務効果・工数・安全性を分離。Engineering確認済み。試作の昇格閾値は提案で未合意。Step 10未着手。生成・実装・実測なし。

2026-12-14　DEC-022。[Step 10 概略計画](docs/PLAN.md)作成済み。Gate 1はLead FDEの確認待ち。限定PoCの実行時期は提案。Step 11未着手。

2026-12-14　DEC-023。12/18（金）までに発表。12/16（水）に動作と提案の通し確認、17日に発表候補版固定を目指す。改訂計画はGate 1確認待ち。

2026-12-14　Gate 1通過。日程は前倒し優先の努力目標。Step 11本番設計に着手。実行許可は含まない。

2026-12-14　DEC-024。Step 11 [本番構成案](docs/PRODUCTION.md) C3B83690 作成。NFR10項目と試算照合済み。未実測。次はStep 12試作設計、本番との差分をGate 2で確認。日別予定を待たず進行、生成・実装は保留。

2026-12-14　Step 12 [試作設計案](docs/PROTOTYPE.md) CE5C33F5 作成。初版12653B57の独立監査で必須修正なし、補足5点はAstra照合。Gate 2の両設計と限定PoCを別々に確認待ち。実装・生成・PoC実行なし。

2026-12-14　DEC-025。最初は[VPNの切り分け一例](docs/PLAN.md#最初に動かす一例dec-025)だけを動かす案。全体構成は到達像。Gate 2と縮小したPoCの実行は未承認。

2026-12-14　DEC-026。既存資産に依存しないモデル比較をdocs/PLAN.mdに記録。候補のみ。Gate 2・限定PoC未承認。

2026-12-14　G2-R完了。[確認事項A・B](docs/PLAN.md#gate-2で確認すること)のAは本番 C3B83690 と試作 C9BFDA71 の設計、BはVPNの同一例2条件のみ。計画 5B4DE8AE。公開比較・チケット集計を再確認し、実行範囲・モデル欠測・評価分母の指摘を修正。Assurance再確認済み。両判断とも未承認。Step 13、PoC、生成・実装は未着手。

2026-12-14　DEC-027。PRE-01の[先行検証](docs/PRECHECK.md) 763DA514、[計画](docs/PLAN.md) 063FD426。離席中の追加指示でB（VPNの単独2条件）を実施済み。試作設計C9BFDA71末尾の「実行未承認」は当時の状態。OCRとSQLiteの軽量検証も完了。Astraがpytest 3件、OCR出力30行、検索151条件、SQLを再確認。Assuranceは初版と追加分（優先度分布・検索時の権限適用順）を独立確認し、必須修正なし。Gate 2のA（設計）は保留。製品実装、全量生成、モデル推論、工数効果測定は未実施。

PRE-01の利用記録は非公開で保管。本人の実働時間・請求額は未確認。

## 担当表

|役割ID|作業ID・圧縮回数|対象|範囲|引き継ぎ|
|---|---|---|---|---|
|Astra|MIG-03・/root・2回|DEC-028・043、main f45adf5|GRID-Aの共有準備、手順・照合、GitHub更新。実験追加なし|共有用コピーで3周の再採点と固定28件の照合に成功。軽量テスト16件とGRIDの16件を実施（重複あり）。共有版はGit履歴で確認。Surface実機は未確認|
|Assurance|MIG-Q3・/root/mig_q3・0回|DEC-028・043、GRID-A lock 2B89D037、README B438A416、共有前tree 215ad8e6|今回のGitHub共有範囲、照合手順と依存関係の読取専用確認。編集・送信・実験禁止。必須修正と限界をAstraへ|固定18件・3周の記録を照合。Windows向け必須修正なし。Astraが計時のOS制約を追記、割当終了|
|Astra|GRID-A・/root・2回|検証計画7B789142、評価票131931F0、受入4ECEAA11|EXP-02の設計固定、評価実装・実行・報告。変更は.poc/grid、引き継ぎ・決定のみ|実施・監査完了、次は新規チャット|
|Assurance|GRID-Q・/root/grid_q・0回|検証計画7B789142、評価票131931F0、受入4ECEAA11、protocol 0ED706D7、grid_score 3C397D0F→7943618A、run_grid D7690B53、compare_runs C2714F22、lock 2B89D037、score ED902A02、matrix F9AC6C5B、replay D4470091、事後DA48A5FE|EXP-02事前監査・結果独立検算。読取・照合専用、編集・通信・再推論禁止。必須修正・限界をAstraへ|指摘2点解消、結果と事後検算を再照合。必須修正なし、割当終了|
|Business|GRID-L・/root/grid_l・0回|検証計画7B789142、GRID-B初版のqueries・docs・facts（版通知後のみ）|正解案を見ずに56問の正解を独立に付与。変更は.poc/grid/labels.jsonのみ。検索・gold閲覧・通信禁止。Astraへ差異候補と版を報告|独立判定AF8B3295、56問一致。合成資料の表示に関する限界は結果参照、割当終了|
|Business|GRID-B・/root/grid_b・0回|検証計画7B789142、評価票131931F0、GRID-Aの入力契約|新規合成56問の事実と検索資料、正解案を.poc/grid/data/ 内だけに作成、検算。検索実行・採点・通信禁止。Astraへ根拠・限界・版を報告|queries A5661DF9、docs E8413386、facts 8BB7C9A2、gold ED11C3C8。割当終了|
|Engineering|GRID-E・/root/grid_e・0回|検証計画7B789142、旧検索A67DA0C5、GRID-Aの入出力契約|.poc/grid/engine/ の検索4×5×3、単体試験と計時実装のみ。合成した小例でテスト。実データ・正解閲覧、実験・取得・通信禁止。Astraへ根拠・版を報告|run_grid D7690B53、test 3F51B617。割当終了|
|Astra|REV-A43・/root・1回|DEC-031、REFERENCE ED68D3C6、回答前監査案|回答前の独立検討と再構成の要否を説明。担当記録のみ。規約変更・公開なし|Lead FDEへ回答|
|Assurance|REV-Q43・/root/rev_q43・0回|AGENTS 468C9EC5、REFERENCE ED68D3C6、PROJECT_CONTEXT 5D56772D、DEC 069F522B、監査案v1→v2|重要な回答前の監査と差戻し方法の妥当性を独立検討。既存手順・反例・必要修正をAstraへ。読取専用、編集・実験・通信禁止|会話での重要な推奨の初回提示前確認、前提からの再構成、終了・保留条件をv2で再監査。必須指摘解消、効果未検証。割当終了|
|Astra|MOD-A・/root・1回|DEC-042、VAL-A 8C85D983、候補台帳EF37E0ED|候補と比較条件の明記、検証設計をGitHubに共有。モデル取得・実験なし|対象版と反映を確認|
|Assurance|MOD-Q・/root/val_q・0回|DEC-042、候補台帳EF37E0ED、検証計画7B789142|モデル27件の区分・比較条件と計画の整合性を読取専用で独立確認しAstraへ。編集・実験・通信禁止|整合確認済み、必須修正なし。実測・利用許諾・費用は未確認。割当終了|
|Astra|VAL-A・/root・1回|DEC-041、評価票131931F0、受入4ECEAA11|PoC再計画、計画へのリンク、決定と引き継ぎ。実験・技術採用なし|計画案をLead FDEへ|
|Assurance|VAL-Q・/root/val_q・0回|原本BCF77E30、評価票131931F0、受入4ECEAA11、POC_VALIDATION E86D7477→8C85D983|再計画案の独立監査。読取と照合のみ、編集・外部通信・実験禁止。必須修正、限界、根拠をAstraへ|修正版の再照合完了、追加必須修正なし。独自式と完全一致の差は表記揺れ単独の効果ではない。割当終了|
|Astra|LOOP-A・/root・0回|DEC-038、評価票131931F0、ACCEPTANCE 4ECEAA11、loop/protocol A2C0EAA1|A〜F固定比較と改善・結果をLead FDEへ。実験は.poc/loop限定、記録は引き継ぎ・決定。通信、取得、製品変更、全量生成禁止|LOOP-V監査済み。試作方式は未採用|
|Business|LOOP-B・/root/blind1・0回|原本BCF77E30、評価票131931F0、ACCEPTANCE 4ECEAA11、loop/protocol A2C0EAA1|未調整12件の業務用合成例と独立正解を.poc/loop/blind/{cases,docs,gold}.jsonだけに作成。通信・他所編集・実験・採点禁止。Astraへハッシュと整合性のみ|初版完了。事前監査に伴い同担当がblind/support.jsonのみを追加、cases4AEBC078 docsCE6E1917 gold0BDCBFEFは変更禁止。support376118B0を照合し割当終了|
|Engineering|LOOP-S・/root/reuse7・0回|loop/protocol A2C0EAA1、evidence bench0F8A562B、評価票131931F0|検索B〜Dの実装・開発群での改善とテストを.poc/loop/search内のみ。未調整群閲覧・実行、他所編集、通信、取得禁止。Astraへ結果と版を報告|検索A67DA0C5、テスト4件、割当終了|
|Assurance|LOOP-Q・/root/qa_all・0回|protocol A2C0EAA1、freeze C61B8A5F、task 6B9EFD24、flow33E5707E、evaluate2012E932、blind cases4AEBC078 docsCE6E1917 gold0BDCBFEF、検索A67DA0C5|独立事前照合・採点監査、Astraへ不整合と限界。読取検算のみ、実験・編集・通信禁止|改訂版freeze7B18F17B task6DB9F862 support376118B0 evaluate688806A8 の事前再照合完了、割当終了。結果はLOOP-V参照|
|Engineering|RAG-A・/root/raga・0回|loop/lock9975D80F task6DB9F862、init.log記載のA0.json|方式Aの独立回答。必読・指定入力のみ。正解・他方式・採点・外部送信・再試行禁止。loop/A.jsonlのみ作成し版をAstraへ。|DACD37D5 記録完了、割当終了|
|Engineering|RAG-B・/root/ragb・0回|loop/lock9975D80F task6DB9F862、init.log記載のB0.json|方式Bの独立回答。必読・指定入力のみ。正解・他方式・採点・外部送信・再試行禁止。loop/B.jsonlのみ作成し版をAstraへ。|98255F6C 記録完了、割当終了|
|Engineering|RAG-C・/root/ragc・0回|loop/lock9975D80F task6DB9F862、init.log記載のC0.json|方式Cの独立回答。必読・指定入力のみ。正解・他方式・採点・外部送信・再試行禁止。loop/C.jsonlのみ作成し版をAstraへ。|44956B9D 記録完了、割当終了|
|Engineering|RAG-D・/root/ragd・0回|loop/lock9975D80F task6DB9F862、init.log記載のD0.json|方式Dの独立回答。必読・指定入力のみ。正解・他方式・採点・外部送信・再試行禁止。loop/D.jsonlのみ作成し版をAstraへ。|0A97A8E4 記録完了、割当終了|
|Engineering|RAG-E・/root/rage・0回|loop/lock9975D80F task6DB9F862、init.log記載のE0.json|方式Eの独立回答。必読・指定入力のみ。正解・他方式・採点・外部送信・再試行禁止。loop/E1・E2.request.json と E.jsonlのみ作成し版をAstraへ。指定のflow.py expand経由だけで追加観測、FはHの引継ぎとF1参照可|DACD37D5 記録完了、割当終了|
|Engineering|RAG-H・/root/ragh・0回|loop/lock9975D80F task6DB9F862、init.log記載のF0.json|方式Fの第1専門担当の調査と引継ぎ（H）。必読・指定入力のみ。正解・他方式・採点・外部送信・再試行禁止。loop/F1.request.json と引継ぎF.notes.jsonのみ作成し版をAstraへ。指定のflow.py expand経由だけで追加観測、FはHの引継ぎとF1参照可|F5FAEDC0 記録完了、割当終了|
|Engineering|RAG-F・/root/ragf・0回|loop/lock9975D80F task6DB9F862、init.log記載のF0.json|方式Fの第2専門担当の追加調査と最終回答。必読・指定入力のみ。正解・他方式・採点・外部送信・再試行禁止。loop/F2.request.json と F.jsonlのみ作成し版をAstraへ。指定のflow.py expand経由だけで追加観測、FはHの引継ぎとF1参照可|DACD37D5 記録完了、割当終了|
|Assurance|LOOP-V・/root/verify_loop・0回|原本BCF77E30、ACCEPTANCE4ECEAA11、loop/lock9975D80F、rank841E03FC、alternate722B7EE1、A/E DACD37D5 B98255F6C C44956B9D D0A97A8E4|LOOPの回答・証拠・評価ドリフトの独立検算。読取のみ。通信・編集・再推論禁止。Astraへ必須修正と限界を報告|A〜F結果監査。F1 288BA81F notes F5FAEDC0 F2 F91AEB81 F回答DACD37D5、集計885D2761。原記録と一致、割当終了|
|Astra|CX-A・/root・0回|原本BCF77E30、DEC-039、EXP-01|縮退要件とCodexの参考判定を照合し、.poc/evidence/codex/、決定記録と引き継ぎのみ。外部API・製品変更・有料実験禁止。結果と限界をLead FDEへ|照合完了|
|Engineering|CX-E・/root/cx_eval・0回|evidence task32A737D2、cases01392A1C、docs0061F299、bench0F8A562Bの39〜53行|Codexの参考回答。必読資料と指定入力のみ。正解・既存回答・採点・解法・通信・外部API・製品編集禁止。12問の生回答を .poc/evidence/codex/raw.jsonl のみへ1回記録しAstraへ報告|raw 76C7DAB5 記録完了、割当終了|
|Assurance|CX-Q・/root/qa_all・0回|原本BCF77E30、evidence task32A737D2、cases01392A1C、docs0061F299、gold48EFF81D、score0449AF01|CX-Eの生回答と採点・縮退の解釈を独立監査し必須修正と限界をAstraへ。読取検算のみ。編集・再推論・通信禁止|raw 76C7DAB5、results 21BEE818、全12問と原本を独立照合。必須修正なし、割当終了|
|Astra|ALL-A・/root・0回|DEC-038、評価票131931F0、比較計画49F2F467|残りPoC、評価データと判定・記録。製品変更・全量生成・有料利用・公開禁止。Lead FDEへ結果報告|予備結果・監査確認済み、テスト4件成功|
|Engineering|ALL-E7・/root/reuse7・0回|比較計画49F2F467、評価票131931F0、CMP-A1 compare 7DCEC5AE|EXP-07の60条件、正解確認、テスト・計測・限界を .poc/reuse7/ のみ作成しAstraへ。既存標準ライブラリのみ。通信・取得・製品変更・他実験禁止|README FFCFE6E5、結果69B73A47、テスト2件成功、割当終了|
|Assurance|ALL-Q・/root/qa_all・0回|原本BCF77E30、評価票131931F0、比較計画49F2F467、evidence plan165DCAF2 cases01392A1C docs0061F299 gold48EFF81D、reuse7 結果69B73A47 samples14D837FD|入力正解・評価範囲と各結果を独立監査、必須修正・限界をAstraへ。読取検算のみ、編集・実験・通信禁止|事前照合・EXP-07完了。evidence bench0F8A562B classify75768596 desk4B477C8F score0449AF01 task32A737D2 結果minilm D0FD76F4 masked A40B0CC3 classification 5EAF385F desk 06B6639F smollm F95DC218 qwen 3A25B99E score A94CE8FF、README 52710772 を独立照合、集計に必須修正なし・割当終了|

|役割ID|作業ID・圧縮回数|対象|範囲|引き継ぎ|
|---|---|---|---|---|
|Astra|EXP-A8・/root・0回|DEC-038、評価票131931F0|EXP-08限定、.poc/automatic-correlation と決定・引き継ぎのみ。通信・製品変更・課金禁止。検証と監査結果をLead FDEへ|14:27 IST開始、14:31測定、監査完了|
|Assurance|EXP-Q8・/root/audit8・0回|原本BCF77E30、評価票131931F0、streams 1850C7E4→C7E08474、expected 8CEA2527、procedure 007E9F79、protocol 527135E4、rules A656AF69|EXP-08の事前照合と結果の独立監査。読取・検算のみ。編集・実験実行・通信禁止。必須修正と未検証をAstraへ|事前再照合済み。結果01F89789、README A178134B、correlate 2D2707D0、measure AA6A718F、test DF5E8F0D を照合。必須修正なし、割当終了|

| 役割ID | 作業ID・圧縮回数 | 対象 | 範囲 | 引き継ぎ |
|---|---|---|---|---|
| Astra | MIG-01・2回 | DEC-028 | 移行資料、再現手順、GitHubへの初回登録と照合のみ | 次回は新規チャットで0回から開始。専門担当は未割当 |
| Astra | ASIS-01・0回 | DEC-029、原本p.1 | 現状業務の図示と決定・引き継ぎ記録のみ | 図示済み。専門担当は未割当 |
| Astra | ASIS-02・0回 | DEC-029、原本p.1・5 | 技術者の調査例と引き継ぎ・決定記録のみ | 整理済み。実際の調査手順は未確認 |
| Astra | ASIS-03・0回 | DEC-030、原本p.1・3・5 | 集約方針と承認・引き継ぎの記録のみ | 記録済み。効果は未実測 |
| Astra | LOAD-03・0回 | 原本BCF77E30、BUSINESS 7907F94E、DEC 978C3FA3、PRECHECK 763DA514 | ③負荷・重複分析を業務資料と引き継ぎに記録しLead FDEへ報告。代替設計・実装・実測禁止 | 整理完了 BUSINESS 49E5F6EF・未実測 |
| Business | LOAD-B3・/root/business_load・0回 | 原本BCF77E30 p.1〜3、BUSINESS 7907F94E、DEC 978C3FA3、PRECHECK 763DA514 | ③負荷・重複分析。6例の共有候補・必要な個別確認・測定上の注意を根拠付きでAstraに報告。読取のみ、編集・代替設計・実装・実測禁止 | 確認完了・Astraへ報告済み、割当終了 |
| Astra | ROLE-04・0回 | 原本BCF77E30、BUSINESS 49E5F6EF、DEC 978C3FA3、REQUIREMENTS 976CD29B | ④導入前後の役割分担案を業務資料・引き継ぎに記録しLead FDEに提示。技術選定・実装・実測禁止 | 比較表を追加 BUSINESS 5BAF0FB3→4A1E9AFD・未実測 |
| Business | ROLE-B4・/root/business_roles・0回 | 原本BCF77E30 p.1〜3、5〜6、BUSINESS 49E5F6EF、DEC 978C3FA3、REQUIREMENTS 976CD29B | ④原本6例で自動処理・判断支援・人に残す判断・承認の境界と過剰代替の注意を根拠付きでAstraに報告。読取のみ、編集・技術選定・実装・実測禁止 | 6例の照合とAstraへの報告完了、割当終了 |
| Astra | FUNC-05・0回 | 原本BCF77E30、BUSINESS 4A1E9AFD、DEC 0E228AFE、PLAN 063FD426 | ⑤機能・役割の必要性を比較しLead FDEへ提示。規約・計画・決定・引き継ぎ、業務比較表の実証区分訂正。採用確定・実装・実験禁止 | 提案済み PLAN 619F1A0F、BUSINESS F4B7812F |
| Engineering | FUNC-E5・/root/eng_roles・0回 | 原本BCF77E30 p.1〜3、5〜6、BUSINESS 4A1E9AFD、PLAN 063FD426、PROTOTYPE C9BFDA71 | ⑤通常処理・AI・専門連携の必要性と反証、試作と本番の技術要件を照合し根拠と判断条件をAstraへ。読取のみ。編集・採用確定・実装・実験禁止 | 照合完了・Astraに報告済み、割当終了 |
| Astra | DEMO-06・1回 | 原本BCF77E30、PLAN 619F1A0F、DEC 28B7CBF9、REQUIREMENTS 976CD29B | 周辺機能の実演・証拠・模擬の範囲を計画、決定、引き継ぎに記録しLead FDEへ報告。方式確定・実装・実験禁止 | 範囲照合済み。Gate 2-A保留 |
| Astra | TECH-07・1回 | 原本BCF77E30、PRODUCTION C3B83690、PROTOTYPE C9BFDA71、PLAN FD0FF733、DEC CE0899A8 | 発表用の概念図と本番候補の質疑案、決定・引き継ぎの記録。技術選定・実装・実験禁止 | 方針承認済み。PLAN 398EAB31の実演図とPRODUCTION C3B83690の本番図をMermaidでSVG生成確認。Gate 2-A保留 |
| Astra | G3-13・1回 | 原本BCF77E30、PLAN 975FAAE4、DEC 0C0F7515、REQUIREMENTS 976CD29B、ACCEPTANCE 4ECEAA11 | Step 13。詳細作業分解、計画、決定、引き継ぎと独立照合を統括しLead FDEへ報告。実装・生成・実験禁止 | 105 ID照合・案提示、実行保留 |
| Engineering | ADR-E13・/root/adr13・0回 | 原本BCF77E30、PLAN 975FAAE4、PRODUCTION C3B83690、PROTOTYPE C9BFDA71、PRECHECK 763DA514 | Step 13の技術選定案・ADR最低5件をdocs/ADR.mdだけに作成しAstraへ。実装・生成・実験・採用確定禁止 | 8C4C587F 完了・割当終了 |
| Business | COST-B13・/root/cost13・0回 | 原本BCF77E30、PLAN 975FAAE4、BUSINESS F4B7812F、PRODUCTION C3B83690、TRAINING 8F52BE77 | Step 13の試作・本番の費用と現状維持・3案の投資比較をdocs/COST.mdだけに作成しAstraへ。実装・生成・実測・予算決定禁止 | 56ACCC5E 完了・割当終了 |
| Assurance | G3-Q13・/root/check13・0回 | 原本BCF77E30、REQUIREMENTS 976CD29B、WORKPLAN AFAC1E9D→46BC22C1、PLAN D971D44C、ADR 8C4C587F、COST 56ACCC5E | Step 13の作業表、技術案、費用の独立監査。原本と照合し要修正、未検証、影響をAstraに報告。読取のみ。変更・実装・実験禁止 | 教材分担・初回範囲・必須3問の指摘解消を再確認、割当終了 |
| Astra | CMP-13・1回 | PLAN D971D44C、WORKPLAN 46BC22C1、PRECHECK 763DA514、ADR 8C4C587F、DEC 94DE3118 | 技術比較の順序・実験範囲案を計画・作業表・決定・引き継ぎに記録しLead FDEへ。実行・採用禁止 | PLAN C90895FF、WORKPLAN B432C9C7。比較案提示 |
| Astra | CMP-A1・1回 | PLAN C90895FF、DEC A7ED9D30、PRECHECK 763DA514 | 比較PoCの正解・入力固定と測定条件、結果照合・記録を統括。実験は.poc/shared-investigation/のみ。製品変更・通信・課金禁止 | 完了。README 8D4A7D10、テスト3件と測定値を再照合 |
| Engineering | CMP-E1・/root/shared1・0回 | PLAN C90895FF 39〜44行、DEC-036、Astra指定の合成入力契約 | .poc/shared-investigation/ の比較用Python・テスト・測定記録のみ。標準ライブラリ、単一処理、60分以内。製品変更・外部送信・課金・採用決定禁止。結果・版をAstraへ | 7DCEC5AE、テスト0DAD2855、結果9731826A。完了・割当終了 |
| Assurance | CMP-Q1・/root/sharedcheck・0回 | DEC-036、PLAN C90895FF、cases 85E67D51、expected 5D4A9FE5、compare 3FBB2303→7DCEC5AE、results 9731826A、samples 1B59C6C9 | .poc/shared-investigation/ の正解と結果、測定記録を独立監査。読取・再計算のみ。変更・再測定・外部送信禁止。問題・未確認点をAstraへ | 出力・集計の独立確認完了、必須修正なし・割当終了 |
| Astra | POC-A2・1回 | PLAN C90895FF、ADR 8C4C587F、WORKPLAN B432C9C7、DEC 44FE52CA、CMP-A1 9731826A | 検証の設計、別PCの再現手順、計画・引き継ぎ・決定の更新と照合。追加実験・技術採用・Gitへの登録と公開は対象外 | 設計案作成。EXPERIMENTS 1E318D9E。未実行 |
| Engineering | POC-E2・/root/route2・0回 | PLAN C90895FF、ADR 8C4C587F、PRODUCTION C3B83690、PROTOTYPE C9BFDA71、REQUIREMENTS 976CD29B | docs/INFERENCE.mdだけに業務ごとの推論呼出し・代替経路を設計。根拠と限界をAstraへ。製品変更・通信・実験・採用確定禁止 | BBAD5D33 完了・割当終了 |
| Business | POC-B2・/root/value2・0回 | BUSINESS F4B7812F、ACCEPTANCE 4ECEAA11、PLAN C90895FF、CMP-A1 9731826A | 顧客価値と比較の不足・優先順位を原本と照合しAstraへ。読取のみ。編集・実装・通信・実験禁止 | 反証と業務効果の比較を確認・割当終了 |
| Assurance | POC-Q2・/root/eval2・0回 | 原本BCF77E30、INFERENCE BBAD5D33、EXPERIMENTS 939C6694→1E318D9E、CMP-A1 9731826A | 推論設計・比較条件・別PCの手順を独立照合。読取のみ。変更・実験・送信禁止。問題と未確認をAstraへ | 2点の補足を再確認、追加修正なし・割当終了 |
| Astra | MIG-02・2回 | DEC-028、DEC-038、更新前のmain 5f8650e | 引き継ぎ資料と既存の検証成果をGitHubで共有し、版を照合する。追加実験なし | 共有版はGit履歴で確認 |
| Astra | SPEC-A3・2回 | EXPERIMENTS 1E318D9E、INFERENCE BBAD5D33、PLAN 3AC5752B、ACCEPTANCE 4ECEAA11、DEC 41D9F6E9 | 技術採用前の検証項目・評価票を確定案として計画と引き継ぎに記載。製品変更・実験・送信禁止 | 評価案と確認完了。新規チャットに移行、実行許可待ち |
| Engineering | SPEC-E3・/root/spec3・0回 | EXPERIMENTS 1E318D9E、INFERENCE BBAD5D33、PLAN 3AC5752B、ACCEPTANCE 4ECEAA11 | 自動相関と推論選定の比較単位、判定条件、最初の実験で見落とす点をAstraへ。読取限定、実験・変更・通信禁止 | 比較と判定条件を照合、割当終了 |
| Assurance | SPEC-Q3・/root/scoring3・0回 | 原本BCF77E30、POC_SCORECARD 84B3667A→131931F0、EXPERIMENTS 1E318D9E→49F2F467、ACCEPTANCE 4ECEAA11 | 検証項目・実行範囲・評価基準と原本の独立監査。読取限定、実験・編集・通信禁止。問題と未確認をAstraへ | 初版指摘2点の解消を確認、割当終了 |

### 初期調査の担当履歴

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | AS-03・統括・0回 | 原本p.1,3 | Step 3文書化 | 完了。AS-Bが業務分析、AS-Qが独立監査し必須修正なし |
| Astra | NW-03・統括・1回 | 25V_474N_Microwave の Alarm.csv と Topology.npy | 隣接ペアまでの分析・引き継ぎのみ | 集計完了。Step 4の課題選定は未確定 |
| Astra | NW-04・統括・1回 | 課題英語原本 BCF77E30、取得4ソース10件 | 区間別分析と顧客主張の照合を資料化。解決策は対象外 | 完了。2C3A1622、主要集計・修正2件・入力ハッシュを確認 |
| Business | NW-B4・旧担当・0回 | 課題英語原本 BCF77E30、UCI 6294e29a | 業務指標の独立集計、読取のみ | 完了・Astraに報告済み |
| Engineering | NW-E4・旧担当・0回 | 474台 7FC2E6C7、439台 FAD2FDB1 | 区間別の独立集計、読取のみ | 完了・Astraに報告済み |
| Assurance | NW-Q4・旧担当・0回 | NETWORK_EVIDENCE.md 164D2CE1→2C3A1622、英語原本BCF77E30、取得4ソース | 読取専用、主要主張と集計の独立監査 | 完了。439台版の29台の内訳とUCI欠損の記述を再監査し解消。全ペア・全行番号の独立照合は対象外 |

NW-04では、直列12台内の単独438群のうち全474台で単独は393群。別に17接続グループの同じ183台で広域発報が再現。発報群は障害数ではない。5分周期・フラップ・降雨・機種は未確定。4ソースを同一障害に結び付けるキーは未確認。プネの例は原本p.1、原因既知の重大障害5件の合成はp.4の要件。

原本p.4の公開4ソースを[data/raw（復元手順）](data/README.md)に保存（10ファイル、未加工）。ticketsはCSVごとに列が異なる。alarmのTopology.npyはMicrowave 2種に収録。抽出・合成は未実施。

### Step 4 担当表

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | AS-04・統括・1回 | 課題英語原本BCF77E30、NETWORK_EVIDENCE.md 2C3A1622 | Step 4の優先順位・負荷・損失・リスクを整理。設計、生成は対象外 | DEC-009承認済み・完了 |
| Business | AS-B4・旧担当・0回 | 原本BCF77E30、NETWORK_EVIDENCE.md 2C3A1622、BUSINESS.md 89956CF6 | 読取専用。5課題の優先順位と損失の重複・限界を評価 | 完了・Astraに報告済み |
| Assurance | AS-Q4・旧担当・0回 | 原本BCF77E30、NETWORK_EVIDENCE.md 2C3A1622、BUSINESS.md 9A66614C | 読取専用。Step 4の根拠・試算を監査 | 完了・必須修正なし |
| Engineering | MODE-E・旧担当・0回 | 原本BCF77E30、質問時の調査と定期取得案 | 読取専用、保持・鮮度・性能の成立条件 | 報告完了。性能未検証 |
| Assurance | MODE-Q・旧担当・0回 | 原本BCF77E30、質問起点・イベント起点の解釈 | 読取専用、要件と提案を独立監査 | 報告完了。質問まで初動を保留する本番案は不可 |
| Business | MODE-B・旧担当・0回 | 原本BCF77E30、質問起点・イベント起点の業務 | 読取専用、顧客の主目的との整合 | 報告完了。専門担当は全員未割当 |

[DEC-008](docs/DECISION_LOG.md#dec-008初動はイベント駆動追加調査は質問に応じて行う) 承認済み。アラート・チケット受信から初動を自動化し、質問に応じて追加調査。特権操作は承認後に実行・検証・記録する。主題はITSM担当者の情報探索・照合負荷と安全な復旧判断。NWは一例。ログの保存場所、取得周期、方式は未決定。

### Step 5 担当表

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | KPI-05・統括・2回 | 英語原本BCF77E30、DEC-008/009（32EA27D2）、BUSINESS.md 90C9C604→D61F03F9 | BUSINESS.mdへ成功条件と測定案を追記、決定と引き継ぎを記録。生成・実装なし | 草案・監査完了。DEC-010を記録。5-A〜5-Dは未着手、実測なし |
| Business | KPI-B5・旧担当・0回 | 同原本BCF77E30、DEC-008/009（32EA27D2）、BUSINESS.md 90C9C604 | 読取のみ。業務KPI、目標案と比較・経済評価の注意を検討。設計・実装禁止 | 完了・Astraに報告済み |
| Assurance | KPI-Q5・旧担当・0回 | 英語原本BCF77E30 p.2〜7、BUSINESS.md C3072819→D61F03F9 | 読取のみ。Step 5草案の本番目標・試作要件・提案の区分と計算を独立監査。編集・実装禁止 | 模擬操作は最低2件と修正。101・112・117行の再監査完了、追加修正なし。専門担当は全員未割当 |
| Astra | KPI-5A・旧担当・0回 | 原本BCF77E30、DEC-008〜010 B5914C12、BUSINESS.md D61F03F9 | 導入実績と3指標の比較をLead FDEへ報告。引き継ぎのみ編集。数値決定・生成・実装禁止 | 4事例照合済み |
| Business | KPI-B5A・旧担当・0回 | DEC-008〜010 B5914C12、BUSINESS.md D61F03F9、公開一次資料 | 通常問い合わせの導入実績の比較条件・測定法・限界と出典をAstraへ報告。読取のみ。数値決定・生成・実装禁止 | 完了・Astraへ報告済み |
| Astra | KPI-5B・旧担当・0回 | NETWORK_EVIDENCE.md 2C3A1622、公開4ソース | P1〜5集計と限界をLead FDEへ報告。引き継ぎのみ編集。生成・実装・率決定禁止 | 集計・照合完了 |
| Business | KPI-B5B・旧担当・0回 | UCI 6294E29A、BUSINESS.md D61F03F9、NETWORK_EVIDENCE.md 2C3A1622 | UCI再割当・KB利用・承認の業務評価と測定限界をAstraへ報告。読取のみ。生成・実装・率決定禁止 | 完了・Astraへ報告済み |
| Astra | KPI-5C・旧担当・0回 | BUSINESS.md D61F03F9、DEC B5914C12 | 3シナリオ比較手順をBUSINESS.mdと引き継ぎに記録しLead FDEへ報告。生成・実装・率決定禁止 | 設計完了 F672F3B9・未実測 |
| Business | KPI-B5C・旧担当・0回 | BUSINESS.md D61F03F9、DEC B5914C12 | 3シナリオの正答・保留・失敗判定案をAstraへ報告。読取のみ。生成・実装・率決定禁止 | 完了・Astraへ報告済み |
| Engineering | KPI-E5C・旧担当・0回 | BUSINESS.md D61F03F9、DEC B5914C12 | 3シナリオの計時・公平な比較条件案をAstraへ報告。読取のみ。生成・実装・率決定禁止 | 完了・Astraへ報告済み |
| Astra | KPI-5D・旧担当・0回 | BUSINESS F672F3B9、DEC B5914C12、TRAINING 8F52BE77 | 暫定KPIとStep 6への前提をBUSINESS・引き継ぎに記録しLead FDEに提案。率決定・生成・実装禁止 | 提案作成済み 5C046D8B |
| Business | KPI-B5D・旧担当・0回 | BUSINESS F672F3B9、DEC B5914C12、TRAINING 8F52BE77 | 5-A〜Cから3指標の採否とStep 6の前提をAstraへ報告。読取のみ。率決定・生成・実装禁止 | 完了・Astraへ報告済み |
| Assurance | KPI-Q5D・旧担当・0回 | BUSINESS 5C046D8B、DEC B5914C12、TRAINING 8F52BE77、原本BCF77E30 | 5-D案と5-A〜C・原本・投資前提の整合を独立確認し必須修正と未検証をAstraへ報告。読取のみ、生成・実装禁止 | 監査完了・必須修正なし。実測なし |

5-A（2026-12-13）。通常問い合わせでは[Now Assist p.12](https://www.servicenow.com/content/dam/servicenow-assets/public/en-us/doc-type/resource-center/white-paper/wp-now-on-now-our-now-assist-implementation.pdf#page=12)が要約・記録の語数と読み書き速度から利用1回4〜6分の節約を推計。[技術サポート研究 表III](https://academic.oup.com/qje/article/140/2/889/7990658)では段階導入時の担当者・年月・勤務地・勤続期間を調整し平均チャット時間43分に対して3.7分短縮。訂正込みの延べ実作業中央値は不明。

重大障害関連のベンダー公表例。[WeLab Bank](https://www.dynatrace.com/customers/welab/)は原因特定が時間単位から分単位へ。受信起点・影響範囲の正答・誤統合率は不明。[Anaplan](https://www.pagerduty.com/customer/anaplan/)は運用変更と併せ重大障害の平均解決時間が約3時間から30分未満へ。両例とも比較件数・期間、利用者側の復旧確認までの中央値は確認できず。3指標への数値転用なし。

### Step 5-B 公開データ分析（KPI-5B）

2026-12-13　[既存集計と入力版](docs/NETWORK_EVIDENCE.md#集計の参照情報)の4ソース10ファイルを確認。以下は公開標本の内訳。顧客の月間件数、削減可能件数、工数には換算しない。

- P1　同一alarm_id・同一開始時刻に複数機器が発報した行は55台版142/34,838、439台版3,968/64,598、474台版7,037/48,572（14.5%）。完全一致の重複行は各0。WeLabの不要通知削減とは別指標。時差のある関連発報と同時の別件を識別する正解が必要。
- P2　UCI 24,918案件中、履歴に問題IDあり381件、CIあり56件。LoghubのLinuxでhttpd停止8,903行、Apache・SSHを含めUCIとの対応は不明（既存集計4.3）。Anaplanの平均解決時間と利用者影響時間は比較不能。原因・影響の正答時刻と利用者側の復旧確認を別々に測る。
- P3　3 CSVの件名・本文を小文字化、空白圧縮して集約した53,456組中、回答欄あり40,269組。同じ空でない件名で本文が異なる2,826件名・5,739組。うち回答欄が埋まった文面が同じ件名に2組以上ある場合の回答付き文面は5,696組。件名一致だけでは回答の適用可否や時系列は不明。Now Assistやチャット研究との比較には確認・訂正込みの実作業時間が必要。
- P3・P4　[UCI](https://archive.ics.uci.edu/dataset/498/incident+management+process+enriched+event+log)の141,712更新行を案件番号で集約。KB利用履歴あり3,657件、最大再割当回数0回13,549件、1回6,238件、2回以上5,131件。利用ありと再割当ありは2,020件重複。解決時刻欠損は再割当なし1,546件、あり10件。既存集計4.2の優先度別中央値を再確認。転送理由・引受待ち・誤転送を分ける。
- P5　変更要求への参照179案件。優先度の再確認も操作承認の証拠にならない。承認権限・拒否・実行・検証の記録が必要。

### Step 6 担当表

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | INV-06・旧担当・0回 | 原本BCF77E30、BUSINESS 5C046D8B、TRAINING 8F52BE77 | 承認と投資前提を決定記録・業務資料・引き継ぎに記録しLead FDEへ報告。金額確定・生成・実装禁止 | 算定条件を記録・金額未確認 |
| Business | INV-B6・旧担当・0回 | 原本BCF77E30、BUSINESS 5C046D8B、TRAINING 8F52BE77 | 予算と必要改善幅の算定条件をAstraへ報告。読取のみ、金額確定・生成・実装禁止 | 完了・Astraへ報告済み |
| Astra | INV-6A・旧担当・0回 | 原本BCF77E30、BUSINESS B4F6057D、DEC BFA9AED5 | 現状費用と損失の仮説を業務資料と引き継ぎに記録しLead FDEへ報告。金額決定・生成・実装禁止 | 仮説と確認事項を記録・未実測 |
| Business | INV-B6A・旧担当・0回 | 原本BCF77E30、BUSINESS B4F6057D、DEC BFA9AED5 | 現状費用と損失の集計単位、重複、必要証拠をAstraへ報告。読取限定。金額決定・生成・実装禁止 | 完了・Astraへ報告済み |
| Astra | INV-6R・旧担当・0回 | 原本BCF77E30、BUSINESS D615F7E5 | 外部費用と処理量からの制約を業務資料・引き継ぎに整理しLead FDEへ報告。予算確定・生成・実装禁止 | 整理済み・未実測 |
| Business | INV-B6R・旧担当・0回 | BUSINESS D615F7E5、公開資料 | サービスデスク単価と停止損失の公開例・限界を出典付きでAstraへ報告。読取のみ。予算確定・生成・実装禁止 | 完了・Astraへ報告済み |
| Engineering | INV-E6R・旧担当・0回 | 原本BCF77E30 p.1,3〜4、BUSINESS D615F7E5 | 1分仮説と暗黙の処理条件を検算しAstraへ報告。読取のみ。設計確定・生成・実装禁止 | 完了・Astraへ報告済み |
| Astra | INV-6P・旧担当・0回 | 原本BCF77E30、BUSINESS 552E62A2、最新指示 | インド・プネに限定し人員試算と地域訂正を業務資料・決定記録・引き継ぎに反映しLead FDEへ報告。予算確定・生成・実装禁止 | 地域限定はDEC-013で撤回 |
| Business | INV-B6P・旧担当・0回 | 原本BCF77E30、BUSINESS 552E62A2、最新指示 | インドの人員試算を検算しAstraへ報告。読取のみ。予算確定・生成・実装禁止 | 検算完了・Astraへ報告済み |
| Astra | G0-06・旧担当・0回 | 原本BCF77E30、DEC 66880041、BUSINESS 2115FC56 | 6-C・6-DとGate 0案を業務資料と引き継ぎに記録しLead FDEへ提示。承認代行・生成・実装禁止 | 旧案・G0-Vで改訂 |
| Business | G0-B6・旧担当・0回 | 原本BCF77E30、DEC 66880041、BUSINESS 2115FC56、TRAINING 8F52BE77 | 6-C・6-Dの判断条件と測定案をAstraへ報告。読取限定。数値確定・生成・実装禁止 | 完了・報告済み |
| Assurance | G0-Q6・旧担当・0回 | 原本BCF77E30、BUSINESS 218F3666、DEC 66880041、REFERENCE 1A199D55 | 6-C・6-DとGate 0案の独立監査。必須修正と未確認事項をAstraへ報告。読取のみ、生成・実装禁止 | 独立監査完了・必須修正なし |
| Astra | G0-V・旧担当・0回 | 原本BCF77E30、BUSINESS 218F3666、DEC 66880041 | ステークホルダー別の優先順位と投資仮説を業務資料・引き継ぎに反映しLead FDEに再提示。承認代行・実装禁止 | EAB678B9を提示・DEC-018承認済み |
| Business | G0-BV・旧担当・0回 | 原本BCF77E30、BUSINESS 218F3666、DEC 66880041 | 顧客価値の優先順位・採算判定・除外項目をAstraに報告。読取のみ、承認・実装禁止 | 完了・報告済み |
| Assurance | G0-QV・旧担当・0回 | 原本BCF77E30、BUSINESS EAB678B9、DEC 66880041 | 改訂Gate 0の価値・仮説・必須条件と回収式を独立照合しAstraへ報告。読取のみ、承認・実装禁止 | 独立監査完了・必須修正なし |
| Astra | REV-0・旧担当・0回 | 原本BCF77E30、DEC 902DF1F4、BUSINESS A5A5A1A7 | 整合性と修正要否をLead FDEに報告。承認・引き継ぎ記録のみ。Step 7未着手 | 確認済み・修正案は未適用 |
| Assurance | REV-Q0・旧担当・1回 | 原本BCF77E30、DEC 902DF1F4、BUSINESS A5A5A1A7、REFERENCE 1A199D55 | 初期からGate 0までの不整合と影響を独立確認しAstraに報告。読取のみ。編集・先行実装禁止 | 完了・Gate 0の再審議不要 |
| Astra | REV-1・旧担当・1回 | 原本BCF77E30、BUSINESS A5A5A1A7、NETWORK_EVIDENCE 2C3A1622 | R1〜R7の文書反映と再検証をLead FDEへ報告。Step 7・生成・実装禁止 | 反映・検算完了 |
| Business | REV-B1・旧担当・1回 | 原本BCF77E30、BUSINESS 6A54B523、NETWORK_EVIDENCE E09C8766、DEC FF2BDF1C | R1〜R7の業務整合、重複・適用限界をAstraに報告。読取のみ、編集・Step 7禁止 | 業務確認完了・必須修正なし |
| Assurance | REV-Q1・旧担当・1回 | 原本BCF77E30、BUSINESS 6A54B523、NETWORK_EVIDENCE E09C8766、DEC FF2BDF1C | R1〜R7の原本・決定・UCIとの独立監査結果をAstraに報告。読取のみ、編集・Step 7禁止 | 独立監査とUCI再集計完了・必須修正なし |

### Step 7 担当表

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | REQ-07・旧担当・1回 | 英語原本BCF77E30 p.1〜7 | 要件対応表と引き継ぎを更新しLead FDEへ報告。生成・実装なし | 要件抽出・照合済み。教材受領は未確認 |

### Step 8 担当表

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | SCOPE-08・旧担当・1回 | 原本BCF77E30、DEC-021、Step 7の105 ID | 提供範囲案を要件対応表と引き継ぎに記録。生成・設計・実装なし | 本番と試作の範囲案を整理。実現性はStep 10で確認 |

### Step 9 担当表

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | ACC-09・旧担当・1回 | 原本BCF77E30、REQUIREMENTS 976CD29B | 受入条件案と引き継ぎを記録しLead FDEに報告。生成・実装なし | 受入条件案と105 IDの照合完了。実測なし |
| Engineering | ACC-E9・旧担当・0回 | 原本BCF77E30、REQUIREMENTS 976CD29B、BUSINESS 6A54B523 | AI品質閾値・運用試験の注意点をAstraへ報告。読取のみ、生成・実装禁止 | 技術確認・報告完了 |

### Step 10 担当表

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | PLAN-10・旧担当・1回 | REQUIREMENTS 976CD29B、ACCEPTANCE 4ECEAA11、DEC-022 | 概略計画・進行計画・決定・引き継ぎを記録しLead FDEへ提示。生成・実装なし | Gate 1レビュー待ち |

### Step 11 担当表

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | ARCH-11・旧担当・1回 | PLAN 11068E0C、DEC-023 | 設計照合、進行計画の引き継ぎと決定記録。実行禁止 | 構成案・容量式照合完了 |
| Engineering | ARCH-E11・旧担当・0回 | BCF77E30、REQUIREMENTS 976CD29B、ACCEPTANCE 4ECEAA11、PLAN 11068E0C | 本番設計をdocs/PRODUCTION.mdのみ作成。NFR全件、容量・境界・運用・松竹梅を網羅しAstraへ報告。生成・実装禁止 | 作成・報告完了 |

### Step 12 担当表

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | ARCH-12・旧担当・1回 | PLAN 11068E0C、DEC-024 | 試作設計と本番との差分・限定PoC案を確認しGate 2提示。引き継ぎ管理。実行禁止 | 補足確認・Gate 2提示 |
| Engineering | ARCH-E12・旧担当・0回 | PRODUCTION C3B83690、REQUIREMENTS 976CD29B、ACCEPTANCE 4ECEAA11、PLAN 11068E0C、原本BCF77E30 | docs/PROTOTYPE.mdのみ作成。構成、責任、スキーマ、API、権限、画面、実演、差分、限定PoC案をAstraへ報告。生成・実装禁止 | CE5C33F5作成・補足済み |
| Assurance | ARCH-Q12・旧担当・1回 | 原本BCF77E30、PRODUCTION C3B83690、PROTOTYPE 12653B57、PLAN 11068E0C | Gate 2前に設計差分と必須範囲・未検証を独立確認、Astraへ報告。読取のみ、生成・実装禁止 | 初版監査完了・必須修正なし |

### Gate 2 前の確認

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | G2-R・旧担当・1回 | DEC-025〜026、PLAN A8CFB0D0→5B4DE8AE | 最小例・候補比較の根拠と承認対象を確認し計画・引き継ぎに反映。実行禁止 | 比較と判定票を確認済み・AとBは判断待ち |
| Assurance | G2-Q・旧担当・0回 | PLAN A8CFB0D0→5B4DE8AE、PROTOTYPE CE5C33F5→C9BFDA71、ACCEPTANCE 4ECEAA11、DEC-025〜026 | 読取限定。最小例の判定、実行境界と比較根拠の不整合・未検証を独立確認しAstraへ報告。編集・生成・実装・推論実験禁止 | 3点とも解消を再確認・追加指摘なし |
| Engineering | G2-E・旧担当・0回 | PROTOTYPE CE5C33F5、DEC-025〜026、G2-Q指摘 | docs/PROTOTYPE.mdの末尾の限定PoC提案のみ範囲を同期。実行・生成・実装禁止。Astraへ報告 | C9BFDA71 反映済み |

### 離席中の先行検証

| 役割ID | 作業ID・セッション・圧縮回数 | 目的・参照元・対象版 | 変更範囲・禁止事項・完了条件・報告先 | 状態・次の操作 |
|---|---|---|---|---|
| Astra | PRE-01・旧担当・1回 | 最新の離席中指示、PLAN 5B4DE8AE | 先行PoC・技術調査・軽量性能確認、結果の照合と文書。設計の承認代行、製品実装、課金禁止 | 検証・記録完了。設計判断待ち |
| Engineering | PRE-E1・旧担当・0回 | PLAN 5B4DE8AE、PROTOTYPE C9BFDA71、最新の離席中指示 | Final/.poc/vpn-correlation/ のみ。VPN一例2条件の最小合成入力・判定処理・検証・証拠、試作設計末尾の制約。追加取得・有料・外部通信・本体変更禁止。Astraに結果報告 | 2条件通過・2B2AE8DB |
| Business | PRE-B1・旧担当・0回 | BUSINESS 6A54B523、PLAN 5B4DE8AE、ACCEPTANCE 4ECEAA11、NETWORK_EVIDENCE E09C8766 | 読取限定。VPN小例からの便益推計の限界と実測に必要な最小記録、再利用判断が逆転する条件をAstraへ報告。数値確定・生成・実装禁止 | 比較条件・逆転条件を確認済み |
| Engineering | PRE-O1・旧担当・0回 | PROTOTYPE C9BFDA71 Q04、DEC-027 | Final/.poc/ocr/ のみ。安全な合成エラー文からローカルOCRの読み取り精度と時間を小規模確認しAstraへ報告。外部送信、追加取得、実画像、課金、製品変更禁止 | 原寸・2倍比較完了。7FDD47C4・B78B5CEE |
| Engineering | PRE-S1・旧担当・0回 | DEC-027、NETWORK_EVIDENCE E09C8766、Huawei 474台 7FC2E6C7 | Final/.poc/alarm-lookup/ のみ。公開アラームの絞り込みに対するSQLite複合索引の有無を軽量実測。入力読取のみ、通信・取得・課金・本体変更禁止。結果と限界をAstraへ報告 | 151条件照合済み。A5C1B45F |
| Assurance | PRE-Q1・旧担当・0回 | DEC-027、PRECHECK 6C2C8B26→763DA514、.poc 配下 VPN 2B2AE8DB、OCR 7FDD47C4・B78B5CEE、検索 A5C1B45F | 読取限定。実行証拠と記録を独立照合し必須修正・未確認をAstraへ。再現検証のみ可。編集・新規生成・追加取得禁止 | 初版と追加分の照合完了・必須修正なし。OCRは保存値を検算 |

[過去の試行](docs/REFERENCE.md#完了記録)は履歴。

## 新規チャット用の開始プロンプト

> AstraとしてFinalを引き継ぎ、AGENTS.md指定の4ファイルを全文再読してください。DEC-008〜043、PLAN.md、PRECHECK.mdと手元の資料を照合し、復旧状況を報告してください。原本やデータが欠けていれば未確認と明示してください。12/16の通し確認目標、12/18の発表期限、REL01の受領状況、Gate 2のA（DEC-034で通過）とB（VPN一例2条件は実施済み）を確認し、DEC-029・030に沿って現状業務と集約方針、LOAD-03の整理結果、ROLE-04とFUNC-05の提案・承認状況、DEMO-06の実証範囲とTECH-07の承認範囲（本番候補の説明方針）を照合してください。Step 13の3資料とG3-13の承認状況を確認し、DEC-035の比較方針とDEC-036の初回比較結果、DEC-037の推論・別PCの検証計画、DEC-038の評価票（docs/POC_SCORECARD.md）と最新の実行許可を照合してください。DEC-039〜040とALL-A・CX-A・LOOP-Aの結果・限界を照合し、合成データと独立正解の準備、限定API比較の要否を確認してください。DEC-041とdocs/POC_VALIDATION.mdの段階、未承認事項、封印群、再現条件を確認してください。DEC-042とdocs/MODEL_CANDIDATES.mdでモデルIDと用途を照合してください。DEC-043とMIG-03で共有する.poc/grid/README.md、CROSS_CHECK.md、lock.json、matrix.csv、code_sensitivity.jsonの有無と対象版を確認してください。初回60条件と事後検算を分け、同じ開発群で採用を決めず、現行手順・廃止版の扱いと根拠不足時の保留を次の判断事項として扱ってください。重要な推奨は提示前に作成者以外が独立照合し、差戻し時は前提と影響範囲から再検討して再監査してください。既存モデルのみの指示を維持し、外部送信、課金、取得は個別の許可が必要です。実行指示がある場合は再承認を求めず許可された範囲で進め、未承認なら判断事項を提示してください。削減率は未確定。未指示の再実行、全量生成、本体実装、課金は行わないでください。
