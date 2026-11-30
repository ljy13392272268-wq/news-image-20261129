# 新闻1129 第 8 轮评审说明（v7 复审）

## 本轮要审什么

v7 是 v6 按第 7 轮评审意见修完的版本，已经推到 GitHub main，commit
`0d8c2907393e41648758714fbd6e4ee0f7475c70`。请对 v7 做一次完整复审，给出
结论：能交付（CAN SUBMIT）还是不能，并列出全部 P0 / P1 / P2。

仓库：`ljy13392272268-wq/news-image-20261129`（公开）。
要审的文件（该 commit 的 raw 链接）：

- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/0d8c2907393e41648758714fbd6e4ee0f7475c70/stories.py
- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/0d8c2907393e41648758714fbd6e4ee0f7475c70/render.py
- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/0d8c2907393e41648758714fbd6e4ee0f7475c70/entry.png.b64
- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/0d8c2907393e41648758714fbd6e4ee0f7475c70/VERIFY-v7.md

本期：2026 年 11 月 29 日（周日）的世界新闻汇总成一张 1024×1024 新闻头版。
40 条（3 大 + 12 小 + 25 简讯），FINAL EDITION，压版时间 18:39 UTC 30 NOV。

## v7 相对 v6 改了什么（第 7 轮逐项）

- P1-1：东京 13 号点防撞 offset 改成先试 (6,−4)，落在 (224.4, 835.3)
  = 149.1°E / 40.3°N 日本近海，距北京 20.6 px，世界地图引线加粗到
  2 px。
- P1-2：伯尔尼 9 号引线起点从 (309, 880) 移到 (312, 878)，距日内瓦
  中心 8.06 px（圆半径 6 + 线半宽 1），引线不再从日内瓦点圆内起画。
- P2-1：卡 10 横幅 "RESULTS FEB" 改成 "COUNTING NOW · SAM"（见下）。
- P2-2：卡 3 正文 "will halt" 改成 "would halt"。
- P2-3：简讯 25 "Kharkiv strikes injure 11" 改成 "injure 14, two
  children"，来源改成 Kyiv Independent。
- P2-4：底部两栏标题移到 y=785、改 11 pt（见下）。
- P2-5：海湾 inset 50×34 → 54×38（26, 882），水道加宽，点内数字
  9 pt → 8 pt。
- P2-6：欧洲定位框改成 L 形——原 [124, 809, 142, 839] 加顶部延伸
  [142, 809, 152, 832]，覆盖到 lon 33.1，基辅在框内；延伸底缘
  y=832 距 Gaza 点顶缘 835 有 2 px 空隙。
- P2-7：不用改（见下）。
- P2-8：卡 1 场景 "RIGHT BLOC · MAJORITY 176" 改成 "176 TO GOVERN"。
- P2-9：DATE CHECK "MON 30 Duterte trial not yet held" 改成
  "MON 30 Duterte trial opens — not 29 Nov news"。
- P2-10：KPI "Ebola deaths in Congo" 改成 "DRC Ebola deaths"。
- P2-11：地区条标签全部居中；CAM / SEA 堆叠代号 8 pt → 7 pt，
  数字与代号留 1 px 间距。
- P2-12：简讯 23 ">78%" 改成 "79.5%"；卡 12 "97 applied per post"
  改成 "97 qualified per post"。

## 请特别确认的两处判断

- P2-1：评审首选 "FINAL RESULTS FEB · SAM" 实测 160.1 px，排不进
  OFFICIAL 标签前的约 154 px，所以用了 "COUNTING NOW · SAM"
  （139.1 px）。CNE 29 日晚 18:00–18:30 已在 SIER 平台滚动初步
  结果，"COUNTING NOW" 在压版时间是准确的。请确认这个取舍可以。
- P2-4：评审建议栏目头下移 4–6 px，但移到 y=786 或更低会碰到首行
  简讯（墨迹起于 798），所以只移到 y=785、改 11 pt——标题墨迹
  788–796，小卡底边 784（间隔 4 px），首行简讯墨迹 798（间隔
  2 px），碰边问题已解决。请确认这个取舍可以。

## 第 7 轮评审本身的一处错误

评审说交接说明写“欧洲 8 点”，这个说法是错的：第 6 轮交接、第 7 轮
交接、VERIFY-v6.md 全文都查过，没有任何地方写“欧洲 8 点”。欧洲
inset 实际就是 7 个点（1, 3, 4, 5, 6, 7, 9），7+2（海湾）+6（世界
地图）=15，与 15 张卡对应。点数已写死在 VERIFY-v7.md 的 "Map point
counts" 一节，请核实这个数是对的，不要再误判。

## 评审要求（请逐条做到）

- 通读 stories.py、render.py、VERIFY-v7.md；把 entry.png.b64 解码成图，
  目视全图和地图（东京、伯尔尼、海湾 inset、欧洲 L 形框）/ 时间轴 /
  地区条 / 页脚裁图。
- 核实全部 40 条的日期和事实：每条必须是 29 日发生或 29 日首次报道的
  新闻。重点核：东京点是否在海上、引线是否指向东京；伯尔尼引线是否
  还连着日内瓦点；海湾 inset 是否可读；L 形框是否覆盖基辅又不压
  Gaza 点；卡 10 横幅、卡 3、简讯 25、简讯 23、卡 12 的新写法。
- 检查地图各点是否在正确位置、地区条计数是否合计 40、每张卡正文是否
  恰好 2 行、无重叠无截断、大卡标题是否还有孤字。
- **每一项都要给出核实结果，不许留 "未核实 / 没验 / 跑不了"。**
  如果某项你暂时验不了，请自己想办法验（换来源、换工具），不要把
  未核实项留给下一轮。
- 结论写明：能交付还是不能；P0 / P1 / P2 各几条，每条一句话 + 证据。
  如果能交付，请说清还有没有非阻塞的小问题。

## 背景（供参考，不用复述）

- 前 7 轮：v1→v7，轮轮修完。第 4 轮结论 CAN SUBMIT，第 5 轮审终版
  NOT SUBMITTABLE，第 6 轮审 v5 CANNOT SUBMIT，第 7 轮审 v6 NOT YET
  （P0=0、P1=2、P2=12、未核实 0）——v7 就是修这批。
- 绝不能再用的旧新闻：华为欺诈案判决（11 月 24 日）、COP31 无协议
  闭幕（11 月 22 日）。29 日之前发生的新闻不能当 29 日新闻。
- 厄瓜多尔：只报投票 + 80%+ turnout + 34 个投票站搬迁 + 2,500 个
  安置点，终选结果 2027 年 2 月才出，不要写获胜者。
- Hormuz 三油轮触雷是伊朗单方面说法（CLAIM），CENTCOM 说主航道
  无水雷，卡上必须保留 CLAIM 标注和双方说法。
