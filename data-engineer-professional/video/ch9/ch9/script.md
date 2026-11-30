# DEP 第9章 モデリング（現行Section 10・Web6%／日本語PDF7%：要確認／新試験 セクション9・5%＋比較は新5）（非公式学習用・未公開）
<!-- 出典：学習ガイド §9.1〜9.4、付録A.8・A.12（ブランチ guide-remove-personal-schedule）。
公式：delta-lake、liquid-clustering、optimize、partitioning、dimensional-modeling。
コード例は学習用の抜粋。main.study は演習用の例。 -->

## SLIDE: 第9章　論理・更新・物理を分けて決める
@sec: 9-1
@code_label: 明細粒度の表を置く
@diagram: table | 設計層と、先に立てる問い
@cols: 問い
@size: 28
@row: 論理モデル | 一行は注文か明細か、\nどの金額を加算できるか
@row: 更新モデル | 追記か、upsertか、履歴保持か
@row: 物理モデル | 検索・joinに合う配置と\nファイルサイズか
```sql
CREATE TABLE main.study.sales_lines (
  order_id BIGINT, line_id BIGINT,
  product_id BIGINT,
  amount DECIMAL(12,2)
) USING DELTA;
```
[L] めたん: モデリングの章ね。速く集計できれば、表の設計は十分なのかしら。
[L] ずんだもん: そうは限らないのだ。高速な誤集計も、正しいが運用不能な表も、本番要件を満たさないのだ。
[R] ずんだもん: 一行の意味、キー、履歴、更新方式、配置、ファイル粒度を、分けて決めるのだ。
[R] めたん: 論理と更新と物理で、問いが違うのね。

## SLIDE: 第9章　Liquidを有効にしても粒度は直らない
@sec: 9-1
@code_label: レイアウトでは直らないこと
@diagram: grid | 配置を変えても残る問題
@card: 粒度 | 粒度不一致は直らない
@card: 冗長列 | 更新整合性を悪化させない
@card: Liquid | 有効化しても粒度は別
```text
Liquid を有効にしても
  粒度不一致は修正されない

冗長列の追加で
  更新整合性を悪化させない

高速な誤集計も、
  正しいが運用不能な表も、
  本番要件を満たさない
```
[L] めたん: {Liquid|リキッド}を有効にすれば、粒度のずれも直るのかしら。
[L] ずんだもん: 直らないのだ。{Liquid|リキッド}を有効にしても、粒度不一致は修正されないのだ。
[R] ずんだもん: 右の整理図。冗長列を足して、更新の整合性を悪化させないのだ。
[R] めたん: 一行が注文なのか明細なのかは、先に決めるのね。

## SLIDE: 第9章　新試験ではDeltaとIcebergのレイアウトへ
@sec: 9-1
@code_label: 物理レイアウトの再構成
@diagram: ba | 両方のレイアウトへ再構成
@before: 現行 | Deltaの\nモデル設計
@after: 新試験 | DeltaとIcebergの\nレイアウト再構成
@result: 論理・更新・物理は両方に残る
@note: DV等はIcebergに同じようには付かない
```text
新試験では Delta と Iceberg、
  パーティション、クラスタリング、
  コンパクションへ再構成

一行が注文か明細かは
  パーティション列では直らない

コンパクションは小ファイル整理
  毎回の VACUUM 0 とは別
```
[L] めたん: このモデルの目標は、新試験でも{Delta|デルタ}だけなのかしら。
[L] ずんだもん: 再構成されるのだ。{Delta|デルタ}と{Iceberg|アイスバーグ}の表について、パーティション、クラスタリング、コンパクションを設計するのだ。
[R] ずんだもん: 一行が注文か明細かは、パーティション列を決めても直らないのだ。削除ベクターなどは、{Iceberg|アイスバーグ}に最初から同じようには付かないのだ。
[R] めたん: コンパクションは、毎回の{VACUUM|バキューム}ゼロとは別の作業なのね。

## SLIDE: 第9章　クラスタリングキーで配置を維持する
@sec: 9-2
@code_label: 検索列でまとめる例
@diagram: flow | 利用パターンに合わせて維持する
@node: 利用パターンを見る
@node: クラスタリングキーを選ぶ
@node: 検索に適した配置を維持する
@note: 静的なpartitionは変化へ追随しにくい
```sql
CREATE TABLE main.study.clicks (
  user_id BIGINT, event_time TIMESTAMP,
  page STRING
) USING DELTA
  CLUSTER BY (user_id);
```
[L] めたん: 配置は、最初に決めた{partition|パーティション}のままでよいのかしら。
[L] ずんだもん: 静的な{partition|パーティション}設計は、データの増加や検索の変化へ追随しにくいのだ。
[L] ずんだもん: {Liquid Clustering|リキッドクラスタリング}は、キーに基づき検索に適した配置を維持する方式なのだ。
[R] めたん: 利用パターンに応じて、キーと最適化を選ぶのね。

## SLIDE: 第9章　キー変更だけで全ファイルは再配置されない
@sec: 9-2
@code_label: キー変更と、AUTOの使い分け
@diagram: grid | すぐに起きること、起きないこと
@card: キー変更 | 即座の全再配置ではない
@card: 公式確認 | 形式と既存表は公式で要確認
@card: AUTO | アクセスが未知なら候補
```text
キー変更だけで
  全ファイルは即座に再配置されない

Runtime・形式・既存表は
  公式で要確認

フィルタ列が安定なら
  CLUSTER BY (列) を明示
未知・変化するなら
  CLUSTER BY AUTO を候補
```
[L] めたん: キーを変えれば、全ファイルがすぐに並び替わるのかしら。
[L] ずんだもん: そうは限らないのだ。キー変更だけで、全ファイルが即座に再配置されるとは限らないのだ。
[R] ずんだもん: 対応{Runtime|ランタイム}、形式、既存表の状態は、公式で要確認なのだ。
[R] ずんだもん: フィルタ列が安定なら{CLUSTER BY|クラスターバイ}を明示し、未知や変化するなら{CLUSTER BY AUTO|クラスターバイオート}を候補にするのだ。
[R] めたん: どちらも、{Liquid Clustering|リキッドクラスタリング}の使い方なのね。

## SLIDE: 第9章　partition・ZORDER・Liquidを条件で選ぶ
@sec: 9-3
@code_label: 方式を選ぶ四つの軸
@diagram: table | 方法と、適する条件と罠
@cols: 適する条件 | 罠
@size: 26
@row: partition | 安定した列で\n量をまとめる | user_id等で\n細分化し過ぎる
@row: ZORDER | 非LiquidのDelta\n検索列の配置 | 同じ表へ重ねない
@row: Liquid | 変化するアクセス\n配置の柔軟性 | 不要なjoinは\n解消しない
```text
表サイズ、検索列、
  カーディナリティ、運用工数
  で選ぶ

どの方法も無条件に
  併用すればよいわけではない
```
[L] めたん: 配置の方式は、全部重ねて使えばよいのかしら。
[L] ずんだもん: そうはしないのだ。どの方法も、無条件に併用すればよいわけではないのだ。
[R] ずんだもん: 右の表。表サイズ、検索列、カーディナリティ、運用工数で選ぶのだ。{user_id|ユーザーアイディー}などで細かく切り過ぎないのだ。
[R] めたん: 誤った{partition|パーティション}は、小ファイルと偏りを増やすのね。

## SLIDE: 第9章　Liquid表へZORDERを重ねない
@sec: 9-3
@code_label: 非Liquidの既存表で検討する
@diagram: flow | 適用する表を先に見分ける
@node: 既存の非Liquid表か確認する
@node: 検索列を ZORDER でまとめる
@node: Liquid 表へは重ねない
@note: 無条件に併用すればよいわけではない
```sql
OPTIMIZE main.study.legacy_events
ZORDER BY (customer_id);
```
[L] めたん: {ZORDER|ゼットオーダー}は、どの{Delta|デルタ}表にもかけてよいのかしら。
[L] ずんだもん: そうはしないのだ。非{Liquid|リキッド}の既存{Delta|デルタ}で検討する例なのだ。{Liquid|リキッド}表には適用しないのだ。
[R] ずんだもん: 左は、既存表の検索列をまとめ直す操作なのだ。
[R] めたん: {Liquid|リキッド}は、不要な結合や全件{collect|コレクト}まで解消するわけではないのね。

## SLIDE: 第9章　リキッドとZORDERの比較は新5へ移る
@sec: 9-3
@code_label: 最適化の比較は新5へ
@diagram: ba | 現行9.2と9.3の行き先
@before: 現行 | 現行9.2と9.3
@after: 新試験 | 新5の最適化へ移る
@result: 新9はモデルとレイアウトの設計に寄る
@note: CLUSTER BY AUTOも新5で明示される
```text
現行 9.2 と 9.3 は
  新5の最適化手法へ移る

新9はモデルとレイアウトの設計
  どの最適化コマンドを選ぶか
  より設計に寄る

CLUSTER BY AUTO も
  新5で明示される
```
[L] めたん: この比較の目標は、新試験でもモデリングのままなのかしら。
[L] ずんだもん: 移るのだ。現行9.2と9.3は、新5の最適化手法の選択へ移るのだ。
[R] ずんだもん: 新9は、どの最適化コマンドを選ぶかより、モデルとレイアウトを設計する側に寄るのだ。
[R] ずんだもん: {CLUSTER BY AUTO|クラスターバイオート}も、新5で明示されるのだ。
[R] めたん: 比較の中身は残るけれど、区分が変わるのね。

## SLIDE: 第9章　factとdimensionを分ける
@sec: 9-4
@code_label: 正しい版のdimensionへ結ぶ
@diagram: flow | 有効期間で版を選んで結合する
@node: fact のイベント時刻を見る
@node: dimension の有効期間と照合する
@node: 正しい版の属性で解釈する
@note: 履歴保存と、正しい版への結合は別
```sql
SELECT f.order_id, d.segment, f.amount
FROM main.study.sales f
  JOIN main.study.customer_dim d
ON f.customer_id = d.customer_id
AND f.sold_at >= d.valid_from
AND (f.sold_at < d.valid_to
     OR d.valid_to IS NULL);
```
[L] めたん: 分析の表は、一つの大きな表にまとめればよいのかしら。
[L] ずんだもん: 測定イベントの{fact|ファクト}と、分析軸の{dimension|ディメンション}を分けるのだ。
[L] ずんだもん: 売上などを、共通の粒度、属性、履歴で解釈するためなのだ。
[R] ずんだもん: 左は、{fact|ファクト}が正しい版の{dimension|ディメンション}へ対応するよう結合する例なのだ。
[R] めたん: キーと履歴期間を定義してから、結合するのね。

## SLIDE: 第9章　Type 1とType 2、factの粒度を守る
@sec: 9-4
@code_label: 履歴の持ち方と、集計の粒度
@diagram: table | モデルと、効果と注意
@cols: 効果／注意
@size: 28
@row: Type 1 | 最新へ上書き、\n過去属性を失う
@row: Type 2 | 履歴保持。業務キーだけで\n全履歴へjoinしない
@row: fact粒度 | ヘッダー／明細の総額を\n重複SUMしない
```text
Type 1 は最新へ上書きし
  過去属性を失う

Type 2 は履歴を保持する
  業務キーだけで全履歴へ
  join しない

履歴を保存することと、
  fact が正しい版へ
  結びつくことは別
```
[L] めたん: 履歴を保存しておけば、結合は業務キーだけでよいのかしら。
[L] ずんだもん: それだけでは足りないのだ。履歴を保存することと、{fact|ファクト}が正しい版へ結びつくことは別なのだ。
[R] ずんだもん: 右の表。{Type 2|タイプツー}は履歴を保持する。業務キーだけで全履歴へ{join|ジョイン}しないのだ。ヘッダーと明細の総額を、重複して{SUM|サム}しないのだ。
[R] めたん: {Type 1|タイプワン}は最新へ上書きして、過去の属性を失うのね。

## SLIDE: 第9章　MVとMetric Viewが分析モデルに加わる
@sec: 9-4
@code_label: 事前集計と、定義の再利用
@diagram: ba | ディメンショナルモデルへの追加
@before: 現行 | factとdimension
@after: 新試験 | MVとMetric View\nが加わる
@result: 定義の再利用と事前集計は別
@note: CREATE文は公式で要確認
```text
Materialized View は
  結果を物理的に保持する
Metric View は
  指標定義を再利用する層

CREATE 文は公式で要確認
SCD の実装手順は新1

現行配点は 6% または 7% で要確認
新9の配点は 5%
```
[L] めたん: この分析モデルは、新試験でも{fact|ファクト}と{dimension|ディメンション}だけなのかしら。
[L] ずんだもん: 拡がるのだ。事前集計の{Materialized View|マテリアライズドビュー}と、定義を再利用する{Metric View|メトリックビュー}が明示されるのだ。
[R] ずんだもん: 結果のファイルを先に計算するのと、指標定義を権限のもとで再利用するのは、責務が違うのだ。
[R] ずんだもん: {CREATE|クリエイト}文は公式で要確認なのだ。{SCD|エスシーディー}の実装手順は、新1の{AUTO CDC|オートシーディーシー}なのだ。
[R] めたん: 現行の配点は{6%|ろくパーセント}または{7%|ななパーセント}で要確認、新9は{5%|ごパーセント}なのね。
