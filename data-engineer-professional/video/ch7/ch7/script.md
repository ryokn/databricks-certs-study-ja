# DEP 第7章 取り込み・取得（現行Section 2・7%／新試験 セクション2・12%）（非公式学習用・未公開）
<!-- 出典：学習ガイド §7.1〜7.2、付録A.3・A.5（ブランチ guide-remove-personal-schedule）。
公式：ingestion、cloud-object-storage/auto-loader、ingestion の形式、kafka、cdf、streaming-delta。
コード例は学習用の抜粋。main.study は演習用の例。 -->

## SLIDE: 第7章　入力源と形式に合う読み方を選ぶ
@sec: 7-1
@code_label: 読み方を組み合わせる
@diagram: table | 症状ではなく、形式の読み方
@cols: 読み方の軸
@size: 28
@row: Delta /\nParquet\nORC / AVRO | 対応するreaderとスキーマ
@row: JSON / CSV\nXML | パース、型、壊れた入力・\n救済を検討
@row: Text /\nBinary | 文字列やバイナリの意味を定義
@row: Kafka等 | 専用source・認証・\noffsetとpayloadのdecode
```text
ファイルとメッセージバスでは
  進捗・認証・スキーマの
  扱いが違う

合わせること
  ソースコネクタ
  形式の reader
  状態と救済
```
[L] めたん: 取り込みの章ね。ファイルもメッセージも、同じ読み方でよいのかしら。
[L] ずんだもん: そうは限らないのだ。入力源と形式に合う読取り方式を選ぶのだ。ファイルとメッセージバスでは、進捗、認証、スキーマの扱いが違うのだ。
[R] ずんだもん: 右の表。形式ごとの読み方の軸を、先に押さえるのだ。
[R] めたん: ソースのコネクタ、形式のリーダー、状態と救済を組み合わせるのね。

## SLIDE: 第7章　Kafkaは専用sourceで読む
@sec: 7-1
@code_label: ファイル読みと専用source
@diagram: grid | ファイルとバスで違うもの
@card: 進捗 | ファイルは増分一覧。\nバスはoffset
@card: 認証 | 環境に応じて\n別に指定する
@card: スキーマ | バスはpayloadを\ndecodeする
```python
parquet_df = (spark.read
    .format('parquet')
    .load(parquet_path))

kafka_df = (spark.readStream
    .format('kafka')
    .option(
        'kafka.bootstrap.servers',
        broker)
    .option('subscribe', topic).load())
```
[L] めたん: {Kafka|カフカ}のトピックも、ファイルパスとして読めばよいのかしら。
[L] ずんだもん: そうはしないのだ。対応する{source|ソース}を使うのだ。認証などの必要設定は、環境に応じて別途指定するのだ。
[L] ずんだもん: 左は、{parquet|パーケット}のファイル読みと、{Kafka|カフカ}の専用{source|ソース}の例なのだ。
[R] めたん: バスでは、オフセットとペイロードのデコードも見るのね。

## SLIDE: 第7章　同じ設定ですべての形式は読めない
@sec: 7-1
@code_label: 形式ごとの読み方と救済
@diagram: grid | 混同してはいけないもの
@card: Auto\nLoader | 形式ごとに設定は違う
@card: 提供範囲 | 公式で要確認
@card: rescued\ndata | スキーマ救済であり\n業務品質判定ではない
```text
全形式が同じ Auto Loader
  設定で読けるわけではない

コネクタ・Runtime・
  ライブラリは公式で要確認

rescued data は
  業務品質の判定器ではない
```
[L] めたん: 列挙された形式は、同じ{Auto Loader|オートローダー}の設定で全部読めるのかしら。
[L] ずんだもん: そういう意味ではないのだ。形式ごとに読み方は違うのだ。クラウド別のコネクタや{Runtime|ランタイム}、ライブラリの対応は、公式で確認するのだ。
[R] ずんだもん: 右の整理図。{_rescued_data|レスキュードデータ}はスキーマの救済であって、業務品質の判定器ではないのだ。
[R] めたん: 壊れた入力の扱いと、業務ルールの判定は分けるのね。

## SLIDE: 第7章　新試験では列挙される形式が変わる
@sec: 7-1
@code_label: 列挙の入替を押さえる
@diagram: ba | 名指しされる形式の変化
@before: 現行 | ORC / AVRO\nとXML・テキスト
@after: 新試験 | Icebergを追加\nバスを3つ明示
@result: 読めなくなったわけではない
@note: DV等はIcebergに最初から同じには付かない
```text
新試験が名指しする形式
  Delta / Parquet / JSON
  Iceberg / CSV / バイナリ
  Kafka / Kinesis / Pub/Sub

ORC、AVRO、XML、テキストは
  列挙から外れる
  読めなくなったのではない

新2は12%。共有も入る
```
[L] めたん: この列挙は、新試験でもそのままなのかしら。
[L] ずんだもん: 入替があるのだ。新試験が名指しするのは、{Delta|デルタ}、{Parquet|パーケット}、{JSON|ジェイソン}なのだ。
[L] ずんだもん: {Iceberg|アイスバーグ}、{CSV|シーエスブイ}、バイナリも入る。バスは{Kafka|カフカ}、{Kinesis|キネシス}、{Pub/Sub|パブサブ}と明示されるのだ。
[R] ずんだもん: {ORC|オーアールシー}、{AVRO|アブロ}、{XML|エックスエムエル}、テキストは列挙から外れる。読めなくなったわけではないのだ。
[R] めたん: {Iceberg|アイスバーグ}は着地形式として加わるのね。削除ベクターなどは、最初から同じようには付かないのね。
[R] ずんだもん: そうなのだ。新2は配点が{12%|じゅうにパーセント}になる。共有とフェデレーションも、この区分へ入るのだ。

## SLIDE: 第7章　履歴を上書きせずDeltaへ足す
@sec: 7-2
@code_label: 新規データを追記する
@diagram: grid | 合わせておく契約
@card: 追記契約 | 履歴を上書きせず足す
@card: schema | 上流と下流で合わせる
@card: チェック\nポイント | 再実行時の\n重複防止を検討
```python
(batch_df.write
    .format('delta')
    .mode('append')
    .saveAsTable('main.study.events'))
```
[L] めたん: 届いたデータは、毎回テーブルを作り直せばよいのかしら。
[L] ずんだもん: 追記専用は、履歴を上書きせず、新規データを{Delta|デルタ}へ足すパターンなのだ。
[L] ずんだもん: 左のように、{append|アペンド}で足す。追記の契約、{schema|スキーマ}、{checkpoint|チェックポイント}と再実行時の重複防止を合わせるのだ。
[R] めたん: 同じ保存層から、バッチ分析と増分処理を繋ぎやすくするのね。

## SLIDE: 第7章　同じ保存層でバッチとStreamingをつなぐ
@sec: 7-2
@code_label: 同じ表を増分で読む
@diagram: flow | 同じ表をバッチと増分で使う
@node: バッチで append
@node: 同じ Delta 表へ保存
@node: readStream.table で増分
@note: checkpointはクエリ専用の永続パス
```python
stream_df = spark.readStream.table(
    'main.study.events')
```
[L] めたん: ストリーミングで読むときは、何を指定するのかしら。
[L] ずんだもん: {readStream|リードストリーム}で同じ表を読むのだ。{start|スタート}するときは、クエリ固有の永続{checkpoint|チェックポイント}と{sink|シンク}を指定するのだ。
[R] ずんだもん: 右の流れ図。バッチで足した表を、増分の入力にもするのだ。
[R] めたん: {checkpoint|チェックポイント}を、別のクエリと共有しないのね。

## SLIDE: 第7章　上流の契約で下流の読み方を変える
@sec: 7-2
@code_label: 追記と更新では設計が違う
@diagram: table | 上流の契約と、下流の設計
@cols: 下流の設計
@row: 追記のみ | 通常の増分readを検討
@row: 更新・削除あり | CDF等で変更を\n適用する設計を検討
```text
append モードだけでは
  業務イベントの
  二重登録まで防げない

変更コミットを
  読み飛ばしても
  下流が正しい現在状態に
  なるとは限らない
```
[L] めたん: {append|アペンド}で書いておけば、二重登録も防げるのかしら。
[L] ずんだもん: それだけでは防げないのだ。{append|アペンド}モードだけで、業務イベントの二重登録まで防げるわけではないのだ。
[R] ずんだもん: 右の表。追記だけなら通常の増分{read|リード}を検討する。更新や削除があるなら、{CDF|シーディーエフ}等で変更を適用する設計を検討するのだ。
[R] めたん: 変更コミットを読み飛ばしても、下流が正しい現在状態になるとは限らないのね。

## SLIDE: 第7章　追記専用パイプラインは独立目標から外れる
@sec: 7-2
@code_label: 現行2.2から新1・新5へ
@diagram: ba | 独立目標からの読み替え
@before: 現行 | Deltaの追記専用\nが独立目標
@after: 新試験 | 独立目標からは\n外れる
@result: STは新1、CDFは新5に残る
@note: 製品から追記が消えたわけではない
```text
現行は独立した目標

新試験では
  独立目標から外れる

追記ログを ST で受ける設計は
  新1の ST と
  新5の CDF の話として残る
```
[L] めたん: この追記専用の目標は、新試験でもそのまま残るのかしら。
[L] ずんだもん: 独立した目標からは外れるのだ。製品から追記が消えたわけではないのだ。
[R] ずんだもん: 追記しかないログを{Streaming Table|ストリーミングテーブル}で受ける設計は、新1の{ST|エスティー}と、新5の{CDF|シーディーエフ}の話として残るのだ。
[R] めたん: 独立目標として深追いせず、残る文脈で押さえるのね。
