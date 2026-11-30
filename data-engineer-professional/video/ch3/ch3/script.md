# DEP 第3章 変換・クレンジング・品質（現行Section 3・10%／新試験 セクション3・12%）（非公式学習用・未公開）
<!-- 出典：学習ガイド §3.1〜3.2、付録A.6（ブランチ guide-remove-personal-schedule）。
公式：sql-ref-window-functions、joins、ldp/expectations、ingestion/auto-loader、structured-streaming/foreach（WINDOW/JOINの公式ページは英語版のみの記載あり）。
コード例は学習用の抜粋。main.study は演習用の例。
VARIANT と ai_query は付録A.6の新規項目であり、現行第3章の節ではないのでこの動画では扱わない。 -->

## SLIDE: 第3章　残す・まとめる・結ぶ
@sec: 3-1
@code_label: 顧客ごとに最新の1件を残す
@diagram: table | 3つの道具の役割
@cols: 何をするか
@size: 30
@row: Window | 行を残して、グループ内の\n順序や集計を計算
@row: GROUP BY | 粒度を変えてまとめる
@row: join | 関係する表を結ぶ
```sql
SELECT * EXCEPT (rn) FROM (
  SELECT *,
    ROW_NUMBER() OVER (
      PARTITION BY customer_id
      ORDER BY changed_at DESC,
               event_id DESC
    ) AS rn
  FROM main.study.customer_events
) WHERE rn = 1;
```
[L] めたん: 変換の章は、まず{Window|ウィンドウ}と結合と集計なのね。
[L] ずんだもん: 左は、顧客ごとに最新の1件を残す例なのだ。行を残したまま、グループ内の順番を計算しているのだ。
[R] ずんだもん: 右の比較表を見るのだ。{Window|ウィンドウ}は行を残す。{GROUP BY|グループバイ}は粒度を変えてまとめる。{join|ジョイン}は関係する表を結ぶのだ。
[R] めたん: 似た結果に見えても、残すのかまとめるのかで意味が変わる、ということね。
[R] ずんだもん: そうなのだ。先に、どの道具で何を残すかを決めるのだ。

## SLIDE: 第3章　計算の前に契約を決める
@sec: 3-1
@code_label: 先に決める4つのこと
@diagram: table | 道具と、先に確認する契約
@cols: 先に決めること
@size: 28
@row: ROW_NUM\n/ RANK | 一件だけ残すか、\n同順位を残すか
@row: ROWS /\nRANGE | 物理行ベースか、\n順序値ベースか
@row: LEFT JOIN | 右側のWHEREで\n実質innerにならないか
@row: SUM /\nCOUNT | NULL、重複、\njoin後の粒度
```text
計算の前に決めること

  1. 粒度
  2. キーの一意性
  3. 順序
  4. window frame

似た出力でも、重複やNULL、
期間の意味で誤集計する
```
[L] めたん: 同じ関数でも、結果がずれることがあるのはなぜかしら。
[L] ずんだもん: 似た出力でも、重複や{NULL|ヌル}、期間の意味で誤集計するからだ。左のとおり、粒度、キーの一意性、順序、枠を先に決めるのだ。
[R] ずんだもん: 右の表が、その契約なのだ。一件だけ残すなら{ROW_NUMBER|ロウナンバー}。同順位を残すなら{RANK|ランク}を疑うのだ。
[R] ずんだもん: {ROWS|ロウズ}は物理行、{RANGE|レンジ}は順序の値ベース。{LEFT JOIN|レフトジョイン}のあと、右側に{WHERE|ウェア}を置くと、実質インナーになり得るのだ。
[R] めたん: {SUM|サム}や{COUNT|カウント}は、結合したあとの粒度も見ないとだめなのね。

## SLIDE: 第3章　非一意なjoinで金額が膨らむ
@sec: 3-1
@code_label: 次元を結合してから合計する
@diagram: flow | キーが非一意だと何が起きるか
@node: 売上事実 join 顧客次元
@node: 次元のキーが非一意
@node: SUMすると金額が膨らむ
@note: SUM(DISTINCT)はキー対応の代わりではない
```sql
SELECT d.region,
  SUM(f.amount) AS sales
FROM main.study.orders f
JOIN main.study.dim_customer d
  ON f.customer_id
   = d.customer_id
GROUP BY d.region;
```
[L] めたん: 左のように次元表を結合してから合計する、よくある形ですわ。
[L] ずんだもん: 右の流れを見るのだ。次元のキーが非一意だと、事実の行が増えて、{SUM|サム}した金額が膨らむのだ。
[R] めたん: それなら、{SUM DISTINCT|サム ディスティンクト}で重複を除けばいいのでは？
[R] ずんだもん: それは正しいキー対応の代わりにはならないのだ。同じ金額が本当に二度ある場合まで消してしまうのだ。
[R] ずんだもん: 先に、結合キーが一意かを確かめるのだ。

## SLIDE: 第3章　WHEREとHAVING、LEFT JOINの条件
@sec: 3-1
@code_label: 集約の前後で条件を分ける
@diagram: table | 条件を、どこにかけるか
@cols: 見る対象
@size: 28
@row: WHERE | 集約前の各行
@row: HAVING | 集約後のグループ
@row: LEFT JOIN\n+右WHERE | 非一致行が落ち、\n実質INNER
```sql
SELECT customer_id,
  SUM(amount) AS total
FROM main.study.orders
WHERE amount > 0
GROUP BY customer_id
HAVING SUM(amount) >= 1000;
```
[L] めたん: 左の{WHERE|ウェア}と{HAVING|ハビング}、両方あると迷いそうですわ。
[L] ずんだもん: {WHERE|ウェア}は集約前の各行、{HAVING|ハビング}は集約後のグループを見るのだ。左は、正の行だけを足して、合計が1000以上の顧客を残しているのだ。
[R] ずんだもん: 右の表の3行目もひっかけなのだ。{LEFT JOIN|レフトジョイン}のあと、右側の列で{WHERE|ウェア}すると、非一致の行が落ちて実質インナーになるのだ。
[R] めたん: 外側結合のつもりが、条件の置き場所で意味が変わるのね。
[R] ずんだもん: そうなのだ。条件を、いつ、どの表にかけるかを先に読むのだ。

## SLIDE: 第3章　隔離は破棄の代わりではない
@sec: 3-2
@code_label: 同じ規則からvalidフラグを作る
@diagram: flow | 正常と隔離へ分岐する
@node: 同じ品質規則
@node: validフラグを作る
@node: 正常へ || 隔離へ
@note: 破棄だけでは原因分析と再処理ができない
```sql
SELECT *,
  coalesce(
    amount >= 0
    AND customer_id IS NOT NULL,
    false
  ) AS valid
FROM main.study.raw_orders;
```
[L] めたん: 品質の話になると、不正な行は捨てればよい、と考えそうですわ。
[L] ずんだもん: 破棄だけでは、原因の分析や再処理の要件を満たさないのだ。左のように、同じ品質規則から{valid|バリッド}フラグを作るのだ。
[R] ずんだもん: 右の流れ図。同じ規則でフラグを付けて、正常と隔離の二系統へ分岐するのだ。
[R] めたん: 隔離先に残すから、あとで直して入れ直せる、ということね。
[R] ずんだもん: そうなのだ。検証できて、修復できる形にするのが目的なのだ。

## SLIDE: 第3章　違反した行の4つの扱い
@sec: 3-2
@code_label: 先に決める、4つの扱い
@diagram: table | 違反行をどう扱うか
@cols: 違反行 | 影響
@size: 28
@row: EXPECT\n（記録） | 保持 | メトリクスで観測
@row: DROP ROW | 破棄 | 他の正常行は継続
@row: FAIL\nUPDATE | 更新を失敗 | 不整合の公開を止める
@row: quarantine | 別出力へ保存 | 原因分析・再処理を\n可能に
```text
先に決めること

  残して観測するのか
  落として進めるのか
  更新を止めるのか
  別出力に残すのか

同じ規則を
  4つの扱いに使い分ける
```
[R] めたん: 違反した行の扱い方は、ひとつではないのね。
[R] ずんだもん: 右の表で選ぶのだ。{EXPECT|エクスペクト}の記録は行を残して、メトリクスで観測するのだ。
[R] ずんだもん: {DROP ROW|ドロップロウ}は違反行だけ破棄して、ほかの正常行は続ける。{FAIL UPDATE|フェイルアップデート}は更新自体を失敗させて、不整合の公開を止めるのだ。
[L] ずんだもん: 左の隔離は、別出力へ保存するのだ。原因分析と再処理を可能にするのだ。
[L] めたん: 記録、破棄、失敗、隔離。先に、残したいのか止めたいのかを決めるのね。

## SLIDE: 第3章　NOTと_rescued_dataは別の話
@sec: 3-2
@code_label: 不明はfalseにする例
@diagram: grid | 混同しやすい2つのもの
@card: NOT\n(条件) | NULLを自動では\ntrueにしない
@card: rescued\ndata | 解析・スキーマの救済。\n負額などの業務判定ではない
```sql
-- NULLの比較はNULL
-- NOTしても自動では真にならない
SELECT *,
  coalesce(
    amount >= 0
    AND customer_id IS NOT NULL,
    false
  ) AS valid
FROM main.study.raw_orders;
```
[L] めたん: 左で{coalesce|コアレッス}しているのは、なぜかしら。
[L] ずんだもん: 金額が{NULL|ヌル}だと、比較の結果も{NULL|ヌル}になるのだ。{NOT|ノット}したからといって、自動では真にならない。不明は偽にする、という例なのだ。
[R] ずんだもん: 右の整理図。{_rescued_data|レスキュードデータ}は、解析やスキーマの救済なのだ。負の金額のような、業務ルールの判定器ではないのだ。
[R] めたん: 読み取れたことと、業務として正しいことは別、ということね。
[R] ずんだもん: そうなのだ。どちらも、品質規則の代わりにはならないのだ。

## SLIDE: 第3章　クラシック分岐と新試験での読み替え
@sec: 3-2
@code_label: クラシックで分岐する場合
@diagram: ba | 現行3.2から新3へ
@before: 現行 | Lakeflowと\nクラシックの隔離
@after: 新試験 | 隔離・削除・\nエラーに一本化
@result: クラシック隔離は新試験の目標外
@note: 複数出力を一つの原子的更新と思わない
```text
クラシックで分岐する場合

  分岐先を自分で書く
  再実行は冪等に設計する

  複数の出力先が
  自動で一つの
  原子的更新にはならない

  foreachBatch 等で設計する
```
[L] めたん: クラシックの{Auto Loader|オートローダー}でも、同じ隔離ができるのでは？
[L] ずんだもん: できる場合はあるのだ。ただし左のとおり、分岐先と再実行の冪等性は自分で設計するのだ。
[L] ずんだもん: 複数の出力が、自動で一つの原子的な更新になるとは考えないのだ。
[R] ずんだもん: 右の前後比較。現行は{Lakeflow|レイクフロー}とクラシックの隔離が並ぶ。新試験は{expectation|エクスペクテーション}に一本化され、隔離、削除、エラーを実装するのだ。
[R] めたん: クラシックで隔離先を自作する目標は、外れるのね。
[R] ずんだもん: そうなのだ。表の4つの意味は、新試験でもそのまま使えるのだ。
