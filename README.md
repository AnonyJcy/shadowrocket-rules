# Shadowrocket Rules：标准分流、WireGuard 与 Tailscale 家庭串流

[中文](#-中文文档) | [English](#-english-documentation)

---

## 🇨🇳 中文文档

每日同步 [Johnshall 的 Shadowrocket 规则](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever)，另提供适用于 iPhone / iPad 的 WireGuard 分流和家庭串流配置。三种配置可并存，不会互相覆盖。

### 怎么选？

| 场景 | 选哪版 |
| :--- | :--- |
| 日常分流，或者路由器已负责 WireGuard | **标准版**（如 `lazy.conf`） |
| 手机在外面，用 Shadowrocket 接入 `10.10.0.0/24`（SSH、ServerBox 等） | **WireGuard 增强版**（如 `wg_lazy.conf`） |
| 用小火箭内置 Tailscale 串流并拦截广告 | **[家庭串流版](#家庭串流快速上手)** |

### 📋 1. 标准官方纯净规则（适合校园网/路由器已连 WireGuard 环境）

| 规则名称 | 规则特性 | 订阅链接 (Raw) |
| :--- | :--- | :--- |
| **lazy.conf** | 懒人配置（无策略组，推荐） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/lazy.conf` |
| **lazy_group.conf** | 懒人配置（带策略组） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/lazy_group.conf` |
| **sr_ad_only.conf** | 仅广告拦截 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_ad_only.conf` |
| **sr_adb.conf** | 广告与行为拦截 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_adb.conf` |
| **sr_backcn.conf** | 回国模式 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_backcn.conf` |
| **sr_backcn_ad.conf** | 回国模式 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_backcn_ad.conf` |
| **sr_cnip.conf** | 国内 IP 直连 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_cnip.conf` |
| **sr_cnip_ad.conf** | 国内 IP 直连 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_cnip_ad.conf` |
| **sr_direct_banad.conf** | 直连模式 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_direct_banad.conf` |
| **sr_proxy_banad.conf** | 全局代理 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_proxy_banad.conf` |
| **sr_top500_banlist.conf** | Top500 常用黑名单 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_top500_banlist.conf` |
| **sr_top500_banlist_ad.conf** | Top500 黑名单 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_top500_banlist_ad.conf` |
| **sr_top500_whitelist.conf** | Top500 常用白名单 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_top500_whitelist.conf` |
| **sr_top500_whitelist_ad.conf** | Top500 白名单 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_top500_whitelist_ad.conf` |

---

### 📋 2. WireGuard / 内网穿透增强规则（`wg_` 前缀，适合蜂窝/移动网络）

| 规则名称 | 规则特性 | 订阅链接 (Raw) |
| :--- | :--- | :--- |
| **wg_lazy.conf** | 懒人配置（无策略组，WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_lazy.conf` |
| **wg_lazy_group.conf** | 懒人配置（带策略组，WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_lazy_group.conf` |
| **ts_home_lazy_group.conf** | Tailscale 家庭串流与去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_lazy_group.conf` |
| **wg_sr_ad_only.conf** | 仅广告拦截（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_ad_only.conf` |
| **wg_sr_adb.conf** | 广告与行为拦截（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_adb.conf` |
| **wg_sr_backcn.conf** | 回国模式（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_backcn.conf` |
| **wg_sr_backcn_ad.conf** | 回国模式 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_backcn_ad.conf` |
| **wg_sr_cnip.conf** | 国内 IP 直连（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_cnip.conf` |
| **wg_sr_cnip_ad.conf** | 国内 IP 直连 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_cnip_ad.conf` |
| **wg_sr_direct_banad.conf** | 直连模式 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_direct_banad.conf` |
| **wg_sr_proxy_banad.conf** | 全局代理 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_proxy_banad.conf` |
| **wg_sr_top500_banlist.conf** | Top500 常用黑名单（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_top500_banlist.conf` |
| **wg_sr_top500_banlist_ad.conf** | Top500 黑名单 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_top500_banlist_ad.conf` |
| **wg_sr_top500_whitelist.conf** | Top500 常用白名单（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_top500_whitelist.conf` |
| **wg_sr_top500_whitelist_ad.conf** | Top500 白名单 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_top500_whitelist_ad.conf` |

---

### 🛠 使用教程

#### 场景 1：在寝室 / 连上了已配置 WireGuard 的路由器 Wi-Fi
1. 在 Shadowrocket「配置」中下载并勾选 **标准版**（例如 `lazy.conf`）；
2. 首页开启连接，内网流量由路由器底层直接路由，外网流量走小火箭代理分流。

#### 场景 2：在室外 / 蜂窝网络下需要访问 10.x 内网
1. 在 Shadowrocket「配置」中下载并勾选 **`wg_` 增强版**（例如 `wg_lazy.conf`）；
2. 点击配置详情 **(i)** -> **规则 (Rules)** -> 点击顶部的 `10.10.0.0/24` 规则，将策略切换为你的 **WireGuard 节点**；
3. 首页开启连接即可享受完整的 Raw Socket 内网穿透。

---

### 家庭串流订阅（全套）

以下 14 种分流模式都支持小火箭内置 Tailscale。已有广告规则的版本保留原过滤方式，其余版本加入 AdvertisingLite。

| 订阅 | 分流模式 |
| :--- | :--- |
| [`ts_home_lazy.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_lazy.conf) | 懒人配置（无策略组，推荐） |
| [`ts_home_lazy_group.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_lazy_group.conf) | 懒人配置（带策略组） |
| [`ts_home_sr_ad_only.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_ad_only.conf) | 仅广告拦截 |
| [`ts_home_sr_adb.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_adb.conf) | 广告与行为拦截 |
| [`ts_home_sr_backcn.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_backcn.conf) | 回国模式 |
| [`ts_home_sr_backcn_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_backcn_ad.conf) | 回国模式 + 去广告 |
| [`ts_home_sr_cnip.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_cnip.conf) | 国内 IP 直连 |
| [`ts_home_sr_cnip_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_cnip_ad.conf) | 国内 IP 直连 + 去广告 |
| [`ts_home_sr_direct_banad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_direct_banad.conf) | 直连模式 + 去广告 |
| [`ts_home_sr_proxy_banad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_proxy_banad.conf) | 全局代理 + 去广告 |
| [`ts_home_sr_top500_banlist.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_top500_banlist.conf) | Top500 常用黑名单 |
| [`ts_home_sr_top500_banlist_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_top500_banlist_ad.conf) | Top500 黑名单 + 去广告 |
| [`ts_home_sr_top500_whitelist.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_top500_whitelist.conf) | Top500 常用白名单 |
| [`ts_home_sr_top500_whitelist_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_top500_whitelist_ad.conf) | Top500 白名单 + 去广告 |

### 家庭串流快速上手

1. 在小火箭内置 Tailscale 中配置自己的控制服务器和认证密钥。开启子网路由，关闭强制 DERP。控制地址和凭据留在设备上。
2. 从上表任选一条订阅。推荐 [ts_home_lazy_group.conf](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_lazy_group.conf)。全局路由选「配置」，代理类型选 HTTP。无需额外模块或 WG 节点。
3. 在 Moonlight 或 VoidLink 中添加 `100.88.0.3`。此地址有单独的 /32 路由。其他 `100.88.0.0/16`、`10.10.0.0/24` 和 `192.168.1.0/24` 也交给 Tailscale。访问后两个网段需要控制端已批准对应的子网路由。回到同网段的 Wi-Fi 时可切回日常配置。
4. `wg_home_*` 和 `mesh_home_stream_ad.conf` 仅保留旧订阅兼容，现有设备可逐台切换。

### 🤖 自动化运维

- **定时同步**：由 GitHub Actions 于每日北京时间 08:30 (UTC 00:30) 自动拉取上游发布版本，生成标准版、WG 增强版和对应各个基础模式的家庭串流版。
- **纯净开源**：不含任何私人服务器 IP、凭据或密钥，安全透明。

---

## 🇬🇧 English Documentation

This repository syncs [Johnshall’s Shadowrocket rules](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever) daily and publishes three kinds of profiles. You can import them side by side.

| When | Profile |
| :--- | :--- |
| Everyday routing, or a router already handles WireGuard | **Standard**, e.g. `lazy.conf` |
| Your phone uses Shadowrocket to reach `10.10.0.0/24` over WireGuard | **WireGuard Enhanced**, e.g. `wg_lazy.conf` |
| You use built-in Tailscale and want streaming with ad blocking | **[Home Streaming](#home-streaming-quick-start)** |

### 📋 Standard Subscription URLs (Raw)

| Rule Name | Features | Raw Subscription URL |
| :--- | :--- | :--- |
| **lazy.conf** | Lazy config (No policy groups, recommended) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/lazy.conf` |
| **lazy_group.conf** | Lazy config (With policy groups) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/lazy_group.conf` |
| **sr_ad_only.conf** | Ad blocking only | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_ad_only.conf` |
| **sr_adb.conf** | Ad + tracker blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_adb.conf` |
| **sr_backcn.conf** | Mainland China direct / return | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_backcn.conf` |
| **sr_backcn_ad.conf** | Mainland China direct + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_backcn_ad.conf` |
| **sr_cnip.conf** | China IP Direct | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_cnip.conf` |
| **sr_cnip_ad.conf** | China IP Direct + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_cnip_ad.conf` |
| **sr_direct_banad.conf** | Direct mode + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_direct_banad.conf` |
| **sr_proxy_banad.conf** | Global proxy + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_proxy_banad.conf` |
| **sr_top500_banlist.conf** | Top 500 blocklist | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_top500_banlist.conf` |
| **sr_top500_banlist_ad.conf**| Top 500 blocklist + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_top500_banlist_ad.conf` |
| **sr_top500_whitelist.conf** | Top 500 whitelist | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_top500_whitelist.conf` |
| **sr_top500_whitelist_ad.conf**| Top 500 whitelist + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/sr_top500_whitelist_ad.conf` |

---

### 📋 WireGuard Enhanced URLs (Raw)

| Rule Name | Features | Raw Subscription URL |
| :--- | :--- | :--- |
| **wg_lazy.conf** | Lazy config (No policy groups, WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_lazy.conf` |
| **wg_lazy_group.conf** | Lazy config (With policy groups, WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_lazy_group.conf` |
| **ts_home_lazy_group.conf** | Tailscale streaming and ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_lazy_group.conf` |
| **wg_sr_ad_only.conf** | Ad blocking only (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_ad_only.conf` |
| **wg_sr_adb.conf** | Ad + tracker blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_adb.conf` |
| **wg_sr_backcn.conf** | Mainland China direct / return (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_backcn.conf` |
| **wg_sr_backcn_ad.conf** | Mainland China direct + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_backcn_ad.conf` |
| **wg_sr_cnip.conf** | China IP Direct (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_cnip.conf` |
| **wg_sr_cnip_ad.conf** | China IP Direct + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_cnip_ad.conf` |
| **wg_sr_direct_banad.conf** | Direct mode + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_direct_banad.conf` |
| **wg_sr_proxy_banad.conf** | Global proxy + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_proxy_banad.conf` |
| **wg_sr_top500_banlist.conf** | Top 500 blocklist (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_top500_banlist.conf` |
| **wg_sr_top500_banlist_ad.conf**| Top 500 blocklist + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_top500_banlist_ad.conf` |
| **wg_sr_top500_whitelist.conf** | Top 500 whitelist (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_top500_whitelist.conf` |
| **wg_sr_top500_whitelist_ad.conf**| Top 500 whitelist + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_sr_top500_whitelist_ad.conf` |

---

### Home Streaming Subscription URLs

All 14 modes use built-in Tailscale and keep existing ad filters or add AdvertisingLite.

| Subscription | Routing mode |
| :--- | :--- |
| [`ts_home_lazy.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_lazy.conf) | Lazy config (No policy groups, recommended) |
| [`ts_home_lazy_group.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_lazy_group.conf) | Lazy config (With policy groups) |
| [`ts_home_sr_ad_only.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_ad_only.conf) | Ad blocking only |
| [`ts_home_sr_adb.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_adb.conf) | Ad + tracker blocking |
| [`ts_home_sr_backcn.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_backcn.conf) | Mainland China direct / return |
| [`ts_home_sr_backcn_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_backcn_ad.conf) | Mainland China direct + Ad blocking |
| [`ts_home_sr_cnip.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_cnip.conf) | China IP Direct |
| [`ts_home_sr_cnip_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_cnip_ad.conf) | China IP Direct + Ad blocking |
| [`ts_home_sr_direct_banad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_direct_banad.conf) | Direct mode + Ad blocking |
| [`ts_home_sr_proxy_banad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_proxy_banad.conf) | Global proxy + Ad blocking |
| [`ts_home_sr_top500_banlist.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_top500_banlist.conf) | Top 500 blocklist |
| [`ts_home_sr_top500_banlist_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_top500_banlist_ad.conf) | Top 500 blocklist + Ad blocking |
| [`ts_home_sr_top500_whitelist.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_top500_whitelist.conf) | Top 500 whitelist |
| [`ts_home_sr_top500_whitelist_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_sr_top500_whitelist_ad.conf) | Top 500 whitelist + Ad blocking |

### Home Streaming Quick Start

1. Configure the controller and authentication key locally in Shadowrocket's built-in Tailscale. Enable subnet routes and leave forced DERP off.
2. Choose one subscription above. Start with [ts_home_lazy_group.conf](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/ts_home_lazy_group.conf), Config routing and HTTP proxy mode. No separate module or WG node is required.
3. Use `100.88.0.3` in Moonlight or VoidLink. The host route takes priority. Tailscale also handles `100.88.0.0/16`, `10.10.0.0/24` and `192.168.1.0/24`. The last two require approved subnet routes. Switch to your everyday profile on overlapping home networks.

Legacy WG Home and dual-tunnel URLs remain available during migration. GitHub Actions syncs daily at 00:30 UTC.
