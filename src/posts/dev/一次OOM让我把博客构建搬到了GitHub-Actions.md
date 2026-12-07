---
title: "一次 OOM 让我把博客构建搬到了 GitHub Actions：顺带清掉 5 个 CI 技术债"
icon: rocket
date: 2026-12-07
update: 2026-12-07
categories:
  - 工程实践
  - 软件架构
tags:
  - CI/CD
  - GitHub Actions
  - Node.js
  - 技术债
  - 实践分享
author: Mr.Sun
star: true
public-safe: true
---

# 一次 OOM 让我把博客构建搬到了 GitHub Actions

起因很小：我想在本地跑一次博客构建，结果把一台 3.6GB 的小机器撑爆了。

查下来发现两件事：一是我**根本不该在本地构建**（GitHub Actions 早就在自动构建了）；二是这套 CI 里攒了 5 个技术债，Node 20 弃用警告只是表象。

这篇把诊断过程和清理顺序记下来，重点是**几个差点让我判断错的坑**。

---

## 一、现象：机器挂了 3.5 小时

不是 sshd 卡住，是**整台机器的用户态都挂了**——TCP 22 能连（内核在响应 SYN），但 SSH banner 不来；HTTP/HTTPS 12 秒超时。`uptime` 显示没重启过，所以是运行态挂住，不是崩溃。

内存曲线（sysstat 采样）是决定性证据：

| 时间 | 可用内存 | 使用率 | 承诺率 |
|---|---|---|---|
| 18:00 | 65 MB | 87.85% | **153.25%** |
| 18:22 | 58 MB | 88.47% | 153.39% |
| 19:20（OOM 后） | 2.7 GB | 13.28% | 98.09% |

`%commit` 153% 说明配置本身就超卖了——**承诺内存是物理内存的 1.53 倍**，这种状态下不出事只是运气。

OOM 那一刻的内核报告更直白：

```
free:21393 pages              ← 物理 free 只剩 21MB
active_file:0  inactive_file:140   ← pagecache 几乎为 0,没有可回收的缓存
Free swap  = 228kB            ← 2GB swap 全部用光
Total swap = 2035708kB
```

**物理内存和 swap 双双耗尽**，内核只能杀进程。被杀的是一个吃 **2.8GB 常驻内存**的 node 进程。

## 二、根因：本地构建的 V8 堆 1.85GB，机器只有 3.6GB

日志把因果链完整记了下来，两次构建两种死法：

**第一次——Node 自己 OOM：**

```
✔ Compiling with vite - done in 23.95s
- Rendering 347 pages

[2764922] 52349 ms: Mark-Compact 1851.7 (1867.1) -> 1843.9 (1864.8) MB
FATAL ERROR: Ineffective mark-compacts near heap limit
             Allocation failed - JavaScript heap out of memory
Aborted (core dumped)
```

V8 堆涨到 **1.85GB**，撞到 Node 默认堆上限（≈1.86GB），V8 自己 abort。

**第二次——被内核 OOM killer 杀：**

```
✔ Compiling with vite - done in 23.71s
- Rendering 347 pages
Killed
```

这次 V8 还没到自己的上限，但系统内存已经 88% + swap 耗尽，内核直接杀。

### 这里有个两难

- **不调高堆上限** → 构建永远失败（第一次就是这样）
- **调高堆上限**（`--max-old-space-size=3072`）→ 构建能过，但会吃掉 3GB，**在 3.6GB 机器上必然把系统拖垮**

**所以在 3.6GB 上这事解不了**——要么扩容，要么把构建挪走。

## 三、解法：构建交给 GitHub Actions

查了一下才发现，**我的 CI 早就在自动构建部署了**：

```yaml
on:
  push:
    branches: [master]
  workflow_dispatch:

- Build with VuePress
  env:
    NODE_OPTIONS: --max-old-space-size=6144   # runner 约 7GB,堆设 6GB
- Upload Pages artifact → Deploy to GitHub Pages
```

GitHub runner 有 7GB 内存、堆设 6GB——**本地跑不动的东西，它跑得动**。

而那次 OOM 的时间线很讽刺：

| 时间 | 事件 |
|---|---|
| 17:59 | 提交 → Actions 触发 → **success**，文章上线 |
| 18:00:17 | 我在本地手动 `npm run build` → V8 堆 1.85GB → abort |
| 19:20:47 | 又跑一次 → 被 OOM killer 杀 |

**文章在 17:59 就通过 Actions 上线了，那两次本地构建纯属重复劳动**——它们唯一的"成果"是把机器撑爆。

**结论：以后写完文章 `git push` 就行，本地不构建。**

## 四、顺手清技术债：5 个 action + 1 个无效配置

Node 20 弃用警告一直挂着，我原以为改个 `node-version` 就行——**错了**。

### 坑 1：警告说的是 action 运行时，不是构建的 Node

```
##[warning]Node.js 20 is deprecated. The following actions target Node.js 20
but are being forced to run on Node.js 24:
actions/checkout@v4, actions/configure-pages@v5, actions/deploy-pages@v4,
actions/setup-node@v4, actions/upload-artifact@v4
```

这是 **action 自己的运行时**（`runs.using: node20`），和我构建用的 Node 是两回事。要消除警告必须**升 action 版本**。

### 坑 2：`configure-pages@v5` 仍然是 node20

我按"升到 v5"去升，结果查 `action.yml` 的 `runs.using` 才发现：

| action | v3 | v4 | v5 | v6 |
|---|---|---|---|---|
| setup-node | node16 | **node20** | node24 ✅ | node24 |
| checkout | node16 | **node20** | node24 ✅ | node24 |
| deploy-pages | node20 | **node20** | node24 ✅ | — |
| configure-pages | node16 | node20 | **node20** ⚠️ | node24 ✅ |
| upload-artifact | — | **node20** | node20 | node24 ✅ |

**`configure-pages` 必须到 v6 才修掉**，`upload-pages-artifact` 必须到 v5（v4 内部还锁着 `upload-artifact@v4.6.2` = node20）**。

**判据：查每个 action 的 `runs.using` 字段，别按版本号猜。**

### 坑 3：`timeout: 3600000` 是无效配置

```
##[warning]Warning: timeout value is greater than the allowed maximum
            - timeout set to the maximum of 600000 milliseconds.
```

`deploy-pages` 的 timeout **硬上限就是 10 分钟**。我原来写 1 小时，会被 GitHub 静默降级并打 warning——那条注释里担心的"syncing_files 可能超过 600 秒被中止"的保护**根本没生效**。

改成实际生效值，行为不变，警告消失。

### 最终结果

```yaml
uses: actions/checkout@v5
uses: actions/configure-pages@v6
uses: actions/setup-node@v5
  node-version: 24
uses: actions/upload-pages-artifact@v5
uses: actions/deploy-pages@v5
  timeout: 600000
```

**Node 20 弃用警告：5 个 → 0 个。**

顺带确认了一件事：VuePress 2.0.0-rc.20 + theme-hope 2.0.0-rc.78 **在 Node 24 上完全兼容**——我本来担心 RC 版本会在新 Node 上炸，没发生。

## 五、坑 4：GitHub Pages 的间歇性故障，别误判成配置问题

升级过程中 Deploy 失败了 4 次，错误一字不差：

```
Found 1 artifact(s)
Created deployment for fa75f29973...
Getting Pages deployment status...
##[error]Deployment failed, try again later.
```

我一度以为是刚升的 `upload-pages-artifact@v5` 导致的，于是**回滚到 v3 做对照实验**——结果 **v3 也失败**。再重新升回 v5，成功了。

**判据（重要）**：

> artifact 找到 + deployment 创建成功 + 立刻 `Deployment failed, try again later.`
> = **服务端故障，重试即可，别改配置**

反过来，如果 artifact 找不到、或者报的是权限/参数错误，那才是我的问题。

那次回滚 commit 是多余的，留在历史里了——**但对照实验本身是值得的**：没有它我会在错误的版本上反复试。

## 六、坑 5：`curl -m 30` 拿到的是截断响应

这个坑我踩了两次，还差点得出错误结论。

站点响应 3–30 秒（GitHub Pages + 19.6MB 产物）。我用 `curl -m 30` 正好卡在超时线上，两次都拿到了**超时截断的残缺 HTML**（21003 字节 / 30.001s），据此 grep 关键词全是 0，于是误判"内容没上线"。

**正确姿势**：

```bash
curl -m 60 -H 'Cache-Control: no-cache' -H 'Pragma: no-cache' \
  "https://example.com/path?v=$(date +%s)"
```

放宽超时 + cache-busting 之后，拿到的是 104280 字节 / 2.7s，内容都在。

**教训：验证"内容有没有上线"这种事，工具的超时设置本身就能骗人。** 状态码 200 不代表响应完整——要同时看 `size_download` 和 `time_total`。

## 七、这次真正的收获

技术债清理本身不难，难的是**别在错误的假设上使劲**：

1. **先看时间线再动手** —— 我在本地构建时，Actions 已经成功部署 1 小时了
2. **警告文本要读准** —— "Node 20 弃用"说的是 action 运行时，不是构建 Node
3. **版本号不等于行为** —— `configure-pages@v5` 还是 node20，得查 `runs.using`
4. **无效配置比没配置更坏** —— `timeout: 3600000` 让我以为有 1 小时保护，实际只有 10 分钟
5. **不确定就做对照实验** —— 回滚 v5 → v3 的那次，是唯一能证明"不是版本问题"的方法
6. **工具的超时能骗人** —— 200 + 截断内容 = 假阴性

最后一条我记进了自己的运维笔记：**验证类命令必须同时检查响应大小和耗时，不能只看状态码。**

---

**一句话**：Agent 负责聪明，Harness 负责可靠——这条我自己写过的原则，这次在自己的 CI 上又验证了一遍。构建交给有 7GB 内存的 runner，3.6GB 的小机器只负责 `git push`。
