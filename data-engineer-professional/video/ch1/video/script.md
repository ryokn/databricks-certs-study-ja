# DEP 第1章サンプル：Python・SQLによるコード開発（全11ページ・新試験 セクション1・23%）（非公式学習用・未公開）

<!-- 出典：../guide-ch1.md（ryokn/databricks-certs-study-ja の DEP 学習ガイド §1.1〜1.11・付録A.4 を再構成）
公式：Databricks Certified Data Engineer Professional 試験ガイド（日本語、2026-10パス「Oct 2026_JA」）新しい試験 セクション1。
[L]/[R] は台詞が左（具体例）/右（図）のどちらの話か。@diagram: image は ../diagrams/png の Mermaid 図（ガイドの図と同じソース）。
@layout: wide は Mermaid 図を大きく見せるために左右比を変えた版（左 約714px／右 約1043px）。
コード例は学習用の抜粋で、そのまま単独実行するものではない。公式サンプル問題の問題文は載せない。
12/7 の日本語試験が現行10区分か新9区分かは公式に未記載（要確認）。
-->

## SLIDE: 第1章　この章で扱うこと
@code_label: 第1章の目次
@diagram: grid | 4つのまとまり
@card: 1-1〜1-3 | 配点と、配備・依存
@card: 1-4〜1-7 | UDF・ST/MV・CDC
@card: 1-8〜1-9 | 状態付きStreamingと復旧
@card: 1-10〜1-11 | Jobsの分岐とまとめ
```text
1-1 23%の分野	1-7  3つのCDC
1-2 devからprod	1-8  watermark
1-3 依存	1-9  checkpoint
1-4 UDF	1-10 If/For Each
1-5 ST か MV	1-11 まとめ
1-6 AUTO CDC	
```
[L] ずんだもん: 今日は{Databricks|データブリックス}データエンジニア・プロフェッショナルの、コード開発なのだ。
[L] めたん: 左が、この章で扱う11のページですのね。
[R] ずんだもん: 右のように、4つのまとまりで進めるのだ。
[R] ずんだもん: 配備と依存、UDFと表の選び方とCDC、ストリーミング、最後にジョブとまとめなのだ。
[R] めたん: 見返すときは、画面の番号で探せばいいのね。

## SLIDE: 第1章　コード開発は最大の23%
@code_label: 新試験セクション1（要約）
@diagram: table | 現行1から新1で変わった点
@cols: 現行 | 新試験
@row: 配点 | 22% | 23%
@row: CDC | AUTO CDC | SCD Type 1/2を明示
@row: Streaming | 使い分け | 状態付き処理を追加
@row: テスト | デバッガーも | デバッガーは外れる
```text
新しい試験 2026-11-20〜
 セクション1：23%
 60問換算で約14問
主な目標:
 Bundles・依存・UDF
 Lakeflow・Jobs・ST/MV
 AUTO CDC・状態付きStreaming
 テスト（assert系）
```
[L] めたん: 11月20日からの新しい試験で、配点が一番高い分野ですのね。
[L] ずんだもん: 23パーセントで、60問なら14問くらい。全体の4分の1近くあるのだ。
[R] ずんだもん: 右の比較表が旧試験からの変化。{SCD|エスシーディー}の型と、状態付きストリーミングが明記されたのだ。
[R] めたん: 逆に、組み込みデバッガーは目標から外れたのね。
[L] めたん: 12月7日の日本語試験が、どちらの範囲かは公式に書かれていないのよね。
[L] ずんだもん: そこは要確認なのだ。ただ、旧範囲の第1章が土台なので、中身はほとんど共通なのだ。

## SLIDE: 第1章　同じソースをdevからprodへ
@code_label: Bundleのプロジェクト構成
@diagram: image | 同じソースを昇格させる流れ
@image: fig1-bundle-promotion.png
@layout: wide
```text
project/
  databricks.yml
  resources/jobs.yml
  src/transforms.py
  tests/test_transforms.py

$ databricks bundle deploy \
    -t dev
```
[L] めたん: まずはプロジェクトの形ね。ノートブックを1つ書けば済むのではなくて？
[L] ずんだもん: チームで運用するなら、変換、テスト、ジョブの定義を、別々のフォルダに分けるのだ。
[L] ずんだもん: 環境の違いは{databricks.yml|データブリックス ヤムル}の{targets|ターゲッツ}に書く。{dev|デブ}と{prod|プロッド}の差をコードで持つのだ。
[R] ずんだもん: 右の流れ図は、同じソースをテストしてから、{dev|デブ}、{prod|プロッド}の順に配備する流れなのだ。
[R] めたん: 下の、ノートブックを手でコピーする道は、なぜ駄目なのかしら。
[R] ずんだもん: 同じコミットから作り直せないからなのだ。複製を環境分離と呼ぶ選択肢は、ひっかけなのだ。

## SLIDE: 第1章　依存の失敗は環境ごとに切り分け
@code_label: 失敗したタスクと同じ環境で確認
@diagram: grid | 配布形態ごとの注意
@card: PyPI | 版の固定と、依存の競合
@card: wheel | 対応するPythonとプラットフォーム
@card: ソース | ビルド依存と再現性
```python
import importlib.metadata as md

# 版とimport先を確かめる
print(md.version('requests'))
```
[L] めたん: ノートブックでは{import|インポート}できたのに、ジョブで失敗することがあるわね。
[L] ずんだもん: ノートブックの成功は、サーバーレスや、パイプライン、{Bundle|バンドル}で配った環境の証明にはならないのだ。
[L] ずんだもん: だから、失敗したタスクと同じ環境で版を確かめる。左のコードがその最小確認なのだ。
[R] ずんだもん: 右の整理図は配布形態ごとの注意。{PyPI|パイピーアイ}は版の競合、{wheel|ホイール}は対応するPythonなのだ。
[R] めたん: 全部を最新版に上げてから調べるのはどう？
[R] ずんだもん: 原因を再現できなくなるのでNGなのだ。

## SLIDE: 第1章　UDFは制約で選ぶ
@code_label: Pandas UDF（列をまとめて計算）
@diagram: table | どの関数を選ぶか
@cols: 適する場面
@row: 組み込み・SQL | SQLで書ける式
@row: Pandas UDF | まとめて計算できる処理
@row: Python UDF | Pythonでしか書きにくい処理
@row: UC関数 | カタログに登録して権限付きで共有
```python
import pandas as pd
from pyspark.sql.functions \
    import pandas_udf

@pandas_udf('double')
def add_fee(
    x: pd.Series,
) -> pd.Series:
    return x * 1.1
```
[L] めたん: 次は{UDF|ユーディーエフ}、ユーザー定義関数ね。
[R] ずんだもん: 右の比較表の上から考えるのだ。{SQL|エスキューエル}で書けるなら、{UDF|ユーディーエフ}にしないのだ。
[L] ずんだもん: 列をまとめて計算できるなら{Pandas UDF|パンダス ユーディーエフ}。左のように、シリーズで受け取って返すのだ。
[R] ずんだもん: Pythonでしか書けない処理は{Python UDF|パイソン ユーディーエフ}。新試験は{Unity Catalog|ユニティカタログ}の関数も範囲なのだ。
[R] めたん: カタログに登録して、権限ごと共有できるのね。
[L] ずんだもん: 全件を{collect|コレクト}してドライバで処理する案は、分散処理の代わりにならないのだ。

## SLIDE: 第1章　Streaming TableかMaterialized Viewか
@code_label: Lakeflowの2種類の表
@diagram: image | 要件から選ぶ流れ
@image: fig2-st-or-mv.png
@layout: wide
```sql
-- 届いた行を増分で処理
CREATE OR REFRESH
  STREAMING TABLE raw_events
AS SELECT * FROM
  STREAM read_files(...)
-- クエリ結果を保存
CREATE OR REFRESH
  MATERIALIZED VIEW daily_sales
AS SELECT ...
```
[L] めたん: {Streaming Table|ストリーミングテーブル}と{Materialized View|マテリアライズドビュー}、どちらも{SQL|エスキューエル}で作れるわね。
[L] ずんだもん: {ST|エスティー}は届いた行だけを増分で処理。{MV|エムブイ}はクエリの結果を保存して、正しく保つのだ。
[R] ずんだもん: 右の流れ図で選ぶのだ。入力が追記だけか。過去の行も直るなら{MV|エムブイ}なのだ。
[R] ずんだもん: 追記だけで、届いた分をすぐ処理したいなら{ST|エスティー}。集計結果が目的なら{MV|エムブイ}なのだ。
[R] めたん: {MV|エムブイ}なら必ず増分で安い、とは言えないのね。
[R] ずんだもん: そう。新試験は、レイテンシ、コスト、更新要件の3つで選ばせるのだ。

## SLIDE: 第1章　AUTO CDCとSCD Type 1 / 2
@code_label: AUTO CDC（旧APPLY CHANGES）
@diagram: table | Type 1とType 2
@cols: Type 1 | Type 2
@row: 残すもの | 現在の行だけ | 変更ごとの履歴行
@row: 更新 | 上書き | 有効期間で管理
@row: 向く要件 | 最新のマスタ | 当時の属性で分析
@row: SQL | SCD TYPE 1 | SCD TYPE 2
```sql
CREATE FLOW customer_cdc AS
AUTO CDC INTO customer_hist
FROM STREAM(cdc_events)
KEYS (id)
APPLY AS DELETE WHEN
  operation = 'DELETE'
SEQUENCE BY seq
COLUMNS * EXCEPT (operation)
STORED AS SCD TYPE 2;
```
[L] めたん: 次は変更データ、{CDC|シーディーシー}ね。
[L] ずんだもん: 追加、更新、削除のイベントを、表に正しく反映するのが{AUTO CDC|オートシーディーシー}なのだ。
[L] ずんだもん: {KEYS|キーズ}で同じ顧客を見分けて、{SEQUENCE BY|シーケンスバイ}で業務上の順番を決める。届いた順とは限らないのだ。
[R] ずんだもん: 右の表が{SCD|エスシーディー}の型。タイプ1は最新だけ上書き、タイプ2は変更ごとに履歴の行を残すのだ。
[R] めたん: 当時の住所で売上を分析したいなら、タイプ2ね。
[L] ずんだもん: そうなのだ。Pythonでは{stored_as_scd_type|ストアード アズ エスシーディー タイプ}で指定するのだ。

## SLIDE: 第1章　3つの「CDC」を混同しない
@code_label: 担当する分野の違い
@diagram: image | 運ぶ・適用・公開
@image: fig3-three-cdc.png
@layout: wide
@note: 3つは別の機能。1つの設定では済まない
```text
① 運ぶ
  Lakeflow Connect（新2）
② 適用
  AUTO CDC（新1）
③ 公開
  Change Data Feed（新5）
```
[R] めたん: {CDC|シーディーシー}という言葉、ほかにも出てきて混乱しますわ。
[R] ずんだもん: 右の流れ図で整理するのだ。ソースから変更を運ぶのが{Lakeflow Connect|レイクフローコネクト}で、新しい第2分野。
[R] ずんだもん: 運んだ変更を表に適用するのが{AUTO CDC|オートシーディーシー}で、この第1分野なのだ。
[R] ずんだもん: 表の変更を下流に公開するのが、チェンジデータフィードで、第5分野なのだ。
[L] めたん: 名前が似ていても、運ぶ、適用、公開で役割が違うのね。

## SLIDE: 第1章　状態付きStreaming：watermark
@code_label: 遅延の境界と出力モード
@diagram: table | 出力モードで書くもの
@cols: 書くもの
@row: append | 確定した新しい行
@row: update | 変わった集計行
@row: complete | 集計結果の全体
```python
t, d = 'event_time', '10 minutes'
(events
 .withWatermark(t, d)
 .groupBy(window(t, d)).count()
 .writeStream
 .outputMode('append')
 .option('checkpointLocation', cp)
 .toTable('event_counts'))
```
[L] めたん: 新しく厚くなった、状態付きストリーミングね。状態って何かしら。
[L] ずんだもん: 10分ごとの件数のように、マイクロバッチをまたいで覚えておく途中結果なのだ。
[L] ずんだもん: {watermark|ウォーターマーク}は、これより遅いイベントはもう来ない、とみなす時刻の境界なのだ。
[L] ずんだもん: 古い状態を捨てられるので、状態が膨らみ続けないのだ。
[R] ずんだもん: 右の比較表は出力モード。{append|アペンド}は確定した行、{update|アップデート}は変わった行、{complete|コンプリート}は全体なのだ。
[R] めたん: {complete|コンプリート}は全体を出すから、状態を持ち続ける方向なのね。
[L] ずんだもん: {watermark|ウォーターマーク}を処理時間のタイムアウトと取り違える選択肢は、ひっかけなのだ。

## SLIDE: 第1章　checkpointとforeachBatchで復旧
@code_label: foreachBatchで書く
@diagram: image | 障害から再開する流れ
@image: fig4-stateful-recovery.png
@layout: wide
```python
def upsert(df, batch_id):
    # キーでMERGEして冪等にする
    ...

(events.writeStream
 .foreachBatch(upsert)
 .option('checkpointLocation', cp)
 .start())
```
[R] めたん: 障害で止まったら、状態はどうなるの？
[R] ずんだもん: 右のシーケンス図を見るのだ。クエリは、読んだ位置と状態を{checkpoint|チェックポイント}に保存しながら進むのだ。
[R] ずんだもん: ドライバが落ちても、同じ{checkpoint|チェックポイント}から再開すれば、状態を二重に数えずに続きから処理できるのだ。
[L] めたん: 左の{foreachBatch|フォーイーチバッチ}で外部に書く場合も同じ？
[L] ずんだもん: そこがひっかけ。{foreachBatch|フォーイーチバッチ}の書き込みは、再実行で2回以上走ることがあるのだ。
[L] ずんだもん: だから外部への書き込みは、キーで{MERGE|マージ}するなどして冪等にするのだ。
[L] めたん: {checkpoint|チェックポイント}を消したり、別のクエリと共有したりも駄目ね。

## SLIDE: 第1章　JobsのIf/ElseとFor Each
@code_label: Lakeflow Jobsの設定イメージ
@diagram: flow | 品質で分岐するジョブ
@node: 品質チェックのタスク
@node: If/Else：合格？
@node: はい：公開 || いいえ：隔離レポート
```text
For Each の入力:
  [{"table": "sales"},
   {"table": "orders"}]

入れ子タスクの引数:
  table = {{input.table}}
```
[L] めたん: ジョブの組み立てはどうかしら。
[L] ずんだもん: {Lakeflow Jobs|レイクフロージョブズ}の{For Each|フォーイーチ}で、同じ処理を複数の入力に回せる。左は表の名前を渡す例なのだ。
[R] ずんだもん: 右の流れ図は{If/Else|イフエルス}。品質チェックの結果で、公開か、隔離レポートかを分けるのだ。
[R] めたん: 前のタスクが終わっただけでは、分岐しないのね。
[L] ずんだもん: そう、条件の結果に依存させるのだ。それと、{For Each|フォーイーチ}の中に{For Each|フォーイーチ}は入れられないのだ。

## SLIDE: 第1章　まとめ：テストとひっかけ
@code_label: テストの最小例
@diagram: grid | 今日のひっかけ総復習
@card: 依存 | ノートブック成功はジョブ成功ではない
@card: MV | 必ず増分で安いとは限らない
@card: CDC | 運ぶ・適用・公開は別の機能
@card: Streaming | 外部への書き込みは冪等に
```python
from pyspark.testing.utils import \
    assertDataFrameEqual

actual = df.transform(keep_valid)
assertDataFrameEqual(actual,
                     expected_df)
```
[L] めたん: テストの目標は残っているのよね。
[L] ずんだもん: 変換を関数に分けて{transform|トランスフォーム}で適用し、{assertDataFrameEqual|アサート データフレーム イコール}で期待結果と比べるのだ。
[R] ずんだもん: 右は今日のひっかけのまとめ。依存、{MV|エムブイ}、{CDC|シーディーシー}、ストリーミングの4つなのだ。
[R] めたん: 詳しくは、学習ガイドの第1章と図で復習しますわ。
[R] ずんだもん: ご視聴ありがとうなのだ。
