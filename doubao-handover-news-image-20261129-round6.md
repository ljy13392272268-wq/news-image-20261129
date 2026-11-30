# 新闻1129 第 6 轮评审说明（v5 复审）

## 本轮要审什么

v5 是终版按第 5 轮评审意见修完的版本，已经推到 GitHub main，commit
`e3d5f43bcf16f0114f7590b5deff84e709006ef4`。请对 v5 做一次完整复审，给出结论：
能交付（CAN SUBMIT）还是不能，并列出全部 P0 / P1 / P2。

仓库：`ljy13392272268-wq/news-image-20261129`（公开）。
要审的文件（该 commit 的 raw 链接）：

- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/e3d5f43bcf16f0114f7590b5deff84e709006ef4/stories.py
- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/e3d5f43bcf16f0114f7590b5deff84e709006ef4/render.py
- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/e3d5f43bcf16f0114f7590b5deff84e709006ef4/entry.png.b64
- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/e3d5f43bcf16f0114f7590b5deff84e709006ef4/VERIFY-v5.md

本期：2026 年 11 月 29 日（周日）的世界新闻汇总成一张 1024×1024 新闻头版。
40 条（3 大 + 12 小 + 25 简讯），FINAL EDITION，压版时间 14:22 UTC 30 NOV。

## v5 相对终版改了什么（第 5 轮逐项）

- P0-1：4 条错日期简讯全部换成已核实的 29 日简讯：30 号英格兰 T20
  锁定系列赛（Reuters，29 日 SCG，Marsh 119 徒劳）；31 号莫亨巴根 1–0
  东孟加拉加尔各答德比（IANS，29 日，Maclaren 67'）；35 号内马尔 500
  球、桑托斯 3–2 维多利亚（Supersport，29 日）；38 号安哥拉沙滩足球
  非洲杯 5–4 毛里塔尼亚（CAF，29 日 Saly）。地区分布不变（OCE / SAS /
  SAM / AFR），地区条仍合计 40。
- P0-2：卡 14 航班数字改成 6,250+ 延误、649 取消，by 8:30pm ET，
  来源 FlightAware · BBC。
- P1-1：地图 15 号 Gaza 点回到真实投影位置（34.5°E / 31.5°N），不再
  落在北非；防撞改动的是 Hormuz / Lusail 的点。
- P1-2：卡 6 "Timber's header" 改成 "Timber's late leveller"（83 分钟角球
  蹭髋部入网，路透 / Timber 本人确认）。
- P2-1：时间轴 12 刻度上移 4px；大卡重排；标题上移；DATE CHECK 上移；
  页脚两行拉开；大陆多边形钳进地图框。
- P2-2：inset 引线重排：9 号锚点移出 4 号圆圈，7 号引线缩到 4.5px，
  3 号左移离右框 5px。
- P2-3：小卡横幅统一用地区条代码（WEU / SAM / EAS / NAM 等），窄段
  CAM / SEA 加 8pt 代码标签。
- P2-4：卡 12 改成 "97 applied per post"（官方 97:1）；卡 10 横幅改成
  "RESULTS FEB · SAM"，"results wait until February" 措辞已删。
- P2-5：压版时间改成 "14:22 UTC 30 NOV"（实际渲染时间 + 日期）。
- P2-6：2,500 已放进卡 10 正文（见下）。

## 请特别确认的两处——第 5 轮评审本身的错误

第 5 轮评审有两处写错了，v5 没有按错的改，请在复审里确认 v5 的做法是对的：

1. 卡 14 的数字：第 5 轮说 AP 报道 "6,400+ 延误 / 130+ 取消"，这个
   数字在任何来源里都找不到（CNN 晚 8:30 是 6,200+ / 100+；USA Today
   晚 6 点是 5,280 / 123）。v5 用的是 BBC 引用的 FlightAware 晚 8:30
   快照：6,250+ 延误、649 取消，by 8:30pm ET。请核实 BBC 原文，确认
   6,250 / 649 是对的。
2. 2,500 的卡号：第 5 轮把它写成卡 15（Gaza），错了——2,500 个安置点
   是厄瓜多尔的（卡 10），第 4 轮的要求是保留并改措辞（"2,500
   contingency sites"）。v5 已把它放进卡 10 正文："Turnout topped 80%;
   34 stations moved, 2,500 contingency sites." 卡 15 从未含此数字。

## 评审要求（请逐条做到）

- 通读 stories.py、render.py、VERIFY-v5.md；把 entry.png.b64 解码成图，
  目视全图和地图 / 时间轴 / 地区条 / 页脚裁图。
- 核实全部 40 条的日期和事实：每条必须是 29 日发生或 29 日首次报道的
  新闻，重点核 4 条新换的简讯（30 / 31 / 35 / 38）和卡 14 的航班数字。
- 检查地图 15 号点是否在加沙真实位置、inset 引线是否还有歧义、地区
  条计数是否合计 40、每张卡正文是否恰好 2 行、无重叠无截断。
- **每一项都要给出核实结果，不许留 "未核实 / 没验 / 跑不了"。**
  如果某项你暂时验不了，请自己想办法验（换来源、换工具），不要把
  未核实项留给下一轮。
- 结论写明：能交付还是不能；P0 / P1 / P2 各几条，每条一句话 + 证据。
  如果能交付，请说清还有没有非阻塞的小问题。

## 背景（供参考，不用复述）

- 前 4 轮：v1→v4，轮轮修完，第 4 轮结论 CAN SUBMIT（0 P0、0 新 P1、
  0 未核实），6 个 P2 留到终版。第 5 轮审的是终版（40 条），结论
  NOT SUBMITTABLE，2 P0 + 2 P1 + 6 P2 + 1 未核实——v5 就是修这批。
- 绝不能再用的旧新闻：华为欺诈案判决（11 月 24 日）、COP31 无协议
  闭幕（11 月 22 日）。29 日之前发生的新闻不能当 29 日新闻。
- 厄瓜多尔：只报投票 + 80%+  turnout + 34 个投票站搬迁 + 2,500 个
  安置点，终选结果 2027 年 2 月才出，不要写获胜者。
- Hormuz 三油轮触雷是伊朗单方面说法（CLAIM），CENTCOM 说主航道
  无水雷，卡上必须保留 CLAIM 标注和双方说法。
