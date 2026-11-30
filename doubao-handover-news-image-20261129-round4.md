# 新闻图 11 月 29 日第四轮评审（评审-only，不写代码）

## 任务要求

- 只评审，不写代码、不改仓库、不生成可执行文件。只输出文字建议清单。
- 评审对象：已推送到 GitHub 的最新提交 3ca2bd3c8b76b09181cea9ec95948366bf6ab6d4（仓库 ljy13392272268-wq/news-image-20261129，main 分支）。这是 v4：第三轮评审指出的 2 个 P1 都已按评审意见改过，这一轮是复核——改完的版本必须再审一轮、拿到结论才能交。
- 读代码和图片的方法：用 GitHub 网页直接读 raw 文件（raw.githubusercontent.com/ljy13392272268-wq/news-image-20261129/3ca2bd3c8b76b09181cea9ec95948366bf6ab6d4/），或 git clone 该仓库。不要假设本地有文件。
- 先用 Python 跑 main.py 两次，确认输出字节相同，再看图。

## 评审对象说明

这是一张 1024x1024 的报纸头版风新闻图，汇总 2026 年 11 月 29 日（星期日）的世界新闻。这是早版（early edition）：印时 00:09 UTC，29 日才开始 9 分钟，按 UTC 严格核对后能用的 29 日新闻只有 23 条：3 张大卡、8 张小卡、12 条简讯（分 4 条今日新闻 + 8 条背景），另有地图、时间轴、DATE CHECK、KPI 条、页脚来源。图上诚实写明了 EARLY EDITION 和 PRESS TIME 00:09 UTC。程序是 Python 3.13 标准库，main.py 把内置的 base64 图片解码到 /output/entry.png。

- 仓库文件：render.py（画图）、stories.py（23 条新闻数据 + KPI + 时间轴）、main.py、entry.png.b64、VERIFY-v4.md、README.md、LICENSE、.makefun/owner.json、fonts/（3 个 DejaVu 字体，render.py 需要的那 3 个）
- 已核实（Muse 独立核对）：图片 1024x1024，185,757 字节；main.py 两次运行 sha256 完全一致（37d3257e0cf7803ed8499d0cee9fe96c12a1c29e37a408b37a2ff99b6c863253）；kit 检查 4 通过、1 失败、14 跳过、5 项待提交时检查，唯一失败是 transcripts_present（还没打包 transcripts，预期内）；卡 11 两倍裁图看过。

## v4 相对 v3 改了什么（第三轮的 2 个 P1 都要复核是否真改好了）

只有 stories.py 改了两行，其他文件和 v3 字节相同：

1. P1-1：小卡 11（BRIGHTON v NEWCASTLE）顶部 banner 从 "14:00" 改成 "14:05"——英超官方 11 月赛程修订，Brighton 对 Newcastle 是 29 日 14:05（英国时间 / UTC），FotMob、OneFootball、thefootballfaithful、Sports Mole、Energy Radio 赛程表一致。注意：比赛结果 Newcastle 1–0 是印时之后的事，v4 没有写结果，只改了时间。
2. P1-2：小卡 11 正文从 "Sunday's Premier League action opens on the south coast." 改成 "Sunday's Premier League action continues on the south coast."——29 日英超首场是 12:00 GMT 的 Everton–Liverpool（利物浦官网、RotoWire、TNT Sports、Sports Mole、talksport 一致），Brighton 14:05 不是开场；"continues" 也不再和卡 7 "The Merseyside derby headlines a full Premier League Sunday" 打架。改后正文仍是 2 行（177.0 / 163.1px，句号结尾）。

第三轮评审的 5 个 P2 留到终版刷新（终版重建 29–35 条、换结果时会重做相关版面），这一轮不用复核它们，但如果发现它们在 v4 里变严重了（比如重叠、截断），要指出来。

## 重点看

先给结论（这版能不能交），再按 P0 / P1 / P2 逐条写，每条写清楚：问题是什么、在图上哪里、怎么改、改完怎么验证。重点看：

- 上面 2 项改动是不是每一项都真落地了、改对了，有没有改错、改出新问题。尤其看卡 11：banner 是不是 14:05，正文是不是 "continues"、2 行、句号结尾；时间轴的 14:00 节点是棋局第五盘，不要和 Brighton 的 14:05 混淆。
- 还有没有别的事实错误（日期、时间、比分、数字、来源）。
- 300px 缩略图下卡 11 的 banner 和正文能不能读清。
- 还有没有标题、正文、来源行互相重叠或贴着的地方。

## 每一项都要有核实结果

评审里列出的每一项，都必须是你自己动手核实过的（跑代码、量像素、查来源、看图），不能只写“没验”或“跑不了”就放过。凡是没法直接核实的，自己想办法解决：写测试脚本、拉长实测、去比赛页下载 kit、换方法、换个形式要文件——不管什么原因，都要给出每项的核实结果。评审不算完成，除非“没验”清单是空的。

## 不要建议改的东西

- 不要建议重写整个程序或换技术路线。
- 不要建议删时间轴、DATE CHECK、地图。
- 不要建议把早版印时改成全天结束后的时间（那是假话）。
- 不要建议在 v4 里加赛果（西班牙 / 厄瓜多尔计票、卡塔尔冠军、戴维斯杯冠军、英超比分）——那些是终版刷新的事，v4 印时 00:09 UTC 时它们还没发生。

## 交付

在聊天里直接输出建议清单，先给结论（这版能不能交），再按 P0 / P1 / P2 逐条写。不要发代码块，不要发文件。

## 红线

不要碰 .makefun/owner.json 和 LICENSE，不要提交，不要打包 transcripts，不要碰任何密钥。
