# VERIFY-final — best-news-image-20261129, final edition

终版（FINAL EDITION），2026-11-30 制作。v4（commit 3ca2bd3c）复制而来，v4 目录未动。
本文件由构建者逐项核查后写就；提交前仍需 Doubao 第 5 轮评审 verdict（站规）。

## 1. 成品

- entry.png：1024×1024 RGB，235,904 字节（< 1 MiB 上限）
- sha256：`3a044d60d750dd297533df9ed2fdeb7f6445a78f3b074ce7a9a3f731b0c4fa22`
- entry.png.b64 sha256：`53a03731f05011d96549c63f64c325830355f6026c73c7e86ef15c4082022852`
- entry_300.png：300×300，sha256 `f199b13473155b1088eb8077ae9d14c90a0db383baf3ef7dda35833f7c4b4dad`
  （由 render.py 从终版图 LANCZOS 重生；300px 下小字糊是全页字号问题，见 §7 P2 处置）
- 印时：PRESS_TIME = "12:22 UTC"（2026-11-30 12:22 UTC 渲染，30 日 12:00 UTC 之后）
- 图上写 FINAL EDITION，不写 EARLY EDITION

## 2. 确定性（两次运行字节相同）

- render.py 跑两次：sha256 均为 `3a044d60d750dd297533df9ed2fdeb7f6445a78f3b074ce7a9a3f731b0c4fa22`，235,904 字节
- main.py 跑两次（/tmp/out1、/tmp/out2 两个输出目录）：sha256 均与上同，235,904 字节
- entry.png.b64 解码后与 entry.png 字节相同（roundtrip 通过）
- main.py 只解码 entry.png.b64，不联网、不读时钟、无随机数；render.py 纯本地 Pillow 绘图

## 3. 40 条故事清单（每条带来源）

大卡（3）：

| # | 标题 | 地区 | 可信度 | 来源 |
|---|------|------|--------|------|
| 1 | SPAIN'S RIGHT WINS 186 SEATS（PP 132 · VOX 52 · PSOE 116 · UPN 2 · OTH 48；右翼 186/350，过半数 176；Sánchez 认输，Feijóo 将任首相） | WEU | CONFIRMED | Interior Ministry · Reuters · El País |
| 2 | IRAN CLAIMS 3 TANKERS MINED（IRGC 称 3 艘油轮触雷；CENTCOM 称击毁一艘布雷无人艇、主航道无水雷；无船名/船旗/伤亡、无独立证实） | ME | CLAIM | IRGC · CENTCOM · Reuters |
| 3 | ZELENSKY OFFERS FRONTLINE CEASEFIRE（愿沿当前前线停火转入外交；特朗普 29 日称"进展"；莫斯科 29 日晚无回应；俄过去一周 1,960+ 无人机） | EEU | CONFIRMED | Al Jazeera · Reuters |

小卡（12）：

| # | 标题 | 地区 | 可信度 | 来源 |
|---|------|------|--------|------|
| 4 | SINDAROV WINS GAME 5（白棋胜 Gukesh，47 手，31...Qd2 失误，比分 3–2） | WEU | CONFIRMED | Chess.com · FIDE |
| 5 | ITALY KEEP DAVIS CUP（意大利 2–1 西班牙，Musetti 赢两场） | WEU | CONFIRMED | Reuters |
| 6 | ARSENAL HELD BY CITY（Arsenal 2–2 Man City，Timber 头球保住 6 分领先） | WEU | CONFIRMED | BBC · Reuters |
| 7 | DERBY ENDS ALL SQUARE（Everton 1–1 Liverpool，Szoboszlai 进球后 Frimpong 乌龙扳平） | WEU | CONFIRMED | BBC |
| 8 | EBOLA TOLL HITS 6,025（刚果（金）死亡 6,025，确诊 12,254 例，8 省，第 17 次疫情） | AFR | OFFICIAL | DRC Health Ministry |
| 9 | SWISS EASE ARMS EXPORTS（武器出口松绑 54.3% 通过，烟花限制 59.8% 通过，养老金增值税加税 55.2% 否决，已婚税 58.9% 否决） | WEU | OFFICIAL | Swiss Chancellery |
| 10 | ECUADOR VOTES, WAITS（投票率 80%+，34 个受灾投票站移站，结果等到 2027 年 2 月，不宣布胜者） | SAM | OFFICIAL | CNE · Prensa Latina |
| 11 | ANTONELLI TAKES QATAR（第 10 胜，领先 Russell 31.476 秒，Piastri 第三） | ME | CONFIRMED | Formula 1 · Reuters |
| 12 | CHINA'S EXAM DRAWS 2.7m（270.4 万人实到，参考率 88.6%，报录比 76:1） | EAS | OFFICIAL | People's Daily |
| 13 | OMBUDSMAN TAKES THE CUP（日本杯冠军 2:22.7，Calandagan 第二） | EAS | CONFIRMED | BloodHorse |
| 14 | US FLIERS FACE LONG DAY（感恩节返程日 5,800 延误、639 取消） | NAM | CONFIRMED | FlightAware · AP |
| 15 | ISRAEL OKS GAZA FORCE（以色列 29 日晚批准国际稳定部队试点部署，任务为解除哈马斯武装） | ME | CONFIRMED | Reuters |

简讯（25，编号接续卡号 16–40，一行一条，无 TODAY / CONTEXT 分组）：

| # | 内容 | 地区 | 来源 |
|---|------|------|------|
| 16 | Brighton 0–1 Newcastle: Barnes penalty settles it | WEU | BBC |
| 17 | Palace 2–3 Hull: Slater's 80th-minute winner | WEU | BBC |
| 18 | Fulham 1–2 Bournemouth: Kluivert double, then red | WEU | BBC |
| 19 | Sunderland 0–2 Spurs: Maddison brace, one a corner | WEU | BBC |
| 20 | Strictly: Graeme Hall out; Goodrem tops with 44 | WEU | BBC |
| 21 | Catherine's film about her cancer airs on BBC One | WEU | BBC |
| 22 | MiDNI counts as ID at Spanish polls | WEU | Interior Ministry |
| 23 | Spain turnout tops 78%, best since 1982 | WEU | Interior Ministry |
| 24 | 140 drones fired; Ukraine downed 101 | EEU | Air Force |
| 25 | Kharkiv strikes injure 11, incl. two children | EEU | Ukrinform |
| 26 | Schiphol fog cancels 57, delays 246 | WEU | EUROCONTROL |
| 27 | NFL: Giants edge Colts 34–30 on punt return | NAM | Reuters |
| 28 | Dubai Sevens: NZ women 27–0, Fiji men win | OCE | World Rugby |
| 29 | Tall Blacks beat Syria 116–83, book World Cup 2027 | OCE | FIBA |
| 30 | Australia drop Lyon and Labuschagne for NZ Tests | OCE | ICC |
| 31 | India sweep World Junior chess gold in Caracas | SAS | FIDE |
| 32 | Modi hosts 140th Mann Ki Baat radio show | SAS | IANS |
| 33 | Thailand warns of heavy rain in the south | SEA | Met Dept |
| 34 | Innospace rocket test succeeds from Alcântara | SAM | Yonhap |
| 35 | Brazil Black Friday orders rise 10.5% | SAM | Rio Times |
| 36 | WHO chief urges US to lift Cuba sanctions | CAM | FAZ |
| 37 | Sudan: 14 killed in West Kordofan drone strikes | AFR | AFP |
| 38 | Africa health summit ends with Ebola vaccine deal | AFR | CPHIA |
| 39 | Ethiopia's Tola wins Florence Marathon | AFR | Abay Times |
| 40 | Iran claims US is building bases in Kenya | AFR | IRGC |

核实方式：简报给定的已核实事实（西班牙席位与投票率、英超 6 场、卡塔尔 GP、埃博拉、瑞士公投、Strictly、戴维斯杯、日本杯、棋局、中国国考、厄瓜多尔）直接采用；其余约 20 条由构建者用 browser.search / browser.open 逐条核实为 29 日发生或 29 日首次报道（美国航班、迪拜七人制、Tall Blacks、澳大利亚名单、加沙 ISF、乌克兰 140/101 无人机、哈尔科夫、印度青年棋冠、Mann Ki Baat、Innospace 火箭、巴西黑五、WHO/古巴、Schiphol、NFL、苏丹、CPHIA、佛罗伦萨马拉松、泰国暴雨、伊朗称美国在肯尼亚建基地）。
已排除、未采用：RAF Lakenheath 无人机（11 月 13 日）、加拿大/墨西哥女足出线（28 日比赛）、布隆迪 Rwasa 禁选（27 日）、苏丹青尼罗 19 死（25 日）、南苏丹选民登记延期（28 日宣布）、韩日议会决议（30 日）、Duterte 认罪（30 日）、南非矿工救援（日期不清）、ExxonMobil 尼日利亚 10 亿美元（信源弱）、印度–丹麦联合行动计划（28 日）、帕尔梅拉斯解放者杯决赛（28 日）。

地区分布（11 个地区，合计 40）：WEU 15、AFR 5、EEU 3、ME 3、SAM 3、OCE 3、EAS 2、SAS 2、NAM 2、CAM 1、SEA 1。
地区色条实测总宽 976px（x=24..1000），计数与上一致。

## 4. 版式逐项结账（简报 10 项大改 + 细节）

| 项 | 要求 | 落地情况 |
|---|------|----------|
| 40 条目标 | 3 大卡 + 12 小卡 + 25 简讯 | 已达成，见 §3；卡号 1–15，简讯 16–40 |
| 地区 | 9–11 个地区，色条计数合计 40 | 11 个地区，合计 40（§3 末） |
| KPI 条 | 全换结果数，5–6 格，不用选民数 | 6 格：186 西班牙右翼席位 / 3 伊朗称触雷油轮 / 6,025 刚果（金）埃博拉死亡 / 2–1 意大利保戴维斯杯 / 31.5s 卡塔尔 GP 胜差 / 54.3% 瑞士武器出口赞成票；标签全部单行（≤143px @11pt，实测最宽 138.4px） |
| 时间轴 | 加 00/06/12/18/24 刻度，8 节点全部过去时 | 刻度 00/06/12/18/24 已加；8 节点：Spain polls opened / Ecuador voted / Turnout reported / Chess Game 5 / Qatar GP started / Arsenal v Man City / Catherine film aired / Spain polls closed，全部过去时；时刻标签双行错开（偶数行 y=252、奇数行 y=263），文字标签双行错开（y=275/286），实测无重叠 |
| 地图图例 | 地图下加逐点文字图例 | 已加，两行 8pt：`1 Madrid 2 Hormuz 3 Kyiv 4 Geneva 5 Bologna 6 London 7 Liverpool` / `8 Kinshasa 9 Bern 10 Quito 11 Lusail 12 Beijing 13 Tokyo 14 San Francisco 15 Gaza`；实测最宽 351.2px（上限 360） |
| 欧洲 inset | 重新设计，引线 2px，点 7 的 4px 小尾巴修掉，点在陆地、最小间距 ≥12px | 引线 2px；7 个点经 lon/lat 多边形测试全部在陆地上；最小间距 15.1px（5 号 Bologna 与 9 号 Bern 之间）；点 7（Liverpool）引线锚点已修，无小尾巴 |
| 简讯编号 | 接续卡号，去掉 TODAY / CONTEXT 分组 | 16–40 接续，无分组；每条一行，带来源 |
| DATE CHECK | 终版口径 "Scores and counts as known at the end of 29 Nov" | 标题行右侧灰字已改终版口径；9 项：台湾投票 SAT 28、Man Utd 0–4 Brentford SAT 28、解放者杯决赛 SAT 28、LA M5.0 地震 SAT 28、Kunar 校园爆炸 SAT 28、缅甸婚礼袭击 SAT 28、华为案判决 TUE 24、COP31 无协议 SUN 22、Duterte 庭审 MON 30 未开 |
| 霍尔木兹 | 可信度标签 CLAIM，不用 CONFIRMED | 大卡 2 用 CLAIM；简讯 40 正文写 "Iran claims…" |
| 印时/版次 | 实际制作时间（30 日 12:00 UTC 之后），写 FINAL EDITION | 12:22 UTC；FINAL EDITION 戳框在 masthead 右侧 |
| ALSO TODAY 标题 | 上移 2px | y=790（v4 为 792） |
| DATE CHECK 标题 | 上移 2px | y=952（v4 为 954） |
| 末行距底边 | 至少 3px | 页脚末行墨迹最低行 y=1020，距底边 3px（实测） |
| 第 4 轮定稿 1 | 卡 10 的 29 改成 34 | 已落地：卡 10 正文写 34 个受灾投票站移站 |
| 第 4 轮定稿 2 | "2,500 sites ready" 改成 "2,500 contingency sites" | 无处可落：终版卡 10 未采用 2,500 这个数字（正文只写 34 个移站 + 结果等到 2027 年 2 月），故措辞改法没有对应文本；数字本身未出现在终版图上 |
| 第 4 轮定稿 3 | "Man Utd 0–4 Brentford"（主队在前） | 已核实是 28 日比赛，只进 DATE CHECK 排除项（SAT 28），不进正文故事 |
| 卡正文 | 每张 2 行、句号结尾；标题不超宽 | 大卡标题 2 行、正文 2 行句号结尾；小卡标题 1 行、正文 2 行句号结尾；WHY 行最宽 276.2px（上限 298）；stat banner 最宽 302.8px（上限 316）；小卡 banner 最宽 136.9px |

## 5. 像素核查（对最终 entry.png 实测）

- 简讯：用正确公式重算（10px 圆点+编号偏移 + 编号 + 4px + 正文 + 来源），最宽 298.3px（#19），全部 ≤300px；逐行实测最右墨迹：左栏最远 699（栏边 700），右栏最远 995（栏边 1000），无溢出、无遮盖（见 §8 的教训）
- KPI：6 条标签全部单行，实测 123.6–138.4px（上限 143px）；数字 24pt + 标签 1 行，墨迹不越格底
- 时间轴：时刻标签两行内无重叠（13:30/14:00、16:00/16:30、18:40/19:00 三对均错行）；文字标签两行内无重叠
- DATE CHECK：内容最低墨迹 y=995，距框底（999）4px；每项 ≤312.4px（栏宽 320）
- 页脚：末行最低墨迹 y=1020，距底边 3px
- 地图：世界地图点用偏移防撞（最小间距 18px，半径 8，偏移后画 1px 引线）；粗多边形测试：东京、加沙两点落在海岸线外（粗多边形精度所致），目视两点均在所绘陆地边缘、带引线指向真实位置，其余 6 个非欧点均在陆地多边形内
- 全图 + 大卡 / 小卡 / 地图 / 底部裁图已目视：无重叠、无截断、无错字（300px 缩略图除外，见 §7）

## 6. kit 检查（2026-11-30 12:16 UTC 跑）

命令：`node cli/makefun.mjs check --kit . --repo ~/workspace/makefun/news-image-20261129-final --worktree`
（kit 在 ~/workspace/makefun/news-image-20261129-kit）

- **4 passed / 1 failed / 14 skipped / 5 checked at submission**，与预期一致
- pass：competition_open、snapshot（13 files, 2,583,902 bytes）、license_osi（MIT）、entrypoint（main.py 选 python3.13）
- FAIL：transcripts_present（no transcripts were uploaded）——预期失败：transcript 打包是提交步骤，由父代理后续处理；本地 check 无法通过此项
- 14 skipped：strategy_note、committed_secret、transcripts_recorded、thinking_*（10 项）、thinking_own_work 等，均为无 transcript 可查
- 5 at submission：repo_public、repo_owner、repo_created_after_open、commit_in_repo、duplicate_snapshot（提交时由站点检查）
- kit 提示站点 level 77、本 kit level 63，建议 curl 下载新 kit——未采纳，与 v1/v2/v3 及物理组相同的决定

## 7. P2 处置

- 300px 缩略图糊：是全页字号问题，缩到 300px 后小字必然糊，无需重做版式；entry_300.png 已由 render.py 从终版图重生
- "2,500 sites ready"→"2,500 contingency sites"：见 §4，终版卡 10 未用 2,500 这个数字，无对应文本可改
- ALSO TODAY / DATE CHECK 标题上移 2px、页脚末行距底边 3px：已落地（§4、§5）

## 8. 本次构建中发现并修复的 3 个新问题（终版图已无此问题）

1. KPI 标签两行被单元格底边划断：KPI 格高 48px，数字 24pt + 标签 2 行越过格底。已修：6 条标签全部缩成单行（≤138.4px），格内留白充足。
2. 时间轴时刻标签重叠："13:30"/"14:00"、"16:00"/"16:30"、"18:40"/"19:00" 三对时刻标签因圆点仅隔 20px 而互相覆盖（之前只验了文字标签间距，漏了时刻标签）。已修：时刻标签双行错开（偶数行 y=252、奇数行 y=263）；时间轴上移、刻度线 y=240–244、轴线 y=244；大卡 y=298、高 184；小卡高 94（三行 y=490/590/690，标题 y+40、正文 y+54、来源 y+81）。
3. 简讯宽度测量漏算 10px：测量公式漏了行首圆点+编号的 10px 偏移，导致 #20（"Strictly…— BBC"）和 #26（"…— EUROCONTROL"）的末字被下一栏的圆点遮盖，#27、#29 超出右缘（最远到 x=1009）。已修：6 条简讯缩短（#20 去 "Delta"、#24 去 "overnight"、#25 "including"→"incl."、#26 去 "flights"、#27 "rally past"→"edge"、#29 改写保留比分），用正确公式重算最宽 298.3px，逐行实测无溢出（§5）。

## 9. 环境与交付

- Pillow 10.2.0；FreeType：`PIL.features.version('freetype')` 返回 None（本机 Pillow 构建未报告），系统 libfreetype6 为 2.13.2（ldd 确认 Pillow 链接 libfreetype.so.6）
- Python 3.12.3（本地；kit 要求 entrypoint python3.13，v4 已通过）
- 字体：v4 fonts/ 的 3 个 DejaVu TTF（DejaVuSans、DejaVuSans-Bold、DejaVuSerif-Bold），未动
- .makefun/owner.json、LICENSE：从 v4 原样复制，未动
- 交付文件（~/workspace/makefun/news-image-20261129-final/）：main.py、stories.py、render.py、entry.png、entry.png.b64、entry_300.png、README.md、LICENSE、VERIFY-final.md（本文件）、fonts/（3 个 TTF）、.makefun/owner.json；已删 __pycache__
- v4 目录未动（mtime 均 ≤ 2026-11-30 10:10）；未推仓库、未提交、未发邮件
- 全部代码由构建者在本会话里自己写；Doubao 不参与写代码；评审文字里没有代码
