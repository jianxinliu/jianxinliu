<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img src="assets/header-light.svg" alt="xiawan — 给 AI agent 补基础设施" width="100%">
</picture>

> 补的是 agent 碰不到的那几样东西：数据库、密钥、消息、部署。

2025 年开始做，顺序是遇到什么缺什么就补什么。现在有四块，各自解决一个具体问题：

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pillars-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/pillars-light.svg">
  <img src="assets/pillars-light.svg" alt="agent 的四块基础设施：Quay 数据入口、wellspring 凭证与隐私、cc-im-bridge 触达与审批、berth 上架" width="100%">
</picture>

---

## 精选项目

### Agent 基础设施

- **[Quay](https://github.com/jianxinliu/Quay)** · `Python` · `Apache-2.0` — 人和 agent 共用一个数据库工作台：人直接跑 SQL，agent 只能提变更，人点过才执行。查询、表结构、审批记录、图表导出都在一个窗口里。
- **[wellspring](https://github.com/jianxinliu/wellspring)** · `Bun` · `TypeScript` — 凭证分发工具，编出来是一个二进制，能当 MCP、当 CLI 用，也有 Web 管理台。agent 拿得到密钥，看不到明文，PII 按敏感度分三档给。仓库里另有六篇调研：凭证网关、运行时隔离、MCP 的几种接法。
- **[cc-im-bridge](https://github.com/jianxinliu/cc-im-bridge)** · `Node` — 在手机企微里跟电脑上的 Claude Code 会话对话，也能在手机上批准它要执行的命令。链路是企微机器人长连接、本机 Unix socket、会话钩子；没有第三方依赖，WebSocket 客户端是自己写的。
- **[berth](https://github.com/jianxinliu/berth)** · `TypeScript` · `Docker` — 团队用的轻量 PaaS。一个镜像加一份 `app.yaml`，路由、登录、建库、定时任务、通知都不用自己接，每个应用分到一条固定路径。

### 工具与应用

- **[claude-plugins](https://github.com/jianxinliu/claude-plugins)** · `TypeScript` — Claude 桌面端的插件集，仓库根目录就是 marketplace。一个插件是侧边栏会话面板，管分区、看上下文用量；一个把回复渲染成图表、架构图、时序图，能导出 PNG。
- **[earth-3d](https://github.com/jianxinliu/earth-3d)** · `three.js` — 一个 HTML 文件就能跑的 3D 地球，没有构建步骤，[线上能玩](https://earth.sdx88.com)。
- **[Folio / a5print](https://github.com/jianxinliu/a5print)** · `Python` — 把 EPUB 或 GitHub 上的开源书排成 A5 版心，再拼成骑马钉拿去打印装订。
- **[flow](https://github.com/jianxinliu/flow)** · `Swift` · `SwiftUI` — macOS 上的置顶小窗，最多放 5 个任务。
- **[jarvis](https://github.com/jianxinliu/jarvis)** · `Python` — 个人助理平台，做得像个桌面系统：有启动台，应用能随时装上卸下，各自跑在一个路由前缀下。
- **[daily-trace](https://github.com/jianxinliu/daily-trace)** · `Tauri 2` · `Vue 3` — 本地笔记加长期任务跟踪，按日期归档。
- **[kid_db_query_helper](https://github.com/jianxinliu/kid_db_query_helper)** · `Node` — 2019 年写的 Web 版 SQL 查询分析器，路由是手写的。Quay 是同一件事的第二次尝试。
- **[primary-school-math](https://github.com/jianxinliu/primary-school-math)** · `JavaScript` — 给小孩练四则运算的网页，打包成了 APK。

### 自己实现过的底层

- **[netty_domain_sniffer](https://github.com/jianxinliu/netty_domain_sniffer)** · `Java` · `Netty` — 在代理里从 TLS ClientHello 的 SNI 拿到目标域名，不接管后面的握手。Netty 自带的 `SniHandler` 会换成 `SslHandler`，代理场景用不了，所以自己实现了。
- **[pm](https://github.com/jianxinliu/pm)** · `Java` — 照着 Spring 和 SpringBoot 写的玩具框架，只用 JDK，Web 服务器基于 NIO 自己实现。
- **[goredis](https://github.com/jianxinliu/goredis)** · `Go` — 用 Go 写的简易 Redis，实现了部分命令，带 Web 端。

---

## 这些年

| 阶段 | 在做的事 |
| --- | --- |
| 2025 — 现在 | 给 agent 补基础设施：数据库入口、凭证、消息审批、部署；桌面端的会话面板和回复渲染插件也在这条线上 |
| 2023 — 2024 | 全栈和桌面应用：Tauri、Wails、Vue 3、three.js |
| 2021 — 2023 | Go 微服务：go-zero、服务监控、PaaS 雏形 |
| 2019 — 2021 | Java、Spring Cloud：写 starter、照着 Spring 写框架、文件系统模拟 |

早年的 Java、Go 练习仓库都还在，没删。

### 近三年，按阶段拆开

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/timeline-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/timeline-light.svg">
  <img src="assets/timeline-light.svg" alt="2023.12 到 2026.12 的提交节奏，以及七个主线阶段" width="100%">
</picture>

4k+ 次提交、80+ 个仓库，多数在企业侧。下面只写做了哪类工作，不写具体项目。

| 时间段 | 主线 | 具体做了什么 |
| --- | --- | --- |
| 2023.12 — 2024.03 | 代理线路平台 | 线路创建与连接的 v2 结构、线路模板与资源描述接口，配套运营后台 |
| 2024.04 — 2024.09 | 移动端 H5 广告 SDK | 真机适配、点击链路、设备匹配、限流与地理信息，连后台配置台一起做 |
| 2024.10 — 2024.11 | 分账报表系统 | 收入分成口径、数据同步、金额精度 |
| 2024.12 — 2025.05 | 节奏放缓 | 只剩零星的采集项维护与线路续期，产出明显变少 |
| 2025.06 — 2026.03 | 广告 SDK 平台化 | 投放效果调优、包名策略、动态下发、WebView 容器 |
| 2026.04 — 2026.08 | 内容站与自动化 | SEO 文章生成、邮件与投诉处理自动化、原生 SDK、SOCKS5 代理、MCP daemon |
| 2026.09 — 现在 | agent 基础设施 | 凭证分发、数据库入口、桌面插件、模型服务供应链的可用性验证 |

个人侧同期就是上面「精选项目」里的那些：Quay、wellspring、cc-im-bridge、claude-plugins、nutrilens 等。

统计口径：GitHub 提交记录，按作者去重；企业侧只保留能力描述，不含项目、域名与业务指标。

---

## 写作

写实现细节多，写概念科普少：[jianxinliu.github.io](https://jianxinliu.github.io/)

<br>

<div align="center">
<sub>有问题或想交流，开 issue 就行。</sub>
</div>
