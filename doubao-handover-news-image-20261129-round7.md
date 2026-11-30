# 新闻1129 第 7 轮评审说明（v6 复审）

## 本轮要审什么

v6 是 v5 按第 6 轮评审意见修完的版本，已经推到 GitHub main，commit
`9db6fb10d3e08139abe6078d6bef45e308283dee`。请对 v6 做一次完整复审，给出
结论：能交付（CAN SUBMIT）还是不能，并列出全部 P0 / P1 / P2。

仓库：`ljy13392272268-wq/news-image-20261129`（公开）。
要审的文件（该 commit 的 raw 链接）：

- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/9db6fb10d3e08139abe6078d6bef45e308283dee/stories.py
- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/9db6fb10d3e08139abe6078d6bef45e308283dee/render.py
- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/9db6fb10d3e08139abe6078d6bef45e308283dee/entry.png.b64
- https://raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/9db6fb10d3e08139abe6078d6bef45e308283dee/VERIFY-v6.md

本期：2026 年 11 月 29 日（周日）的世界新闻汇总成一张 1024×1024 新闻头版。
40 条（3 大 + 12 小 + 25 简讯），FINAL EDITION，压版时间 16:44 UTC 30 NOV。

## v6 相对 v5 改了什么（第 6 轮逐项）

- P1-1：卡 6 标题 "ARSENAL HELD BY CITY" 改成中性比分 "ARSENAL 2–2 MAN
  CITY"（阿森纳两度落后、两度扳平，从未领先，任何 "held by / hold"
  的写法都会误导）。
- P1-2：18 号简讯 "Kluivert double" 改成 "Kluivert winner, then red"
  （Kluivert 62' 只进 1 球，80' 黄牌、90+6' 两黄变红）。
- P1-3：卡 10 的 2,500 数字保留，来源行改成 "CNE · Prensa Latina ·
  Teleamazonas"（见下）。
- P1-4：地图 2 号（Hormuz）和 11 号（Lusail）移出世界地图，进新建的
  海湾小 inset（GULF_BOX，地图底部南太平洋空白水域），两点按真实位置
  摆放、无引线；页脚改成 "Europe and Gulf dots are in the insets."。
  世界地图上没有加定位框。
- P2-1：地区条窄段 CAM / SEA 改成代号叠数字（8pt 代号 + 7pt 数字），
  条上可见数字合计 40。
- P2-2：时间线说明字 10pt→9pt，行距拉到 14 px，加右对齐规则，说明
  不再横向重叠。
- P2-3：Europe 定位框右缘 150→142，Gaza 点左缘 144.4 px，间隔 2.4 px，
  不再重叠。
- P2-4：简讯贴边修掉（最小右端余量 4.8 px；40 号距 DATE CHECK 顶框
  9 px）；18 / 19 / 23 / 28 号改短。
- P2-5：inset 4 号点移到 (305, 882) = 锚点本身（Geneva 6.1°E /
  46.1°N），无引线。
- P2-6：大卡标题孤字修掉：卡 1 "RIGHT WINS 186 SEATS" 单行、卡 2
  "IRAN: 3 TANKERS MINED" 单行、卡 3 两行均衡。

## 请特别确认的一处——第 6 轮评审本身的错误

第 6 轮评审说卡 10 的 2,500 是 teleSUR 的 "2.500 observadores
electorales"（选举观察员），这个说法是错的：

- 2,500 个应急投票点是真的、有 CNE 出处：CNE 主席 Cabrera 11 月 18 日
  在 Teleamazonas 上说 CNE 有约 2,500 个备用场地（"alrededor de 2.500
  espacios alternativos"）；FM Mundo 11 月 15 日模拟演练报道 "más de
  2.500 recintos alternativos de contingencia"；LEXIS 同样写 "más de
  2.500 espacios alternativos"。这是 CNE 准备的备用/替代投票点，不是
  teleSUR 的选举观察员。
- 真正的问题是 v5 的来源行 "CNE · Prensa Latina" 没有覆盖这个数字
  （Prensa Latina 只写了 >80% 和 5,749 名官员），v6 已把来源行改成
  "CNE · Prensa Latina · Teleamazonas"。
- 评审建议的替代写法 "final results due 13 Feb" 没有采用（13 Feb
  这个日期没有核实过）；横幅已有 "RESULTS FEB · SAM"。

请核实以上出处，确认 v6 的做法是对的。

## 评审要求（请逐条做到）

- 通读 stories.py、render.py、VERIFY-v6.md；把 entry.png.b64 解码成图，
  目视全图和地图（含海湾 inset）/ 时间轴 / 地区条 / 页脚裁图。
- 核实全部 40 条的日期和事实：每条必须是 29 日发生或 29 日首次报道的
  新闻。重点核：海湾 inset 里的 2 号（Hormuz）和 11 号（Lusail）位置
  是否地理正确、inset 是否可读；卡 10 三个数字的出处（turnout >80%、
  34 个投票站搬迁、2,500 个应急投票点）；卡 6 标题；18 号简讯。
- 检查地图各点是否在正确位置、inset 引线是否还有歧义、地区条计数
  是否合计 40、每张卡正文是否恰好 2 行、无重叠无截断、大卡标题是否
  还有孤字。
- **每一项都要给出核实结果，不许留 "未核实 / 没验 / 跑不了"。**
  如果某项你暂时验不了，请自己想办法验（换来源、换工具），不要把
  未核实项留给下一轮。
- 结论写明：能交付还是不能；P0 / P1 / P2 各几条，每条一句话 + 证据。
  如果能交付，请说清还有没有非阻塞的小问题。

## 背景（供参考，不用复述）

- 前 6 轮：v1→v6，轮轮修完。第 4 轮结论 CAN SUBMIT，第 5 轮审终版
  NOT SUBMITTABLE（2 P0 + 2 P1 + 6 P2 + 1 未核实），第 6 轮审 v5
  CANNOT SUBMIT（P0=0、P1=4、P2=6、未核实 0）——v6 就是修这批。
- 绝不能再用的旧新闻：华为欺诈案判决（11 月 24 日）、COP31 无协议
  闭幕（11 月 22 日）。29 日之前发生的新闻不能当 29 日新闻。
- 厄瓜多尔：只报投票 + 80%+ turnout + 34 个投票站搬迁 + 2,500 个
  安置点，终选结果 2027 年 2 月才出，不要写获胜者。
- Hormuz 三油轮触雷是伊朗单方面说法（CLAIM），CENTCOM 说主航道
  无水雷，卡上必须保留 CLAIM 标注和双方说法。
