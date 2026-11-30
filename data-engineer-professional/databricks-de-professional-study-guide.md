# Databricks Certified Data Engineer Professional 体系的学習ガイド（日本語）

確認日：2026-11-30（JST）。非公式の学習教材です。合格は保証しません。実際の試験問題の再現でもありません。

本文は、2026-11-20に公開された[日本語公式Exam Guide][JA]の9区分に沿って読みます。英語版は[2026-10-09のExam Guide][EN]を副次の出典にします。問題・選択肢・解答はこのMarkdownに置きません。旧10区分の模試は [`databricks-de-professional-mock-exam.html`](databricks-de-professional-mock-exam.html)、9区分の難問ドリルは [`databricks-de-professional-hard-new-domains.html`](databricks-de-professional-hard-new-domains.html) です。旧10区分のHTMLは、冒頭の注意書きも古い案内のまま残しています。範囲の判断は、このガイドの0章を優先してください。解説動画の台本は [`video/README.md`](video/README.md) にあり、第0章の限定公開は [YouTube（13:20）](https://youtu.be/CadS9Lccr9o) です。動画の章番号は、組み替え前の番号です。

<a id="toc"></a>
## 目次

- [章立て一覧](#ch-list)
- [直近1週間の総復習](#ch-review)
  - [1. Python および SQL を使用したデータ処理コードの開発（23%）](#review-1)
  - [5. コスト・パフォーマンス最適化（15%）](#review-5)
  - [2. データ取り込みと取得（12%）](#review-2)
  - [3. データ操作（12%）](#review-3)
  - [配点が続く区分](#review-rest)
- [0. 試験の一次情報](#ch-0)
  - [0.1 どの文書を主にするか](#sec-0-1)
  - [0.2 時間、問題数、推奨経験](#sec-0-2)
  - [0.3 公式9区分の配点](#sec-0-3)
  - [0.4 旧10区分から今の9区分へ](#sec-0-4)
  - [0.5 外れた目標と、統合された目標](#sec-0-5)
  - [0.6 模試対応表（旧10区分の54行）](#sec-0-6)
  - [0.7 新旧名称](#sec-0-7)
  - [0.8 初学者のための用語](#sec-0-8)
  - [0.9 基礎から読む場合](#sec-0-9)
- [1. Python および SQL を使用したデータ処理コードの開発（23%）](#ch-1)
  - [1.A 開発のためのPythonとツールの使用](#sec-1-a)
  - [1.B Lakeflow Pipelines・SQL・SparkによるETLパイプラインの構築とテスト](#sec-1-b)
- [2. データ取り込みと取得（12%）](#ch-2)
  - [7.1 ★メッセージバス／クラウドから各種フォーマットを取り込む](#sec-7-1)
  - [7.2 ★DeltaでバッチとStreamingの追記専用パイプラインを作る](#sec-7-2)
  - [10.1 ★Delta SharingのD2Dとオープン共有D2O](#sec-10-1)
  - [10.2 ★適切なガバナンスを持つLakehouse Federation](#sec-10-2)
  - [10.3 ★任意のコンピューティング基盤へのライブデータ共有](#sec-10-3)
- [3. データ操作（12%）](#ch-3)
  - [3.1 ★Window関数・join・aggregationによる大規模変換](#sec-3-1)
  - [3.2 ★LakeflowとクラシックAuto Loaderで不正データを隔離](#sec-3-2)
- [4. モニタリングとアラート（10%）](#ch-4)
  - [4.A モニタリング](#sec-4-a)
  - [4.B アラート通知](#sec-4-b)
- [5. コスト・パフォーマンス最適化（15%）](#ch-5)
  - [2.1 ★Unity Catalog managed tablesが運用を減らす理由](#sec-2-1)
  - [2.2 ★Deletion vectors・Liquid Clustering等のDelta最適化](#sec-2-2)
  - [2.3 ★Data skippingとfile pruningの仕組み](#sec-2-3)
  - [2.4 ★CDFでStreaming Tableの変更追跡制限と遅延に対処](#sec-2-4)
  - [2.5 ★Query Profileでdata skipping・join・shuffleを分析](#sec-2-5)
  - [9.2 ★Liquid Clusteringでレイアウト判断を簡素化](#sec-9-2)
  - [9.3 ★Liquidとpartitioning／ZORDERを比較](#sec-9-3)
- [6. データセキュリティとコンプライアンスの確保（8%）](#ch-6)
  - [5.A データセキュリティメカニズムの適用](#sec-5-a)
  - [5.B コンプライアンスの確保](#sec-5-b)
- [7. データガバナンス（5%）](#ch-7)
  - [8.1 ★説明・タグ等のメタデータで発見性を高める](#sec-8-1)
  - [8.2 ★Unity Catalogの権限継承モデル](#sec-8-2)
- [8. デバッグとデプロイ（10%）](#ch-8)
  - [6.A デバッグとトラブルシューティング](#sec-6-a)
  - [6.B CI/CDのデプロイ](#sec-6-b)
- [9. データモデリング（5%）](#ch-9)
  - [9.1 ★大規模データ向けのスケーラブルなDeltaモデル](#sec-9-1)
  - [9.4 ★分析向けディメンショナルモデル](#sec-9-4)
- [10. 公式サンプルの論点（転載なし）](#ch-10)
- [11. 模擬試験（HTML版）](#ch-11)
  - [追加の演習問題（外部リソース）](#sec-11-extra)
- [12. 出典と、引き続き確認すること](#ch-12)

<a id="ch-list"></a>
## 章立て一覧

学習時間は、配点と本文の分量に合わせた目安（オリジナルの見積もり、公式の所要時間ではない）。

| 章番号 | タイトル | 一言の内容要約 | 推定学習時間 |
|---:|---|---|---:|
| 0 | [試験の一次情報](#ch-0) | 公式PDFと認定ページの差、9区分の配点、旧10区分からの対応 | 約2時間 |
| 1 | [Python および SQL を使用したデータ処理コードの開発（23%）](#ch-1) | 宣言型パイプライン、STとMV、AUTO CDC、ジョブとテスト | 約8時間 |
| 2 | [データ取り込みと取得（12%）](#ch-2) | ファイルとバスの取り込み、増分CDC、共有とFederation | 約4時間 |
| 3 | [データ操作（12%）](#ch-3) | 粒度を守る変換、VARIANT、ai_query、expectation | 約3時間 |
| 4 | [モニタリングとアラート（10%）](#ch-4) | system tables、ジョブとパイプラインの取得、event log、通知 | 約3時間 |
| 5 | [コスト・パフォーマンス最適化（15%）](#ch-5) | ファイル最適化、クラスタリング、CDF、Query Profile | 約5時間 |
| 6 | [データセキュリティとコンプライアンスの確保（8%）](#ch-6) | 最小権限、ABAC、匿名化、保持と削除 | 約3時間 |
| 7 | [データガバナンス（5%）](#ch-7) | 発見のためのタグと、権限の継承 | 約2時間 |
| 8 | [デバッグとデプロイ（10%）](#ch-8) | 失敗の診断とrepair、Bundles、Git folders | 約3時間 |
| 9 | [データモデリング（5%）](#ch-9) | 物理レイアウト、ディメンショナルモデル、Metric Views | 約2時間 |
| 10 | [公式サンプルの論点（転載なし）](#ch-10) | 公式10題で分かれる判断（問題文は転載しない） | 約1時間 |
| 11 | [模擬試験（HTML版）](#ch-11) | 旧10区分の模試と、9区分の難問ドリルへの入口 | 約4時間 |
| 12 | [出典と、引き続き確認すること](#ch-12) | 出典と、試験前に公式へ戻って確かめる点 | 約30分 |

7.1 や 2.1 のような節番号は模試の対応のため残した旧10区分の番号で、章ごとの対応は [0.4](#sec-0-4) にあり、解説動画の章番号も組み替え前のものです。

<a id="ch-review"></a>
## 直近1週間の総復習

配点の厚い順です。各行は「自分の言葉で説明できる」で印を付けます。時間の割り方は学習計画であり、公式の所要時間ではありません。個人の受験日や会場は書きません。

<a id="review-1"></a>
### 1. Python および SQL を使用したデータ処理コードの開発（23%）

- [ ] レイテンシ、コスト、更新要件でストリーミングテーブルとマテリアライズドビューを選べる。遅れて届く過去日の修正を全体の集計へ反映するときは、追記だけを処理するストリーミングテーブルと役割が違う。
- [ ] 状態付きのStructured Streamingで、watermark、出力モード、foreachBatch、checkpointを分けられる。watermarkは遅延イベントの状態を捨てる境界、checkpointはオフセットと状態の復旧場所である。
- [ ] AUTO CDCのSCD Type 1とType 2を、`stored_as_scd_type`（SQLでは `STORED AS SCD TYPE`）で説明できる。CDF（公開）やLakeflow Connect（取り込み）と混ぜない。
- [ ] Lakeflow JobsのIf/ElseとFor Each、Bundleの構成、サーバーレスの環境・依存関係・性能モード、テスト（`assertDataFrameEqual`、`assertSchemaEqual`、`DataFrame.transform`）を説明できる。
- [ ] 組み込みデバッガーは、この試験の目標から外れている。

<a id="review-5"></a>
### 5. コスト・パフォーマンス最適化（15%）

- [ ] Unity Catalogのマネージドテーブル、Predictive Optimization、リキッドクラスタリングが、どの運用負担を減らすか説明できる。
- [ ] 削除ベクター、リキッドクラスタリング、`CLUSTER BY AUTO` を、表のアクセスパターンで選べる。小さなMERGEのたびにファイル全体を書き換えたくない要件の直接の答えは削除ベクターである。
- [ ] リキッドクラスタリングと、パーティション／ZORDERを比較できる。リキッドの表にZORDERを重ねる前提では読まない。
- [ ] Delta cacheは、同じデータファイルの繰り返し読み取りをワーカーのローカルディスクで速くする。Sparkの `cache()` やSQLの結果キャッシュとは別である。
- [ ] CDFは、行レベルの更新と削除を下流の増分処理へ公開する。
- [ ] Query Profileで、data skipping、join戦略、shuffleを見られる。

<a id="review-2"></a>
### 2. データ取り込みと取得（12%）

- [ ] 形式の列挙は Delta Lake、Parquet、JSON、Iceberg、CSV、バイナリ。メッセージバスの例は Kafka、Kinesis、Pub/Sub。Kafkaはファイルパスではなく専用sourceで読む。
- [ ] Lakeflow Pipelinesの増分CDC（ターゲットは Delta または Iceberg）と、Lakeflow Connect（SQL Server、MySQL、PostgreSQL）を区別できる。
- [ ] OpenSharing（D2DとDatabricks-to-Open）、Clean Rooms、Lakehouse Federation（UCの権限と、接続レベルの資格情報）を区別できる。
- [ ] Deltaの追記専用パイプラインと、「任意のcomputeへのライブ共有」は、独立した目標から外れている。後者はOpenSharingに吸収されている。

<a id="review-3"></a>
### 3. データ操作（12%）

- [ ] Window、join、集計で、粒度、キーの一意性、NULL、frameの違いを説明できる。
- [ ] VARIANTを `parse_json` と `variant_get` で読み、固定スキーマを先に宣言しない半構造化データと、業務品質の検査を分けられる。
- [ ] `ai_query` はパイプラインの中で分類や補完を列として足す。戻り値は、業務ルールを通過した値そのものではない。
- [ ] 品質はLakeflowのexpectationで、不正レコードを隔離する、削除する、エラーにする。クラシックAuto Loaderで隔離先を自作する目標は外れている。

<a id="review-rest"></a>
### 配点が続く区分

- [ ] **4. モニタリングとアラート（10%）**。system tables（billing、compute、access、lakeflow）、REST API／CLI／SDK、event log、Databricks Lakehouseのアラート、Jobs UIとJobs API。監視の手段としてのQuery Profile UIとSpark UIは目標から外れている。event logは監視に残る。
- [ ] **8. デバッグとデプロイ（10%）**。Spark UI、クラスターログ、system tables、Query Profileで診断する。repairとparameter override。Declarative Automation Bundles。Git folders。event logとSpark UIでパイプラインをデバッグする独立目標は外れている。
- [ ] **6. データセキュリティとコンプライアンスの確保（8%）**。最小権限（UCの保護対象とワークスペース資源）。governed tagsによるABAC。匿名化と仮名化。バッチとストリーミングのPII。保持と削除のパージ。公式が例に挙げるのはGDPRの消去権と、忘れられる権利である。
- [ ] **7. データガバナンス（5%）**。タグとコメントは発見のため。権限の強制は別である。カタログ、スキーマ、オブジェクトへの権限継承を説明できる。
- [ ] **9. データモデリング（5%）**。DeltaまたはIcebergのレイアウト（粒度に合うパーティション、アクセスに合うクラスタリング、コンパクション）。ディメンショナルモデル。事前集計のMaterialized Viewと、定義を再利用するUnity Catalog Metric Views。

HTML模試の正答率は、公式の合否ではありません。旧10区分の模試は [`databricks-de-professional-mock-exam.html`](databricks-de-professional-mock-exam.html) で、誤答の節番号は0.4の対応と0.6の表で、今の章へ読み替えます。9区分の難問は [`databricks-de-professional-hard-new-domains.html`](databricks-de-professional-hard-new-domains.html)（オリジナル60問、6セット×10問）です。問題文・選択肢・解答はこのMarkdownには書いていません。

解説動画の台本は [`video/README.md`](video/README.md) です。第0章（13:20）は [YouTube（限定公開）](https://youtu.be/CadS9Lccr9o) にあります。動画の章番号は、このガイドを9区分へ組み替える前の番号です。動画の第2章はコスト（今の第5章）、第7章は取り込み（今の第2章）、第10章は共有（今の第2章）、付録Aは各章へ移した追加トピックです。

<a id="ch-0"></a>
## 0. 試験の一次情報

<a id="new-exam"></a>

<a id="sec-0-1"></a>
### 0.1 どの文書を主にするか

| 一次情報 | 確認した内容 |
|---|---|
| [日本語公式Exam Guide][JA] | 試験公開日・試験ガイド更新日とも **2026-11-20**。9区分、配点の合計100%、採点対象60問、120分（採点対象外の問題に対応する時間を含む）。提供言語は英語、日本語、ブラジルポルトガル語（pt-BR）、韓国語。推奨経験は、出題範囲のタスクにおける1年以上。日本語で受けるときの主出典 |
| [英語公式Exam Guide][EN] | 試験公開・ガイド更新とも **2026-10-09**。同じ9区分、採点対象60問、120分。提供言語の欄は英語のみ。推奨経験は1年。副次の出典 |
| [日本語の認定ページ][JPAGE] | **2026-11-30**に取得。評価欄は採点対象60問、120分、言語に日本語を含む。推奨経験は「試験ガイドに記載されているデータエンジニアリングタスクの実行における実務経験」で、年数はない。試験ガイドのリンク先は上の2026-11日本語PDF。ページ本文の配点表は、旧10区分のまま |
| [英語の認定ページ][PAGE] | **2026-11-30**に取得。評価欄は採点対象60問、120分。推奨経験は “hands-on experience performing the data engineering tasks outlined in the exam guide” で、1年とは書いていない。配点表は旧10区分のまま。ガイドのリンク先は2026-10-09の英語PDF |
| [切り替え前の日本語PDF][JAOLD] | 認定ページが今指すガイドではない。現行試験を2026-11-19まで、新しい試験を2026-11-20からとし、新しい試験の提供言語を英語のみと書いていた。主出典にしない |

<a id="sec-0-2"></a>
### 0.2 時間、問題数、推奨経験

二つの公式Exam Guideは、**120分**と、出題範囲のタスクについての**1年**（日本語ガイドは1年以上）で一致しています。

認定ページの評価欄は、日本語・英語とも**採点対象60問、120分**です。どちらの評価欄も「1年」とは書いていません。両ページのFAQは、すべての認定に推奨される**6か月**のDatabricks経験に加え、試験ガイドにある発展的なタスクの実務を計画する、と書いています。

日本語ページの「90分」は、評価欄にはありません。FAQでAssociate試験と比べる文が崩れており、「90 分で 45 問だった 59 問」のように読めます。英語FAQは、Professionalの方が長く、Associateの「90分で45問」に対して「120分で採点対象59問」だと書いています。この59問は、ガイドPDFの60問とも、評価欄の60問とも数が揃っていません。**要確認**。評価欄と両Exam Guideの制限時間は120分です。

2026-11-30時点で残っている、ページとPDFの食い違いは次です。

- 試験ガイドPDFは9区分で配点の合計が100%。認定ページの配点表は旧10区分のまま（コード22%、取り込み7%、変換10%、共有5%、監視10%、コスト13%、セキュリティ10%、ガバナンス7%、デバッグ10%、モデリング6%。この旧表だけを足すと100%）。ページ上の試験ガイドのリンクは、日本語ページでは2026-11-20のPDF、英語ページでは2026-10-09のPDFを指す。
- 推奨経験は、Exam Guideが1年（日本語は1年以上）、評価欄は年数なし、FAQは全認定共通の6か月を挙げる。
- 英語Exam Guideの提供言語は英語のみ。2026-11-20の日本語Exam Guideは、日本語を含む4言語を挙げる。日本語で受けるときは、日本語ガイドを主にする。
- FAQの59問と、ガイドおよび評価欄の60問。

日本語ガイドが書いている試験の条件は、受験料200米ドル＋税、有効期間2年、前提資格なし、補助資料なし、オンライン監督付きまたはテストセンター、です。採点対象外の問題が含まれる場合があると書き、その分の時間は120分に含まれます。上限の問数は、この版にはありません。切り替え前のPDFにあった「最大10問」は、今の数字として再掲しません。上限は**要確認**。合格点は非公開です。70%などを公式の合格点として扱いません。

推奨トレーニング（日本語ガイド）：講師主導の Advanced Data Engineering with Databricks。自習は、Apache Spark Declarative Pipelinesの高度なテクニック、Databricks Data Privacy、Databricksパフォーマンス最適化、Declarative Automation Bundlesによる自動デプロイ。コースの日本語提供はAcademy上で確認します。

<a id="sec-0-3"></a>
### 0.3 公式9区分の配点

合計は100%です。60問換算は「60 × 配点」を四捨五入した目安で、公式の出題数ではありません。下の丸めを足すと60になります。

| 区分 | 公式の名前（2026-11-20 日本語ガイド） | 配点 | 60問換算（目安） |
|---|---|---:|---:|
| 1 | Python および SQL を使用したデータ処理コードの開発 | 23% | 14 |
| 2 | データ取り込みと取得 | 12% | 7 |
| 3 | データ操作 | 12% | 7 |
| 4 | モニタリングとアラート | 10% | 6 |
| 5 | コスト・パフォーマンス最適化 | 15% | 9 |
| 6 | データセキュリティとコンプライアンスの確保 | 8% | 5 |
| 7 | データガバナンス | 5% | 3 |
| 8 | デバッグとデプロイ | 10% | 6 |
| 9 | データモデリング | 5% | 3 |
| 合計 | | 100% | 60 |

歴史的な注です。切り替え前の日本語PDFは、共有10%とモデリング7%を同時に載せ、合計が106%になっていました。当時の認定ページは共有5%・モデリング6%で、旧10区分の合計は100%でした。その106%は、今の試験の配点ではありません。今の公式な9区分は、日本語ガイド（2026-11-20）と英語ガイド（2026-10-09）で上表のとおり一致し、合計100%です。HTML模試の分野配分は旧10区分のままなので、上の問数とは一致しません。

<a id="sec-0-4"></a>
### 0.4 旧10区分から今の9区分へ

<a id="new-map"></a>

| 旧区分 | 動き | 今の居場所 |
|---|---|---|
| 1 コード開発（22%） | 引き継ぎ | 第1章（23%） |
| 2 取り込みと取得（7%） | 土台 | 第2章（12%）。旧4を受け入れる |
| 3 変換・クレンジング・品質（10%） | 改称 | 第3章 データ操作（12%） |
| 4 共有とフェデレーション | 統合 | 独立した章はない。第2章 |
| 5 モニタリングとアラート（10%） | 引き継ぎ | 第4章（10%） |
| 6 コストと性能（13%） | 引き継ぎ | 第5章（15%）。旧10のレイアウト比較もここ |
| 7 セキュリティ（10%） | 引き継ぎ | 第6章（8%） |
| 8 ガバナンス（7%） | 引き継ぎ | 第7章（5%） |
| 9 デバッグとデプロイ（10%） | 引き継ぎ | 第8章（10%） |
| 10 モデリング | 分割 | 分析モデルと物理レイアウトは第9章（5%）。リキッドとパーティション／ZORDERの比較は第5章 |

見出しの 1.1 や 7.1 は、模試の対応表が指す古い節番号です。章が変わっても、同じ話題のアンカー（`sec-1-1` など）は動かしていません。`sec-2-1-1` もそのままです。

<a id="sec-0-5"></a>
### 0.5 外れた目標と、統合された目標

<a id="new-removed"></a>

製品の画面から機能が消えた、という意味ではありません。試験の独立した目標から外れたか、別の目標に吸収されたか、です。

| 外れた、または吸収された目標 | 今どこで扱うか |
|---|---|
| 組み込みデバッガー（旧1.11の一部） | 第1章のテスト目標には残らない。`assertDataFrameEqual`、`assertSchemaEqual`、`DataFrame.transform` は残る |
| Deltaの追記専用パイプライン（旧2.2） | 独立目標から外れる。追記そのものはストリーミングテーブルやCDFの中で扱う |
| クラシックAuto Loaderによる不正データの隔離（旧3.2の一部） | 第3章はLakeflowのexpectationに一本化。`_rescued_data` はスキーマ救済であり、業務ルールの隔離そのものではない |
| 監視手段としてのQuery Profile UIとSpark UI（旧5.2） | 第5章のコスト分析と、第8章の診断に残る |
| パイプラインデバッグとしてのevent logとSpark UI（旧9.3） | event logは第4章の監視に残る。Spark UIは第8章の一般的な診断に残る |
| 任意のcomputeへのライブ共有（旧4.3） | OpenSharing（D2DとDatabricks-to-Open）に吸収される |
| 独立の「データ共有とフェデレーション」 | 第2章へ統合 |

形式の列挙から外れたのは、ORC、AVRO、XML、テキストです。今の列挙は Delta Lake、Parquet、JSON、Iceberg、CSV、バイナリと、メッセージバスの例としての Kafka、Kinesis、Pub/Sub です。外れた形式を読めなくなった、という意味ではありません。

<a id="sec-0-6"></a>
### 0.6 模試対応表（旧10区分の54行）

HTML模試は旧10区分の60問です。次の表は、その模試と本書の節を結ぶものです。45学習目標＋8親項目＋1原文の継続断片＝54行で、公式が目標数を54と公表したという意味ではありません。対応があることは、その目標の全仕様を一問で網羅する保証ではありません。問題文はHTMLだけにあります。

| ID | Outlineの項目（要約） | 本書の節 | 模試番号 |
|---|---|---|---|
| D1.A | Pythonとツールの使用（親項目） | [1.A](#sec-1-a) | 01、02、03 |
| D1.1 | Bundlesに適したPythonプロジェクト | [1.1](#sec-1-1) | 01 |
| D1.2 | PyPI・wheel・ソースアーカイブと依存 | [1.2](#sec-1-2) | 02 |
| D1.3 | Pandas/Python UDF | [1.3](#sec-1-3) | 03 |
| D1.B | ETLの構築とテスト（親項目） | [1.B](#sec-1-b) | 04、05、06、07、08、09、41、42、43、44 |
| D1.4 | Lakeflow/Auto Loaderのバッチ・Streaming | [1.4](#sec-1-4) | 04、05 |
| D1.5 | UI/API/CLIによるJobsの自動化 | [1.5](#sec-1-5) | 07、20 |
| D1.6 | STとMVの利点・欠点 | [1.6](#sec-1-6) | 05 |
| D1.7 | AUTO CDC（旧APPLY CHANGES） | [1.7](#sec-1-7) | 06 |
| D1.8 | Structured StreamingとLakeflowの比較 | [1.8](#sec-1-8) | 41 |
| D1.9 | If/Else・For Each | [1.9](#sec-1-9) | 07、42 |
| D1.10 | 環境・依存・高メモリ・追加再試行 | [1.10](#sec-1-10) | 08、43 |
| D1.11 | 単体/統合テスト・transform・デバッガー | [1.11](#sec-1-11) | 09、44 |
| D2.1 | 各種形式・メッセージバス・クラウドから取り込み | [7.1](#sec-7-1) | 31、33、45 |
| D2.2 | Deltaでバッチ/Streamingの追記専用パイプライン | [7.2](#sec-7-2) | 32、46 |
| D3.1 | Window・join・aggregation | [3.1](#sec-3-1) | 15、16、47 |
| D3.2 | Lakeflow/クラシックAuto Loaderの隔離 | [3.2](#sec-3-2) | 17、18、48 |
| D4.1 | Delta SharingのD2D/D2O | [10.1](#sec-10-1) | 40、49 |
| D4.2 | ガバナンスのあるFederation | [10.2](#sec-10-2) | 39 |
| D4.3 | 任意のcomputeへライブ共有 | [10.3](#sec-10-3) | 40、50 |
| D5.A | モニタリング（親項目） | [4.A](#sec-4-a) | 19、20、21、51 |
| D5.1 | system tablesで利用・費用・監査・workload | [4.1](#sec-4-1) | 19 |
| D5.2 | Query Profiler UIとSpark UI | [4.2](#sec-4-2) | 51 |
| D5.3 | REST API/CLIでjob/pipeline監視 | [4.3](#sec-4-3) | 20 |
| D5.4 | Pipeline event logの監視 | [4.4](#sec-4-4) | 21 |
| D5.B | アラート通知（親項目） | [4.B](#sec-4-b) | 22、52 |
| D5.5 | SQL Alertsの品質監視 | [4.5](#sec-4-5) | 22 |
| D5.6 | Jobs UI/APIで状態・性能の通知 | [4.6](#sec-4-6) | 52 |
| D6.1 | UC managed tablesと保守削減 | [2.1](#sec-2-1) | 53 |
| D6.1-cont | 原文の「オーバーヘッドとメンテナンスの負担」 | [2.1.1](#sec-2-1-1) | 53 |
| D6.2 | Deletion vectors・Liquid等の最適化 | [2.2](#sec-2-2) | 10、11、14 |
| D6.3 | data skipping・file pruning | [2.3](#sec-2-3) | 54 |
| D6.4 | CDFでStreamingの制限・遅延に対処 | [2.4](#sec-2-4) | 12、55 |
| D6.5 | Profileでskipping/join/shuffle分析 | [2.5](#sec-2-5) | 13 |
| D7.A | セキュリティ適用（親項目） | [5.A](#sec-5-a) | 23、24、25、56 |
| D7.1 | Workspace ACLと最小権限 | [5.1](#sec-5-1) | 23、56 |
| D7.2 | 行フィルタ・列マスク | [5.2](#sec-5-2) | 24 |
| D7.3 | ハッシュ/トークン/抑制/一般化 | [5.3](#sec-5-3) | 25 |
| D7.B | コンプライアンス（親項目） | [5.B](#sec-5-b) | 26、57 |
| D7.4 | バッチ/StreamingでPII検出・マスク | [5.4](#sec-5-4) | 57 |
| D7.5 | 保持に準拠するパージ | [5.5](#sec-5-5) | 26 |
| D8.1 | 説明・メタデータで発見性 | [8.1](#sec-8-1) | 35、58 |
| D8.2 | UC権限継承 | [8.2](#sec-8-2) | 23、34、36 |
| D9.A | デバッグ（親項目） | [6.A](#sec-6-a) | 27、30、59 |
| D9.1 | Spark UI/logs/system/Profileで診断 | [6.1](#sec-6-1) | 30、51 |
| D9.2 | repairとparameter override | [6.2](#sec-6-2) | 27 |
| D9.3 | event log/Spark UIでpipelineデバッグ | [6.3](#sec-6-3) | 59 |
| D9.B | CI/CDデプロイ（親項目） | [6.B](#sec-6-b) | 28、29 |
| D9.4 | Bundlesでbuild/deploy | [6.4](#sec-6-4) | 28 |
| D9.5 | Git foldersによるGitベースCI/CD | [6.5](#sec-6-5) | 29 |
| D10.1 | スケーラブルなDeltaモデル | [9.1](#sec-9-1) | 37、60 |
| D10.2 | Liquidによる配置判断の簡素化 | [9.2](#sec-9-2) | 60 |
| D10.3 | Liquidとpartition/ZORDERの比較 | [9.3](#sec-9-3) | 11、60 |
| D10.4 | ディメンショナルモデル | [9.4](#sec-9-4) | 16、38 |

<a id="sec-0-7"></a>
### 0.7 新旧名称

| 旧名・別表記 | 今の資料での読み方 |
|---|---|
| Delta Live Tables / DLT | Lakeflow Declarative Pipelines、Lakeflow Pipelines。公式ドキュメントは Spark Declarative Pipelines on Lakeflow とも表記する |
| Apache Spark Declarative Pipelines | OSSの宣言型フレームワーク。Databricks版が追加機能を持つ。AUTO CDC等のDatabricks拡張がOSSにも全部あるとは限らない |
| Databricks Asset Bundles / DABs | Declarative Automation Bundles。`databricks bundle` CLIのコマンド名とは区別する |
| APPLY CHANGES | AUTO CDC。Python APIの引数は `stored_as_scd_type`、SQLは `STORED AS SCD TYPE 1` または `2` |
| Repos | Git folders。Git管理だけではデプロイ、テスト、権限設定まで完了しない |
| Workflows / Jobs | Lakeflow Jobs（制御フロー、依存、再実行） |
| Delta Sharing | OpenSharing（D2D / Databricks-to-Open）。Delta Sharingのドキュメントも同じ系統として読む |
| SQL Alerts | Databricks Lakehouseのアラート。対象は、管理されたビジネスメトリクス、データ品質と異常、利用とコスト、SQL warehouseやクエリの健全性、監査とセキュリティ、AIエージェントの品質、Lakeflow Jobの分岐 |
| Delta cache | ドキュメント上のdisk cacheとも照合する。Sparkの `cache()` やSQLの結果キャッシュと同一ではない |

<a id="sec-0-8"></a>
### 0.8 初学者のための用語

| 用語 | 最初に押さえる意味 |
|---|---|
| DataFrame / SQL | 分散データの表と、それを変換する表現 |
| Delta Lake | トランザクションログを持つテーブル形式。業務重複の自動除去とは別 |
| Iceberg | オープンなテーブル形式。取り込みの着地、増分CDCのターゲット、第9章のレイアウトの対象になる |
| Unity Catalog / UC | データ等の名前、権限、メタデータを統制する仕組み |
| catalog.schema.table | テーブルの三階層の名前 |
| bronze / silver / gold | 原本に近い層、検証済み層、利用目的別の層という設計パターン |
| batch / Streaming | 有界な入力を処理する方式／継続する到着を処理する方式 |
| checkpoint | 増分処理の進捗や状態を復旧するための保存物 |
| 冪等性 | 同じ処理を繰り返しても業務上の結果を重複させない性質 |

コードの `main.study` は専用の演習catalog/schemaです。入力表やパスは例です。存在、権限、対応Runtimeを確認して読み替え、prodへそのまま実行しないでください。変数や関数を外部で定義する例は、その前提を注記しています。数値は架空の演習条件で、プラットフォームの制限や費用を推測したものではありません。

<a id="sec-0-9"></a>
### 0.9 基礎から読む場合

期間は学習計画の提案であり、公式の必要学習時間ではありません。実機で使えない有料機能やPreviewは、公式の説明と構成で条件を追い、機能を使うための支出を前提にしません。

| 週 | 学ぶ範囲 | 到達点 |
|---|---|---|
| 第1週 | 用語、第1章 | 状態、STとMV、AUTO CDC、ジョブの制御、テストを説明できる |
| 第2週 | 第5章、第3章 | 症状に合う最適化と、粒度・VARIANT・品質を分けて説明できる |
| 第3週 | 第2章、第6章、第7章 | 取り込み、共有、保護、削除、継承を一連の流れで説明できる |
| 第4週 | 第4章、第8章、第9章、模試 | 監視、診断、修復、配備、モデルを説明できる |

3週間にする場合は、第3週と第4週の演習を並行します。各対応表の行で「説明できる」「最小例を追える」「他の選択肢が要件に合わない理由がわかる」を記録すると、問題番号の暗記に偏りにくくなります。

直近1週間は、冒頭のチェックリストを配点の厚い順に使い、模試の誤答を0.6の表で今の章へ戻します。教材を増やし続けるより、説明できなかった行を潰します。

<a id="new-1"></a>
<a id="ch-1"></a>
## 1. Python および SQL を使用したデータ処理コードの開発（23%）

配点は23%で、9区分の中でいちばん厚い区分です。本番の宣言型パイプラインはストリーミングデータ向けと書かれ、制御フローはLakeflow Jobsで作ります。サーバーレスでは環境、依存関係、性能モードをまとめて選びます。UDFはPandasとPythonに加え、SQLとUnity Catalog関数が範囲に入ります。テストの目標から組み込みデバッガーは外れています。

新たに厚いのは、状態付きのStructured Streamingと、AUTO CDCのSCDです。見出し番号は模試対応表の旧番号です。

<a id="sec-1-a"></a>
### 1.A 開発のためのPythonとツールの使用

データ処理をチームで維持するための開発基盤です。「誰かのノートブックで動く」状態から、環境が違っても同じコードを配備・検証できる状態に進みます。プロジェクト構造、依存関係、UDFを下記の個別項目で学びます。

<a id="sec-1-1"></a>
#### 1.1 ★Bundlesに適したスケーラブルなPythonプロジェクト構造

**何か**：
変換ロジック、実行入口、テスト、リソース設定を分離した構成です。

**なぜ**：
環境ごとの手作業が増えると、同じコミットでも動作が変わるため。

**仕組み**：
- 再利用する変換をモジュール化します。
- Declarative Automation Bundles（旧Databricks Asset Bundles / DABs）のtargetsでdev/prod差を表します。

| 置き場所の例 | 役割 | 混同しないもの |
|---|---|---|
| `src/` | 再利用する処理 | 本番固有の保存先・秘密情報 |
| `tests/` | 期待結果と照合 | 本番データへの副作用 |
| `resources/`、`databricks.yml` | ジョブ等の定義と環境差 | データそのもののバックアップ |

**頻出・罠**：ノートブック複製を環境分離と思わない。同一ソースをテストして昇格させる。Bundleで配備しただけではデータ品質を保証しません。

```text
project/
  databricks.yml
  resources/jobs.yml
  src/transforms.py
  tests/test_transforms.py
```

根拠：[BUNDLE]。

<a id="sec-1-2"></a>
#### 1.2 ★PyPI・wheel・ソースアーカイブの導入と依存関係の切り分け

**何か**：
コードが必要とする外部Pythonパッケージを、実行環境へ揃える工程。

**なぜ**：
対話ノートブックとジョブで環境が異なるとimportや型の互換性で失敗します。

**仕組み**：
- パッケージの配布元・版・Python/Runtime互換性・実際のタスク環境を記録します。
- 最小importで切り分けます。

| 配布形態 | 主な用途 | 注意 |
|---|---|---|
| PyPIパッケージ | 公開・社内インデックスの依存 | 版固定、ネットワーク、依存競合 |
| wheel | 自作処理の配布 | 対応Python・プラットフォーム |
| ソースアーカイブ | ソースからインストール | ビルド依存・再現性 |

そのタスクと同じ環境で、バージョンとimport先を確認する例。

```python
import importlib.metadata as metadata
print(metadata.version('requests'))
```

**頻出・罠**：Notebookで成功してもジョブ・pipeline・serverlessでの導入を証明しません。すべてを最新版へ上げてから原因調査すると再現不能になり得ます。serverlessでは環境の依存指定を確認します。根拠：[LIBRARY]、[SERVERLESS]。

<a id="sec-1-3"></a>
#### 1.3 ★Pandas UDF・Python UDFの開発と選択

**何か**：
標準関数で表現しにくい処理をユーザー定義関数として呼び出す仕組み。

**なぜ**：
独自の処理を分散処理へ組み込む必要があるため。

**仕組み**：
- Python UDFはPython処理、Pandas UDFはバッチ単位のベクトル化処理を活用します。
- 型・NULL・依存関係の契約を明確にします。

| 候補 | 適する場合 | 罠 |
|---|---|---|
| 組み込みSQL | trim/lower等で十分 | 不要なUDF化をしない |
| Python UDF | Python固有のロジック | 行単位の境界コスト・外部副作用 |
| Pandas UDF | ベクトル化が適合する計算 | 常に最速ではない。戻り型を守る |

```python
import pandas as pd
from pyspark.sql.functions import pandas_udf
@pandas_udf('double')
def add_fee(x: pd.Series) -> pd.Series:
    return x * 1.1
```

**頻出・罠**：SQLで済むものを外部HTTP APIのUDFにしない。collectしてdriverで全件処理するのは分散UDFの代わりではありません。UC関数として共有する場合は権限と対応環境も確認。根拠：[UDF]。

<a id="sec-1-b"></a>
### 1.B Lakeflow Pipelines・SQL・SparkによるETLパイプラインの構築とテスト

ETLは抽出・変換・格納の流れです。本番では変換式だけでなく、進捗、再実行、品質、ジョブ依存、実行環境を同時に設計します。Lakeflowの宣言型処理と、自分で状態や書き込みを制御するStructured Streamingを区別します。

<a id="sec-1-4"></a>
#### 1.4 ★Lakeflow PipelinesとAuto Loaderによるバッチ／Streamingの本番パイプライン

**何か**：
クラウドへ届くファイル等を取り込み、依存するテーブルを継続的に作る仕組み。

**なぜ**：
手動の全件読取りでは到着の追跡、再処理、品質確認が属人化するため。

**仕組み**：
- Auto Loaderが増分取り込みを支えます。
- Lakeflowが依存関係・状態・更新を管理します。

Lakeflow pipeline内。専用演習VolumeのJSONを想定。

```sql
CREATE OR REFRESH STREAMING TABLE main.study.raw_events
AS SELECT * FROM STREAM read_files(
  '/Volumes/main/study/input', format => 'json'
);
```

| 概念 | 役割 |
|---|---|
| schemaLocation | 推論したスキーマの管理（クラシックの設定） |
| checkpoint | 読取り進捗・状態・復旧の管理 |
| triggered / continuous | 更新の実行方式。テーブル種類とは別の軸 |

**頻出・罠**：schemaLocationだけで進捗は復元できません。pipelineが管理する状態とクラシックジョブの自前checkpointを混ぜない。取り込みのexactly-onceと業務イベントの重複除去も別です。根拠：[AUTO]、[LDP]。

<a id="sec-1-5"></a>
#### 1.5 ★JobsのUI・API・CLIによるETLの作成と自動化

**何か**：
複数タスクの依存と実行を管理するLakeflow Jobs。

**なぜ**：
ノートブックを個別に手動実行すると順序や回復が不安定になるため。

**仕組み**：
- ジョブ定義を作ります。
- スケジュールやトリガーでrunを起動します。
- task結果を追跡します。

コマンド例。実行・外部変更は本教材では行わない。

```bash
databricks jobs get <job-id>
```

```bash
databricks jobs get-run <run-id>
```

| 識別子 | 指すもの |
|---|---|
| job_id | 再利用されるジョブの定義 |
| run_id | 一回の実行 |
| task_key | 定義内のタスク |

**頻出・罠**：API呼出しが成功してもrun成功とは限りません。UIで作った定義をソース管理せずprodへ手コピーすると再現性を失います。根拠：[JOBS]。

<a id="sec-1-6"></a>
#### 1.6 ★Streaming TableとMaterialized Viewの利点・欠点

> **この試験での位置**：レイテンシ、コスト、更新要件でストリーミングテーブルとマテリアライズドビューを選ぶ目標は第1章です。事前集計としてのマテリアライズドビューと、定義を再利用するMetric Viewsは第9章です。

**何か**：
STは到着行の増分処理、MVはクエリ結果の物理保存と更新に使います。

**なぜ**：
同じSQLに見えても、入力履歴の変更や再計算の意味が異なるため。

**仕組み**：
- STはストリーミングの意味で処理します。
- MVは結果全体を維持する更新計画を使います。

| 要件 | 第一候補 | 条件 |
|---|---|---|
| 改変されないログの新規到着分 | ST | 追記前提と重複を検討 |
| 過去データの修正を含む集計 | MV | 増分可否・完全再計算のコストを確認 |
| 物理保存せず参照時に計算 | 通常View | 元の計算負担が残る |

Lakeflow pipeline内のMVの例。

```sql
CREATE OR REFRESH MATERIALIZED VIEW main.study.daily_sales
AS SELECT sale_date, SUM(amount) AS total
FROM main.study.sales GROUP BY sale_date;
```

**頻出・罠**：「MVなら必ず増分で安い」「STなら更新・削除も自動反映」と断定しない。鮮度、入力の変更、保持したい結果の意味を先に確認。根拠：[LDP]。

<a id="sec-1-7"></a>
#### 1.7 ★AUTO CDC（旧APPLY CHANGES）による変更適用

**何か**：
CDCイベントからターゲットの現在状態や履歴を維持する処理。

**なぜ**：
到着順が乱れた同一キーの更新を、単純なappendで扱えないため。

**仕組み**：
- 次を定義します。
  - キー
  - SEQUENCE BY
  - 削除の意味
  - SCD Type 1/2

```sql
CREATE OR REFRESH STREAMING TABLE main.study.customer_history;
```

```sql
CREATE FLOW customer_cdc AS AUTO CDC INTO main.study.customer_history
FROM STREAM(main.study.cdc_events)
KEYS (id)
APPLY AS DELETE WHEN operation = 'DELETE'
SEQUENCE BY seq
COLUMNS * EXCEPT (operation)
STORED AS SCD TYPE 2;
```

| 指定 | 意味 |
|---|---|
| Type 1 | 最新状態を保持し、更新履歴は残さない |
| Type 2 | 属性の履歴と有効期間を管理 |
| sequence | 変更の業務的順序。到着時刻と同じとは限らない |

**頻出・罠**：CDFは変更を公開する機能、AUTO CDCは変更の適用。遅延到着・同じ順序値・NULL更新・削除を考慮します。OSSのSpark Declarative PipelinesにDatabricksのAUTO CDC拡張がすべてあるとは限りません。根拠：[CDC]。

<a id="new-scd"></a>
#### AUTO CDCのSCD Type 1 / 2

上の1.7のAUTO CDCに、`stored_as_scd_type` が明示されました。Python APIの引数名が `stored_as_scd_type` で、SQLでは `STORED AS SCD TYPE 1` または `2` と書きます。指している選択は同じです。

| 型 | 保持するもの | 向く要件 |
|---|---|---|
| Type 1 | キーの現在行。更新は上書き | 最新状態だけでよいマスタ |
| Type 2 | 変更のたびの履歴行と有効期間 | 過去の属性で当時の事実を説明する分析 |

`KEYS` は同一エンティティの識別、`SEQUENCE BY` は業務上の順序です。到着時刻と同じ列とは限りません。削除は `APPLY AS DELETE WHEN` で表します。同じ順序値、NULLの更新、遅れて届いた古いイベントで、どの行が有効かが変わります。

CDFは変更を下流へ公開する機能で、第5章の目標です。AUTO CDCはその変更をターゲット表へ適用する機能で、この章の目標です。Lakeflow Connectや増分CDCパイプラインは、ソースから変更イベントをレイクハウスへ運ぶ側で、第2章の目標です。三つの「CDC」を一つの設定で済ませたことにはなりません。根拠：[CDC]。

<a id="sec-1-8"></a>
#### 1.8 ★Structured StreamingとLakeflow Pipelinesの使い分け

**何か**：
Structured Streamingは自分で実行・状態・sinkを組み立てるAPI、Lakeflowはテーブル等の定義から依存と更新を管理する宣言型の仕組みです。

**なぜ**：
運用工数と自由度のトレードオフを判断するため。

**仕組み**：
- 標準的な取り込み・品質・CDCを宣言するか、特殊な外部sink等を自前制御するかで選びます。

| 判断軸 | Structured Streaming | Lakeflow |
|---|---|---|
| 独自の書き込み制御 | 自分で組み込みやすい | 対応する宣言型機能を確認 |
| 依存・品質・更新の運用 | 実装責務が大きい | 統合して管理しやすい |
| checkpoint・再実行 | 自前設定と整合確認 | フレームワーク管理の範囲がある |

任意sinkを扱う形の例。外部副作用には別途冪等性が必要。

```python
query = (events.writeStream.foreachBatch(write_idempotently)
         .option('checkpointLocation', checkpoint_dir).start())
```

**頻出・罠**：コード量だけではなく運用制約から選ぶ。foreachBatchは既定でat-least-once。checkpointだけで外部APIの二重処理を防げません。根拠：[FOREACH]、[LDP]。

<a id="new-streaming"></a>
#### 状態付きStreaming

ウィンドウ集計のように、マイクロバッチをまたいで覚えている処理が状態付きです。新しい目標は、watermark、出力モード、foreachBatch、checkpointを、障害後も状態を二重に数えない復旧とセットで説明できることです。土台は上の1.4と1.8です。

watermarkが表すのは、イベント時刻に対して「これより遅いイベントはもう来ない」とみなしてよい境界です。処理時間のタイムアウトとは別の概念です。許容を超えて遅れたイベントの状態を捨てられるので、ウィンドウ状態が無限に膨らむのを抑えられます。

出力モードは、その状態から何を下流へ書くかです。

| モード | 書くもの | 状態との関係 |
|---|---|---|
| append | 確定した新しい行 | 遅延の境界が決まってから閉じたウィンドウを出す使い方と合う |
| update | 変わった集計行 | 途中結果を更新として渡す |
| complete | 集計結果の全体 | 全体を出すために状態を持ち続ける方向になる。古い状態をwatermarkで捨てる使い方とは合いにくい |

foreachBatchは、マイクロバッチごとに任意の書き込みを挟む口です。クエリ自身の再実行は少なくとも一回です。checkpointが外部APIや外部データベースへの副作用まで、自動で一度だけに揃えるわけではありません。副作用側で、キーによるMERGEなど冪等な書き込みが必要です。上の1.8の注意と同じです。

checkpointは、ソースのオフセットとクエリの状態を永続化します。ドライバ障害のあと、同じcheckpointから再開すると、ストリーミングクエリの状態を二重に数えずに続きから処理できます。checkpointのディレクトリを消すと、その復旧情報も消えます。別クエリとcheckpointを共有しません。

```python
# イベント時刻の遅延を区切り、再開用にcheckpointを残す例。
# checkpoint_dir はクエリ専用の永続パスにする。
(events
 .withWatermark('event_time', '10 minutes')
 .groupBy(window('event_time', '10 minutes'))
 .count()
 .writeStream
 .outputMode('append')
 .option('checkpointLocation', checkpoint_dir)
 .toTable('main.study.event_counts'))
```

遅れたイベントを捨ててよい幅と、障害後に状態を復元する場所は、別の設定です。watermarkだけでは復旧できず、checkpointだけでは状態の増大は止まりません。根拠：[WATERMARK]、[FOREACH]。

<a id="sec-1-9"></a>
#### 1.9 ★If/Else・For Eachによる制御フロー

**何か**：
If/Elseは条件分岐、For Eachは入力配列ごとの反復。

**なぜ**：
品質結果や対象一覧に応じて同じジョブを柔軟に動かすため。

**仕組み**：
- 条件結果への依存を作ります。
- For Eachの入れ子タスクへ各要素をパラメーターとして渡します。

```text
For Each Inputs: [{"table":"sales"},{"table":"orders"}]
入れ子タスクのtable引数: {{input.table}}
条件分岐: 品質判定 → If/Else → 公開 または 隔離レポート
```

| 方式 | 適するもの | 注意 |
|---|---|---|
| If/Else | 真偽で異なる処理 | 前タスクの終了だけでは分岐しない |
| For Each | 同じ処理を複数入力へ適用 | 並列度と同一ターゲットへの競合 |

**頻出・罠**：For Eachの配列と巨大な業務データ本体を混同しない。For EachをFor Eachの入れ子タスクにすることはできないと公式に記載されています。下流依存は親For Eachに設定します。根拠：[FOREACHJOB]。

<a id="sec-1-10"></a>
#### 1.10 ★環境・依存・高メモリ・自動最適化の再試行設定

**何か**：
ワークロードに合う実行資源と、再試行の動作を選ぶ設定。

**なぜ**：
メモリ不足と、二重の外部副作用では解決策が違うため。

**仕組み**：
- 実行環境の依存を定義します。
- ノートブックの高メモリ要件や、serverless自動最適化による追加再試行を確認します。

| 制約 | 判断 |
|---|---|
| ノートブックタスクのメモリ不足 | 実行計画・driver/executorを診断し、対応する高メモリ設定を検討 |
| 非冪等な副作用がありat-most-onceが必要 | 明示的retryだけでなくserverless auto-optimizationも確認 |
| 環境にないライブラリ | タスクと同じ環境へ互換依存を宣言 |

```text
Retry Policy:
  業務上の再試行を許可するか？
  Enable serverless auto-optimization (may include additional retries) は適切か？
```

**頻出・罠**：`max_retries=0`だけで追加再試行も完全に止まると決めつけない。公式はat-most-once要件の例としてauto-optimization無効化を案内。高メモリは確認時点でPublic Preview・notebook taskのみと記載。提供条件は要確認。根拠：[SERVERLESS]。

#### サーバーレスの性能モードと、SQL / UCの関数

この章の環境選択には、サーバーレスの環境、依存ライブラリ、性能モードが入ります。性能モードは、レイテンシを優先する実行の選び方です。モードの画面名はジョブ、ノートブック、SQL warehouseで違うので、ドキュメントの現行の名前で確認します。依存関係は、サーバーレス、パイプライン、Bundleで配備した環境のそれぞれで、競合とインストール失敗を切り分けます。ノートブックでimportできたことは、その三つの環境の証明にはなりません。高メモリのノートブックタスクと、自動最適化に含まれる追加再試行の扱いは上の1.10のままです。

UDFは、制約に合う種類を選びます。SQLで書ける式はSQL関数、ベクトル化が合う計算はPandas UDF、Pythonでなければ表現しにくい処理はPython UDFです。Unity Catalog関数は、その定義をカタログに登録し、権限とともに再利用します。組み込み関数で足りる処理をUDFにしない、という上の1.3の判断も残ります。根拠：[SERVERLESS]、[UDF]。

<a id="sec-1-11"></a>
#### 1.11 ★ユニット／統合テスト・DataFrame.transform・組み込みデバッガー

> **この試験での位置**：単体テスト、統合テスト、`assertDataFrameEqual`、`assertSchemaEqual`、`DataFrame.transform` は第1章に残ります。組み込みデバッガーは目標から外れています。画面の機能が消えたという意味ではありません。

**何か**：
単体テストは小さな変換の正しさ、統合テストは実際のI/Oや権限・依存の接続を確認します。

**なぜ**：
実行成功や行数一致だけでは、誤った値・型を見逃すため。

**仕組み**：
- 変換を関数へ分離します。
- 固定入力と期待DataFrame・スキーマを比較します。

```python
from pyspark.testing.utils import assertDataFrameEqual, assertSchemaEqual
```

```python
def keep_valid(df):
    return df.filter('id IS NOT NULL AND amount >= 0')
```

```python
actual = input_df.transform(keep_valid)
assertDataFrameEqual(actual, expected_df)
assertSchemaEqual(actual.schema, expected_df.schema)
```

| 道具 | 役割 | 罠 |
|---|---|---|
| assertDataFrameEqual / assertSchemaEqual | 期待結果・型の検証 | 行順やNULL/型の前提を明確に |
| 組み込みデバッガー | breakpoint、step、変数確認 | 確認時点でPython用。全executorの状態が見える道具ではない |
| 統合テスト | テーブル・権限・ジョブ連携 | 単体テストだけでは代替不可 |

**頻出・罠**：デバッガーで一度通すことと、自動回帰テストは別。Notebookデバッガーの対応compute/Runtimeは公式で確認。根拠：[TEST]、[DEBUGGER]。

<a id="new-2"></a>
<a id="ch-2"></a>
## 2. データ取り込みと取得（12%）

配点は12%です。旧い取り込みの区分に、独立していた共有とフェデレーションが入りました。目標は、多様な形式とメッセージバスからの取り込み、DeltaまたはIcebergをターゲットにする増分CDC、Lakeflow ConnectによるデータベースCDC、OpenSharingとClean Rooms、UCの権限と接続レベルの資格情報を使ったFederationです。

Kafkaは、メッセージバスの例として公式の列挙に入っています。Kafkaだけの区分を別に作る必要はありません。見出しの7.1や10.1は、模試対応表の旧番号です。

<a id="sec-7-1"></a>
### 7.1 ★メッセージバス／クラウドから各種フォーマットを取り込む

**何か**：
入力源とフォーマットに対応する読取り方式を選ぶ設計。

**なぜ**：
ファイルとメッセージバスでは進捗・認証・スキーマの扱いが違うため。

**仕組み**：
- ソースコネクタで取り込みます。
- フォーマットのreaderで解釈します。
- 状態と救済を管理します。

2026-11-20の日本語ガイドが名指しする形式は、Delta Lake、Parquet、JSON、Iceberg、CSV、バイナリです。メッセージバスの例は Kafka、Kinesis、Pub/Sub です。切り替え前の列挙にあった ORC、AVRO、XML、テキストは、今の形式リストにはありません。読めなくなったという意味ではありません。

| 今の形式リスト | 読み方の軸 |
|---|---|
| Delta Lake / Parquet / Iceberg | テーブル形式または列指向ファイル。Icebergは着地形式でもある |
| JSON / CSV | パース、型、壊れた入力の救済を検討する |
| Binary | バイナリの意味を定義する |
| Kafka、Kinesis、Pub/Sub | 専用source、認証、offset、payloadのdecode。Kafkaはファイルパスでは読まない |

```python
parquet_df = spark.read.format('parquet').load(parquet_path)
```

Kafkaをファイルパスとして読むのではなく、対応sourceを使う。
認証情報等の必要設定は環境に応じて別途指定する。

```python
kafka_df = (spark.readStream.format('kafka')
            .option('kafka.bootstrap.servers', broker)
            .option('subscribe', topic).load())
```

**頻出・罠**：列挙された全形式が同じAuto Loaderオプションで読めるという意味ではありません。クラウド別コネクタ、Runtime、ライブラリ対応は公式で確認。`_rescued_data`を業務品質の判定器と思わない。根拠：[AUTO]、[FORMAT]、[KAFKA]。

<a id="new-iceberg"></a>
#### Icebergと、列挙の変化

この試験が形式として名指しするのは、Delta Lake、Parquet、JSON、Iceberg、CSV、バイナリです。メッセージバスは Kafka、Kinesis、Pub/Sub と書かれています。切り替え前の列挙にあった ORC、AVRO、XML、テキストは、この列挙にはありません。

Icebergはオープンなテーブル形式です。この試験では、取り込みの着地形式、増分CDCのターゲット、第9章の物理レイアウトの対象として登場します。削除ベクター、リキッドクラスタリング、CLUSTER BY AUTO、Predictive Optimizationは、第5章ではDeltaとUCマネージドテーブルの手法として問われます。Icebergを選んだ表に、それらが最初から同じように付いているものとしては扱いません。ファイルを小さく分割しすぎない、検索に合うまとまりを作る、というレイアウトの考え方は第9章でDeltaとIcebergの両方にかかります。対応するRuntimeと構文は環境で確認します。根拠：[ICEBERG]、[KAFKA]。

<a id="new-connect"></a>
#### Lakeflowの増分CDCと、Lakeflow Connect

増分CDCパイプラインは、Lakeflow Pipelinesで変更を継続的に取り込み、ターゲット形式を Delta か Iceberg にします。ソースの変更を全件上書きで置き換えるバッチとは、進み方の契約が違います。

Lakeflow Connectは、SQL Server、MySQL、PostgreSQL から挿入・更新・削除を、カスタムの抽出コードを最小にして取り込むマネージドコネクタです。接続（connection）にソース側の認証を置き、取り込みパイプラインが変更イベントをレイクハウスへ運びます。資格情報をノートブックへ直書きしません。

このコネクタが向くのは、運用中のデータベースの変更を継続的に複製する要件です。毎晩のJDBC全件読み取りと上書き、データベースをCSVで書き出してAuto Loaderで読む方法、OpenSharingでテーブルを共有する方法は、それぞれ別の仕事です。Connectが運んだイベントを業務表の現在状態や履歴にする処理は、下流のAUTO CDCやMERGEの仕事です。ソースでCDCが有効か、権限、リージョン、ゲートウェイの要否は公式のコネクタ条件で確認します。根拠：[CONNECT]、[CDC]。

下の7.2「Deltaの追記専用パイプライン」は独立目標から外れています。追記しかないログをStreaming Tableで受ける設計自体は、第1章のストリーミングテーブルと第5章のCDFの話として残ります。

<a id="sec-7-2"></a>
### 7.2 ★DeltaでバッチとStreamingの追記専用パイプラインを作る

> **この試験での位置**：Deltaの追記専用パイプラインは、独立した目標から外れています。追記しかない入力はストリーミングテーブルや通常の増分読み取りで扱い、更新と削除を下流へ渡す話は第5章のCDFです。この節は模試の対応表がまだ指します。

**何か**：
履歴を上書きせず、新規データをDeltaへ足すパターン。

**なぜ**：
同じ保存層からバッチ分析と増分処理を接続しやすくするため。

**仕組み**：
- 次を合わせます。
  - 追記の契約
  - schema
  - checkpointと再実行時の重複防止

```python
batch_df.write.format('delta').mode('append').saveAsTable('main.study.events')
```

```python
stream_df = spark.readStream.table('main.study.events')
```

start()する時はクエリ固有の永続checkpointとsinkを指定する。

| 上流の契約 | 下流の設計 |
|---|---|
| 追記のみ | 通常の増分readを検討 |
| UPDATE/DELETEあり | CDF等で変更を適用する設計を検討 |

**頻出・罠**：変更コミットを読み飛ばしても下流が正しい現在状態になるとは限りません。appendモードだけで業務イベントの二重登録まで防げるわけでもありません。根拠：[CDF]、[STREAMDELTA]。

<a id="new-sharing"></a>
#### OpenSharingとClean Rooms、Federation

OpenSharingは、Delta Sharingを、今のガイドの呼び方でまとめたものです。D2DはDatabricksからDatabricksへ、Databricks-to-Openは対応する外部クライアントへ、許可したオブジェクトを渡します。受信者、共有する対象、権限を明示します。共有元の管理者アカウントを渡す方法でも、公開バケットへ全部置く方法でもありません。旧4.3の「任意のcomputeへのライブ共有」は、このOpenSharingの説明に吸収され、独立した目標としては残っていません。下の10.3は模試対応表のための節で、独立目標としては読みません。根拠：[OPENSHARE]、[SHARE]。

Clean Roomsは、相手に生データを自由にクエリさせる共有とは別の共同作業です。参加者がデータを持ち寄り、承認された分析だけを実行します。相手の生データを自分のワークスペースへコピーして使う場ではありません。プライバシーを守った共同分析が要件のときに選びます。PostgreSQLの変更を取り込むコネクタでもありません。根拠：[CLEAN]。

Lakehouse Federationは、外部システムのデータをUC経由で問い合わせます。この章では、UC上の権限と、接続レベルの認証情報の両方を明示しています。foreign catalogのSELECTができても、接続に入っている資格情報が外部システム側で足りなければ読めません。逆に、接続の資格情報が強くても、UCの権限が広ければ利用者へ見えすぎます。下の10.2の接続と外部権限の切り分けに、UC権限が同じ文で結び付いた、と読むとよいです。根拠：[FED]。

<a id="sec-10-1"></a>
### 10.1 ★Delta SharingのD2Dとオープン共有D2O

**何か**：
管理下のデータを受信者へ安全に提供する仕組み。

**なぜ**：
CSVの手配布や管理者ログイン共有では制御・鮮度を維持しにくいため。

**仕組み**：
- shareへ対象を追加します。
- 受信者の環境に合う認証・参照方式を選びます。

| 方式 | 受信側 |
|---|---|
| D2D | Databricks間。受信側metastore等を識別 |
| D2O / open sharing | Databricks外。対応クライアントと認証を確認 |

```text
provider → share（許可した対象のみ）→ recipient
```

**頻出・罠**：すべてを公開バケットへ置く方法ではありません。受信者へ共有元の管理者アカウントを渡さない。今の呼び方はOpenSharingです。根拠：[SHARE]。

<a id="sec-10-2"></a>
### 10.2 ★適切なガバナンスを持つLakehouse Federation

**何か**：
外部システム上のデータをUC経由で問い合わせる仕組み。

**なぜ**：
全面コピーを避けつつ統制した参照が必要な場合があるため。

**仕組み**：
- connectionとforeign catalogを用います。
- 接続資格情報・外部権限・UC権限を整合させます。

管理者が接続とforeign catalogを設定済みの例。

```sql
SELECT * FROM external_sales.public.orders LIMIT 10;
```

| 層 | 確認事項 |
|---|---|
| connection | 外部認証・到達性 |
| foreign catalog | 外部オブジェクトのUC表現 |
| 実行 | pushdown、ソース負荷、対応機能 |

**頻出・罠**：UCのSELECTだけで外部認証も不要にはなりません。ソース側負荷がゼロになる保証もない。根拠：[FED]。

<a id="sec-10-3"></a>
### 10.3 ★任意のコンピューティング基盤へのライブデータ共有

> **この試験での位置**：「任意のコンピューティング基盤へのライブ共有」は独立目標から外れ、OpenSharing（D2DとDatabricks-to-Open）に吸収されています。

**何か**：
受信者の利用基盤に合う共有方式で、許可したデータを参照させる設計。

**なぜ**：
毎日の独立コピー配布では鮮度・更新・権限変更が追いにくいため。

**仕組み**：
- 対応する共有クライアントを使います。
- 鮮度とアクセスのライフサイクルを管理します。

| 要件 | 候補 |
|---|---|
| 管理下データを他者へ提供 | Delta Sharing / OpenSharing |
| 外部DBをコピーせず自分が照会 | Federation |
| ローカル保持して継続変換 | 取り込み・CDC |

```text
受信側：認証・対応クライアント・共有テーブルの参照
確認：共有停止後の新規アクセスと、既に取得済みのコピーの扱いを分ける
```

**頻出・罠**：「任意の基盤」は無条件に全機能が同じという意味ではありません。共有を失効しても受信者が既に保存したコピーを魔法のように消せるとは考えない。根拠：[SHARE]。

<a id="new-3"></a>
<a id="ch-3"></a>
## 3. データ操作（12%）

旧い「変換・クレンジング・品質」が、名前を「データ操作」に変えて12%になっています。Window、join、集計は残ります。半構造化データのVARIANTと、`ai_query` によるエンリッチメントが加わります。品質はLakeflowのexpectationに一本化され、違反行を隔離する、削除する、エラーにする、の三つを実装します。

<a id="sec-3-1"></a>
### 3.1 ★Window関数・join・aggregationによる大規模変換

**何か**：
Windowは行を残してグループ内の順序・集計を計算し、GROUP BYは粒度を変え、joinは関係を結びます。

**なぜ**：
似た出力でも重複・NULL・期間の意味で誤集計するため。

**仕組み**：
- 次を先に決めます。
  - 粒度
  - キー一意性
  - 順序
  - window frame

```sql
SELECT * EXCEPT (rn) FROM (
  SELECT *, ROW_NUMBER() OVER (
    PARTITION BY customer_id ORDER BY changed_at DESC, event_id DESC
  ) AS rn FROM main.study.customer_events
) WHERE rn = 1;
```

| 道具 | 要確認の契約 |
|---|---|
| ROW_NUMBER / RANK | 一件だけ残すか、同順位を残すか |
| ROWS / RANGE frame | 物理行ベースか、順序値ベースか |
| LEFT JOIN | 右側のWHERE条件で実質innerにならないか |
| SUM / COUNT | NULL、重複、join後の粒度 |

**頻出・罠**：非一意dimensionをjoinしてSUMすると金額が膨らみます。SUM(DISTINCT amount)は正しいキー対応の代わりではありません。集約前のWHEREと集約後のHAVINGを区別。根拠：[WINDOW]、[JOIN]。

<a id="new-variant"></a>
#### VARIANT

VARIANTは、形が揃わないJSONのような半構造化データを、固定スキーマを先に宣言せずに格納し、フィールドを取り出す型です。ブロンズに文字列のまま置いたペイロードを、`parse_json` でVARIANT列にし、`variant_get` やコロンによるパスでフィールドを読みます。

```sql
SELECT
  variant_get(payload, '$.order_id', 'string') AS order_id,
  payload:amount::decimal(12, 2) AS amount
FROM (
  SELECT parse_json(raw_json) AS payload
  FROM main.study.raw_events
);
```

形がレコードごとに揺れる入力を、取り込み前に厳密なParquetへ固めなくてよい、というのがこの型の使いどころです。解析できたことと、金額が0以上であるといった業務品質を満たしたことは別です。必須フィールドの欠落はexpectationで見ます。利用者の契約が安定した列であるなら、シルバーでは通常の型へ落とします。キーごとに1行へ展開する処理や、`regexp_extract` でフィールドを切り出す処理は、VARIANTの代替として最初に選ぶものではありません。根拠：[VARIANT]。

<a id="new-ai"></a>
#### ai_query

AI Functionsの `ai_query` は、SQLの中からモデル推論を呼び、分類や文章の補完を列として足す関数です。パイプラインのエンリッチメントに使います。

```sql
-- エンドポイント名は、そのワークスペースで有効なものを指定する。
SELECT ai_query('endpoint-name', comment) AS sentiment
FROM main.study.reviews;
```

戻り値はモデルの出力です。業務ルールを通過した値ではありません。空文字、想定外のラベル、個人情報の混入を、通常の列と同じように検証します。エンドポイントへの権限、呼び出しの費用、プロンプトへ載せるデータの機微さは、関数を書く前に見ます。Python UDFから任意のHTTPへ投げる実装の置き換えとして、ガバナンスのない呼び出しを増やさない、という第1章の1.3の判断も残ります。根拠：[AIQUERY]。

<a id="sec-3-2"></a>
### 3.2 ★LakeflowとクラシックAuto Loaderで不正データを隔離

> **この試験での位置**：品質はLakeflow Pipelinesのexpectationで、不正レコードを隔離する、削除する、エラーにする、に一本化されています。クラシックAuto Loaderで隔離先を自作する目標は外れています。`_rescued_data` はスキーマ救済であり、業務ルールの隔離そのものではありません。

**何か**：
正常データと不正データを分離し、検証・修復可能にする品質設計。

**なぜ**：
破棄だけでは原因分析や再処理の要件を満たさないため。

**仕組み**：
- 同じ品質規則からvalidフラグを作ります。
- 正常・隔離の二系統へ分岐します。

```sql
SELECT *, coalesce(amount >= 0 AND customer_id IS NOT NULL, false) AS valid
FROM main.study.raw_orders;
```

| 方法 | 違反行 | 影響 |
|---|---|---|
| EXPECT（記録） | 保持 | メトリクスで観測 |
| DROP ROW | 破棄 | 他の正常行は継続 |
| FAIL UPDATE | 更新を失敗 | 不整合の公開を止める |
| quarantine | 別出力へ保存 | 原因分析・再処理を可能に |

**頻出・罠**：`NOT(condition)`はNULLを自動的にtrueにしません。`_rescued_data`は解析・スキーマの救済で、負額等の業務ルールを自動判定しません。クラシックではforeachBatch等で分岐先と再実行の冪等性を設計し、複数出力が自動で一つの原子的更新になると考えない。根拠：[EXPECT]、[AUTO]、[FOREACH]。

<a id="new-4"></a>
<a id="ch-4"></a>
## 4. モニタリングとアラート（10%）

配点は10%のままです。system tablesは billing、compute、access、lakeflow と系統が指定されています。ジョブとパイプラインの取得には REST API、CLIに加えSDKが入ります。event logは、パイプラインの健全性とデータ品質を監視する側に残ります。

Query ProfileとSpark UIを「監視の手段」として使う目標は外れています。同じ道具は、第5章のボトルネック分析と第8章の障害調査に残ります。費用の帰属をSpark UIのタイムラインだけで集計する置き方は、この章の目標に合いません。

アラートは SQL Alerts という狭い名前から、Databricks Lakehouseのアラートへ広がっています。対象として書かれているのは、管理されたビジネスメトリクス、データ品質と異常、利用状況とコスト、SQL warehouseやクエリの健全性、監査とセキュリティのイベント、AIエージェントの品質、Lakeflow Jobの分岐です。ジョブの成功、失敗、所要時間の通知は、Jobs UIとJobs APIの目標として別に残ります。

SDKは、REST APIやCLIと同じく、ジョブ定義とrun、パイプラインの更新状態をプログラムから取る経路です。HTTPの成功と、runの結果は別です。呼び出し方の現行のクラス名は公式のSDKドキュメントで確認します。根拠：[SDK]、[SYSTEM]。

<a id="sec-4-a"></a>
### 4.A モニタリング

モニタリングは継続的に状態・品質・費用を把握する工程です。アプリの成功終了、データ品質の達成、予算内であることは別の観測対象であり、単一のログだけではすべてを証明できません。

<a id="sec-4-1"></a>
#### 4.1 ★system tablesでリソース・費用・監査・ワークロードを観測

**何か**：
Databricks運用情報をUC上でクエリ可能にしたテーブル群。

**なぜ**：
個々の画面やログを集めるだけでは横断分析が難しいため。

**仕組み**：
- billing、compute、access、lakeflow等を、適切なキーと時間で関連づけます。

```sql
SELECT usage_date, sku_name, usage_unit, SUM(usage_quantity) AS quantity
FROM system.billing.usage
GROUP BY usage_date, sku_name, usage_unit;
```

| 対象 | 主な参照先 |
|---|---|
| 利用量 | system.billing.usage |
| 監査 | system.access.audit等 |
| ジョブ実行 | system.lakeflowの関連テーブル |

**頻出・罠**：利用量≠ドル。価格と結合するならSKU・クラウド・有効期間・通貨等を確認。system tableの権限・提供リージョン・保持条件は個別に確認します。根拠：[SYSTEM]。

<a id="sec-4-2"></a>
#### 4.2 ★Query Profiler UIとSpark UIでワークロードを監視

> **この試験での位置**：Query Profile UIとSpark UIを監視の手段として使う目標は外れています。Query Profileは第5章のボトルネック分析、Spark UIとQuery Profileは第8章の障害調査に残ります。event logは監視の側に残ります。

**何か**：
Query Profileはクエリの演算計画、Spark UIはjob/stage/task等の実行情報。

**なぜ**：
スキャン過多と一部taskのスキューでは観察すべき粒度が違うため。

**仕組み**：
- 時間帯・run・クエリを対応づけます。
- 分布とボトルネックを確認します。

| 道具 | 向く問い | 代用できないもの |
|---|---|---|
| Query Profile | どのSQL演算子が重いか | 全社の課金集計 |
| Spark UI | 特定taskの遅延・spill・偏り | 品質ルールごとの違反数 |
| system tables | 横断的な傾向 | すべての局所的な実行詳細 |

```sql
EXPLAIN FORMATTED SELECT customer_id, SUM(amount)
FROM main.study.orders GROUP BY customer_id;
```

**頻出・罠**：EXPLAINは計画であり実測値ではありません。計画とUIの実行結果を合わせて確認。根拠：[QUERY]、[SPARKUI]。

<a id="sec-4-3"></a>
#### 4.3 ★REST API・CLIでジョブ／パイプラインを監視

**何か**：
運用情報をプログラムから取得する公開インターフェース。

**なぜ**：
人手で画面を見続けずに継続監視するため。

**仕組み**：
- ジョブ定義とrunを区別します。
- 非同期状態を取得し、必要なtask結果を判定します。

```bash
databricks jobs get-run <run-id>
```

```bash
databricks pipelines get <pipeline-id>
```

**頻出・罠**：HTTP 200は情報取得の成功。runのライフサイクル／resultやflowの更新結果は別です。定義IDと実行IDの取り違え、ページング・取得間隔・権限にも注意。根拠：[JOBS]、[CLI]。

<a id="sec-4-4"></a>
#### 4.4 ★Lakeflow Pipeline event logで健全性と品質を監視

**何か**：
パイプラインの更新・flow・品質等のイベント情報。

**なぜ**：
ジョブが成功しても大量のDROPがあればデータ品質は悪化しているため。

**仕組み**：
- 次を関連づけます。
  - イベントの種類
  - 実行
  - flow
  - 期待条件のメトリクス

pipeline_idと参照権限がある演習環境の例。

```sql
SELECT timestamp, event_type, details
FROM event_log('<pipeline-id>')
ORDER BY timestamp DESC;
```

| 調査対象 | event logが役立つ点 |
|---|---|
| DROP行の増加 | 期待条件ごとの品質統計 |
| 更新失敗 | 対象flow・エラーの文脈 |

**頻出・罠**：公式はevent deliveryがbest-effortであり、全イベントの到達を保証しないと説明しています。品質メトリクスにも利用条件があります。event logは全社の請求台帳ではありません。event logへの権限と元テーブルの権限も同義ではない。根拠：[EVENTLOG]。

<a id="sec-4-b"></a>
### 4.B アラート通知

通知は観測結果を担当者へ届ける工程です。しきい値の評価、鮮度、実行時刻、宛先、ミュート条件が揃って初めて運用上の検知になります。

<a id="sec-4-5"></a>
#### 4.5 ★SQL Alertsによるデータ品質監視

**何か**：
SQL結果を条件評価して通知する機能。

**なぜ**：
正常終了でも欠損や件数異常を検出する必要があるため。

**仕組み**：
- 不正件数や鮮度をクエリにします。
- 評価タイミング・閾値・通知先を設計します。

```sql
SELECT count_if(amount < 0 OR amount IS NULL) AS invalid_rows,
       MAX(ingested_at) AS last_ingest
FROM main.study.orders;
```

**頻出・罠**：古い正常値を毎分評価しても、当日のデータ未着を発見できません。ゼロ行を正常とするか欠測とするかを決める。品質検査SQLと通知設定は別工程です。今のガイドはDatabricks Lakehouseのアラートという広い対象も使います。根拠：[ALERT]。

<a id="sec-4-6"></a>
#### 4.6 ★Lakeflow JobsのUI／Jobs APIで状態・性能の通知を設定

**何か**：
ジョブやタスクの開始・成功・失敗・実行時間等に基づく通知。

**なぜ**：
業務データの条件だけでなく実行障害・遅延を知るため。

**仕組み**：
- 次を分けて設定します。
  - job-level/task-level
  - duration閾値
  - 宛先
  - retry時の通知条件

| 条件 | 設計ポイント |
|---|---|
| タスク再試行ごとの失敗を検知 | task-level通知とmute条件 |
| ジョブ全体の長時間化 | expected durationとDuration Warning |
| 一部失敗を含む成功状態 | 通知イベントと実際のresultの意味 |

```text
通知設計票：対象(job/task) → イベント → 閾値 → 宛先 → 再試行中のmute
```

**頻出・罠**：公式はjob-level通知が失敗タスクのretryごとには送られないと説明。Succeeded with failuresは通知上の成功として扱われる点に注意。Slack等への実通知は本教材では送信しません。根拠：[NOTIFY]。

<a id="new-5"></a>
<a id="ch-5"></a>
## 5. コスト・パフォーマンス最適化（15%）

配点は15%で、コード開発の次に厚い区分です。Predictive Optimization、`CLUSTER BY AUTO`、Delta cacheが加わり、リキッドクラスタリングとパーティション／ZORDERの比較がここへ移ります。CDFは、行レベルの更新と削除を下流の増分処理へ公開する、という書き方です。見出しの2.1や9.2は、模試対応表の旧番号です。

<a id="sec-2-1"></a>
### 2.1 ★Unity Catalog managed tablesが運用を減らす理由

> **この試験での位置**：Unity Catalogのマネージドテーブルに加え、Predictive Optimizationとリキッドクラスタリングが、運用とメンテナンスの負担をどう減らすかが同じ説明に入ります。詳しくはこの章の後半です。

**何か**：
UCがメタデータだけでなくデータのライフサイクルも管理するテーブル。

**なぜ**：
ファイル配置、統計、保守を個々の開発者に任せると運用が増えるため。

**仕組み**：
- プラットフォームの保守・最適化と統合します。
- 権限をテーブル名で扱います。

```sql
CREATE TABLE main.study.orders (id BIGINT, amount DECIMAL(12,2)) USING DELTA;
```

| 種類 | 主な責務 |
|---|---|
| UC managed | UCが保存・ライフサイクル・最適化を管理 |
| external | メタデータをUC管理、外部保存先の運用責務は残る |
| foreign | 外部システム上のデータを表現 |

**頻出・罠**：managedでも権限・保持・費用の設計は必要。外部テーブルにもmanaged専用の機能が必ず効くとは限りません。根拠：[MANAGED]、[PO]。

<a id="sec-2-1-1"></a>
#### 2.1.1 原文の継続項目：オーバーヘッドとメンテナンスの負担

日本語PDFでは「理解する」の次に「オーバーヘッドとメンテナンスの負担。」が別の黒丸になっています。意味は2.1の継続と読み、見落としを防ぐため見出しを分けました。独立した新しい公式出題目標と断定するものではありません。

**基礎**：保守負担はファイル整理・統計更新・安全な古いデータ削除等の作業量です。**頻出・罠**：自動化は保守を統合しますが、データ品質や法的保持要件の判断まで代行しません。SQL例・比較は2.1を参照。根拠：[MANAGED]、[PO]。

<a id="sec-2-2"></a>
### 2.2 ★Deletion vectors・Liquid Clustering等のDelta最適化

**何か**：
更新・削除時の書き換えや、読み取りのファイル量を減らす機能。

**なぜ**：
CPU追加だけではI/Oや小ファイルの負担を減らせないため。

**仕組み**：
- DVは行の無効化を管理します。
- Liquidは検索パターンに沿うデータ配置を担います。
- OPTIMIZEはファイル整理を担います。

```sql
OPTIMIZE main.study.orders;
```

| 手法 | 主な目的 | 罠 |
|---|---|---|
| OPTIMIZE | 小ファイルのcompaction等 | VACUUMと同じではない |
| Deletion vectors | 行変更の書き換え負担抑制 | 即時物理消去ではない |
| Liquid Clustering | データ配置・検索効率 | partition/ZORDERと無条件に併用不可 |

**頻出・罠**：問題の症状が更新書き換え、ファイル数、不要スキャンのどれかを見分けます。根拠：[LIQUID]、[DV]、[OPTIMIZE]。

<a id="sec-2-3"></a>
### 2.3 ★Data skippingとfile pruningの仕組み

**何か**：
クエリに不要なファイルを読まない最適化。

**なぜ**：
大規模データではI/O量が支配的になりやすいため。

**仕組み**：
- 次を使って対象を絞り込みます。
  - フィルタと統計
  - partitionやデータ配置

```sql
SELECT SUM(amount) FROM main.study.orders
WHERE order_date >= DATE '2026-11-01' AND order_date < DATE '2026-12-01';
```

| 観測 | 確認すること |
|---|---|
| 対象が少ないのにスキャンが多い | フィルタ、統計、配置 |
| 絞り込み列へ複雑な変換を適用 | predicateが最適化されるか実行計画で確認 |

**頻出・罠**：結果の行数と読んだファイル量は別。高カーディナリティ列で過細分化すると小ファイル問題も起こります。根拠：[SKIPPING]、[QUERY]。

#### CDFは変更の公開

この章のCDFは、更新と削除を含む行レベルの変更を、下流が増分で消費できるように公開します。切り替え前の「Streaming Tableの制限とレイテンシを解消する」という書き方から、公開の目的が前面に出ています。下の2.4に手順の表があります。追記しかない入力なら通常の増分読み取りで足りることが多く、更新と削除を下流へ届けるときにCDFを検討します。CDFを有効にしたことと、AUTO CDCで履歴表を維持したことは、公開と適用で別です。根拠：[CDF]。

<a id="sec-2-4"></a>
### 2.4 ★CDFでStreaming Tableの変更追跡制限と遅延に対処

> **この試験での位置**：CDFは、行レベルの更新と削除を下流の増分処理へ公開します。切り替え前の「Streaming Tableの制限と遅延に対処する」という書き方から、公開の目的が前に出ています。AUTO CDCで履歴を適用することとは別です。

**何か**：
Deltaの行変更を公開するChange Data Feed。

**なぜ**：
通常のappendストリームでは更新・削除を下流へ正しく伝えられないため。

**仕組み**：
- 変更種別・commit情報を読みます。
- 必要な更新・削除を適用します。

```sql
ALTER TABLE main.study.orders
SET TBLPROPERTIES (delta.enableChangeDataFeed = true);
```

```sql
SELECT _change_type, _commit_version, id
FROM table_changes('main.study.orders', 12, 15);
```

| 種別 | 現在状態への適用の考え方 |
|---|---|
| insert / update_postimage | 新規作成・更新後を反映 |
| delete | 対象を削除 |
| update_preimage | 更新前。用途に応じ処理、単純な新規売上として足さない |

**頻出・罠**：有効化前の全変更を復元する機能ではありません。保持期間と下流遅延を整合させ、永久監査履歴とは区別。CDFを読むだけでターゲットへ自動適用されるわけでもありません。根拠：[CDF]。

<a id="sec-2-5"></a>
### 2.5 ★Query Profileでdata skipping・join・shuffleを分析

**何か**：
SQLの演算子やI/O、実行時間を観察する道具。

**なぜ**：
遅い理由を測定せずに設定を変えても、費用だけ増えるため。

**仕組み**：
- スキャン、join、shuffle、spill等を追います。
- 改善後に再計測します。

```sql
EXPLAIN FORMATTED
SELECT f.id, d.category FROM main.study.orders f
JOIN main.study.products d ON f.product_id = d.product_id;
```

| 症状 | 第一に検討 |
|---|---|
| 大量スキャン | pruning・統計・配置 |
| 一部taskだけ極端に遅い | キー偏り・skew |
| 大きなshuffle/spill | join/集約のデータ量・戦略・メモリ |

**頻出・罠**：broadcastは小さい側の実サイズと資源を確認。何でも巨大クラスタ化、何でもbroadcastは避けます。根拠：[QUERY]。

<a id="new-perf"></a>
#### Predictive Optimization

Predictive Optimizationは、UCのマネージドテーブルに対して、OPTIMIZEやVACUUMなどの保守をプラットフォームが選んで実行する機能です。手で保守コマンドをスケジュールする負担を減らします。アカウント、カタログ、スキーマ、テーブルの単位で有効にできます。外部テーブルへ同じ自動保守が付く前提では読みません。

小さなMERGEのたびにファイル全体を書き換えたくない、という要件の直接の答えは削除ベクターです。Predictive Optimizationを止めると書き込みが増幅しなくなる、という関係にはなっていません。無効化は自動保守を止めるだけで、削除ベクターの役割は別です。根拠：[PO]、[DV]。

#### リキッドクラスタリングと CLUSTER BY AUTO

リキッドクラスタリングは、検索に使う列でデータをまとめ、パーティション設計を固定しなくてよい配置です。詳しい説明は下の9.2です。

CLUSTER BY AUTOは、クラスタリング列を自分で固定せず、クエリのパターンからプラットフォームに選ばせます。フィルタ列が安定して分かっている表は `CLUSTER BY (列)` を明示します。アクセスが未知だったり変わる表は AUTO を候補にします。どちらもリキッドクラスタリングの使い方です。キーを変えた瞬間に全ファイルが並び替わるわけではありません。

パーティションは、安定した低めのカーディナリティで、まとまったデータ量を切るときに検討します。`user_id` のような細かい列でのパーティションは、小ファイルと偏りを増やします。ZORDERは、リキッドクラスタリングを使っていない既存Deltaで検索列をまとめ直す操作です。リキッドの表へZORDERを重ねる前提では読みません。詳しい比較は下の9.3です。根拠：[LIQUID]、[PARTITION]。

#### Delta cache

Delta cacheは、同じデータファイルの繰り返し読み取りを速くするために、ワーカーのローカルディスクへデータを載せるキャッシュです。Sparkの `cache()` や `persist()`、SQLの結果キャッシュとは別物です。ワーカーが入れ替わると、載っていたキャッシュは使えません。読み取り結果の正しさを変える機能でもありません。結合の増加やデータの偏りも直しません。同じファイルを同じ実行環境で何度もスキャンするときに効きます。根拠：[CACHE]。

<a id="sec-9-2"></a>
### 9.2 ★Liquid Clusteringでレイアウト判断を簡素化

> **この試験での位置**：リキッドクラスタリングによるレイアウト判断と、パーティション／ZORDERとの比較は第5章の最適化です。第9章のモデリングは、分析モデルとDelta/Icebergのレイアウト設計です。

**何か**：
クラスタリングキーに基づき検索に適した配置を維持する方式。

**なぜ**：
静的なpartition設計がデータの増加や検索の変化へ追随しにくいため。

**仕組み**：
- 利用パターンに応じたキーと最適化を選びます。

```sql
CREATE TABLE main.study.clicks (
  user_id BIGINT, event_time TIMESTAMP, page STRING
) USING DELTA CLUSTER BY (user_id);
```

**頻出・罠**：キー変更だけで全ファイルが即座に再配置されるとは限りません。対応Runtime・形式・既存表の状態を確認。この試験では CLUSTER BY AUTO も明示されています。根拠：[LIQUID]。

<a id="sec-9-3"></a>
### 9.3 ★Liquidとpartitioning／ZORDERを比較

**何か**：
物理的にデータをまとめる異なる方式。

**なぜ**：
誤ったpartitioningは小ファイル・偏りを増やすため。

**仕組み**：
- 次で選びます。
  - 表サイズ
  - 検索列
  - カーディナリティ
  - 運用工数

| 方法 | 適する条件の考え方 | 罠 |
|---|---|---|
| partition | 安定した列で十分なデータ量をまとめる | user_id等で細分化し過ぎる |
| ZORDER | 非LiquidのDeltaで検索列の配置 | Liquidと同じ表へ重ねない |
| Liquid | 変化するアクセスや配置の柔軟性 | 不要なjoin・全件collectまで解消はしない |

非Liquidの既存Deltaで検討する例。Liquid表には適用しない。

```sql
OPTIMIZE main.study.legacy_events ZORDER BY (customer_id);
```

**頻出・罠**：どの方法も無条件に併用すればよいわけではありません。根拠：[LIQUID]、[PARTITION]。

<a id="new-6"></a>
<a id="ch-6"></a>
## 6. データセキュリティとコンプライアンスの確保（8%）

配点は8%です。最小権限は、ワークスペースの資源に加え、Unity Catalogのセキュリティ保護可能なオブジェクトにもかけます。ジョブの実行権限と、テーブルのSELECTは別の制御です。

匿名化と仮名化（ハッシュ化、トークン化、抑制、一般化）は残り、列マスクなどUCの機能が例に入ります。PIIの検出とマスクは、バッチとストリーミングの両方で、UCの機能を使って実装します。

パージは、DeltaとUCの機能で、データ保持および削除ポリシーを満たす戦略です。公式ガイドが例に挙げるのは、GDPRの消去権と、GDPRの忘れられる権利による削除です。これは例であり、この章で他の法令の解説を足すものではありません。行をDELETEしたあとも、タイムトラベルや保持期間内のファイルから読めるなら、消去が終わったことにはなりません。保持に合うVACUUMと、共有先やCDFへの残り方を見ます。行フィルタで隠すことと、データを消すことは別です。

<a id="sec-5-a"></a>
### 5.A データセキュリティメカニズムの適用

認証は「誰か」、認可は「何をしてよいか」です。ワークスペースのジョブ・ノートブックと、UCのデータには異なるアクセス制御があります。行・列の可視制御と、保存データの削除も分けます。

<a id="sec-5-1"></a>
#### 5.1 ★Workspace ACLと最小権限

**何か**：
ジョブ・ノートブック等に対する閲覧・実行・編集等の許可。

**なぜ**：
データを読めることと本番ジョブを変更できることは異なるため。

**仕組み**：
- グループやサービスプリンシパルへ必要な操作だけ付与します。
- ジョブ実行主体のデータ権限も確認します。

| 層 | 保護するもの |
|---|---|
| Workspace ACL | ジョブ・ノートブック等 |
| UC権限 | catalog/schema/table等 |
| クラウド側認証 | ストレージや外部サービス |

データ読取り側の最小例。これだけでジョブ編集権限は得ない。

```sql
GRANT USE CATALOG ON CATALOG main TO `study_analysts`;
```

```sql
GRANT USE SCHEMA ON SCHEMA main.study TO `study_analysts`;
```

```sql
GRANT SELECT ON TABLE main.study.orders TO `study_analysts`;
```

**頻出・罠**：SELECTがあっても親のUSE権限が必要。ジョブを起動する権限とrun-as主体の権限を混同しない。根拠：[ACL]、[PRIV]。

<a id="sec-5-2"></a>
#### 5.2 ★行フィルターと列マスク

**何か**：
行フィルターは見える行、列マスクは見える列値を制御。

**なぜ**：
全行の集計は許すがPIIは伏せる等の要件を満たすため。

**仕組み**：
- 利用者の属性等に応じる関数・ポリシーをテーブル／列へ適用します。

| 要件 | 選択 |
|---|---|
| 自部門の行だけ | 行フィルター |
| 全取引は見せるがemailを伏せる | 列マスク |
| 複数テーブルにタグで統一制御 | ABACはこの試験の目標。対応条件を確認する |

専用演習環境の例。関数と列の型・適用権限を先に確認。

```sql
CREATE OR REPLACE FUNCTION main.study.mask_email(s STRING)
RETURNS STRING
RETURN CASE WHEN is_account_group_member('pii_readers') THEN s ELSE '***' END;
```

```sql
ALTER TABLE main.study.customers ALTER COLUMN email
SET MASK main.study.mask_email;
```

**頻出・罠**：マスクは物理消去ではない。動的ビューだけ保護しても元テーブルへの別経路が開いていれば要件を満たさない。根拠：[MASK]。

<a id="sec-5-3"></a>
#### 5.3 ★ハッシュ化・トークン化・抑制・一般化

**何か**：
識別情報を加工する方法。

**なぜ**：
分析の有用性を保ちながら個人の識別リスクを下げるため。

**仕組み**：
- 用途に応じ、置換・削除・粒度低下等を選びます。

| 方法 | 使い方 | 注意 |
|---|---|---|
| ハッシュ化 | 一貫した置換で照合 | 辞書攻撃・再識別。匿名化とは限らない |
| トークン化 | 代替値へ置換 | 対応表と鍵の保護 |
| 抑制 | 不要な値や列を出さない | 分析可能性が減る |
| 一般化 | 年齢帯等へ粒度を落とす | 組み合わせによる再識別 |

```sql
SELECT sha2(email, 256) AS email_hash FROM main.study.customers;
```

**頻出・罠**：例のハッシュだけで「完全匿名化」と主張しない。決定的ハッシュは同じ入力を照合でき、候補が狭い入力は推測可能です。法的分類は再識別可能性と利用条件で評価。根拠：[MASK]。

<a id="sec-5-b"></a>
### 5.B コンプライアンスの確保

技術設定だけでなく、情報の所在、利用目的、保持期限、削除・監査の手順を一貫させることです。特定の関数を使っただけで法令遵守が完了するわけではありません。

<a id="sec-5-4"></a>
#### 5.4 ★PIIを検出・マスクするバッチ／Streamingパイプライン

**何か**：
PIIの所在を把握し、各経路で保護する設計。

**なぜ**：
silverだけマスクしてもbronze、隔離、ログ等に漏れ得るため。

**仕組み**：
- 分類→アクセス制御→マスク→観測を、再処理を含む全経路へ適用します。

```text
入力 → bronze → 検証・隔離 → silver → gold
           各保存物・ログ・再処理入力に同じ保護方針を適用
```

| 工程 | 達成すること | それだけでは未達のもの |
|---|---|---|
| PII検出 | 所在の発見 | アクセス拒否 |
| マスク | 利用時の可視制御 | 原本の消去 |
| 監査 | 利用の追跡 | 不正利用の自動防止すべて |

**頻出・罠**：バッチだけにルールを適用し、ストリームの別入口を放置しない。検査のエラー出力やサンプルログにも実値を書き過ぎない。根拠：[CLASSIFY]、[MASK]。

<a id="sec-5-5"></a>
#### 5.5 ★保持ポリシーに準拠したパージ

**何か**：
不要な個人データ等を安全に削除するライフサイクル管理。

**なぜ**：
SQLのDELETEだけでは古いファイルや再取り込み経路が残るため。

**仕組み**：
- 対象範囲を洗い出します。
- 次を組み合わせます。
  - 論理削除
  - 再導入防止
  - 物理整理
  - 保持
  - 監査

例示。対象と保持要件を確認した専用環境でのみ実行する。

```sql
DELETE FROM main.study.customers WHERE customer_id = 123;
```

旧ファイル整理は長時間読み取りや保持規則の確認後に検討する。

| 操作 | 意味 |
|---|---|
| DELETE | 現在の論理状態から除去 |
| 必要なREORG等 | DV等で残るデータの物理再書き込みを検討 |
| VACUUM | 保持条件を満たした不要ファイルを削除 |

**頻出・罠**：ゼロ時間保持でのVACUUMを一般解にしない。bronze/silver/gold、バックアップ、共有先、再処理の復活も対象範囲に含めます。根拠：[VACUUM]、[DV]。

<a id="new-abac"></a>
#### タグに基づくABAC

ABACは、管理されたタグを属性にして、行フィルタや列マスクをポリシーで適用する制御です。たとえば列に `pii` という管理タグを付け、そのタグが付いた列へマスク関数を適用するポリシーを一つ定義します。後から作られたテーブルでも、同じタグが付けば同じポリシーの対象になります。数百の表へ `ALTER COLUMN SET MASK` を繰り返す個別設定とは、規則の置き場所が違います。

タグを付けただけではマスクになりません。ポリシーが、タグとマスク関数または行フィルタを結びます。表の数だけ動的ビューを複製する方法とも違います。ビューは定義のコピーであり、元表への直接のSELECTを止めるとは限りません。governed tags、ポリシーを作る権限、クラウドごとの提供は公式で確認します。第7章の「タグは発見のため、権限は強制」に、タグを属性として強制へつなぐABACがこの章で加わります。根拠：[ABAC]、[MASK]、[TAGS]。

<a id="new-7"></a>
<a id="ch-7"></a>
## 7. データガバナンス（5%）

配点は5%です。目標は二つで、発見性と権限継承です。

発見性は、Unity Catalogのタグとコメントです。コメントは粒度、制約、更新頻度、責任の文脈を書きます。タグは機密区分や部門など、検索と分類に使う属性です。コメントやタグにPIIの実値を書きません。タグがABACの条件になるときは、第6章のポリシーとセットで意味を持ちます。タグだけではSELECTを拒否しません。根拠：[COMMENTS]、[TAGS]。

権限継承は、カタログ、スキーマ、オブジェクトへ及ぶ仕組みです。カタログへ付与した適用可能な権限は、その後に作られたスキーマやテーブルへも継承されます。新しいテーブルごとに付与し直す必要は、競合する付与がない限りありません。継承されるのは所有権そのものではありません。SELECTとUSE、直接付与と継承の残り方は下の8.2のとおりです。根拠：[PRIV]。

<a id="sec-8-1"></a>
### 8.1 ★説明・タグ等のメタデータで発見性を高める

**何か**：
データの意味・責任者・分類をカタログへ記録すること。

**なぜ**：
列名だけでは正しい粒度や使い方がわからず誤利用されるため。

**仕組み**：
- コメントで意味を説明します。
- タグで分類・検索を一貫させます。

```sql
COMMENT ON TABLE main.study.orders IS '注文単位。返品は別レコード。責任部署は営業分析。';
```

| 道具 | 適するもの |
|---|---|
| コメント | 粒度・制約・更新頻度等の文脈 |
| タグ | 機密分類・部門等の統一属性 |
| 権限／ポリシー | アクセスの強制 |

**頻出・罠**：「confidential」と書いただけではSELECTを拒否しません。PII実値をタグやコメントへ拡散しない。governed tagsとABACの連携は一般タグだけの動作と区別。根拠：[COMMENTS]、[TAGS]。

<a id="sec-8-2"></a>
### 8.2 ★Unity Catalogの権限継承モデル

**何か**：
catalog/schemaで付与した適用可能な権限が配下へ及ぶ仕組み。

**なぜ**：
大量の現在・将来のオブジェクトを個別付与せず管理するため。

**仕組み**：
- どの親やグループから権限を得ているかを評価します。

広い範囲へ付与する例。最小権限として妥当か先に評価。

```sql
GRANT SELECT ON SCHEMA main.study TO `study_analysts`;
```

| 区別 | 正しい理解 |
|---|---|
| SELECTとUSE | テーブル読取りと親の使用権限は別 |
| 直接付与と継承 | 子の直接GRANTを外しても親の権限が残り得る |
| SELECTと所有権 | 読取り可能でも所有者になるわけではない |

**頻出・罠**：すべての権限が同じ対象へ同じように継承されるとは限りません。ALL PRIVILEGES、MANAGE、所有権の意味はリファレンスで確認。根拠：[PRIV]。

<a id="new-8"></a>
<a id="ch-8"></a>
## 8. デバッグとデプロイ（10%）

配点は10%のままです。残る目標は四つです。Spark UI、クラスターログ、system tables、Query Profileで診断する。repairとparameter overrideで失敗した実行を直す。Declarative Automation Bundlesで配備する。Git foldersでGitベースのCI/CDを組む。

外れたのは、Pipeline event logとSpark UIでLakeflowパイプラインをデバッグする、という独立目標です。event logは第4章で健全性と品質を監視します。Spark UIは、この章の一般的な診断の中に残ります。

repairは失敗したタスクからやり直す手段で、全タスクの再実行とは違います。パラメータの上書きは、その実行に渡す値を変える手段で、ソースの定義を直したことにはなりません。Bundleは `databricks.yml` のターゲットと上書きで、dev、staging、prodへ同じ定義を配備します。UIでジョブを作り直してJSONを受け渡す方法は、この目標の配備ではありません。Git foldersはノートブックとコードをGitで追う場所で、それだけではテスト、権限、本番への昇格は終わりません。

<a id="sec-6-a"></a>
### 6.A デバッグとトラブルシューティング

デバッグは失敗した層を特定し、根拠を集めて原因を狭める工程です。driver、executor、外部I/O、認可、品質、依存関係のどこで止まったかを先に確認します。

<a id="sec-6-1"></a>
#### 6.1 ★Spark UI・cluster logs・system tables・Query Profileを使う診断

**何か**：
異なる粒度の診断情報を組み合わせる方法。

**なぜ**：
import例外をshuffle指標で調べても原因は見つからないため。

**仕組み**：
- 失敗の段階と実行ID・時刻を揃えて追います。

| 症状 | まず確認 |
|---|---|
| import時に失敗 | タスク出力・driver logs・依存 |
| 一部taskの遅延 | Spark UI、キー分布 |
| SQLの大量スキャン | Query Profile |
| 長期的な実行・費用増加 | system tables |

driverへ全件collectせず、小さな再現入力で切り分ける。

```python
small = spark.createDataFrame([(1, 10.0)], 'id long, amount double')
small.explain('formatted')
```

**頻出・罠**：OOMはdriverかexecutorかを区別。大きなcollectやスキューを資源追加だけで隠さない。根拠：[SPARKUI]、[QUERY]、[SYSTEM]。

<a id="sec-6-2"></a>
#### 6.2 ★失敗runの修復とパラメーターoverride

**何か**：
原因修正後、必要なタスクを選んで実行を回復する仕組み。

**なぜ**：
成功した高コストな上流まで毎回再実行すると副作用と費用が増えるため。

**仕組み**：
- repair対象・後続依存・再処理範囲のパラメーターを確認します。
- 既存出力との整合を保ちます。

```text
A成功 → B失敗 → C未実行
原因修正 → Bと必要なCをrepair
期間引数を変える場合 → Aの既存出力と処理範囲が整合するか確認
```

**頻出・罠**：repairはバグの自動修正ではありません。引数を変えたのに既存checkpointや出力の意味を見直さないと不整合になります。根拠：[REPAIR]。

<a id="sec-6-3"></a>
#### 6.3 ★Pipeline event logとSpark UIでLakeflow／Sparkをデバッグ

> **この試験での位置**：Pipeline event logとSpark UIでパイプラインをデバッグする独立目標は外れています。event logは第4章で健全性とデータ品質を監視します。Spark UIは上の6.1の診断に残ります。

**何か**：
flowの失敗理由と分散実行のボトルネックを結びつける調査。

**なぜ**：
品質ルール違反とshuffleのメモリ不足では修正が異なるため。

**仕組み**：
- event logで対象flow・期待条件・エラーを絞ります。
- 必要ならSpark UIや入力サンプルで確認します。

```sql
SELECT timestamp, event_type, details
FROM event_log('<pipeline-id>')
WHERE event_type IN ('flow_progress', 'update_progress')
ORDER BY timestamp DESC;
```

**頻出・罠**：FAIL UPDATEのエラーを無条件にDROPへ変えて隠さない。原因が品質なら入力／規則、資源なら実行計画と分布を調べます。根拠：[EVENTLOG]、[SPARKUI]。

<a id="sec-6-b"></a>
### 6.B CI/CDのデプロイ

CIは変更を検証する工程、CDは検証した成果物を環境へ配備する工程です。Gitに置いただけ、validateが通っただけでは、本番の設定・依存・権限・業務結果は保証されません。

<a id="sec-6-4"></a>
#### 6.4 ★Declarative Automation Bundlesでリソースをbuild/deploy

**何か**：
ジョブ等のリソースと環境差を宣言する仕組み。

**なぜ**：
UIでの手作業の差を減らし、同じ定義を昇格するため。

**仕組み**：
- `databricks.yml`、resources、targetsをソース管理します。
- 検証・配備・実行を分離します。

検証します。

```bash
databricks bundle validate -t dev
```

配備します。

```bash
databricks bundle deploy -t dev
```

実行します。

```bash
databricks bundle run -t dev <resource-key>
```

| 工程 | 保証する範囲 |
|---|---|
| validate | 設定の検証 |
| deploy | リソースの配備 |
| run | ワークロード実行の開始・追跡 |

**頻出・罠**：validateは業務品質テストではありません。環境の保存先・実行主体・アクセス権、deploy stateの分離まで確認。根拠：[BUNDLE]。

<a id="sec-6-5"></a>
#### 6.5 ★Git folders（旧Repos）によるGitベースCI/CD

**何か**：
コード変更を履歴・レビュー・配備へつなげる運用。

**なぜ**：
本番UI上の手動修正とGitが乖離すると次の配備で消えるため。

**仕組み**：
- 特定コミットやタグをテストします。
- 同じソースを環境別設定で昇格します。

```text
変更 → PR/レビュー → 単体・統合テスト → Bundle検証
     → dev/staging配備 → 承認 → 同一コミットをprodへ
```

**頻出・罠**：Git pullだけでジョブ設定・依存・権限がすべて同期されるとは限りません。秘密情報をGitへ入れず、環境差は設定に分離。根拠：[GIT]、[BUNDLE]。

<a id="new-9"></a>
<a id="ch-9"></a>
## 9. データモデリング（5%）

配点は5%です。リキッドクラスタリングと、パーティションやZORDERとの比較は第5章へ移しました。この章は、どの最適化コマンドを選ぶかより、モデルとレイアウトを設計する側です。

物理レイアウトの目標は、大規模なDeltaまたはIcebergの表について、パーティションをデータの粒度に合わせ、クラスタリングを関係のアクセスパターンに合わせ、コンパクションでファイルサイズの偏りを抑えることです。一行が注文なのか明細なのか、という論理的な粒度は、パーティション列を決めても直りません。論理、更新、物理を分ける考え方は、DeltaとIcebergの両方にかかります。コンパクションは小さいファイルをまとめ、削除ベクターで印だけ付いた行を後から整理する作業です。毎回のMERGEの直後に保持0でVACUUMする操作とは別です。Icebergを選んだ表に、削除ベクター、リキッドクラスタリング、CLUSTER BY AUTO、Predictive Optimizationが最初から同じように付いているものとしては扱いません。対応するRuntimeと構文は環境で確認します。根拠：[ICEBERG]、[LIQUID]、[OPTIMIZE]。

見出しの9.1と9.4は模試対応表の旧番号です。9.2と9.3の本文は第5章にあります。

<a id="sec-9-1"></a>
### 9.1 ★大規模データ向けのスケーラブルなDeltaモデル

**何か**：
正しい業務粒度と効率的な保存・更新を両立するモデル。

**なぜ**：
高速な誤集計も、正しいが運用不能な表も本番要件を満たさないため。

**仕組み**：
- 次を分けて決めます。
  - 一行の意味
  - キー
  - 履歴
  - 更新方式
  - 配置
  - ファイル粒度

```sql
CREATE TABLE main.study.sales_lines (
  order_id BIGINT, line_id BIGINT, product_id BIGINT, amount DECIMAL(12,2)
) USING DELTA;
```

| 設計層 | 問い |
|---|---|
| 論理モデル | 一行は注文か明細か、どの金額を加算できるか |
| 更新モデル | 追記か、upsertか、履歴保持か |
| 物理モデル | 検索・joinに合う配置とファイルサイズか |

**頻出・罠**：Liquidを有効にしても粒度不一致は修正されません。冗長列の追加で更新整合性を悪化させない。根拠：[MANAGED]、[LIQUID]。

<a id="sec-9-4"></a>
### 9.4 ★分析向けディメンショナルモデル

**何か**：
測定イベントのfactと、分析軸のdimensionを分けたモデル。

**なぜ**：
売上等を共通の粒度・属性・履歴で解釈するため。

**仕組み**：
- キーと履歴期間を定義します。
- factが正しいdimensionの版へ対応するよう結合します。

```sql
SELECT f.order_id, d.segment, f.amount
FROM main.study.sales f JOIN main.study.customer_dim d
ON f.customer_id = d.customer_id
AND f.sold_at >= d.valid_from
AND (f.sold_at < d.valid_to OR d.valid_to IS NULL);
```

| モデル | 効果／注意 |
|---|---|
| Type 1 dimension | 最新へ上書き、過去属性を失う |
| Type 2 dimension | 履歴保持。業務キーだけで全履歴へjoinしない |
| fact粒度 | ヘッダー／明細の総額を重複SUMしない |

**頻出・罠**：履歴を保存することと、factが正しい版へ結びつくことは別です。根拠：[CDC]、[JOIN]。

<a id="new-metric"></a>
#### Materialized ViewとMetric Views

ディメンショナルモデルの目標に、二つの道具が明示されました。

Materialized Viewは、クエリ結果を物理的に保持し、更新します。ダッシュボードが読む事前集計の速さに使います。遅れて届いた過去日の修正を、集計全体へ反映したいときは、追記だけを処理するStreaming TableよりMVが候補になります。必ず増分で安い、とは第1章の1.6のとおり断定しません。

Unity CatalogのMetric Viewは、売上純額のような指標の定義を一度だけ登録し、権限のもとで再利用する意味の層です。式、ディメンション、メジャーの定義がガバナンスの対象になります。結果のファイルを先に計算するMVとは責務が違います。定義がバラバラで数値も遅く、両方の問題があるなら、Metric Viewで定義を一つにし、MVでその集計を事前計算する、と役割を分けます。

ダッシュボードへのコメント、共有スニペット、ノートブックへコピーしたPython UDFは、ガバナンスされた単一の定義にはなりません。Metric ViewのCREATE文は更新が続いているので、試験前に公式の構文を確認します。根拠：[METRIC]、[LDP]。

上の9.4のfactとdimension、Type 1とType 2の有効期間、join前の粒度は、この章の分析モデルとして残ります。SCDの実装手順は第1章のAUTO CDCです。

<a id="ch-10"></a>
## 10. 公式サンプルの論点（転載なし）

日本語ガイドには10個のサンプルがあります。ここにあるのは論点の要約であり、問題文、選択肢、解答の翻訳や複製ではありません。サンプルの全文は公式PDFにあります。

2026-11-20の日本語PDFのサンプル導入には、「試験日が2026年10月9日以前の場合」という文が残っています。試験公開日が2026-11-20である本文と食い違う、古い文言です。この文を、今の出題範囲の条件としては使いません。**要確認**（公式PDFに古い文言が残っている）。

| サンプルのテーマ | 覚える判断 |
|---|---|
| STとMV | 到着行だけか、修正を含む全体の集計か |
| 状態付きStreaming | watermarkで状態の増大を抑え、checkpointでオフセットと状態を復旧する |
| DBの変更取り込み | Lakeflow ConnectのマネージドCDCと、全件ロード、ファイル取り込み、OpenSharingを区別する |
| 半構造化データ | VARIANT（`parse_json`、`variant_get`）と、固定スキーマや正規表現での切り出しを区別する |
| 運用とコストの観測 | system tablesと、局所的なSpark UIやドライバログを区別する |
| 更新時の書き換え | 削除ベクターと、保持0のVACUUMやPredictive Optimizationの無効化を区別する |
| 統一したPIIポリシー | governed tagsのABACと、表ごとのマスク、複製した動的ビューを区別する |
| UCの継承 | カタログへの付与が、その後に作られたオブジェクトへ及ぶ。所有権の自動付与とは別 |
| 環境別デプロイ | Bundleのtargetsと、UIでの作り直しやノートブックのコピーを区別する |
| 指標と事前集計 | Metric Viewは定義、Materialized Viewは事前計算した集計。コメントやコピーしたUDFは単一の定義にならない |

<a id="ch-11"></a>
## 11. 模擬試験（HTML版）

[`databricks-de-professional-mock-exam.html`](databricks-de-professional-mock-exam.html) をブラウザで開きます。旧10区分向けのオリジナル60問で、採点、選択肢別の解説、根拠リンク、分野別の成績、進捗の保存があります。配分は旧10区分の `build/domains.json` の `weight` と `count` に従い、第0.3節の9区分の問数とは一致しません。

9区分の難問ドリルは [`databricks-de-professional-hard-new-domains.html`](databricks-de-professional-hard-new-domains.html) です。オリジナル60問を6セットに分け、配点は公式の9区分（23、12、12、10、15、8、5、10、5）に沿っています。問題文・選択肢・解答はこのMarkdownには書いていません。

旧10区分のHTML冒頭の注意書きは、この改訂より前の案内のままです。旧10区分の `questions.json`、`template.html`、`app.js`、`test.js` は、9区分への組み替えでは変えていません。範囲、言語、配点は、このガイドの0章と2026-11-20の日本語PDFを優先してください。

<a id="sec-11-extra"></a>
### 追加の演習問題（外部リソース）

本リポジトリ内の9区分ドリルは [`databricks-de-professional-hard-new-domains.html`](databricks-de-professional-hard-new-domains.html) です。外部教材ではありません。第三者の問題は、このパックへコピーも翻訳転載もしていません。品質、著作権の由来、合格への効果は保証しません。公開リンクの到達記録は `build/source-checks.json` です。2026-11-30に、2026-11-20版の日本語ガイドURLがHTTP 200であることを確認しました。

**公式（最優先）**

1. [日本語公式Exam Guide（2026-11-20）][JA]。9区分、配点、公式サンプル。丸暗記より、判断の理由を説明する。
2. [英語公式Exam Guide（2026-10-09）][EN]。同じ9区分の英語表現。提供言語の欄は英語のみなので、日本語受験の言語判断には使わない。
3. [日本語の認定ページ][JPAGE]と[英語の認定ページ][PAGE]。登録とAcademyへの入口。配点表は旧10区分のままなので、範囲はPDFを主にする。
4. [公式AI Prep Guide](https://www.databricks.com/sites/default/files/2026-06/ai-prep-guide-any-databricks-certification.pdf)。未知のシナリオと実機確認のチェックリストを、公式の範囲を根拠に作る。AIのコマンドや権限は公式で検証する。

**日本語の追加候補**

- [Yota Arahata「【日本語試験問題集】Databricks認定データエンジニア-プロフェッショナル-」](https://www.udemy.com/course/databricks-data-engineer-professional-jp-ay/)。日本語の練習問題と解説。購入前に、商品ページの更新日と、9区分への適合を確認する。名称が新しいことだけで最新版対応とは判断しない。
- [立石のぞみ「本番形式 模擬試験 全6回」](https://www.udemy.com/course/databricks-data-engineer-professional-jp-nt/)。商品ページが2026-10-09の9区分対応をうたう場合でも、ページ上の「日本語なし」や「70%」は公式の提供言語や合格点ではない。2026-11-20の日本語ガイドは、提供言語に日本語を含む。合格点は非公開である。

**英語の追加候補**

- [Alex Cole: Comprehensive Resource Guide](https://www.alexcole.net/databricks-certified-data-engineer-professional-comprehensive-resource-guide/)。試験目標から公式ドキュメントとデモへ辿る補助。問題集として再配布しない。
- [CertLake](https://www.certlake.com/)。英語の練習候補。無料と有料の条件、対象とする試験版は利用前に確認する。問題の中身をこのパックへ再配布しない。

短期の復習では教材を増やしすぎず、説明できなかった区分を一つ選び、公式ガイドのサンプルを自分の言葉で説明し、可能なら専用の演習環境で最小例を追います。英語の問題は元のサイト上で読み、メモは論点だけにします。

「real exam questions」「本試験そのまま」「流出問題」「合格保証」を売るサイトや問題集は使いません。過去の受験者から実際の問題を受け取る方法も使いません。

<a id="ch-12"></a>
## 12. 出典と、引き続き確認すること

試験の範囲、配点、時間、言語、推奨経験は、0章の順で公式PDFを主にし、認定ページとの差を隠しません。機能の仕様は公式ドキュメントを優先します。ドキュメントの到達記録の多くは2026-11-07（JST）のもので、クラウドやRuntimeで条件が変わります。コードは説明用の最小例であり、この改訂では実機での実行テストをしていません。専用の演習環境、権限、対応Runtimeで確認してください。

引き続き確認すること：FAQの59問とガイドの60問／推奨経験の「1年」と「6か月」と「年数なし」のどれを予約画面が示しているか／採点対象外の上限問数／サーバーレスの性能モードの画面上の名前／高メモリの提供条件／Icebergで使える最適化の範囲／ABACとMetric Viewsの現行構文／Clean Roomsの参加の形／Lakeflow Connectのソース側CDCの前提。確認していないクラウドへ、機能の有無を広げて読まないでください。サンプル導入に残る「2026年10月9日以前」は、0章と第10章のとおり、今の出題条件としては使いません。

[JA]: https://www.databricks.com/jp/sites/default/files/2026-11/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-Oct-2026_JA.pdf
[JAOLD]: https://www.databricks.com/jp/sites/default/files/2026-10/databricks-certified-data-engineer-professional-exam-guide-oct-2026-ja.pdf
[EN]: https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Professional-Exam-Guide-9-Oct-2026.pdf
[PAGE]: https://www.databricks.com/learn/certification/data-engineer-professional
[JPAGE]: https://www.databricks.com/jp/learn/certification/data-engineer-professional
[BUNDLE]: https://docs.databricks.com/aws/en/dev-tools/bundles/
[CDC]: https://docs.databricks.com/aws/en/ldp/cdc
[FOREACH]: https://docs.databricks.com/aws/en/structured-streaming/foreach
[EXPECT]: https://docs.databricks.com/aws/en/ldp/expectations
[LIQUID]: https://docs.databricks.com/aws/en/tables/clustering
[PO]: https://docs.databricks.com/aws/en/optimizations/predictive-optimization
[CDF]: https://docs.databricks.com/aws/en/tables/features/change-data-feed
[PRIV]: https://docs.databricks.com/aws/en/data-governance/unity-catalog/access-control/privileges-reference
[ABAC]: https://docs.databricks.com/aws/en/data-governance/unity-catalog/abac/
[VARIANT]: https://docs.databricks.com/aws/en/semi-structured/variant
[SYSTEM]: https://docs.databricks.com/aws/en/admin/system-tables/
[CONNECT]: https://docs.databricks.com/aws/en/ingestion/lakeflow-connect/
[FED]: https://docs.databricks.com/aws/en/query-federation/
[METRIC]: https://docs.databricks.com/aws/en/uc-semantics/metric-views
[VACUUM]: https://docs.databricks.com/aws/en/tables/operations/vacuum

[LIBRARY]: https://docs.databricks.com/aws/en/libraries/
[SERVERLESS]: https://docs.databricks.com/aws/en/jobs/run-serverless-jobs
[UDF]: https://docs.databricks.com/aws/en/udf/
[AUTO]: https://docs.databricks.com/aws/en/ingestion/cloud-object-storage/auto-loader/
[LDP]: https://docs.databricks.com/aws/en/ldp/
[FOREACHJOB]: https://docs.databricks.com/aws/en/jobs/for-each
[TEST]: https://docs.databricks.com/aws/en/notebooks/testing
[DEBUGGER]: https://docs.databricks.com/aws/en/notebooks/debugger
[MANAGED]: https://docs.databricks.com/aws/en/tables/managed
[DV]: https://docs.databricks.com/aws/en/delta/deletion-vectors
[OPTIMIZE]: https://docs.databricks.com/aws/en/delta/optimize
[SKIPPING]: https://docs.databricks.com/aws/en/delta/data-skipping
[QUERY]: https://docs.databricks.com/aws/en/sql/user/queries/query-profile
[WINDOW]: https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-window-functions
[JOIN]: https://docs.databricks.com/aws/en/sql/language-manual/sql-ref-syntax-qry-select-join
[JOBS]: https://docs.databricks.com/aws/en/jobs/
[SPARKUI]: https://docs.databricks.com/aws/en/compute/troubleshooting/debugging-spark-ui
[CLI]: https://docs.databricks.com/aws/en/dev-tools/cli/
[EVENTLOG]: https://docs.databricks.com/aws/en/ldp/monitor-event-logs
[ALERT]: https://docs.databricks.com/aws/en/sql/user/alerts/
[NOTIFY]: https://docs.databricks.com/aws/en/jobs/notifications
[ACL]: https://docs.databricks.com/aws/en/security/auth/access-control/
[MASK]: https://docs.databricks.com/aws/en/data-governance/unity-catalog/filters-and-masks/
[CLASSIFY]: https://docs.databricks.com/aws/en/data-governance/unity-catalog/data-classification
[REPAIR]: https://docs.databricks.com/aws/en/jobs/repair-job-failures
[GIT]: https://docs.databricks.com/aws/en/repos/
[FORMAT]: https://docs.databricks.com/aws/en/ingestion/
[KAFKA]: https://docs.databricks.com/aws/en/connect/streaming/kafka
[STREAMDELTA]: https://docs.databricks.com/aws/en/delta/delta-streaming
[COMMENTS]: https://docs.databricks.com/aws/en/comments
[TAGS]: https://docs.databricks.com/aws/en/database-objects/tags
[PARTITION]: https://docs.databricks.com/aws/en/tables/partitions
[SHARE]: https://docs.databricks.com/aws/en/delta-sharing/
[AIQUERY]: https://docs.databricks.com/aws/en/sql/language-manual/functions/ai_query
[CACHE]: https://docs.databricks.com/aws/en/optimizations/disk-cache
[CLEAN]: https://docs.databricks.com/aws/en/clean-rooms/
[ICEBERG]: https://docs.databricks.com/aws/en/iceberg/
[WATERMARK]: https://docs.databricks.com/aws/en/structured-streaming/watermarks
[OPENSHARE]: https://docs.databricks.com/aws/en/opensharing/
[SDK]: https://docs.databricks.com/aws/en/dev-tools/sdk-python/
