# Databricks Certified Data Engineer Associate 学習ガイド＋模擬試験（日本語・1日集中版）

> 対象: 公式講座は受講済み・基礎知識あり・今週末に受験予定の人向け。基礎説明は最小限にし、**頻出ポイントと「ひっかけ」** に絞っています。
> 根拠: 公式 Exam Guide（2026-08-06 更新版 PDF）／公式試験ページ／docs.databricks.com（2026-10 時点の内容を確認）。
> コード表記: 試験は「SQL で書けるものは SQL、それ以外は Python」。このガイドも同じ方針です。

---

## 0. 試験概要・配点・使い方

### 0-1. 試験概要（公式 Exam Guide / 試験ページより）

| 項目 | 内容 |
|---|---|
| 問題数 | 採点対象 **45 問**（4 択の選択問題）。最大 10 問の非採点問題が混ざる可能性あり（識別不可・時間は加味済み） |
| 試験時間 | **90 分**（1 問あたり約 2 分） |
| 受験料 | **USD 200**（税別） |
| 形式 | オンライン監督（proctored）またはテストセンター。持ち込み・参照資料は不可 |
| 言語 | 英語 / **日本語** / ポルトガル語(BR) / 韓国語 |
| 有効期間 | 2 年（再認定は更新試験または最新の本試験） |
| 前提条件 | なし（推奨: Databricks での実務 6 か月程度） |
| 公式推奨講座 | Data Engineering with Databricks（講師）／Data Ingestion with Lakeflow Connect／Deploy Workloads with Lakeflow Jobs／DevOps Essentials for Data Engineering／Build Data Pipelines with Apache Spark Declarative Pipelines／Getting started with Governance |

- Exam Guide は「**受験日の 2 週間前に最新版を確認**」するよう案内しています（Exam Published: 2026-05-04 / Updated: 2026-08-06）。
- 製品名の揺れに注意: 試験ガイドは **Lakeflow Jobs / Lakeflow Connect / Apache Spark Declarative Pipelines（= 旧 DLT = Lakeflow Declarative Pipelines）/ Declarative Automation Bundles（= 旧 Databricks Asset Bundles, DABs）/ Git folders（= 旧 Repos）** を併記しています。選択肢に新旧どちらの名前が出ても同じものを指す前提で読むこと。docs 側は現在「Lakeflow pipelines」と表記する箇所も多いです。

### 0-2. 出題比率（Exam Outline）

| # | ドメイン | 配点 | 約何問（45 問換算） | 本ガイドの模擬問題数 |
|---|---|---|---|---|
| 1 | Databricks Intelligence Platform | 6% | 約 3 | 2 |
| 2 | Data Ingestion and Loading | 21% | 約 9–10 | 6 |
| 3 | Data Transformation and Modeling | 22% | 約 10 | 7 |
| 4 | Working with Lakeflow Jobs | 16% | 約 7 | 5 |
| 5 | Implementing CI/CD | 10% | 約 4–5 | 3 |
| 6 | Troubleshooting, Monitoring, and Optimization | 10% | 約 4–5 | 3 |
| 7 | Governance and Security | 15% | 約 7 | 4 |

（約何問は 45×配点の単純計算。実際の配分は変動します。）

### 0-3. 使い方

1. 先に **セクション 1〜7 の学習ノート**（配点の大きい順。7 は最も軽い Platform）を読む。「ひっかけポイント」は必ず目を通す。セクション 8 は公式サンプル 10 問の要点。
2. **セクション 9 の 30 問**を本番形式で解く（目安 40 分）。解答セクションは**見ない**こと。
3. **セクション 10** で答え合わせし、ドメイン別スコア表に記入。70% 未満のドメインはそのノートを再読。
4. 最後に**セクション 11 の直前チェックリスト**で仕上げ。
- 時間が無い場合は、各章の「ひっかけポイント」と太字・表だけ拾い読みしても要点は押さえられます。

### 0-4. 1日学習スケジュール案（約 7〜8 時間。短縮版は ★ のみ）

| 時間 | 内容 |
|---|---|
| 09:00–10:15 ★ | セクション 1 Data Transformation and Modeling（22%）＋ Spark Declarative Pipelines |
| 10:15–11:15 ★ | セクション 2 Data Ingestion and Loading（21%） |
| 11:15–12:00 ★ | セクション 3 Lakeflow Jobs（16%） |
| 12:00–13:00 | 昼休憩（Databricks Free Edition で COPY INTO / Auto Loader / 小さな job を触ると定着する） |
| 13:00–13:45 ★ | セクション 4 Governance and Security（15%） |
| 13:45–14:30 ★ | セクション 5 CI/CD（10%）＋ セクション 6 Troubleshooting（10%） |
| 14:30–14:50 ★ | セクション 7 Platform（6%）＋ セクション 8 公式サンプル問題の要点 |
| 14:50–15:30 ★ | セクション 9 模擬試験 30 問（時間を計る） |
| 15:30–16:15 ★ | セクション 10 答え合わせ・弱点ドメイン再読 |
| 16:15–16:45 | セクション 11 チェックリスト／公式ドキュメントで曖昧点の確認 |

---

## 1. Data Transformation and Modeling（22%）

### 1.1 Bronze → Silver のクリーニング（PySpark / SQL）
```python
from pyspark.sql import functions as F

silver = (spark.table("main.bronze.orders")
    .dropna(subset=["order_id"])                               # null 行の除去（subset で対象列を限定）
    .fillna({"channel": "unknown"})                            # 欠損の補完
    .withColumn("amount", F.col("amount").cast("decimal(10,2)"))  # 型の標準化
    .withColumn("order_ts", F.to_timestamp("order_ts"))
    .withColumnRenamed("cust", "customer_id")                  # 列名変更
    .drop("_rescued_data")                                     # 列削除
    .dropDuplicates(["order_id"]))                             # キー指定の重複排除
silver.write.mode("overwrite").saveAsTable("main.silver.orders")
```
```sql
CREATE OR REPLACE TABLE main.silver.orders AS
SELECT order_id,
       CAST(order_ts AS TIMESTAMP)  AS order_ts,
       CAST(amount   AS DECIMAL(10,2)) AS amount
FROM main.bronze.orders
WHERE order_id IS NOT NULL;           -- NULL 判定は IS NULL / IS NOT NULL
```
**ひっかけポイント**
- SQL の `= NULL` / `!= NULL` は**常に NULL（偽扱い）**で 1 行も返らない。必ず `IS [NOT] NULL`。
- `df.dropna()` の既定は **how="any"（どれか 1 列でも null なら行削除）**。列を絞るなら `subset=`。
- `distinct()` は**全列**一致で重複排除、`dropDuplicates(["key"])` は**指定列**のみ。「最新 1 件を残す」は `dropDuplicates` では**どの行が残るか不定** → `ROW_NUMBER() OVER (PARTITION BY key ORDER BY ts DESC) = 1` を使う。
- `df.write.mode("overwrite")` は既存データを置き換え（`append` は追記）。`saveAsTable` は UC では 3 階層名を指定。

### 1.2 結合・集合演算
| 操作 | 書き方 | 注意 |
|---|---|---|
| inner / left join | `a.join(b, "key", "left")` | 複数キーは `on=["k1","k2"]`。列名同一なら `"key"` 指定で重複列が出ない |
| broadcast join | `a.join(F.broadcast(small), "key")` | 小さい側をブロードキャストし shuffle 回避。自動閾値 `spark.sql.autoBroadcastJoinThreshold`（**既定 10 MB**） |
| cross join | `a.crossJoin(b)` | 直積。意図せず発生させない |
| union | `a.union(b)` | **DataFrame の union は重複を除去しない（= SQL の UNION ALL）**。かつ**列の位置**で結合 |
| 列名で結合 | `a.unionByName(b)` | 列順が違う時はこれ。`allowMissingColumns=True` で欠損列を許容 |

**ひっかけポイント**
- **SQL の `UNION` は重複除去、`UNION ALL` は保持。DataFrame の `union` / `unionAll` は両方とも位置ベースで重複を除去しない**（`unionAll` は `union` の別名）。重複除去したいなら `.distinct()` を足す。
- 列順が異なる DataFrame の `union` は**エラーにならず値が誤った列に入る**ことがある → `unionByName`。
- left join 後の `WHERE right.col = ...` は inner join 化してしまう（null 行が消える）。

### 1.3 列・行・構造の操作
```python
df.withColumn("first", F.split("full_name", " ")[0])         # 分割
df.select("order_id", F.explode("items").alias("item"))        # 配列 → 1 要素 1 行（null/空配列の行は消える）
df.select("order_id", F.explode_outer("items").alias("item"))  # null/空配列の行も残す（item=null）
df.filter((F.col("amount") > 0) & F.col("status").isin("PAID","SHIPPED"))
```
```sql
SELECT order_id, explode_outer(items) AS item FROM main.silver.orders;
```
- **ひっかけ**: `explode` は null / 空配列の行を**落とす**。落としたくなければ `explode_outer`。
- 条件式は Python では `&` `|` `~`（括弧必須）。`and` / `or` は使えない。

### 1.4 重複排除・集計
```python
df.agg(F.count("*"), F.countDistinct("customer_id"),
       F.approx_count_distinct("customer_id"), F.mean("amount")).show()
df.summary().show()     # count, mean, stddev, min, 25%, 50%, 75%, max
df.describe().show()    # count, mean, stddev, min, max（パーセンタイルなし）
```
- `approx_count_distinct` は HyperLogLog++ による**近似**（大規模・高速、誤差あり）。厳密な値は `countDistinct`。
- `summary()` はパーセンタイル付き、`describe()` は付かない。

### 1.5 チューニングパラメータ（Exam Outline 記載の 5 つ）
| 設定 | 既定値/意味 | メモ |
|---|---|---|
| `spark.sql.shuffle.partitions` | 既定 200。shuffle 後のパーティション数（DataFrame/SQL） | 多すぎ→小タスク大量、少なすぎ→大パーティション・spill。AQE が coalesce することもある |
| `spark.default.parallelism` | RDD 操作の既定並列度 | **DataFrame/SQL の shuffle には効かない**（それは上の設定） |
| `spark.executor.memory` / `spark.driver.memory` | executor / driver のメモリ | クラスタ作成時の Spark config。driver OOM は driver 側を上げる |
| `spark.sql.autoBroadcastJoinThreshold` | 既定 10 MB。これ以下なら broadcast join を自動選択 | `-1` で無効化。明示ヒントは `F.broadcast()` |
- **「変更したら必ず再計測する」**（Spark UI / query profile で前後比較）が公式の観点。
- **AQE（Adaptive Query Execution）は既定で有効**: 実行時に shuffle partition の coalesce、join 戦略変更、**skew join の分割（join のみ）**。

### 1.6 Gold 層オブジェクトの使い分け（UC 上）
| オブジェクト | 中身 | 更新 | 向いている用途 |
|---|---|---|---|
| **View** | 保存クエリ（データ非保持） | 参照のたびに計算 | 論理的な切り口、軽量。毎回再計算 |
| **Materialized view (MV)** | 事前計算結果を保持 | 定期/手動 refresh。可能なら**増分**、必要なら全再計算 | BI 向け集計・**join / 次元変更に対して常に正しい**結果 |
| **Streaming table (ST)** | append 中心の増分テーブル | 新着レコードだけ処理（過去は再処理しない） | ingest（Auto Loader / Kafka）、低遅延、exactly-once |
| **Table**（Delta） | 通常のテーブル | 自分で書き込み・メンテ | 汎用 |

**ひっかけポイント（ST vs MV）**
- ST は**「速いが過去は直さない」**: クエリを変更しても既存行には反映されない（反映は **full refresh**）。ST 内の join は**次元側が変わっても再計算されない**。
- MV は**常に正しい結果**になるよう必要なら全再計算する。増分 refresh は **serverless pipeline** かつ対応クエリ・Delta ソース（row tracking 等）で有効。classic compute では常に全再計算。
- **ingest（Auto Loader / Kafka 等、一度だけ処理したいソース）には MV でなく ST**。ソースを削除/アーカイブする前提のデータにも ST。
- MV 作成は **Pro / serverless SQL warehouse** か pipeline 内。standalone MV/ST の裏では serverless pipeline が動く。
- 参照のみ権限: MV の手動 refresh には `REFRESH` 権限、MV 作成には `CREATE MATERIALIZED VIEW`。

```sql
-- 標準的な bronze → silver → gold（pipeline 内 / DBSQL）
CREATE OR REFRESH STREAMING TABLE bronze_orders
AS SELECT * FROM STREAM read_files('/Volumes/main/landing/orders/', format => 'json');

CREATE OR REFRESH STREAMING TABLE silver_orders (
  CONSTRAINT valid_id        EXPECT (order_id IS NOT NULL) ON VIOLATION DROP ROW,
  CONSTRAINT non_negative    EXPECT (amount >= 0)                      -- 既定 = warn（違反行も保持しメトリクスのみ）
) AS SELECT order_id, CAST(order_ts AS TIMESTAMP) AS order_ts, CAST(amount AS DECIMAL(10,2)) AS amount
     FROM STREAM(bronze_orders);

CREATE MATERIALIZED VIEW gold_daily_sales AS
SELECT DATE(order_ts) AS order_date, SUM(amount) AS total_amount
FROM silver_orders GROUP BY DATE(order_ts);
```

### 1.7 Spark Declarative Pipelines（旧 DLT）の要点
- **宣言的**: 変換（クエリ）を定義すると、依存関係解決・オーケストレーション・リトライ・監視・データ品質を pipeline が担当。データセット種別は **streaming table / materialized view / temporary view**（＋ sink / flow）。
- Python API: `from pyspark import pipelines as dp` → `@dp.table`（streaming を返せば ST）、`@dp.materialized_view`、`dp.create_streaming_table()`、`dp.create_auto_cdc_flow()`、`@dp.expect*`。旧 `import dlt` / `dlt.apply_changes` は旧名称。
- Pipeline の実行モード: **triggered**（更新が終わったら停止。スケジュール/Jobs の pipeline task から実行）と **continuous**（常時稼働）。
- Pipeline は **Lakeflow Jobs の pipeline task** としてオーケストレーションする（job の DAG に組み込める）。
- **Auto Loader を pipeline で使うとスキーマ/checkpoint 場所は自動管理**（自分で指定不要）。

#### Expectations（データ品質）— アクション 3 種
| アクション | SQL | Python | 動作 |
|---|---|---|---|
| warn（**既定**） | `EXPECT (cond)` | `@dp.expect` | **不正行も target に書く**。メトリクスのみ記録 |
| drop | `EXPECT (cond) ON VIOLATION DROP ROW` | `@dp.expect_or_drop` | 不正行を捨てる。件数はメトリクスに記録 |
| fail | `EXPECT (cond) ON VIOLATION FAIL UPDATE` | `@dp.expect_or_fail` | 更新を失敗（トランザクションをロールバック）。手動対応が必要 |
- 複数条件をまとめる `expect_all / expect_all_or_drop / expect_all_or_fail` は **Python のみ**（辞書で渡す）。
- 制約式に**カスタム Python 関数・外部サービス呼び出し・他テーブルを参照するサブクエリは使えない**。
- `fail` の場合はメトリクスは記録されない（更新自体が失敗するため）。
- **ひっかけ**: 「`EXPECT` と書けば違反行が落ちる」は誤り。落とすには **`ON VIOLATION DROP ROW`**。
- 対応: 対象は ST / MV / temporary view。**`AUTO CDC FROM SNAPSHOT` では expectations 非対応**。
- 通常の Delta テーブルの品質制約は **`CHECK` 制約 / `NOT NULL`**（違反すると**書き込みトランザクション自体が失敗**）:
  `ALTER TABLE main.silver.orders ADD CONSTRAINT positive_amount CHECK (amount >= 0);`

#### CDC: AUTO CDC（旧 APPLY CHANGES）
```sql
CREATE OR REFRESH STREAMING TABLE customers_current;     -- target は streaming table を先に宣言

CREATE FLOW customers_cdc_flow AS
AUTO CDC INTO customers_current
FROM STREAM(customers_cdc_raw)                            -- source はストリーミングで読む
KEYS (customer_id)                                        -- 必須: 行を一意に識別するキー
APPLY AS DELETE WHEN op = 'DELETE'                        -- 削除イベントの条件
SEQUENCE BY seq_no                                        -- 必須: 順序（out-of-order 到着の整列）
COLUMNS * EXCEPT (op, seq_no)
STORED AS SCD TYPE 1;                                     -- 既定は SCD TYPE 1。履歴を残すなら SCD TYPE 2
```
```python
dp.create_streaming_table("customers_current")
dp.create_auto_cdc_flow(target="customers_current", source="customers_cdc_raw",
    keys=["customer_id"], sequence_by=F.col("seq_no"),
    apply_as_deletes=F.expr("op = 'DELETE'"), except_column_list=["op","seq_no"],
    stored_as_scd_type=1)
```
- **SCD Type 1 = 上書き（最新のみ）、Type 2 = 履歴を保持**（`__START_AT` / `__END_AT` 列が付く。スキーマを明示する場合は `SEQUENCE BY` と同じ型で含める）。
- **ひっかけ**: ① `KEYS` と `SEQUENCE BY` は必須。② target は **streaming table**。③ **MV では CDC を適用できない**。④ 削除は `APPLY AS DELETE WHEN` を書かないと適用されない（既定は upsert）。⑤ スナップショットしかない場合は `AUTO CDC ... FROM SNAPSHOT`（`KEYS`、必要なら `WITH VERSION`）。
- SCD2 の削除は out-of-order 対策で tombstone を保持（`pipelines.cdc.tombstoneGCThresholdInSeconds`、既定 2 日）。

#### 通常 Delta での upsert: MERGE
```sql
MERGE INTO main.silver.customers AS t
USING updates AS s ON t.customer_id = s.customer_id
WHEN MATCHED AND s.op = 'DELETE' THEN DELETE
WHEN MATCHED THEN UPDATE SET *
WHEN NOT MATCHED THEN INSERT *;
```
- **ひっかけ**: source 側に同一キーが複数あると「複数の source 行が 1 つの target 行にマッチ」エラー → 事前に重複排除（最新 1 件に絞る）。
- 「パイプライン内で順序が乱れる CDC を宣言的に」→ AUTO CDC。「ノートブックで 1 回の upsert」→ MERGE。

#### Streaming table のその他の注意
- ST の source が**更新/削除を含む Delta テーブル**だとエラーになる → append-only ソースを読む（Python では `skipChangeCommits` オプションで変更コミットを無視可能）。
- `CREATE FLOW ... INSERT INTO` で 1 つの ST に複数 flow（backfill には `INSERT ONCE INTO`）。
- ST は `CLONE` の source / target にできない。

---

## 2. Data Ingestion and Loading（21%）

### 2.1 まず「どの手段を選ぶか」（Exam Outline の "Prioritize between ..."）
| 要件 | 第一候補 | 理由・注意 |
|---|---|---|
| クラウドストレージ（S3/ADLS/GCS/UC volume）に**継続的に増えるファイル** | **Auto Loader**（`cloudFiles` / SQL の `STREAM read_files(...)` を streaming table で） | 増分・exactly-once・スキーマ推論/進化・数百万ファイル規模に対応 |
| ファイル数が**数千程度**・SQL だけで簡単に・冪等ロード | **COPY INTO** | 冪等（ロード済みファイルをスキップ）。**大量ファイルは Auto Loader を推奨**（公式） |
| **SaaS（Salesforce, Workday, HubSpot, Jira…）／ DB（SQL Server, MySQL, PostgreSQL, Oracle…）** | **Lakeflow Connect の managed connectors** | 認証・CDC・リトライ・スキーマ進化・API 保守まで自動。UC の streaming table に着地 |
| Kafka / Kinesis / Pub/Sub / Pulsar | **standard connectors（SQL/Spark API: Structured Streaming / streaming table）** | カスタマイズ性が高い層 |
| コピーしたくない（その場でクエリ） | Lakehouse Federation / OpenSharing（Delta Sharing） | ingest の代替。重複・陳腐化を避けられるが性能はソース依存 |
| 検証済みサードパーティツール | partner connectors（Partner Connect） | 組織の既存ツールがある場合 |
| ローカルファイルを 1 回だけ | **Add data（ファイルアップロード UI）** → volume / テーブルに作成 | アドホック用途 |
| 上記で足りないソース | community / custom connectors、または notebook で JDBC / REST | 自前実装は Lakeflow Jobs でスケジュール |
- 公式の考え方: **「最も managed な層から始め、要件を満たさなければ一段下の層へ」**（managed connector → pipelines/streaming table（SQL・Spark API）→ 自前）。
- ingestion パターン: **batch**（毎回全量/範囲指定）、**incremental**（新しい分だけ。COPY INTO / Auto Loader / ST）、**streaming**（継続）。Auto Loader は `trigger(availableNow=True)` で「ストリーム API を使った増分バッチ」としても実行可能。

### 2.2 COPY INTO
```sql
CREATE TABLE IF NOT EXISTS main.bronze.orders;   -- target は事前に存在する Delta テーブルが必要（空のプレースホルダ + mergeSchema でスキーマ推論も可）
COPY INTO main.bronze.orders
FROM '/Volumes/main/landing/orders/'
FILEFORMAT = JSON
FORMAT_OPTIONS ('inferSchema' = 'true')
COPY_OPTIONS  ('mergeSchema' = 'true');
```
- **冪等・リトライ可能**: **ロード済みのファイルはスキップ**。**ファイルが後で変更/上書きされていてもスキップされる**。
- `COPY_OPTIONS ('force'='true')` で冪等性を無効化（再ロード→**重複の危険**）。`mergeSchema`（既定 false）でスキーマ進化。
- `VALIDATE`: **書き込まずに**パース/スキーマ/制約を検証（プレビュー）。`FILES = (...)`（最大 1000 件）と `PATTERN = 'glob'` は**併用不可**。
- 認可: ソースは **external location / volume の `READ FILES` / `READ VOLUME`**（UC 管理）。インラインの一時 credential も可。
- 同一テーブルへの COPY INTO の**並行実行は「別々のファイル集合」なら可**。ただし**性能向上目的の並行化は非推奨**（1 コマンドで複数ファイルの方が速い）。
- **ひっかけ**: COPY INTO は **SQL のバッチコマンド**（ストリーミングではない・Auto Loader のような checkpoint ディレクトリは使わない）。ロード済みファイルを記録して冪等性を担保する。

### 2.3 Auto Loader
```python
(spark.readStream.format("cloudFiles")
   .option("cloudFiles.format", "json")
   .option("cloudFiles.schemaLocation", "/Volumes/main/bronze/_chk/orders_schema")   # スキーマ推論・進化に必須
   .option("cloudFiles.inferColumnTypes", "true")                                    # 既定では JSON/CSV は全列 string
   .load("/Volumes/main/landing/orders/")
 .writeStream
   .option("checkpointLocation", "/Volumes/main/bronze/_chk/orders")                 # 進捗（RocksDB）を保存 → exactly-once
   .option("mergeSchema", "true")                                                    # 進化した新列を target に反映
   .trigger(availableNow=True)                                                       # 溜まった分を処理して終了（増分バッチ）
   .toTable("main.bronze.orders"))
```
```sql
-- SQL（DBSQL / pipeline）: streaming table + read_files が推奨形
CREATE OR REFRESH STREAMING TABLE main.bronze.orders
AS SELECT * FROM STREAM read_files('/Volumes/main/landing/orders/', format => 'json');
```
**ファイル検出モード**
| モード | 仕組み | メモ |
|---|---|---|
| **directory listing（既定）** | 入力ディレクトリを list して新規ファイル検出 | 追加権限不要で手軽 |
| **file notification** | クラウドの通知/キューを利用。**file events を有効化した external location での利用が推奨** | 大規模で高性能。listing を避ける |
- **モードは再起動を跨いで切替可能で、exactly-once は維持**される。**ファイル処理順は保証されない**（どちらのモードでも）。
- UC volume は directory listing（DBR 13.3 LTS+）または file events（DBR 14.3 LTS+）。Azure Blob（wasbs）は file events 非対応。

**スキーマ推論・進化**
- 推論: 最初の **50 GB または 1000 ファイル**（先に到達した方）をサンプルし、`schemaLocation/_schemas` に履歴保存。
- JSON / CSV / XML は**既定で全列 string**（`cloudFiles.inferColumnTypes=true` で型推論）。Parquet / Avro は埋め込み型。
- 型ヒント: `cloudFiles.schemaHints = "amount DECIMAL(10,2), tags MAP<STRING,STRING>"`。スキーマを**自分で渡した場合、ヒントは使われない**（ヒントは推論時のみ）。
- **`_rescued_data` 列**: スキーマに合わないデータ（列欠落・型不一致・大文字小文字不一致）を JSON で保持（欠損を落とさない）。

| `cloudFiles.schemaEvolutionMode` | 新列検出時の挙動 |
|---|---|
| **`addNewColumns`（スキーマ未指定時の既定）** | スキーマ更新後、**ストリームが `UnknownFieldException` で失敗** → **再起動すれば新スキーマで継続**（Lakeflow Jobs でリトライ設定を推奨）。既存列の型は変わらない |
| `addNewColumnsWithTypeWidening` | 上記＋ int→long 等の型拡張。非対応の型変化は rescued に |
| `rescue` | スキーマ不変・失敗しない。新列は `_rescued_data` へ |
| `failOnNewColumns` | 失敗し、スキーマ/ファイルを直すまで再開しない |
| `none`（**スキーマ指定時の既定**） | 進化なし・新列は無視（rescued 列を設定しない限り救済もされない） |
- **ひっかけ**: ① 既定は「**一度失敗してから**進化」。黙って継続はしない。② **スキーマを渡すと `addNewColumns` は使えない**（既定は `none`）。③ 1 つの target に複数ソースを入れる場合、**ソースごとに別の checkpoint** が必要。④ パーティション列（Hive 形式 `key=value`）は推論されるが、**後から増えたパーティション列は進化の対象外**（`cloudFiles.partitionColumns` で指定）。
- **pipeline 内の Auto Loader はスキーマ/checkpoint を自動管理**。単体ノートブックでは自分で指定。
- Auto Loader は **Structured Streaming のソース**（Delta テーブルではなくファイル用）。Kafka 等には使わない。

### 2.4 COPY INTO vs Auto Loader（最頻出の比較）
| 観点 | COPY INTO | Auto Loader |
|---|---|---|
| 実体 | SQL コマンド（バッチ） | Structured Streaming ソース `cloudFiles` / `read_files` |
| 規模 | 数千ファイル程度 | **数百万以上**まで想定 |
| 進捗管理 | テーブルが記録（ロード済みスキップ） | checkpoint（RocksDB）。pipeline では自動 |
| スキーマ進化 | `mergeSchema` | `schemaEvolutionMode` + `_rescued_data` ＋ ヒント |
| 実行形態 | 都度実行 | `availableNow` で増分バッチ／常時ストリーム |
| 再ロード | `force=true` | checkpoint を新規にして再処理 |
- 迷ったら **「大量・継続的・スキーマ変動あり」→ Auto Loader**、**「少量・単発/定期・SQL のみ」→ COPY INTO**。

### 2.5 Lakeflow Connect
- **managed connectors**: UI / API / SDK / CLI / **DABs** から作る、**フルマネージドな ingestion pipeline**。対象は SaaS（Salesforce, Workday, HubSpot, Jira 等）と DB（SQL Server, MySQL, PostgreSQL, Oracle 等。**CDC** を利用）。出力は **UC 管理の streaming table**。認証・CDC・エッジケース・API 保守・自動リトライ・自動スキーマ進化を肩代わり。
- 種類（docs の分類）: Database / SaaS / File（クラウドストレージ、Google Drive、SharePoint 等の構造化・**非構造化**ファイル）/ Streaming（Kafka, RabbitMQ 等）/ **Query-based**（CDC なしで DB を直接クエリ）/ Direct write（Zerobus Ingest API）。
- **standard connectors**: SQL/Spark API でカスタマイズする層（Auto Loader、streaming table、Kafka 等）。**Auto Loader は managed connector ではない**。
- **community connectors**（OSS・Databricks SLA なし）と **custom connectors**（自分の workspace で構築）。
- 統合: ガバナンスは **Unity Catalog**、スケジュールは **Lakeflow Jobs**、監視は pipeline UI。
- **ひっかけ**: 「CDC を自前実装せず DB を増分で複製」→ managed connector。「CDC 不可の DB を定期取得」→ query-based。「Kafka を細かく制御」→ standard（Structured Streaming）。

### 2.6 JDBC/ODBC・REST をノートブックで
```python
jdbc_df = (spark.read.format("jdbc")
   .option("url", "jdbc:postgresql://host:5432/db")
   .option("dbtable", "public.orders")
   .option("user", dbutils.secrets.get("my_scope", "pg_user"))        # 資格情報は secret から（コードに直書きしない）
   .option("password", dbutils.secrets.get("my_scope", "pg_pass"))
   .option("partitionColumn", "order_id").option("lowerBound", 1).option("upperBound", 10_000_000)
   .option("numPartitions", 8)                                         # 並列読み取り
   .load())
jdbc_df.write.mode("append").saveAsTable("main.bronze.orders_pg")
```
- **並列読み取りには `partitionColumn` + `lowerBound` + `upperBound` + `numPartitions` を一式**指定。未指定だと**単一接続・単一タスク**で遅い。`repartition()` は読み取り後なので**読み取りの並列化にならない**。`lowerBound/upperBound` は**フィルタではなくパーティション幅の決定用**。
- REST: ノートブックで `requests` → ページング → `spark.createDataFrame` → 書き込み（volume の raw JSON 保存 → Auto Loader の流れも多い）。**Lakeflow Jobs でスケジュール/リトライ**。トークンは secret scope（または UC secret）へ。
- JDBC は **増分ではなく毎回クエリ**（増分にするなら updated_at の watermark 条件などを自前実装）。

### 2.7 半構造化・非構造化データ
- JSON: Auto Loader は既定で全列 string（ネストも）。型付けは `schemaHints` / `inferColumnTypes`、または silver で `from_json` / struct 列アクセス（`col.field`）/ `explode`。
- `VARIANT` 型: 半構造化データを柔軟に保持（`parse_json`、`col:path::type` でアクセス）。
- 非構造化（画像・PDF 等）: `binaryFile` 形式、または volume に置いて path で参照。File connectors（SharePoint / Google Drive 等）も選択肢。
- ひっかけ: 「スキーマ不明で多段ネストの JSON」→ Auto Loader + `_rescued_data` / schema evolution。「列が増えたら失敗するのが困る」→ `rescue`、または失敗→自動再起動（Jobs）。

---

## 3. Working with Lakeflow Jobs（16%）

### 3.1 構造
- **Job** = 1 つ以上の **task** の DAG（有向非巡回グラフ）。task 間は **Depends on** で依存を定義。**独立した task は並列実行**される。
- Task 種別（試験ガイド記載）: **notebook / SQL（query・alert・dashboard 更新など）/ dashboard / pipeline（Spark Declarative Pipelines）**。ほか Python script・wheel・JAR・dbt・**Run Job（別 job を起動）**。
- 制御フロー用 task: **If/else condition**（分岐）・**For each**（ループ）。
- 情報の受け渡し: **job parameters**（`{{job.parameters.x}}`）、**task values**（`dbutils.jobs.taskValues.set/get`、参照は `{{tasks.<task_key>.values.<key>}}`）。
- **ひっかけ**: bundle の `variables` は**デプロイ時**の値、job parameters は**実行時**の値（bundle の variables を run で変えることはできない）。

### 3.2 依存条件（Run if）
| Run if | 条件 | 条件を満たさない時の task 状態 |
|---|---|---|
| **All succeeded（既定）** | すべての依存が成功 | **Upstream failed** |
| At least one succeeded | 1 つ以上成功 | Upstream failed |
| **None failed** | 失敗が無く、少なくとも 1 つ実行された | Upstream failed |
| **All done** | 依存が**成否に関わらず**すべて完了 | （常に実行） |
| At least one failed | 1 つ以上失敗 | **Excluded**（スキップ） |
| All failed | すべて失敗 | Excluded |
- **「成否に関わらず後片付けを走らせたい」→ All done。「失敗時の通知/補償処理だけ走らせたい」→ At least one failed。**
- `Excluded` の依存は**成功扱い**で評価される。全依存が Excluded ならその task も Excluded。`Upstream failed` / `Upstream canceled` は**失敗扱い**。
- **If/else condition**: 真偽式の結果で下流を分岐（例: `{{tasks.ingest.values.new_rows}} > 0` のときだけ変換を実行）。
- **For each**: 入力配列（手動指定 or 前 task が生成）の各要素に対し別 task を**ループ実行**（並列度 concurrency を指定可）。

### 3.3 リトライ・タイムアウト・同時実行
- **リトライは task 単位**: `max_retries`（0 = しない、-1 = 無制限。**既定は多くの構成でリトライなし**）、`min_retry_interval`（**失敗した run の開始から次の run まで**の間隔）、**`retry_on_timeout`（既定 false）**。
- **Timeout**: 超過すると状態は **Timed Out**。**timeout と retry を両方設定すると timeout は各試行に適用**。**Timed Out は retry_on_timeout=true でなければリトライされない**（max_retries を増やしても無駄）。
- **Maximum concurrent runs**: 既定 **1**。上限に達している間に起動された run は**スキップ**される。頻繁なスケジュール + 長時間処理で「run がスキップされる」原因。
- **Continuous**（常時）job: 常に 1 つの run を維持。連続失敗時は**指数バックオフ**で再試行。

### 3.4 トリガー（Exam Outline: scheduled / file arrival / table update）
| トリガー | 起動条件 | 向いている状況 | 注意点 |
|---|---|---|---|
| **Scheduled** | cron（Quartz）/ 周期 | 決まった時刻・SLA・データが定期的に揃う | データ未着でも走る（空振り・コスト） |
| **File arrival** | **UC external location または volume** に**新規ファイル**が到着 | 到着が不定期なファイルドロップ | 約 **1 分**ごとに確認（best effort）。**上書きでは起動しない**（新規ファイルのみ）。パスに**ワイルドカード不可**。**external table / catalog・schema の managed location を含むパスは不可**。**READ 権限＋job の CAN MANAGE** が必要。サブディレクトリも再帰監視 |
| **Table update** | 指定した **UC テーブル**が更新（`ANY_UPDATED` / `ALL_UPDATED`） | 上流チームのテーブル更新に連動 | テーブル名は `catalog.schema.table` |
| **Continuous** | 常時稼働 | 超低遅延のストリーミング | 常にコストが掛かる |
- File arrival / Table update の詳細オプション: **Minimum time between triggers**（クールダウン）と **Wait after last change**（バッチが揃うまで待つ debounce）。最小値は **60 秒**。
- **選び方**: 「データが予測可能に揃う」→ time-based。「到着が不定・上流に依存」→ **data-driven（file arrival / table update）**。ファイルは external location/volume → file arrival、**テーブル更新** → table update。
- file arrival で起動した job の中身は **Auto Loader（`availableNow`）** で処理する構成が定石（file events 有効化: `cloudFiles.useManagedFileEvents`）。
- **ひっかけ**: ① 「5 分ごとの cron でポーリング」は空振り・コスト増で**不適**。② 「テーブルの保存先パスに file arrival」は**不可**（table update を使う）。③ 同じファイル名での上書きは**トリガーされない**。

### 3.5 失敗時の運用: Repair run
- **Repair run**: 失敗/キャンセルされた **task と、それに依存してスキップされた task だけ**を再実行。**成功済み task は再実行しない**（時間・コスト節約）。
- **複数 task の job のみ**対象（単一 task job は Run now で再実行）。再実行は**現在の job/task 設定**で行われ、repair 時にパラメータを上書き可能。共有 job cluster は **新しい job cluster（例 `my_job_cluster_v1`）**で再実行。
- **task は最初から再実行**され、冪等性は保証されない → append 途中で失敗した task の repair は**重複の危険**（overwrite / MERGE で冪等に設計）。
- Runs タブの **matrix view** で task ごとの成否・所要時間の履歴を把握（Troubleshooting でも使う）。

### 3.6 compute と通知
- 定期 job は **serverless（既定の第一推奨）または job cluster**。複数 task で **job cluster を共有**して起動オーバーヘッドを削減。all-purpose の常用は避ける。
- 通知（失敗/開始/成功/duration 超過）は job / task レベルで email・Slack・webhook 等に設定可能。file arrival trigger の評価失敗も job 失敗通知で受け取れる。

---

## 4. Governance and Security（15%）

### 4.1 Unity Catalog の権限モデル（最頻出）
- 階層: **metastore → catalog → schema → table / view / volume / function / model**。権限は**下位に継承**（catalog や schema への付与は**現在および将来**の子オブジェクトに効く）。
- **テーブルを SELECT するには 3 点セット**: そのテーブルへの **`SELECT`** ＋ 親 schema の **`USE SCHEMA`** ＋ 親 catalog の **`USE CATALOG`**。USE 系は「アクセスの前提」であって、**それ自体ではデータにアクセスできない**。
- `MODIFY`（INSERT/UPDATE/DELETE）も **SELECT が必要**。テーブル作成は schema の `CREATE TABLE`（＋ USE CATALOG / USE SCHEMA）。volume は `READ VOLUME` / `WRITE VOLUME`。MV の手動 refresh は `REFRESH`。
- `BROWSE`: catalog に付与。**データには触れず**、存在・メタデータの閲覧とアクセス申請ができる（USE CATALOG/SCHEMA 不要）。
- **`ALL PRIVILEGES` には `MANAGE` / `READ METADATA` / `EXTERNAL USE SCHEMA` / `EXTERNAL USE LOCATION` が含まれない**。
- **所有者（owner）と `MANAGE`**: `MANAGE` は権限付与・所有権移転・削除ができるが、**データへの権限は別途付与が必要**（自分に付与は可能）。
```sql
GRANT USE CATALOG ON CATALOG prod TO `analysts`;
GRANT USE SCHEMA  ON SCHEMA  prod.sales TO `analysts`;
GRANT SELECT      ON TABLE   prod.sales.orders TO `analysts`;      -- 付与先は user / group / service principal
GRANT SELECT      ON SCHEMA  prod.sales TO `analysts`;             -- 現在＋将来の table/view に継承
REVOKE SELECT     ON SCHEMA  prod.sales FROM `analysts`;           -- 付与した階層で REVOKE
SHOW GRANTS ON TABLE prod.sales.orders;
```
**ひっかけポイント**
- **`DENY`**: Exam Outline は GRANT / REVOKE / DENY に言及しているが、**SQL の `DENY` 文は Unity Catalog では未サポート**（docs: "not supported by Unity Catalog"、`hive_metastore` のレガシー用）。UC での明示的拒否は **ABAC DENY policy（Beta、対象権限は `MANAGE ACCESS CONTROL` のみ）**。**列やテーブルへの SELECT を DENY する選択肢は UC では「誤り」**と判断（公式サンプル Q7 でも DENY は不正解）。ただし選択肢の文脈（レガシー hive_metastore）には注意。
- **継承された権限は、子オブジェクトで REVOKE しても消えない**（付与した親階層で取り消す）。
- 付与先に group を使うのが推奨（user 個別付与は運用が重い）。account-level group を使う。
- 外部ストレージへの直接アクセスは **external location + storage credential**。`READ FILES` / `WRITE FILES`（**WRITE FILES は READ FILES も必要**）、`CREATE EXTERNAL TABLE` / `CREATE EXTERNAL VOLUME` で作成可否を制御。**直接パス読み取りより volume + `READ VOLUME` を推奨**。

### 4.2 managed table vs external table
| 観点 | managed table | external table |
|---|---|---|
| データ置き場 | UC 管理の managed location（metastore/catalog/schema 階層で指定、下位優先） | 自分で指定した `LOCATION`（**external location の配下**） |
| `DROP TABLE` | メタデータ削除＋データも削除（**既定 7 日の復旧期間後**。`UNDROP TABLE` 可） | **メタデータのみ削除。ファイルは残る** |
| 作成権限 | schema の `CREATE TABLE` | `CREATE TABLE` ＋ external location の **`CREATE EXTERNAL TABLE`** |
| メンテ | **predictive optimization の対象**、新規テーブルの既定・推奨 | 自分で OPTIMIZE / VACUUM |
| 形式 | Delta（または Iceberg） | Delta ほか |
```sql
CREATE TABLE prod.sales.ext_orders LOCATION 's3://bucket/orders/';   -- external（LOCATION 指定）
ALTER TABLE prod.sales.ext_orders SET MANAGED;                        -- external → managed 変換
ALTER TABLE prod.sales.ext_orders UNSET MANAGED;                      -- 変換後 14 日以内ならロールバック
```
- **external → managed**: `ALTER TABLE ... SET MANAGED`（**`MOVE`/`COPY` は付けない** — それは foreign table 用）。**Delta 形式・所有者・DBR 17.3 LTS 以上または serverless** が条件。**名前・設定・権限・履歴を保持**し、読み書きのダウンタイムは最小。変換後はストリームの**再起動が必要**。旧 external の元データは **14 日**保持。
- **ロールバック**: `UNSET MANAGED`（**14 日以内**）。**managed を DROP する前に実行**（しないとデータ損失の恐れ）。ロールバック後 **7 日**で managed 側データが削除。
- 変換の代替は CTAS（ただし推奨は SET MANAGED）。

### 4.3 Volumes（非構造化・ファイル）
- **volume** = UC 管理のファイル置き場。パスは **`/Volumes/<catalog>/<schema>/<volume>/<path>`**。managed volume / external volume（external location 配下）。
- 権限は **`READ VOLUME` / `WRITE VOLUME`**（＋ USE CATALOG / USE SCHEMA）、作成は **`CREATE VOLUME`**（external は `CREATE EXTERNAL VOLUME`）。
- ingest の着地点（Auto Loader / COPY INTO / file arrival trigger）に最適。**DBFS マウントより volume** が現在の推奨。

### 4.4 行レベルセキュリティ・列マスク
```sql
-- 列マスク: 値を返す SQL UDF を列に紐付け（戻り値の型は列に一致/キャスト可）
CREATE FUNCTION prod.hr.mask_ssn(ssn STRING)
RETURN CASE WHEN is_account_group_member('hr') THEN ssn ELSE '***-**-****' END;
ALTER TABLE prod.hr.employees ALTER COLUMN ssn SET MASK prod.hr.mask_ssn;

-- 行フィルタ: boolean を返す UDF をテーブルに紐付け（FALSE の行は見えない）
CREATE FUNCTION prod.sales.region_filter(region STRING)
RETURN is_account_group_member('admins') OR region = 'APAC';
ALTER TABLE prod.sales.orders SET ROW FILTER prod.sales.region_filter ON (region);
```
- **列マスク = `ALTER COLUMN ... SET MASK`、行フィルタ = `ALTER TABLE ... SET ROW FILTER ... ON (列)`**。取り違え注意。列ごとに mask は 1 つ。
- グループ判定は **`is_account_group_member('group')`**（account-level group）。
- **テーブルレベルの row filter / column mask は view には設定できない** → view で制御したいなら **dynamic view**（`CASE WHEN is_account_group_member(...)`）。
- 制限: table-level の row filter/mask が付いたテーブルは **time travel 不可・deep/shallow clone 不可・Delta Sharing で共有不可**、`MERGE` に条件あり。性能のため UDF は単純に（SQL UDF 推奨、サブクエリ回避）。
- **ABAC（attribute-based access control）**: **governed tag** を条件にした**ポリシー**を **catalog / schema（/table）に紐付け**、タグが付いたテーブル・列に**自動適用**。**row filter policy / column mask policy**、GRANT policy、DENY policy（Beta）。`CREATE POLICY` で作成。
  - **多数のテーブルに一貫したマスク/フィルタを自動適用したい → ABAC（公式推奨）**。table owner は ABAC ポリシーを上書き・削除できない。
  - 1 テーブル固有のロジック → table-level row filter / column mask。
  - **タグを付けるだけでは何も保護されない**（対応する ABAC ポリシーが必要）。

### 4.5 Delta Sharing（= OpenSharing）・lineage・その他
- **Delta Sharing**: 組織間でデータを**コピーせず**共有する open protocol。docs では **OpenSharing** 名称に移行（既存クライアントは互換）。試験では Delta Sharing 表記も OpenSharing 表記も出うる。
```sql
CREATE SHARE sales_share;
ALTER SHARE sales_share ADD TABLE prod.sales.orders;
CREATE RECIPIENT partner_x;
GRANT SELECT ON SHARE sales_share TO RECIPIENT partner_x;
```
  - provider 側: `CREATE SHARE` / `CREATE RECIPIENT` / `SET SHARE PERMISSION` / `USE SHARE`。recipient は read-only で、share を catalog として mount（`CREATE CATALOG` ＋ `USE PROVIDER`）。
- **Lineage**: UC が**自動取得**（table / **column** レベル）。notebook・job・dashboard・SQL によるクエリが対象。Catalog Explorer の Lineage タブで可視化、`system.access.table_lineage` / `column_lineage`（保持 365 日）で照会。**UC 外（Hive metastore 等）は対象外**。
- **監査**: `system.access.audit`。コスト: `system.billing.usage`。
- **Lakehouse Federation**: 外部 DB（foreign catalog）をコピーせずクエリ。`CREATE CONNECTION` / `USE CONNECTION`。foreign table は read-only。

---

## 5. Implementing CI/CD（10%）

### 5.1 Git folders（旧 Repos）での開発フロー
1. Workspace で **Create → Git folder**（リポジトリ URL・provider を指定）。
2. Git ダイアログ（ノートブックのブランチボタン）で **Create branch**（base ブランチを選択）→ feature ブランチへ切替。
3. 編集 → コミットメッセージを書いて **Commit & Push**。他者の変更は **Pull**。
4. **Pull request は Git プロバイダー側で作成してレビュー・マージ**（デフォルトブランチへの直 push が禁止されている場合は feature ブランチを push して PR）。マージ後、本番用 Git folder で Pull。
- **ひっかけ**: ブランチ切替は Git folder の branch ドロップダウン（uncommitted な変更に注意）。**.dbc の export/import や workspace フォルダのコピーはバージョン管理ではない**。レビュー・マージは Databricks 内ではなく Git プロバイダー。

### 5.2 Declarative Automation Bundles（旧 Databricks Asset Bundles / DABs）
- **インフラ・ジョブ・パイプラインを YAML（`databricks.yml`）でコード化**し、Git 管理して dev/test/prod に**同じコードベースを昇格**。ルートに `databricks.yml` が**ちょうど 1 つ**。
- 管理できる resources: **jobs / pipelines**（Lakeflow Jobs・Spark Declarative Pipelines）、dashboards、clusters、sql_warehouses、schemas・volumes、model serving、apps など。
```yaml
bundle:
  name: orders_etl

variables:
  catalog:
    description: target catalog
    default: dev_catalog

include:
  - resources/*.yml          # 別ファイルへ分割可能

resources:
  jobs:
    orders_job:
      name: orders_job
      tasks:
        - task_key: ingest
          notebook_task:
            notebook_path: ../src/ingest.py    # YAML からの相対パス
            base_parameters:
              catalog: ${var.catalog}          # 変数参照は ${var.<name>}

targets:
  dev:
    mode: development        # [dev <user>] 接頭辞・schedule/trigger 停止・同時実行許可
    default: true
    workspace:
      host: https://dev-workspace.cloud.databricks.com
  prod:
    mode: production         # git branch 検証など。service principal 推奨
    workspace:
      host: https://prod-workspace.cloud.databricks.com
    variables:
      catalog: prod_catalog
    run_as:
      service_principal_name: "<service-principal-application-id>"
```
- **target ごとの上書き**: `targets.<name>` 配下の設定（resources / variables / workspace など）が**トップレベル設定を上書き（マージ）**。未上書きの設定はトップレベルを継承。`default: true` の target は **ちょうど 1 つ**だけ。
- **変数（variables）の値の優先順位（高 → 低）**: ① `--var="name=value"` ② `BUNDLE_VAR_<name>` 環境変数 ③ `.databricks/bundle/<target>/variable-overrides.json` ④ `targets.<t>.variables` ⑤ トップレベル `default`。参照は `${var.name}`。**bundle 変数は deploy 時に解決**。型は既定 string（複雑型は `type: complex`）。`lookup` で名前から ID（cluster, warehouse 等）を解決可能。
- **秘密情報を YAML/コードに書かない**: `variables` ＋ CI の secret から **`BUNDLE_VAR_<name>`** で注入（公式サンプル Q6）。Spark 実行時は secret scope（`dbutils.secrets.get`）。`databricks bundle encrypt` で文字列を「難読化して Git に置く」は公式サンプルでも不正解の選択肢。
- **deployment mode**:
  - **development**: リソース名に `[dev <short_name>]` 接頭辞、job/pipeline に `dev` タグ、**schedule/trigger を一時停止**、**同時実行を許可**、deployment lock 無効、pipeline は development: true。
  - **production**: pipeline が `development: false` であることを検証、**Git ブランチが target の `git.branch` と一致するか検証**（`--force` で回避）、`run_as`/`permissions` の明示を要求。**本番は service principal で実行**が推奨。

### 5.3 Databricks CLI（bundle コマンド）
| コマンド | 役割 |
|---|---|
| `databricks bundle init` | テンプレートから bundle を作成 |
| `databricks bundle validate [-t target]` | 設定の構文・スキーマ検証（`--output json` で解決後の値を確認） |
| `databricks bundle deploy -t <target>` | ワークスペースにコード・リソースを**デプロイ**（実行はしない） |
| `databricks bundle run -t <target> <resource_key>` | **デプロイ済み**の job / pipeline を実行 |
| `databricks bundle summary` | デプロイ済みリソースの概要 |
| `databricks bundle generate` | 既存 job 等から bundle 設定を生成 |
| `databricks bundle destroy -t <target>` | デプロイしたリソースを削除 |
- **典型的な CI/CD**: PR で `validate`（＋テスト）→ test へ `deploy` → `run` → main マージ後に prod へ `deploy`。順序は **validate → deploy → run**（run は deploy 済みが前提）。
- CI での認証: **service principal の OAuth（M2M）**。環境変数 `DATABRICKS_HOST` / `DATABRICKS_CLIENT_ID` / `DATABRICKS_CLIENT_SECRET`、または CLI profile。
- **REST API / SDK**: Jobs API の `run-now`・`runs/repair` 等でも操作可能（外部オーケストレーターや CI から呼び出し）。bundle が「宣言的な IaC」、REST/CLI は「命令的操作」。
- **ひっかけ**: ① `deploy` は job を**実行しない**。② `run` で bundle 変数の値は変えられない（job parameters を使う）。③ prod を dev mode でデプロイしない。④ 環境差分は**ノートブック内の if 分岐ではなく targets / variables**で表現。

---

## 6. Troubleshooting, Monitoring, and Optimization（10%）

### 6.1 Job の監視（Lakeflow Jobs UI）
- **Runs タブ**: 実行履歴と **matrix view**（task × run の成否・所要時間）。現在の所要時間を**過去のベースライン**と比較して劣化（例: 20 分 → 55 分）を検知。
- **DAG（task graph）**で**上流の失敗/ブロッカー**を特定。task の状態: Succeeded / Failed / **Timed Out** / **Upstream failed**（依存失敗）/ **Excluded**（Run if 不成立）/ Skipped / Canceled。
- 指標: 実行時間の推移、**失敗率**、キュー待ち（max concurrent runs によるスキップ）。通知（失敗・duration 超過）で運用を自動化。
- **長期傾向・横断分析**は system tables: `system.lakeflow.job_run_timeline`（run の開始/終了・結果・所要時間）ほか `system.lakeflow.*`、コスト `system.billing.usage`、監査 `system.access.audit`、リネージ `system.access.table_lineage`。保持は通常 365 日。
- 失敗対応: 原因（データ品質・設定・リソース不足・上流障害）を特定 → 修正 → **Repair run**（3.5 参照）。concurrent run 超過は待つか上限を変更。

### 6.2 Spark UI でボトルネックを読む（stage レベル）
| 症状（Stages タブ / Task summary） | 原因 | 対処 |
|---|---|---|
| **Max が Median より桁違いに大きい**（shuffle read/duration）。1 task だけ遅い | **data skew**（特定キーに偏り） | join の skew → **AQE skew join**（既定 on）。**groupBy 集計の skew は AQE では救えない → salting**（キーに乱数 suffix → 2 段階集計）。broadcast できるなら broadcast |
| 全 task が大きい **Spill (Memory/Disk)** | パーティションがメモリに収まらない | `spark.sql.shuffle.partitions` を**増やす**（小パーティション化）／メモリの大きい worker／データ削減 |
| **Shuffle Read/Write が巨大**・stage 間で重い | wide transformation（join / groupBy / distinct）の多用 | 小テーブルは **broadcast join**、不要列・行を早く落とす（filter pushdown）、事前集約 |
| 小さな task が大量・オーバーヘッド大 | partition 過多／小ファイル多数 | partition 数を減らす（AQE coalesce）、`OPTIMIZE` で小ファイル統合 |
| GC time が長い | メモリ逼迫・巨大オブジェクト | メモリ増・データ構造見直し |
- **ひっかけ**: 「executor を増やす」は skew の 1 task には**無効**。「shuffle partitions を**減らす**」は spill / skew を**悪化**させがち。「AQE が既定で on だから skew は常に解決」は誤り（**join のみ**）。
- **Query profile**（SQL warehouse / DBSQL）: クエリの operator 別時間・行数・spill・読み取りファイル数/プルーニングを確認。遅い operator を特定する入口。
- 設定を変えたら**前後を再計測**（Spark UI / query profile / job 履歴）。

### 6.3 Liquid clustering と predictive optimization
- **Liquid clustering**: `CLUSTER BY (col, ...)` でデータレイアウトを最適化。**partitioning と `ZORDER` を置き換える**。**新規テーブルは liquid clustering が推奨**。
  - **partition / ZORDER とは併用不可**。キーは**最大 4 つ**、クエリでよく使うフィルタ列を選ぶ。
  - **クラスタリングキーは後から変更可能（既存データの書き換え不要）**: `ALTER TABLE t CLUSTER BY (a, b)`。**既存データに反映するには `OPTIMIZE`**（再クラスタは `OPTIMIZE t FULL`）。解除は `CLUSTER BY NONE`。
  - **`CLUSTER BY AUTO`（automatic liquid clustering）**: **UC managed table ＋ predictive optimization** が前提。ワークロードに応じてキーを自動選択・変更。
  - 向いている: 高カーディナリティ列でのフィルタ、skew、急成長テーブル、同時書き込み、アクセスパターンが変わるテーブル。
  - クラスタリング実行は `OPTIMIZE`（増分）。書き込み時クラスタリングは一定サイズ以上のトランザクションのみ。
- **Predictive optimization**: **UC managed table** に対し **`OPTIMIZE` / `VACUUM` / `ANALYZE`** を自動実行（統計も自動収集）。2024-11-11 以降のアカウントは既定で有効（既存アカウントも段階的に有効化）。**ZORDER は実行しない**。external table は対象外。**predictive optimization 有効時は定期 OPTIMIZE ジョブを無効化推奨**。
- 手動のメンテ: `OPTIMIZE`（小ファイル統合）、`VACUUM`（既定保持 7 日。保持短縮は time travel を壊す）。

### 6.4 クラスタ起動失敗・ライブラリ競合・OOM（一般的な診断指針）
- **起動失敗**: クラウド側の **quota / 容量不足（インスタンスタイプ枯渇）**、ネットワーク/IAM/instance profile・credential の設定不備、**init script の失敗**、サポート外の Runtime / Spark config。→ cluster の event log / 失敗メッセージを確認し、インスタンスタイプ変更・quota 緩和・init script 修正・serverless 化を検討。
- **ライブラリ競合**: `ImportError` / `ModuleNotFoundError` / `NoSuchMethodError` など。**Runtime 同梱ライブラリとのバージョン衝突**、cluster ライブラリ vs notebook-scoped（`%pip`）の食い違い。→ バージョン固定、**notebook-scoped `%pip` で隔離**、cluster 全体のライブラリを減らす、`dbutils.library.restartPython()`。
- **OOM**:
  - **driver OOM**: `collect()` / `toPandas()` / 大きな broadcast / 巨大な結果取得。**worker を増やしても直らない** → collect を避ける・集計/limit してから取得・driver を大きく。
  - **executor OOM / 大量 spill**: skew、巨大パーティション、`shuffle.partitions` が少ない。→ partition 増、skew 対策、メモリ最適化インスタンス、`spark.executor.memory`。

---

## 7. Databricks Intelligence Platform（6%）

### 7.1 覚えること
- **アーキテクチャ**: control plane（Databricks アカウント内: UI・Jobs スケジューラ等）と compute plane。**classic compute はお客様のクラウドアカウント内**、**serverless compute は Databricks 側アカウント内**で動く。
- **Delta Lake**: ACID トランザクション、**time travel**（`VERSION AS OF` / `TIMESTAMP AS OF`）、`DESCRIBE HISTORY`、`RESTORE TABLE`、スキーマ強制/進化。`VACUUM` は参照されない古いファイルを削除（既定の保持 7 日 = `delta.deletedFileRetentionDuration`）。
- **Unity Catalog (UC)**: 3 階層名前空間 `catalog.schema.table`。metastore → catalog → schema → table / view / volume / function / model。アクセス制御・lineage・監査を一元化。
- **Delta + UC の組み合わせ**で「ロールバック（time travel）＋監査・lineage＋ AI/BI の単一ソース」を満たす（公式サンプル Q2 の論点）。

### 7.2 Compute の選び方（出題されやすい）

| 用途 | 向いている compute | ポイント |
|---|---|---|
| 本番の定期 ETL / Jobs | **Jobs compute（job cluster）または serverless compute for jobs** | 実行ごとに起動・終了。all-purpose より安価。docs は自動化ジョブに serverless を第一推奨 |
| アドホック SQL・BI・同時多数ユーザー | **SQL warehouse（serverless 推奨）** | 同時実行・autoscaling・高速起動。SQL ワークロードで最もコスト効率が良い |
| 対話的な開発・探索 | all-purpose cluster / serverless notebook | 共有で常時起動しがち → コスト高。**本番ジョブには使わない** |
| 軽い開発・検証 | single-node cluster | 同時多数ユーザー向けではない |

- **serverless**: 課金は実際に使った分（アイドルの起動時間を払わない）、起動が速い、自動スケール。classic は細かい設定（独自ライブラリ/init script/特殊インスタンス）が必要な場合。
- **ひっかけ**: 「複数アナリストの同時 SQL」＝ SQL warehouse。「ジョブ用 cluster を all-purpose にして常時起動」は典型的な不正解。

### 7.3 Delta 運用の基本コマンド
```sql
DESCRIBE HISTORY main.sales.orders;
SELECT * FROM main.sales.orders VERSION AS OF 12;
RESTORE TABLE main.sales.orders TO VERSION AS OF 12;   -- 悪い ingest の巻き戻し
OPTIMIZE main.sales.orders;                             -- 小ファイル統合 / liquid clustering のクラスタリング実行
VACUUM main.sales.orders;                               -- 既定 7 日より古い未参照ファイルを削除
```
- **ひっかけ**: `VACUUM ... RETAIN 0 HOURS` は time travel / RESTORE の基盤ファイルを消す。巻き戻しの手段ではない。
- **ひっかけ**: UC **managed table** は DROP 後、既定 **7 日**の復旧期間を経てデータ削除（その間は `UNDROP TABLE` 可）。external table は DROP してもファイルは残る。

---

## 8. 公式サンプル問題（Exam Guide 掲載 10 問）の要点

（実物の PDF も一度解いておくと問題文のスタイル＝長めのシナリオ型・選択肢が似通う、に慣れます）

| # | 論点 | 正解の要点 |
|---|---|---|
| 1 | Spark UI の skew（groupBy で 1 タスクだけ Max shuffle read が巨大） | **D: salt key を足す**。AQE の skew 対策は **join のみ**で groupBy 集計は救わない。executor 増やす/shuffle partitions を減らすは逆効果 |
| 2 | ロールバック＋監査＋AI/BI 単一ソース | **B: Delta（ACID/time travel）＋ Unity Catalog** |
| 3 | audit log の配信（顧客 S3） | **A: JSON、通常 15 分以内、後続配信で既存ファイルが上書きされ得る** → ingest は上書きに耐える設計 |
| 4 | 多数のアナリストのアドホック SQL | **C: serverless SQL warehouse（autoscaling）** |
| 5 | ETL のデプロイ・バージョン管理・オーケストレーション | **D: Declarative Automation Bundles（DABs）を Git で管理し CI/CD で昇格** |
| 6 | bundle で DB パスワードを YAML/ノートに書かない | **A: `variables` を定義し、`BUNDLE_VAR_<name>` 環境変数で注入** |
| 7 | finance_team だけ credit_card_number を見せる | **C: column mask 関数 + `is_account_group_member('finance_team')`**。列への DENY は不可 |
| 8 | external → managed 変換の取り消し | **A: `ALTER TABLE ... UNSET MANAGED`**（変換後 **14 日**以内。ロールバック後 7 日でmanaged側データ削除） |
| 9 | task が Timed Out（45 分で打ち切り、最大 60 分かかる） | **B: task の timeout（実行時間のしきい値）を引き上げる** |
| 10 | 不定期にファイルが届く外部ストレージ | **B: file arrival trigger**（新規ファイル時のみ起動、アイドル時は計算コストなし） |

---

## 9. 模擬試験（30 問・単一選択・目安 40 分）

> 解答は**セクション 10**。見ずに解くこと。各問に配点ドメインを併記。（Q1–2 Platform / Q3–8 Ingestion / Q9–15 Transformation / Q16–20 Jobs / Q21–24 Governance / Q25–27 CI/CD / Q28–30 Troubleshooting）

**Q1.（Platform・易）** Unity Catalog の managed Delta テーブルに、10 分前に誤ったデータを書き込む ingest が走ってしまった。テーブルを直前の正しい状態に戻す最も適切な方法はどれか。
- A. `VACUUM main.sales.orders RETAIN 0 HOURS` を実行する
- B. `DESCRIBE HISTORY` で正しいバージョンを確認し、`RESTORE TABLE main.sales.orders TO VERSION AS OF <n>` を実行する
- C. テーブルを `DROP` し、CSV バックアップから手作業で再作成する
- D. `OPTIMIZE main.sales.orders` を実行して古い状態に戻す

**Q2.（Platform）** 毎晩 1 回スケジュール実行される本番 ETL（notebook task 3 つ）がある。対話的な利用はなく、コストを抑えつつクラスタの手動管理を避けたい。最も適切な compute はどれか。
- A. 全員で共有する all-purpose cluster を auto-termination 無効で常時起動する
- B. Pro SQL warehouse を常時起動し、ノートブックから接続する
- C. 開発者ごとに single-node all-purpose cluster を作り、task ごとに割り当てる
- D. serverless compute for jobs（または実行ごとに作成・終了される job cluster）を使う

**Q3.（Ingestion・易）** S3 のランディング領域に JSON ファイルが継続的に追加され、累計は数百万ファイルに達する。ときどき新しい列が増える。新規ファイルだけを exactly-once で bronze テーブルに取り込み、スキーマ変化も扱いたい。最適な方法はどれか。
- A. `cloudFiles` 形式の Auto Loader（`cloudFiles.schemaLocation` と checkpoint を指定）
- B. 毎回 `COPY INTO ... COPY_OPTIONS ('force' = 'true')` を実行する
- C. 毎回 `spark.read.json` で全ファイルを読み込み、`overwrite` で書き込む
- D. JDBC で読み込み、`append` する

**Q4.（Ingestion）** ロード済みのファイル `orders_0101.json` が、同じパスのまま**修正済みの内容で上書き**された。既定のオプションで同じ `COPY INTO` を再実行すると、どうなるか。
- A. 修正後のファイルが再度読み込まれ、重複行が追加される
- B. `orders_0101.json` はロード済みとしてスキップされ、修正内容は取り込まれない
- C. 変更を検出してエラーで失敗する
- D. 差分の行だけが取り込まれる

**Q5.（Ingestion）** Auto Loader（`cloudFiles.format = json`、`cloudFiles.schemaLocation` 指定、スキーマの明示なし、`cloudFiles.schemaEvolutionMode` 未設定）のストリーム稼働中に、新しい JSON ファイルに既存スキーマにない列 `coupon` が現れた。何が起きるか。
- A. 新列は無視され、ストリームは継続する
- B. 新列は `_rescued_data` に入り、ストリームは継続する
- C. スキーマ情報が更新された後、ストリームが `UnknownFieldException` で失敗する。再起動すると新列を含むスキーマで処理を再開する
- D. ストリームは停止せず、新しい列が自動的に取り込まれ続ける

**Q6.（Ingestion）** Salesforce のオブジェクトを Unity Catalog のテーブルに増分で継続複製したい。独自コードの保守（認証、API 変更対応、スキーマ進化）を最小にしたい。最適な選択肢はどれか。
- A. Salesforce から CSV を手動エクスポートし、Auto Loader で取り込む
- B. Lakeflow Connect の managed connector（Salesforce）で ingestion pipeline を作成する
- C. `COPY INTO` で Salesforce API を直接読み込む
- D. ノートブックの JDBC 読み取りを Lakeflow Jobs で毎時実行する

**Q7.（Ingestion）** Auto Loader のファイル検出モードについて、正しい記述はどれか。
- A. 既定は file notification モードで、directory listing モードは非推奨のため使用できない
- B. モードを切り替えると exactly-once 保証が失われるため、新しい checkpoint が必須である
- C. file notification モードでは、ファイルが到着順に必ず処理される
- D. 既定は directory listing モードで、ほとんどのワークロードには file events を使う file notification モードが推奨される

**Q8.（Ingestion・難）** ノートブックで Postgres の大きなテーブルを `spark.read.format("jdbc")` で読み込んでいるが、1 つの task だけが動き非常に遅い。読み取りを並列化する正しい方法はどれか。
- A. `partitionColumn`、`lowerBound`、`upperBound`、`numPartitions` を指定する
- B. 読み込み後に `.repartition(100)` を呼ぶ
- C. `spark.sql.shuffle.partitions` を 2000 にする
- D. `fetchsize` を 1 に設定する

**Q9.（Transformation・易）** `df1` は列 `(id, name)`、`df2` は列 `(name, id)` の順で、同じ意味の列を持つ。重複は保持したまま、**列名で対応付けて**縦に結合したい。正しいものはどれか。
- A. `df1.union(df2)`
- B. `df1.unionAll(df2)`
- C. `df1.unionByName(df2)`
- D. `df1.join(df2, "id")`

**Q10.（Transformation）** `customers` に同じ `customer_id` の行が複数あり、`updated_ts` が異なる。各 `customer_id` について**最新の 1 行（全列）**を取得する SQL はどれか。
- A. `SELECT DISTINCT * FROM customers`
- B. 下記
  ```sql
  SELECT * FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY customer_id ORDER BY updated_ts DESC) AS rn
    FROM customers) t
  WHERE rn = 1
  ```
- C. `SELECT customer_id, MAX(updated_ts) FROM customers GROUP BY customer_id`
- D. `SELECT * FROM customers GROUP BY customer_id`

**Q11.（Transformation）** 数十 TB の fact テーブルと数 MB の dim テーブルを join するジョブで、sort-merge join の shuffle がボトルネックになっている。最も適切な改善はどれか。
- A. `fact.join(F.broadcast(dim), "dim_id")`
- B. `F.broadcast(fact)` で fact 側をブロードキャストする
- C. `fact.crossJoin(dim)` に書き換える
- D. `spark.sql.autoBroadcastJoinThreshold` を `-1` に設定する

**Q12.（Transformation）** `orders.items` は `ARRAY<STRING>` で、空配列や NULL の注文もある。**すべての注文を残しつつ**、1 要素 1 行に展開したい。正しい SQL はどれか。
- A. `SELECT order_id, explode(items) AS item FROM orders`
- B. `SELECT order_id, flatten(items) AS item FROM orders`
- C. `SELECT order_id, array_join(items, ',') AS item FROM orders`
- D. `SELECT order_id, explode_outer(items) AS item FROM orders`

**Q13.（Transformation）** BI ダッシュボード向けに、`silver_orders` と**後から更新され得る**顧客ディメンションを join して集計した gold データを作る。結果は事前計算され、ディメンションが変更されても常に正しい値で、スケジュールで更新される必要がある。最も適切なものはどれか。
- A. 顧客ディメンションと stream-static join する streaming table
- B. 通常の view
- C. materialized view
- D. `CREATE TABLE AS SELECT` で一度だけ作成した Delta テーブル

**Q14.（Transformation）** pipeline の silver streaming table で、`order_id IS NULL` の行は**テーブルに書き込まず**、pipeline は継続し、違反件数はメトリクスで確認したい。正しい定義はどれか。
- A. `CONSTRAINT valid_id EXPECT (order_id IS NOT NULL)`
- B. `CONSTRAINT valid_id EXPECT (order_id IS NOT NULL) ON VIOLATION DROP ROW`
- C. `CONSTRAINT valid_id EXPECT (order_id IS NOT NULL) ON VIOLATION FAIL UPDATE`
- D. `CONSTRAINT valid_id EXPECT (order_id IS NOT NULL) ON VIOLATION QUARANTINE ROW`

**Q15.（Transformation・難）** CDC フィード `cdc_raw`（列: `id`, `name`, `op` = 'INSERT'/'UPDATE'/'DELETE', `seq`）があり、到着順は乱れる。pipeline で target に**最新状態だけ**を保持し、`op = 'DELETE'` の行は target から削除したい。正しい定義はどれか。
- A.
  ```sql
  CREATE OR REFRESH STREAMING TABLE customers
  AS SELECT id, name FROM STREAM(cdc_raw) WHERE op <> 'DELETE';
  ```
- B.
  ```sql
  CREATE OR REFRESH STREAMING TABLE customers;
  CREATE FLOW f AS AUTO CDC INTO customers FROM STREAM(cdc_raw)
  KEYS (id) APPLY AS DELETE WHEN op = 'DELETE' SEQUENCE BY seq
  COLUMNS * EXCEPT (op, seq) STORED AS SCD TYPE 2;
  ```
- C.
  ```sql
  CREATE OR REFRESH STREAMING TABLE customers;
  CREATE FLOW f AS AUTO CDC INTO customers FROM STREAM(cdc_raw)
  KEYS (id) APPLY AS DELETE WHEN op = 'DELETE' SEQUENCE BY seq
  COLUMNS * EXCEPT (op, seq) STORED AS SCD TYPE 1;
  ```
- D.
  ```sql
  CREATE MATERIALIZED VIEW customers AS SELECT * FROM cdc_raw;
  ```

**Q16.（Jobs・易）** `load_data` task の後に `cleanup`（一時ファイル削除）task を置く。`load_data` が**成功・失敗のどちらでも** `cleanup` を実行したい。`cleanup` の Run if はどれか。
- A. All done
- B. All succeeded
- C. At least one failed
- D. None failed

**Q17.（Jobs）** job は task1→task2→task3→task4→task5 の直列。task1〜3 は成功、task4 は上流 API の一時障害で失敗し、task5 は **Upstream failed** になった。障害が復旧した後に **Repair run** を実行すると、再実行される task はどれか。
- A. task1〜task5 のすべて
- B. task4 のみ
- C. task4 と task5
- D. task1〜task3

**Q18.（Jobs）** task に timeout 30 分・`max_retries = 3` を設定している。外部呼び出しがハングして 1 回目の試行が Timed Out になったが、リトライは実行されなかった。ハングした試行も失敗と同様にリトライさせるには、どうするか。
- A. `max_retries` を 10 に増やす
- B. リトライ間隔（min retry interval）を長くする
- C. 下流 task の Run if を At least one failed にする
- D. task のリトライポリシーで retry on timeout を有効にする

**Q19.（Jobs）** 別チームの pipeline が `prod.sales.orders_silver`（UC managed table）を不定期に更新する。このテーブルが更新されたときだけ下流 job を起動したい。ポーリングによる空振り実行は避けたい。最適なトリガーはどれか。
- A. テーブルの managed storage パスを監視する file arrival trigger
- B. `prod.sales.orders_silver` を対象にした table update trigger
- C. 1 分ごとの scheduled trigger
- D. continuous trigger

**Q20.（Jobs）** 前の task が地域コードの配列（12 要素）を出力する。各要素ごとに同じノートブックを、最大 4 並列で実行したい。使う機能はどれか。
- A. For each task（concurrency 4）
- B. If/else condition task
- C. Run if を At least one succeeded にした task
- D. continuous trigger

**Q21.（Governance・易）** `analysts` グループに、`prod.sales.orders` テーブル**だけ**を SELECT させたい。現在 `analysts` には `prod` 内の権限が一切ない。必要最小限の GRANT の組み合わせはどれか。
- A. `SELECT` on `prod.sales.orders` のみ
- B. `SELECT` on catalog `prod` のみ
- C. `ALL PRIVILEGES` on catalog `prod`
- D. `USE CATALOG` on `prod`、`USE SCHEMA` on `prod.sales`、`SELECT` on `prod.sales.orders`

**Q22.（Governance）** `prod.hr.employees` の `ssn` 列を、`hr` グループ以外にはマスクして見せたい。`prod.hr.mask_ssn` は `is_account_group_member('hr')` を使う SQL UDF として作成済み。正しい適用方法はどれか。
- A. `ALTER TABLE prod.hr.employees ALTER COLUMN ssn SET MASK prod.hr.mask_ssn`
- B. `ALTER TABLE prod.hr.employees SET ROW FILTER prod.hr.mask_ssn ON (ssn)`
- C. `ALTER TABLE prod.hr.employees ALTER COLUMN ssn SET TAGS ('mask' = 'true')`（対応する ABAC ポリシーは存在しない）
- D. `DENY SELECT (ssn) ON TABLE prod.hr.employees TO other_users`

**Q23.（Governance）** Unity Catalog の external Delta テーブルを、名前・権限・履歴を保持し、読み書きの停止を最小限にして managed table に変換したい。公式に推奨される方法はどれか。
- A. `DROP TABLE` してから `CREATE TABLE` で作り直す
- B. `ALTER TABLE ... SET TBLPROPERTIES ('table_type' = 'MANAGED')`
- C. `ALTER TABLE ... SET MANAGED`
- D. `CONVERT TO DELTA`

**Q24.（Governance・難）** catalog 内の 400 以上のテーブルに、PII 列（governed tag `pii` 付与）が点在する。`pii_admins` 以外には PII 列をマスクしたい。**今後 tag が付く新しいテーブルにも自動で**適用でき、テーブル所有者が外せない運用にしたい。最適なものはどれか。
- A. 各テーブルに手動で `SET MASK` を適用する
- B. governed tag を条件にした ABAC column mask policy を catalog に作成する
- C. テーブルごとに dynamic view を作り、元テーブルも全員に公開する
- D. グループごとに別 catalog へデータをコピーする

**Q25.（CI/CD・易）** Git folder で作業する開発者が、変更を main にレビュー付きで取り込みたい。適切な手順はどれか。
- A. main ブランチの Git folder で直接編集して Pull する
- B. ノートブックを .dbc で export し、本番 workspace に import する
- C. feature ブランチを作成 → Commit & Push → Git プロバイダーで pull request を作成・レビュー・マージ
- D. workspace のフォルダを複製して「prod」に名前変更する

**Q26.（CI/CD）** 同じコードベースを dev（小さい compute・schedule 停止）と prod（service principal で実行）にデプロイしたい。環境差分の正しい表現はどれか。
- A. 環境ごとに別リポジトリへ YAML をコピーする
- B. ノートブック内で `if env == "prod"` と分岐する
- C. `databricks bundle run` のオプションで deploy 済みの bundle 変数の値を変更する
- D. `databricks.yml` の `targets`（dev / prod）で、`variables` と設定の上書き（`mode`、`run_as` など）を定義する

**Q27.（CI/CD）** CI で test 環境に対し「設定の検証 → デプロイ → job 実行」を行う。正しいコマンド順はどれか。
- A. `bundle run -t test my_job` → `bundle validate -t test` → `bundle deploy -t test`
- B. `bundle validate -t test` → `bundle deploy -t test` → `bundle run -t test my_job`
- C. `bundle deploy -t test` → `bundle destroy -t test` → `bundle run -t test my_job`
- D. `bundle validate -t test` → `bundle destroy -t test` → `bundle run -t test my_job`

**Q28.（Troubleshooting）** Spark UI の stage で、ほぼすべての task が同程度のサイズ（skew なし）だが、各 task で多量の Spill (Disk) が発生し遅い。AQE は既定のまま。適切な対処はどれか。
- A. `spark.sql.shuffle.partitions` を増やす（またはメモリの大きい worker を使う）
- B. 集計キーに salt を追加する
- C. `spark.sql.shuffle.partitions` を減らす
- D. 大きい側のテーブルに `broadcast` ヒントを付ける

**Q29.（Troubleshooting）** 50 GB の DataFrame に `df.toPandas()` を実行したところ、driver が out-of-memory で失敗した。worker 数は十分ある。適切な対処はどれか。
- A. `spark.sql.shuffle.partitions` を増やす
- B. worker 数をさらに増やす
- C. driver に集める前に Spark 上で集計・フィルタ・limit して小さくする（または collect せず Delta に書き出す）
- D. AQE を無効化する

**Q30.（Troubleshooting）** 新しい UC managed Delta テーブルを作る。クエリのフィルタ列は時期により変わり、従来は `PARTITIONED BY (event_date)` ＋ `ZORDER BY` で小ファイルとメンテ負荷に悩んでいた。Databricks が推奨するレイアウトはどれか。
- A. `PARTITIONED BY (event_date, customer_id)` ＋ 定期的な `OPTIMIZE ... ZORDER BY`
- B. 高カーディナリティ列での Hive 形式パーティション
- C. `PARTITIONED BY (event_date)` と `CLUSTER BY (customer_id)` の併用
- D. `CLUSTER BY AUTO`（liquid clustering ＋ predictive optimization）

---

## 10. 解答・解説・スコア表

### 10-1. 解答一覧
| Q | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 答 | B | D | A | B | C | B | D | A | C | B | A | D | C | B | C |

| Q | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 | 25 | 26 | 27 | 28 | 29 | 30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 答 | A | C | D | B | A | D | A | C | B | C | D | B | A | C | D |

### 10-2. ドメイン別スコア表（○を数えて記入）
| ドメイン | 問題 | 配点 | 正解数 | 正答率 | 70% 未満なら再読 |
|---|---|---|---|---|---|
| Platform | Q1–2 | 2 | / 2 | % | 7 章 |
| Ingestion and Loading | Q3–8 | 6 | / 6 | % | 2 章 |
| Transformation and Modeling | Q9–15 | 7 | / 7 | % | 1 章 |
| Lakeflow Jobs | Q16–20 | 5 | / 5 | % | 3 章 |
| Governance and Security | Q21–24 | 4 | / 4 | % | 4 章 |
| CI/CD | Q25–27 | 3 | / 3 | % | 5 章 |
| Troubleshooting / Monitoring / Optimization | Q28–30 | 3 | / 3 | % | 6 章 |
| **合計** | Q1–30 | 30 | / 30 | % | 目安: 21/30（70%）以上で本番圏内（公式の合格ラインとは無関係の自己目安） |

### 10-3. 解説
**Q1 = B**: Delta の time travel 基盤で `RESTORE TABLE ... TO VERSION AS OF` が巻き戻しの正規手段。A は `VACUUM` が古いファイルを消して**巻き戻し不能にする**操作。C は不要な手作業。D の `OPTIMIZE` は小ファイル統合でデータ内容は戻らない。

**Q2 = D**: 定期の本番 ETL は実行ごとに作成・終了される **jobs compute**（または docs が第一推奨の serverless jobs）。A/C は常時起動・個別管理でコスト増。B の SQL warehouse は SQL ワークロード向きで、notebook task の compute ではない。

**Q3 = A**: 数百万ファイル＋継続追加＋スキーマ変動 → **Auto Loader**（`schemaLocation` と checkpoint で exactly-once・進化）。B の `force=true` は全ファイル再ロードで重複、C は全量再処理、D は無関係。

**Q4 = B**: COPY INTO は冪等で、**ロード済みファイルは後から変更されていてもスキップ**される。再ロードしたい場合のみ `force=true`（重複注意）。変更検出やエラー、差分ロードはしない。

**Q5 = C**: 既定は `addNewColumns`。新列検出時は**スキーマを更新した上でストリームが `UnknownFieldException` で失敗**し、再起動で継続（Jobs の自動リトライ推奨）。無視（A）や rescued 行き（B＝`rescue` モードの挙動）、失敗せず継続（D）は既定ではない。

**Q6 = B**: SaaS（Salesforce 等）は **Lakeflow Connect の managed connector**（認証・CDC/増分・リトライ・スキーマ進化を肩代わりし UC の streaming table へ）。A は手動、C は COPY INTO がファイル用で API 直読不可、D は自前保守が大きく増分化も自前。

**Q7 = D**: 既定は directory listing、**file events を使う file notification が多くのワークロードで推奨**。モード切替後も exactly-once は維持（B 誤り）。**処理順は保証されない**（C 誤り）。directory listing も使用可能（A 誤り）。

**Q8 = A**: JDBC の並列読み取りは **`partitionColumn` / `lowerBound` / `upperBound` / `numPartitions`** を一式指定。`repartition`（B）は読み取り後なので読み取りは単一接続のまま。`shuffle.partitions`（C）は無関係。`fetchsize=1`（D）は往復が増え逆に遅い。

**Q9 = C**: `union` / `unionAll`（別名）は**位置ベース**で、列順が違うと値が誤った列に入る。**`unionByName`** は列名で対応付け、重複も保持（DataFrame の union は重複除去しない）。D は横結合で目的が違う。

**Q10 = B**: `ROW_NUMBER() OVER (PARTITION BY key ORDER BY ts DESC) = 1` で「各キーの最新 1 行」。A は全列一致の重複のみ除去、C は他列が失われる、D は非集約列を含む GROUP BY でエラー。

**Q11 = A**: 小さい dim 側を **broadcast** して shuffle を回避。B は巨大な fact の broadcast で OOM の危険、C は直積で爆発、D は自動 broadcast を無効化するので逆効果。

**Q12 = D**: `explode` は NULL/空配列の行を**落とす**。**`explode_outer`** は行を残し `item = NULL`。`flatten` は配列の配列用でエラー、`array_join` は 1 つの文字列にするだけ。

**Q13 = C**: 事前計算＋次元変更に対して常に正しい＋スケジュール更新 → **materialized view**。A の streaming table は**次元が変わっても join を再計算しない**。B の view は事前計算でなく毎回再計算。D は更新されない。

**Q14 = B**: **`ON VIOLATION DROP ROW`**＝違反行を捨てて継続、件数はメトリクスに記録。A は既定の warn（**違反行も書く**）。C は更新自体が失敗。D は存在しない構文。

**Q15 = C**: **`AUTO CDC INTO`** ＋ `KEYS`・`SEQUENCE BY`（乱れた到着順を整列）・`APPLY AS DELETE WHEN`・**`SCD TYPE 1`（最新のみ）**。B は SCD2（履歴保持）で要件違い。A は DELETE 行を除外するだけで既存行の削除・更新を反映しない。D は MV では CDC を適用できず、ロジックもない。

**Q16 = A**: **All done**＝依存の成否に関わらず実行。B は成功時のみ、C は失敗時のみ、D は「失敗なし」なので `load_data` 失敗時に実行されない。

**Q17 = C**: Repair は**失敗した task と、それに依存してスキップされた task**のみ再実行（task4・task5）。成功済み task1〜3 は再実行されない。※再実行は task 先頭から行われ冪等性は保証されない。

**Q18 = D**: **Timed Out は retry on timeout を有効にしない限りリトライされない**（既定 false）。`max_retries` や間隔（A/B）は timeout の扱いを変えない。C の Run if は下流 task の実行条件でリトライとは無関係。

**Q19 = B**: テーブル更新に連動 → **table update trigger**。A は file arrival が **external table や catalog/schema の managed location を含むパスを監視できない**ので不可。C は空振り、D は常時稼働でコスト増。

**Q20 = A**: 配列の各要素に対するループは **For each task**（concurrency 指定可）。If/else（B）は分岐。C は依存条件、D は常時稼働の job。

**Q21 = D**: テーブルの SELECT には **`USE CATALOG` ＋ `USE SCHEMA` ＋ `SELECT`** が必要。A は USE 系が無く失敗。B も USE 系が無く、付与範囲も過大（全テーブル）。C は過大権限。

**Q22 = A**: 列マスクは **`ALTER COLUMN ... SET MASK 関数`**。B は行フィルタ（用途違い）。C は tag だけでは保護されない（ABAC ポリシーが必要）。D の `DENY` は **Unity Catalog 未サポート**。

**Q23 = C**: external → managed は **`ALTER TABLE ... SET MANAGED`**（名前・設定・権限・履歴を保持、ダウンタイム最小。ロールバックは 14 日以内の `UNSET MANAGED`）。A は履歴・権限を失う、B はそのようなプロパティはない、D は Parquet → Delta 変換用。

**Q24 = B**: **ABAC**（governed tag 条件のポリシーを catalog/schema に紐付け、タグ付きテーブル・列へ自動適用、所有者は上書き不可）が公式推奨。A は規模・新規テーブルに追随できない。C は元テーブルが公開されたままで保護にならない。D はコピーで管理が破綻。

**Q25 = C**: Git folder で **feature ブランチ → Commit & Push → Git プロバイダーで PR・レビュー・マージ**。A はレビューなし、B/D はバージョン管理ではない。

**Q26 = D**: **`targets`（dev/prod）＋ `variables` ＋ target ごとの上書き（`mode`・`run_as` 等）**。A は二重管理、B はコードに環境依存、C は bundle 変数は **deploy 時に解決**され `run` では変えられない。

**Q27 = B**: **validate → deploy → run**。`run` は deploy 済みの resource が前提（A は不可）。`destroy` はデプロイ済みリソースを削除するので C/D は誤り。

**Q28 = A**: skew が無く全 task で spill → partition が大きすぎる。**`spark.sql.shuffle.partitions` を増やす**（または大メモリ worker）。B の salt は skew 用、C の減少は悪化、D は大きい側の broadcast で OOM の危険。

**Q29 = C**: `toPandas()` / `collect()` は全データを **driver** に集める → driver OOM。**worker を増やしても直らない**（B）。集計・フィルタ・limit で縮小するか、collect せず書き出す。A/D は無関係。

**Q30 = D**: 新規テーブルは **liquid clustering** が推奨で、**`CLUSTER BY AUTO`**（UC managed ＋ predictive optimization）ならアクセスパターン変化にも追随。**partition / ZORDER とは併用不可**（A/C 誤り）。B は小ファイル・過剰パーティションの原因。

---

## 11. 直前チェックリスト

### 11-1. 前日〜当日の確認
- [ ] 試験は **45 問 / 90 分**（1 問 2 分目安）。**分からない問題は後回し**にして最後まで一周。選択肢が似ている問題は **「違いの 1 語」**（例: `explode` vs `explode_outer`、`union` vs `unionByName`、`DROP ROW` vs `FAIL UPDATE`、`SET MASK` vs `SET ROW FILTER`）を探す。
- [ ] オンライン受験: 事前に system check・身分証・静かな個室・机の上の片付け（参照資料不可）。
- [ ] 試験ガイドの更新は**受験日の 2 週間前に再確認**（最新版 PDF の Update Information）。

### 11-2. 高頻出の「ひっかけ」総復習
**Ingestion**
- [ ] COPY INTO = **冪等・ロード済みは変更されてもスキップ**・`force=true` で再ロード（重複注意）／大量ファイルは Auto Loader。
- [ ] Auto Loader 既定 = **addNewColumns（失敗→再起動で継続）**、JSON/CSV は既定で全列 string、`schemaLocation` / checkpoint、スキーマ指定時は `none` が既定、`_rescued_data`、処理順は保証なし、モード切替でも exactly-once 維持。
- [ ] managed connector（SaaS / DB CDC）＞ standard（Auto Loader・Kafka 等）＞ 自前（JDBC/REST）。JDBC 並列化は **4 点セット**。
**Transformation**
- [ ] SQL `UNION`＝重複除去 / `UNION ALL`＝保持。**DataFrame `union` は UNION ALL・位置ベース** → `unionByName`。`= NULL` は常に偽 → `IS NULL`。`explode` は null/空配列の行を落とす。
- [ ] **ST = 増分・過去は再処理しない・join は再計算しない／MV = 常に正しい・事前計算・増分 refresh は serverless**。ingest は ST。
- [ ] Expectations: 既定（`EXPECT`）= **警告のみ・違反行は書かれる**／`DROP ROW`／`FAIL UPDATE`。`expect_all*` は Python のみ。サブクエリ不可。
- [ ] AUTO CDC（旧 APPLY CHANGES）: **`KEYS` と `SEQUENCE BY` 必須**・target は ST・削除は `APPLY AS DELETE WHEN`・SCD1（既定）/ SCD2（履歴, `__START_AT`/`__END_AT`）。MERGE は source の重複キーでエラー。
- [ ] チューニング: `shuffle.partitions`（DataFrame/SQL・既定 200）≠ `default.parallelism`（RDD）。`autoBroadcastJoinThreshold` 既定 10 MB。**変更したら再計測**。
**Lakeflow Jobs**
- [ ] Run if: 既定 All succeeded／**All done＝成否問わず**／At least one failed＝失敗時のみ。`Upstream failed` vs `Excluded`。
- [ ] リトライは task 単位。**Timed Out は retry on timeout が必要**。timeout は各試行に適用。max concurrent runs 既定 1（超過はスキップ）。
- [ ] Repair = **失敗＋依存 task のみ**・複数 task job のみ・冪等性は保証されない。
- [ ] Trigger: scheduled（定時）／**file arrival（external location・volume・新規ファイルのみ・上書き不可・ワイルドカード不可・managed table パス不可）**／**table update（UC テーブル）**／continuous。不定期到着 → data-driven。
- [ ] 制御フロー: **If/else（分岐）／For each（ループ）／Run Job**。値の受け渡し = task values / job parameters。
**Governance**
- [ ] SELECT = **SELECT ＋ USE SCHEMA ＋ USE CATALOG**。権限は下位に継承、子での REVOKE では継承分は消えない。`ALL PRIVILEGES` に MANAGE は含まれない。
- [ ] **SQL `DENY` は UC 未サポート**（hive_metastore のみ）。UC の明示拒否は ABAC DENY policy（Beta・MANAGE ACCESS CONTROL のみ）。
- [ ] managed（DROP でデータも削除・既定 7 日で復旧可）vs external（DROP してもファイル残る）。**`SET MANAGED`（external→managed）／`UNSET MANAGED`（14 日以内）**。
- [ ] 列マスク = `ALTER COLUMN SET MASK`／行フィルタ = `SET ROW FILTER ... ON (col)`／`is_account_group_member()`／view には設定不可（dynamic view）／大規模・自動適用は **ABAC（governed tag）**。
- [ ] volume = `/Volumes/c/s/v/...`・`READ VOLUME`/`WRITE VOLUME`。Delta Sharing（= OpenSharing）= コピーなし共有・recipient は read-only。lineage = UC が自動取得（table/column）。
**CI/CD**
- [ ] Git folders: branch 作成 → Commit & Push → **PR は Git プロバイダー**。
- [ ] Bundles: `databricks.yml`・`targets`（`mode: development/production`・`default: true` は 1 つ）・`variables`（`${var.x}`・**`BUNDLE_VAR_x`**・優先順位 `--var` > env > overrides.json > target > default）・**deploy 時に解決**。**validate → deploy → run**、`destroy`。prod は service principal（`run_as`）。
**Troubleshooting**
- [ ] skew（Max≫Median）: join は AQE、**groupBy は salting**。spill: shuffle partitions **増**・大メモリ。shuffle 過多: broadcast / 事前フィルタ。**driver OOM は worker 増では直らない**。
- [ ] Liquid clustering: `CLUSTER BY`・partition/ZORDER 非併用・最大 4 キー・キー変更は書き換え不要（反映は `OPTIMIZE`）・`CLUSTER BY AUTO` は UC managed ＋ predictive optimization。Predictive optimization = OPTIMIZE/VACUUM/ANALYZE（UC managed のみ・ZORDER なし）。
- [ ] 監視: Runs の matrix view・過去比較、system tables（`system.lakeflow.job_run_timeline` 等）、Spark UI の stage/task、query profile。

### 11-3. 出典（URL）と注意
- 公式 Exam Guide（2026-08 版 PDF）: https://www.databricks.com/sites/default/files/2026-10/Databricks-Certified-Data-Engineer-Associate-Exam-Guide-August-2026.pdf
- 試験ページ: https://www.databricks.com/learn/certification/data-engineer-associate
- docs（いずれも docs.databricks.com/aws/en/ 配下、2026-10 時点で確認）:
  - Auto Loader: `ingestion/cloud-object-storage/auto-loader/`（`/schema`, `/file-detection-modes`）／Lakeflow Connect: `ingestion/overview`
  - COPY INTO: `sql/language-manual/delta-copy-into`
  - Pipeline expectations: `ldp/expectations`／CREATE FLOW: `dlt-ref/dlt-sql-ref-create-flow`／AUTO CDC INTO: `dlt-ref/dlt-sql-ref-apply-changes-into`／pipeline refresh: `ldp/concepts/refresh`／Streaming tables: `ldp/concepts/streaming-tables`／MV 増分 refresh: `ldp/incremental-refresh`
  - Jobs: `jobs/file-arrival-triggers`, `jobs/run-if`, `jobs/repair-job-failures`, `jobs/configure-task`
  - Unity Catalog: `data-governance/unity-catalog/manage-privileges/privileges`, `.../filters-and-masks/`, `.../abac/`, `sql/language-manual/security-deny`, `tables/convert-external-managed`
  - Bundles: `dev-tools/bundles/settings`, `.../variables`, `.../deployment-modes`
  - Liquid clustering: `delta/clustering`／Predictive optimization: `optimizations/predictive-optimization`／System tables: `admin/system-tables/`
  - Delta Sharing → OpenSharing の名称変更: https://www.databricks.com/company/newsroom/press-releases/databricks-announces-opensharing
- **注意**:
  - 本ガイドは**公式 Exam Guide の Exam Outline と docs の記述に基づく学習用要約**であり、実際の試験問題・合格基準・出題比率の内訳（約何問）は公式に保証されたものではありません（「約何問」は配点からの単純計算）。
  - Databricks は製品名・機能が頻繁に変わります（Beta 機能を含む）。**受験前に最新の Exam Guide と docs で再確認**してください。特に Git folders での PR 作成の UI 詳細、クラスタ起動失敗/ライブラリ競合/OOM の一般的診断指針（6.4）は公式 docs の個別記事で補強することを推奨します。
  - 模擬問題は学習用の自作問題で、公式問題ではありません。
