<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img src="assets/header-light.svg" alt="xiawan — 给 AI agent 补基础设施" width="100%">
</picture>

> agent 能写代码，但进不了数据库、拿不到密钥、收不到消息。

2025 年起，按 agent 落地的顺序补齐四块：数据入口、凭证与隐私、触达与审批、上架。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pillars-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/pillars-light.svg">
  <img src="assets/pillars-light.svg" alt="agent 的四块基础设施：Quay 数据入口、wellspring 凭证与隐私、cc-im-bridge 触达与审批、berth 上架" width="100%">
</picture>

---

## 精选项目

### Agent 基础设施

- **[Quay](https://github.com/jianxinliu/Quay)** · `Python` · `Apache-2.0` — 人和 agent 共用的数据库工作台。查询与改表分离：agent 只能提交变更，人工确认后执行。调用审计记录会话、语句、行数、耗时与审批结果。
- **[wellspring](https://github.com/jianxinliu/wellspring)** · `Bun` · `TypeScript` — 凭证分发。编译为单个二进制，提供 MCP、CLI、Web 管理台三种入口。agent 通过句柄调用签名与加密，不接触明文；PII 按敏感度分级交付。仓库含六篇调研：凭证网关、运行时隔离、MCP 的接入方式。
- **[cc-im-bridge](https://github.com/jianxinliu/cc-im-bridge)** · `Node` — 把 Claude Code 会话接到企业微信。手机端可查看会话进展，并就地批准权限请求。零第三方依赖，WebSocket 客户端自行实现。
- **[berth](https://github.com/jianxinliu/berth)** · `TypeScript` · `Docker` — 单机轻量 PaaS。一个镜像加一份 `app.yaml`，托管路由、鉴权、建库、定时任务与通知，每个应用分配一条固定路径。

### 工具与应用

- **[claude-plugins](https://github.com/jianxinliu/claude-plugins)** · `TypeScript` — Claude 桌面端插件集，仓库根目录即 marketplace。会话面板按原生分区管理会话并显示上下文用量；回复渲染支持表格、流程图、时序图，可导出 PNG。
- **[earth-3d](https://github.com/jianxinliu/earth-3d)** · `three.js` — 单文件 3D 地球，无构建步骤，[线上可访问](https://earth.sdx88.com)。
- **[Folio / a5print](https://github.com/jianxinliu/a5print)** · `Python` — 将 EPUB 或 GitHub 上的开源书排版为 A5 版心，生成骑马钉拼版，可直接打印装订。
- **[flow](https://github.com/jianxinliu/flow)** · `Swift` · `SwiftUI` — macOS 置顶浮窗，最多 5 个任务。
- **[jarvis](https://github.com/jianxinliu/jarvis)** · `Python` — 个人助理平台，含启动台、应用动态装卸与独立路由前缀。
- **[daily-trace](https://github.com/jianxinliu/daily-trace)** · `Tauri 2` · `Vue 3` — 本地笔记与长期任务跟踪，按日期归档。
- **[kid_db_query_helper](https://github.com/jianxinliu/kid_db_query_helper)** · `Node` — 2019 年的 Web 版 SQL 查询分析器，路由为手写实现。Quay 是同一问题的第二次实现。
- **[primary-school-math](https://github.com/jianxinliu/primary-school-math)** · `JavaScript` — 四则运算练习网页，打包为 APK。

### 自己实现过的底层

- **[netty_domain_sniffer](https://github.com/jianxinliu/netty_domain_sniffer)** · `Java` · `Netty` — 代理场景下从 TLS ClientHello 的 SNI 提取目标域名，不接管后续握手。Netty 自带的 `SniHandler` 会替换为 `SslHandler`，不适用，故自行实现。
- **[pm](https://github.com/jianxinliu/pm)** · `Java` — 参照 Spring 与 SpringBoot 的玩具框架，仅依赖 JDK，Web 服务器基于 NIO 实现。
- **[goredis](https://github.com/jianxinliu/goredis)** · `Go` — Go 实现的简易 Redis，支持部分命令，含 Web 端。

---

## 这些年

| 阶段 | 在做的事 |
| --- | --- |
| 2025 — 现在 | agent 基础设施：数据库入口、凭证、消息与审批、部署，以及桌面端插件 |
| 2023 — 2024 | 全栈与桌面端：Tauri、Wails、Vue 3、three.js |
| 2021 — 2023 | Go 微服务：go-zero、服务监控、PaaS 雏形 |
| 2019 — 2021 | Java / Spring Cloud：starter、参照 Spring 实现的框架、文件系统模拟 |

早年的 Java 与 Go 练习仓库保留未删。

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

---

---

## 写作

博客以实现记录为主：问题、改法、复盘。[jianxinliu.github.io](https://jianxinliu.github.io/)

<br>

<div align="center">
<sub>问题与交流请走 issue。</sub>
</div>
