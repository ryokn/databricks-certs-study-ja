# 図3 三つの「CDC」の担当（運ぶ・適用・公開）

本文：[guide-ch1.md](../guide-ch1.md) の「1.7 AUTO CDCとSCD Type 1／2」。

```mermaid
flowchart LR
  S[("業務DB")] -->|"① 運ぶ<br/>Connect"| E["CDC表"]
  E -->|"② 適用<br/>AUTO CDC"| A["SCD表"]
  A -->|"③ 公開<br/>CDF"| F["下流"]
```

画像版（動画で使用）：[png/fig3-three-cdc.png](png/fig3-three-cdc.png)　／　SVG：[fig3-three-cdc.svg](fig3-three-cdc.svg)
