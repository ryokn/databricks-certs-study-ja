# Data Engineer Professional 解説動画のソース

ずんだもん・四国めたんによる非公式の解説動画です。公式教材・公式試験問題の転載ではなく、合格を保証するものでもありません。

## 第0章の完成動画（git 管理外）

- ローカルファイル名: `dep-pro-ch0.mp4`
- 長さ: 13:20.6
- この mp4 は git に含めていません。
- YouTube（限定公開）: [第0章（13:20）](https://youtu.be/CadS9Lccr9o)

第0章の台本は `ch0/ch0-all/script.md`、チャプターは `ch0/chapters_ch0.txt`、YouTube 用概要欄の草稿は `ch0/youtube_description_ch0.txt`（リポジトリ直下の同名ファイルと同じ内容）です。ビルドは `ch0/build_ch0.py` です。

## 各話の長さ

完成済み mp4 の ffprobe による長さです（エンドカード約4秒を含みます）。mp4 自体は git 管理外です。

| 話 | ローカルファイル名 | 長さ | ソース |
|---|---|---:|---|
| 第0章 試験概要 | `dep-pro-ch0.mp4` | 13:20.6 | `ch0/` |
| 第1章 コード開発 | `dep-pro-ch1-sample.mp4` | 6:02.5 | `ch1/video/` |
| 第2章 コスト・性能最適化 | `dep-pro-ch2.mp4` | 6:08.7 | `ch2/` |
| 第3章 変換・クレンジング・品質 | `dep-pro-ch3.mp4` | 4:05.6 | `ch3/` |
| 第4章 モニタリング・アラート | `dep-pro-ch4.mp4` | 5:58.5 | `ch4/` |
| 第5章 セキュリティ・コンプライアンス | `dep-pro-ch5.mp4` | 5:27.1 | `ch5/` |
| 第6章 デバッグ・デプロイ | `dep-pro-ch6.mp4` | 4:47.4 | `ch6/` |
| 第7章 取り込み・取得 | `dep-pro-ch7.mp4` | 3:15.3 | `ch7/` |
| 第8章 ガバナンス | `dep-pro-ch8.mp4` | 2:47.5 | `ch8/` |
| 第9章 モデリング | `dep-pro-ch9.mp4` | 4:10.7 | `ch9/` |
| 第10章 共有・フェデレーション | `dep-pro-ch10.mp4` | 4:04.1 | `ch10/` |
| 付録A 新試験9分野 | `dep-pro-appA.mp4` | 9:32.6 | `appA/` |

## ビルド

共通の描画・音声キットは `kit/` です。第10章・付録A向けに、タイトルから「第10章」「付録A」を除く正規表現が入っています。各章ディレクトリの `kit` はここにsymlinkしています。

BGM 音源と Noto Sans CJK フォントは git に入れていません。配置方法は `kit/assets/README.md` と `CREDITS.md` を見てください。VOICEVOX Engine が必要です。

```bash
# 例: 第0章
python3 ch0/build_ch0.py
# 例: 第2章
python3 ch2/build_ch2.py
# 例: 付録A
python3 appA/build_appA.py
```

クレジット（エンドカードと概要欄）:

```
VOICEVOX:ずんだもん / VOICEVOX:四国めたん
BGM：昼下がり気分（KK / OpenTracks）
```
