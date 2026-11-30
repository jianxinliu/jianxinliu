<div align="center">

# xiawan

**给 AI agent 造能落地的底座** — 数据库入口、凭证分发、消息通道、上架平台

`Python` · `TypeScript` · `Go` · `Java` · `Swift` · `Vue/React`

[博客](https://jianxinliu.github.io/) · [3D 地球](https://earth.sdx88.com) · [GitHub](https://github.com/jianxinliu)

</div>

---

## 我在做什么

> Agent 写代码已经够快了。但它要真正接管工作，还缺一层「人敢交给它」的基础设施。

过去一年多，我基本沿着「缺什么补什么」的顺序在做这一层：

| 缺口 | 项目 | 它解决什么 |
| --- | --- | --- |
| 数据入口 | **[Quay](https://github.com/jianxinliu/Quay)** | 人和 agent 共用的本地数据库工作台；agent 的每一次写操作都必须经人审批 |
| 凭证与隐私 | **[wellspring](https://github.com/jianxinliu/wellspring)** | agent 用得到密钥，但看不到密钥；PII 分三档交付 |
| 触达与审批 | **[cc-im-bridge](https://github.com/jianxinliu/cc-im-bridge)** | 在手机企微里跟电脑上任意 Claude Code 会话对话，并就地审批它要执行的操作 |
| 上架 | **[berth](https://github.com/jianxinliu/berth)** | AI 写出来的小工具，一个镜像 + 一份 `app.yaml`，就有了路由、登录、数据库、定时任务和通知 |

另有几个还在闭门迭代、暂无公开仓库：`exocortex`（agent 外置大脑：skill / MCP / memory）、`nutrilens`（配料表与营养成分识别）。

---

## 精选项目

### Agent 基础设施

- **[Quay](https://github.com/jianxinliu/Quay)** — Python。本地数据库工作台，人机共用：人跑 SQL 看图表，agent 提变更、人审批后落库。*Apache-2.0*
- **[wellspring](https://github.com/jianxinliu/wellspring)** — Bun/TS 单二进制，MCP + CLI + Web 管理台。附六篇《Agent 密钥与敏感信息管理》专题调研（凭证网关、运行时隔离、MCP 生态），以及自研的分布式凭证交付设计（15 种交付通道）。
- **[cc-im-bridge](https://github.com/jianxinliu/cc-im-bridge)** — Node，零第三方依赖，WebSocket 客户端自写。企微机器人长连接 ↔ 本机 Unix socket ↔ 会话插件，把 `PermissionRequest` 钩子接到手机上。
- **[berth](https://github.com/jianxinliu/berth)** — TypeScript，单机 Docker 上的轻量 PaaS。按「团队 ID / 应用 ID」分配唯一路径泊位，容器、路由、鉴权、建库、定时任务、通知一条链路托管。

### 工具与应用

- **[earth-3d](https://github.com/jianxinliu/earth-3d)** — 单文件 three-globe 地理可视化，无构建步骤，[在线可玩](https://earth.sdx88.com)。
- **[Folio / a5print](https://github.com/jianxinliu/a5print)** — 把开源书或 EPUB 重排成 A5 版心，再拼成骑马钉小册子；一台墨仓打印机就能印出一本书。
- **[flow](https://github.com/jianxinliu/flow)** — Swift/SwiftUI。macOS 置顶浮动窗口，最多 5 个任务，专注当下。
- **[jarvis](https://github.com/jianxinliu/jarvis)** — Python。类操作系统的个人助理平台：启动台、应用动态装卸、路由隔离。
- **[daily-trace](https://github.com/jianxinliu/daily-trace)** — Tauri 2 + Vue 3 + TS 的本地笔记与持续任务跟踪。
- **[LogMind](https://github.com/jianxinliu/LogMind)** — TS 全栈。日报周报自动生成，AI 摘要可换 provider 与 prompt。

### 协议与底层笔记

- **[netty_domain_sniffer](https://github.com/jianxinliu/netty_domain_sniffer)** — 在 Netty 代理里从 TLS ClientHello 的 SNI 扩展嗅探目标域名，且不接管后续握手（官方 `SniHandler` 会替换成 `SslHandler`，代理场景下不可用）。
- **[primary-school-math](https://github.com/jianxinliu/primary-school-math)** — 小学数学四则运算练习，JS + Bootstrap 打包成 APK。

---

## 走过的路

| 阶段 | 在做的事 |
| --- | --- |
| 2025 — 现在 | Agent 基础设施：数据库、凭证、消息通道、部署平台 |
| 2023 — 2024 | 全栈与桌面端：Tauri / Wails / Vue3 / three.js，把想法做成能装的应用 |
| 2021 — 2023 | Go 微服务：go-zero 实战、服务可观测、小型 PaaS 骨架 |
| 2019 — 2021 | Java / Spring Cloud：自己实现 starter、类 Spring 的玩具框架、文件系统模拟 |

早年的 Java 与 Go 练习仓库都还留着，没有删——它们是这条路的地层。

---

## 写作

记录式的技术笔记，偏「怎么做到的」而不是「什么是」：[jianxinliu.github.io](https://jianxinliu.github.io/)

---

<sub>Issues / PR 都欢迎；合作或交流可以直接开 issue 找我。</sub>
