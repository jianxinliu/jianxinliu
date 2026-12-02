<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
  <img src="assets/header-light.svg" alt="xiawan — 给 AI agent 补基础设施" width="100%">
</picture>

> agent 会写代码，但进不了我的数据库，也没有企业微信的账号。

2025 年起，从它最卡的地方开始补。先是数据库：它查不了表，于是有了 Quay。然后是密码，直接给它不安全，于是有了 wellspring。再往后是手机上的审批和部署，对应 cc-im-bridge 和 berth。四块都是自己写的。

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pillars-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/pillars-light.svg">
  <img src="assets/pillars-light.svg" alt="agent 的四块基础设施：Quay 数据入口、wellspring 凭证与隐私、cc-im-bridge 触达与审批、berth 上架" width="100%">
</picture>

---

## 精选项目

### Agent 基础设施

- **[Quay](https://github.com/jianxinliu/Quay)** · `Python` · `Apache-2.0` — 查数据的地方。我直接跑 SQL，agent 也能跑，但要改表就得把 SQL 提上来，我点过才执行。每次调用都记着：谁、什么语句、多少行、批没批。
- **[wellspring](https://github.com/jianxinliu/wellspring)** · `Bun` · `TypeScript` — 密钥从环境变量里挪出来，交给一个本地服务管。agent 调用时只拿到句柄，签名在里面完成，它自己看不到原文。仓库里还放了六篇调研：凭证网关、运行时隔离、MCP 的几种接法。
- **[cc-im-bridge](https://github.com/jianxinliu/cc-im-bridge)** · `Node` — 在外面的时候，手机企微里能看见电脑上的会话在干什么，它卡在一条命令上，我直接回一句批了。中间是企微长连接加一个本地 socket，没有第三方依赖，WebSocket 是自己写的。
- **[berth](https://github.com/jianxinliu/berth)** · `TypeScript` · `Docker` — 写完打个镜像，丢进去就能用。路由、登录、数据库、定时任务、通知它都配好，我只需要写一份 `app.yaml`。

### 工具与应用

- **[claude-plugins](https://github.com/jianxinliu/claude-plugins)** · `TypeScript` — 我自己用的桌面端插件，挂在 Claude 上。一个把会话按分区摆在侧栏，剩多少上下文一眼能看到；一个把回复里的表格、流程图、时序图渲染出来，图能存成 PNG。仓库根目录就是 marketplace，`claude plugin` 直接装。
- **[earth-3d](https://github.com/jianxinliu/earth-3d)** · `three.js` — 一个 HTML 文件，双击打开就是一个能转的地球，不用构建。[线上能玩](https://earth.sdx88.com)。
- **[Folio / a5print](https://github.com/jianxinliu/a5print)** · `Python` — 把 GitHub 上的开源书排成 A5，再拼成骑马钉的版式，打印出来对折装订就是一本。
- **[flow](https://github.com/jianxinliu/flow)** · `Swift` · `SwiftUI` — macOS 上浮着的小窗，只放五条待办，别的都看不见。
- **[jarvis](https://github.com/jianxinliu/jarvis)** · `Python` — 照着桌面系统做的：有启动台，应用能装能卸，各自有自己的路由前缀。
- **[daily-trace](https://github.com/jianxinliu/daily-trace)** · `Tauri 2` · `Vue 3` — 记笔记、跟长期任务，一天一个文件，按日期归档。
- **[kid_db_query_helper](https://github.com/jianxinliu/kid_db_query_helper)** · `Node` — 2019 年写的 Web 版 SQL 查询器，路由是手写分支拼的。Quay 算它的第二次尝试。
- **[primary-school-math](https://github.com/jianxinliu/primary-school-math)** · `JavaScript` — 给孩子练四则运算的网页，打包成 APK 装在平板上。

### 自己实现过的底层

- **[netty_domain_sniffer](https://github.com/jianxinliu/netty_domain_sniffer)** · `Java` · `Netty` — 在代理里从 ClientHello 读 SNI 拿域名，不碰后面的握手。Netty 自带的 `SniHandler` 会换成 `SslHandler`，代理场景用不了，只好自己写。
- **[pm](https://github.com/jianxinliu/pm)** · `Java` — 照 Spring 写的玩具框架，只用 JDK，Web 服务器是 NIO 自己实现的。
- **[goredis](https://github.com/jianxinliu/goredis)** · `Go` — 照 Redis 写的，支持一部分命令，带一个 Web 端。

---

## 这些年

| 阶段 | 在做的事 |
| --- | --- |
| 2025 — 现在 | agent 的基础设施：数据库、密钥、消息、部署，桌面端插件 |
| 2023 — 2024 | 全栈和桌面：Tauri、Wails、Vue 3、three.js |
| 2021 — 2023 | Go 微服务：go-zero、服务监控、PaaS 雏形 |
| 2019 — 2021 | Java / Spring Cloud：starter、照 Spring 写的框架、文件系统模拟 |

早年的 Java、Go 练习仓库都还留着，没删。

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

## 写作

博客记的是实现过程：遇到什么问题、怎么改的、后来发现哪里不对。[jianxinliu.github.io](https://jianxinliu.github.io/)

<br>

<div align="center">
<sub>有事开 issue。</sub>
</div>
