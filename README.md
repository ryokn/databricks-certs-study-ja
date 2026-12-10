# Databricks 認定資格 学習ノート（日本語）

個別に置いていた Databricks 認定の日本語学習教材を、試験ごとのディレクトリにまとめたリポジトリです。このリポジトリは **公開** です。[GitHub Pages](https://ryokn.github.io/databricks-certs-study-ja/)（`main` ブランチの `/`）から、HTML 教材をブラウザでそのまま閲覧できます。

履歴は `git subtree` で各元リポジトリから取り込んでいます。

## ブラウザで見る（GitHub Pages）

ベース URL は https://ryokn.github.io/databricks-certs-study-ja/ です。HTML 教材は次のリンクから開けます。

| 試験 | 内容 | 閲覧リンク |
|------|------|------------|
| Data Engineer Associate | 要点メモつき模擬問題（40問） | https://ryokn.github.io/databricks-certs-study-ja/data-engineer-associate/quiz/databricks-dea-quiz.html |
| Data Engineer Associate | 弱点分野クイズ（CI/CD） | https://ryokn.github.io/databricks-certs-study-ja/data-engineer-associate/quiz/weak-cicd-quiz.html |
| Data Engineer Associate | 弱点分野クイズ（取り込み） | https://ryokn.github.io/databricks-certs-study-ja/data-engineer-associate/quiz/weak-ingestion-quiz.html |
| Data Engineer Associate | 弱点分野クイズ（Lakeflow Jobs） | https://ryokn.github.io/databricks-certs-study-ja/data-engineer-associate/quiz/weak-lakeflow-jobs-quiz.html |
| Data Engineer Associate（初期版） | 練習問題（30問） | https://ryokn.github.io/databricks-certs-study-ja/data-engineer-associate/from-associate-grok/databricks-de-associate-practice.html |
| Data Engineer Professional | 学習ガイド | https://ryokn.github.io/databricks-certs-study-ja/data-engineer-professional/databricks-de-professional-study-guide.html |
| Data Engineer Professional | 模擬試験 | https://ryokn.github.io/databricks-certs-study-ja/data-engineer-professional/databricks-de-professional-mock-exam.html |
| Data Engineer Professional | 新ドメイン難問集 | https://ryokn.github.io/databricks-certs-study-ja/data-engineer-professional/databricks-de-professional-hard-new-domains.html |
| GenAI Engineer Associate | クイズ | https://ryokn.github.io/databricks-certs-study-ja/genai-engineer-associate/quiz.html |
| GenAI Engineer Associate | ずんだもん復習動画（MP4） | https://ryokn.github.io/databricks-certs-study-ja/genai-engineer-associate/videos/review-zundamon.mp4 |

## 試験一覧

| 試験 | ディレクトリ | 元リポジトリ | 元の公開範囲 |
|------|--------------|--------------|--------------|
| Data Engineer Associate | [`data-engineer-associate/`](data-engineer-associate/) | [databricks-data-engineer-associate](https://github.com/ryokn/databricks-data-engineer-associate) | 公開 |
| Data Engineer Associate（初期版・別系統） | [`data-engineer-associate/from-associate-grok/`](data-engineer-associate/from-associate-grok/) | [databricks-data-engineer-associate-grok](https://github.com/ryokn/databricks-data-engineer-associate-grok) | 非公開だった内容 |
| Data Engineer Professional | [`data-engineer-professional/`](data-engineer-professional/) | [databricks-data-engineer-professional-study-ja](https://github.com/ryokn/databricks-data-engineer-professional-study-ja) | 公開 |
| GenAI Engineer Associate | [`genai-engineer-associate/`](genai-engineer-associate/) | [genai-engineer-associate-study-notes](https://github.com/ryokn/genai-engineer-associate-study-notes) | 非公開だった内容 |

## 同じ試験の扱い

Associate は 2 系統あり、本文の重複はほとんどないため両方残しています。

- `data-engineer-associate/` を正本とします（要点メモ、40 問の模擬問題、弱点分野クイズ、ビルドスクリプト）。
- `from-associate-grok/` は別系統の 1 日集中ガイドと 30 問の練習 HTML です。同一ファイルのコピーは入れていません。

## メディア

- `genai-engineer-associate/videos/review-zundamon.mp4`（約 20MB）を含みます。
- 50MB を超えるファイルはありません。

## 元リポジトリについて

統合のマージ後、上記の元リポジトリはアーカイブできます。このリポジトリ側では、マージや元リポジトリのアーカイブは行いません。
