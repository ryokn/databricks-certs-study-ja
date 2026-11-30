# 図1 同じソースをdevからprodへ昇格させる流れ

本文：[guide-ch1.md](../guide-ch1.md) の「1.1 Bundles向けのPythonプロジェクト構造」。

```mermaid
flowchart LR
  G["Git<br/>同じソース"] --> T["CIで<br/>テスト"]
  T --> D["deploy<br/>-t dev"]
  D --> P["deploy<br/>-t prod"]
  N["ノートブックを<br/>手でコピー"] -. "再現不可" .-x P
```

画像版（動画で使用）：[png/fig1-bundle-promotion.png](png/fig1-bundle-promotion.png)　／　SVG：[fig1-bundle-promotion.svg](fig1-bundle-promotion.svg)
