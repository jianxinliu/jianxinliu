<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img src="assets/header-light.svg" alt="xiawan — 给 AI agent 造能落地的底座" width="100%">
</picture>

> Agent 写代码已经够快了。但它要真正接管工作，还缺一层「人敢交给它」的基础设施。

过去一年多，我沿着「缺什么补什么」的顺序在做这一层，四块东西刚好把 agent 围了一圈：从哪儿读数据、密钥怎么给、消息怎么进出、写完的东西怎么上线。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pillars-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/pillars-light.svg">
  <img src="assets/pillars-light.svg" alt="agent 的四块底座：Quay 数据入口、wellspring 凭证与隐私、cc-im-bridge 触达与审批、berth 上架" width="100%">
</picture>

---

## 精选项目

### Agent 基础设施

- **[Quay](https://github.com/jianxinliu/Quay)** · `Python` · `Apache-2.0` — 人和 agent 共用的本地数据库工作台。人跑 SQL、切图表；agent 提变更，人审批后才落库。查询台、表结构、审批流、图表导出都在一个窗口里。
- **[wellspring](https://github.com/jianxinliu/wellspring)** · `Bun` · `TypeScript` — 单二进制的凭证分发工具，形态是 MCP + CLI + Web 管理台。agent 用得到密钥但看不到明文，PII 分三档交付。仓库里还留着一套六篇的专题调研：凭证网关、运行时隔离、MCP 生态的三种接入姿势。
- **[cc-im-bridge](https://github.com/jianxinliu/cc-im-bridge)** · `Node` — 在手机企微里跟电脑上任意 Claude Code 会话对话，并就地审批它要执行的操作。企微机器人长连接 ↔ 本机 Unix socket ↔ 会话插件，零第三方依赖，WebSocket 客户端是自写的。
- **[berth](https://github.com/jianxinliu/berth)** · `TypeScript` · `Docker` — 团队内部的轻量 PaaS。一个镜像加一份 `app.yaml`，路由、鉴权、建库、定时任务、通知全部托管，每个 App 分到一条唯一的路径泊位。

### 工具与应用

- **[earth-3d](https://github.com/jianxinliu/earth-3d)** · `three.js` — 单文件可交互 3D 地球，无构建步骤，[在线可玩](https://earth.sdx88.com)。
- **[Folio / a5print](https://github.com/jianxinliu/a5print)** · `Python` — 把开源书或 EPUB 重排成 A5 版心，再拼成骑马钉小册子；一台墨仓打印机就能印出一本自己的书。
- **[flow](https://github.com/jianxinliu/flow)** · `Swift` · `SwiftUI` — macOS 置顶浮动窗口，最多 5 个任务，专注于当下这一件。
- **[jarvis](https://github.com/jianxinliu/jarvis)** · `Python` — 类操作系统的个人助理平台：启动台、应用动态装卸、每个应用独立路由前缀。
- **[daily-trace](https://github.com/jianxinliu/daily-trace)** · `Tauri 2` · `Vue 3` — 本地笔记与持续任务跟踪，按日期自动归档。
- **[LogMind](https://github.com/jianxinliu/LogMind)** · `TypeScript` — 日报周报自动生成，AI provider 与 prompt 都可替换。

### 协议与底层笔记

- **[netty_domain_sniffer](https://github.com/jianxinliu/netty_domain_sniffer)** · `Java` · `Netty` — 代理服务里从 TLS ClientHello 的 SNI 扩展嗅探目标域名，且不接管后续握手（官方 `SniHandler` 会替换成 `SslHandler`，代理场景下用不了）。
- **[primary-school-math](https://github.com/jianxinliu/primary-school-math)** · `JavaScript` — 小学数学四则运算练习，打包成 APK。

---

## 走过的路

| 阶段 | 在做的事 |
| --- | --- |
| 2025 — 现在 | Agent 基础设施：数据库入口、凭证与隐私、触达与审批、上架 |
| 2023 — 2024 | 全栈与桌面端：Tauri / Wails / Vue 3 / three.js，把想法做成能装的应用 |
| 2021 — 2023 | Go 微服务：go-zero 实战、服务可观测、小型 PaaS 骨架 |
| 2019 — 2021 | Java / Spring Cloud：自己实现 starter、类 Spring 的玩具框架、文件系统模拟 |

早年的 Java 与 Go 练习仓库都还留着，没有删——它们是这条路的地层。

---

## 写作

偏「怎么做到的」而不是「什么是」：[jianxinliu.github.io](https://jianxinliu.github.io/)

<br>

<div align="center">
<sub>Issues 与 PR 都欢迎；合作或交流可以直接开 issue 找我。</sub>
</div>
