# Shadowrocket Rules：标准分流、WireGuard 与 Tailscale 家庭串流

[中文](#-中文文档) | [English](#-english-documentation)

---

## 🇨🇳 中文文档

每日同步 [Johnshall 的 Shadowrocket 规则](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever)，并自动注入国内音乐平台及常见第三方音源直连规则；另提供适用于 iPhone / iPad 的 WireGuard 分流和家庭串流配置。所有配置文件按分组存放于 `standard/`、`wireguard/`、`tailscale/`、`legacy/` 目录中，互不覆盖。

### 怎么选？

| 场景 | 选哪版 | 目录 |
| :--- | :--- | :--- |
| 日常分流，或者路由器已负责 WireGuard | **标准版**（如 `lazy.conf`） | `standard/` |
| 手机在外面，用 Shadowrocket 接入 `10.10.0.0/24`（SSH、ServerBox 等） | **WireGuard 增强版**（如 `wg_lazy.conf`） | `wireguard/` |
| 用小火箭内置 Tailscale 串流并拦截广告 | **[家庭串流版](#家庭串流快速上手)**（如 `ts_home_lazy_group.conf`） | `tailscale/` |
| 旧版 WG Home / Mesh 串流兼容 | **旧版兼容**（如 `wg_home_lazy.conf`） | `legacy/` |

---

### 📋 1. 标准官方纯净规则（`standard/`，适合校园网/路由器已连 WireGuard 环境）

| 规则名称 | 规则特性 | 订阅链接 (Raw) |
| :--- | :--- | :--- |
| **lazy.conf** | 懒人配置（无策略组，推荐） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/lazy.conf` |
| **lazy_group.conf** | 懒人配置（带策略组） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/lazy_group.conf` |
| **sr_ad_only.conf** | 仅广告拦截 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_ad_only.conf` |
| **sr_adb.conf** | 广告与行为拦截 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_adb.conf` |
| **sr_backcn.conf** | 回国模式 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_backcn.conf` |
| **sr_backcn_ad.conf** | 回国模式 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_backcn_ad.conf` |
| **sr_cnip.conf** | 国内 IP 直连 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_cnip.conf` |
| **sr_cnip_ad.conf** | 国内 IP 直连 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_cnip_ad.conf` |
| **sr_direct_banad.conf** | 直连模式 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_direct_banad.conf` |
| **sr_proxy_banad.conf** | 全局代理 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_proxy_banad.conf` |
| **sr_top500_banlist.conf** | Top500 常用黑名单 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_top500_banlist.conf` |
| **sr_top500_banlist_ad.conf** | Top500 黑名单 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_top500_banlist_ad.conf` |
| **sr_top500_whitelist.conf** | Top500 常用白名单 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_top500_whitelist.conf` |
| **sr_top500_whitelist_ad.conf** | Top500 白名单 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_top500_whitelist_ad.conf` |

---

### 📋 2. WireGuard / 内网穿透增强规则（`wireguard/`，适合蜂窝/移动网络）

| 规则名称 | 规则特性 | 订阅链接 (Raw) |
| :--- | :--- | :--- |
| **wg_lazy.conf** | 懒人配置（无策略组，WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_lazy.conf` |
| **wg_lazy_group.conf** | 懒人配置（带策略组，WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_lazy_group.conf` |
| **wg_sr_ad_only.conf** | 仅广告拦截（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_ad_only.conf` |
| **wg_sr_adb.conf** | 广告与行为拦截（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_adb.conf` |
| **wg_sr_backcn.conf** | 回国模式（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_backcn.conf` |
| **wg_sr_backcn_ad.conf** | 回国模式 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_backcn_ad.conf` |
| **wg_sr_cnip.conf** | 国内 IP 直连（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_cnip.conf` |
| **wg_sr_cnip_ad.conf** | 国内 IP 直连 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_cnip_ad.conf` |
| **wg_sr_direct_banad.conf** | 直连模式 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_direct_banad.conf` |
| **wg_sr_proxy_banad.conf** | 全局代理 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_proxy_banad.conf` |
| **wg_sr_top500_banlist.conf** | Top500 常用黑名单（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_top500_banlist.conf` |
| **wg_sr_top500_banlist_ad.conf** | Top500 黑名单 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_top500_banlist_ad.conf` |
| **wg_sr_top500_whitelist.conf** | Top500 常用白名单（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_top500_whitelist.conf` |
| **wg_sr_top500_whitelist_ad.conf** | Top500 白名单 + 去广告（WG 增强） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_top500_whitelist_ad.conf` |

---

### 📋 3. Tailscale 家庭串流订阅（`tailscale/`，全套）

以下 14 种分流模式都支持小火箭内置 Tailscale。已有广告规则的版本保留原过滤方式，其余版本加入 AdvertisingLite。

| 规则名称 | 规则特性 | 订阅链接 (Raw) |
| :--- | :--- | :--- |
| **ts_home_lazy.conf** | 懒人配置（无策略组，推荐） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_lazy.conf` |
| **ts_home_lazy_group.conf** | 懒人配置（带策略组） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_lazy_group.conf` |
| **ts_home_sr_ad_only.conf** | 仅广告拦截 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_ad_only.conf` |
| **ts_home_sr_adb.conf** | 广告与行为拦截 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_adb.conf` |
| **ts_home_sr_backcn.conf** | 回国模式 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_backcn.conf` |
| **ts_home_sr_backcn_ad.conf** | 回国模式 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_backcn_ad.conf` |
| **ts_home_sr_cnip.conf** | 国内 IP 直连 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_cnip.conf` |
| **ts_home_sr_cnip_ad.conf** | 国内 IP 直连 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_cnip_ad.conf` |
| **ts_home_sr_direct_banad.conf** | 直连模式 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_direct_banad.conf` |
| **ts_home_sr_proxy_banad.conf** | 全局代理 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_proxy_banad.conf` |
| **ts_home_sr_top500_banlist.conf** | Top500 常用黑名单 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_top500_banlist.conf` |
| **ts_home_sr_top500_banlist_ad.conf** | Top500 黑名单 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_top500_banlist_ad.conf` |
| **ts_home_sr_top500_whitelist.conf** | Top500 常用白名单 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_top500_whitelist.conf` |
| **ts_home_sr_top500_whitelist_ad.conf** | Top500 白名单 + 去广告 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_top500_whitelist_ad.conf` |

---

### 📋 4. 旧版家庭串流兼容（`legacy/`）

仅保留旧订阅兼容，新设备建议直接使用上方的 `tailscale/` 配置。

| 规则名称 | 规则特性 | 订阅链接 (Raw) |
| :--- | :--- | :--- |
| **wg_home_lazy.conf** | 旧版 WG 家庭串流（无策略组） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_lazy.conf` |
| **wg_home_lazy_group.conf** | 旧版 WG 家庭串流（带策略组） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_lazy_group.conf` |
| **wg_home_stream_ad.conf** | 旧版 WG 家庭串流兼容入口 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_stream_ad.conf` |
| **mesh_home_stream_ad.conf** | 旧版 Mesh 家庭串流兼容入口 | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/mesh_home_stream_ad.conf` |
| **wg_home_sr_ad_only.conf** | 仅广告拦截（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_ad_only.conf` |
| **wg_home_sr_adb.conf** | 广告与行为拦截（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_adb.conf` |
| **wg_home_sr_backcn.conf** | 回国模式（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_backcn.conf` |
| **wg_home_sr_backcn_ad.conf** | 回国模式 + 去广告（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_backcn_ad.conf` |
| **wg_home_sr_cnip.conf** | 国内 IP 直连（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_cnip.conf` |
| **wg_home_sr_cnip_ad.conf** | 国内 IP 直连 + 去广告（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_cnip_ad.conf` |
| **wg_home_sr_direct_banad.conf** | 直连模式 + 去广告（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_direct_banad.conf` |
| **wg_home_sr_proxy_banad.conf** | 全局代理 + 去广告（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_proxy_banad.conf` |
| **wg_home_sr_top500_banlist.conf** | Top500 常用黑名单（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_top500_banlist.conf` |
| **wg_home_sr_top500_banlist_ad.conf** | Top500 黑名单 + 去广告（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_top500_banlist_ad.conf` |
| **wg_home_sr_top500_whitelist.conf** | Top500 常用白名单（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_top500_whitelist.conf` |
| **wg_home_sr_top500_whitelist_ad.conf** | Top500 白名单 + 去广告（旧版 WG Home） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_top500_whitelist_ad.conf` |

---

### 🛠 使用教程

#### 场景 1：在寝室 / 连上了已配置 WireGuard 的路由器 Wi-Fi
1. 在 Shadowrocket「配置」中下载并勾选 **标准版**（例如 `standard/lazy.conf`）；
2. 首页开启连接，内网流量由路由器底层直接路由，外网流量走小火箭代理分流。

#### 场景 2：在室外 / 蜂窝网络下需要访问 10.x 内网
1. 在 Shadowrocket「配置」中下载并勾选 **WireGuard 增强版**（例如 `wireguard/wg_lazy.conf`）；
2. 点击配置详情 **(i)** -> **规则 (Rules)** -> 点击顶部的 `10.10.0.0/24` 规则，将策略切换为你的 **WireGuard 节点**；
3. 首页开启连接即可享受完整的 Raw Socket 内网穿透。

### 家庭串流快速上手

1. 在小火箭内置 Tailscale 中配置自己的控制服务器和认证密钥。开启子网路由，关闭强制 DERP。控制地址和凭据留在设备上。
2. 从 `tailscale/` 任选一条订阅。推荐 `ts_home_lazy_group.conf`。全局路由选「配置」，代理类型选 HTTP。无需额外模块或 WG 节点。
3. 在 Moonlight 或 VoidLink 中添加 `100.88.0.3`。此地址有单独的 /32 路由。其他 `100.88.0.0/16`、`10.10.0.0/24` 和 `192.168.1.0/24` 也交给 Tailscale。访问后两个网段需要控制端已批准对应的子网路由。回到同网段的 Wi-Fi 时可切回日常配置。

### 🤖 自动化运维

- **定时同步**：由 GitHub Actions 于每日北京时间 08:30 (UTC 00:30) 自动拉取上游发布版本，生成 `standard/`、`wireguard/`、`tailscale/` 与 `legacy/` 分组配置，并自动注入国内音乐平台与 LX Music 常用音源直连规则。
- **纯净开源**：不含任何私人服务器 IP、凭据或密钥，安全透明。

---

## 🇬🇧 English Documentation

This repository syncs [Johnshall’s Shadowrocket rules](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever) daily, injects direct rules for domestic music platforms & LX Music sources, and organizes profiles into four folders: `standard/`, `wireguard/`, `tailscale/`, and `legacy/`.

| When | Profile | Folder |
| :--- | :--- | :--- |
| Everyday routing, or a router already handles WireGuard | **Standard**, e.g. `lazy.conf` | `standard/` |
| Your phone uses Shadowrocket to reach `10.10.0.0/24` over WireGuard | **WireGuard Enhanced**, e.g. `wg_lazy.conf` | `wireguard/` |
| You use built-in Tailscale and want streaming with ad blocking | **Tailscale Home Streaming**, e.g. `ts_home_lazy_group.conf` | `tailscale/` |
| Legacy WG Home / Mesh streaming compatibility | **Legacy**, e.g. `wg_home_lazy.conf` | `legacy/` |

### 📋 1. Standard Subscription URLs (`standard/`)

| Rule Name | Features | Raw Subscription URL |
| :--- | :--- | :--- |
| **lazy.conf** | Lazy config (No policy groups, recommended) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/lazy.conf` |
| **lazy_group.conf** | Lazy config (With policy groups) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/lazy_group.conf` |
| **sr_ad_only.conf** | Ad blocking only | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_ad_only.conf` |
| **sr_adb.conf** | Ad + tracker blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_adb.conf` |
| **sr_backcn.conf** | Mainland China direct / return | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_backcn.conf` |
| **sr_backcn_ad.conf** | Mainland China direct + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_backcn_ad.conf` |
| **sr_cnip.conf** | China IP Direct | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_cnip.conf` |
| **sr_cnip_ad.conf** | China IP Direct + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_cnip_ad.conf` |
| **sr_direct_banad.conf** | Direct mode + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_direct_banad.conf` |
| **sr_proxy_banad.conf** | Global proxy + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_proxy_banad.conf` |
| **sr_top500_banlist.conf** | Top 500 blocklist | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_top500_banlist.conf` |
| **sr_top500_banlist_ad.conf** | Top 500 blocklist + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_top500_banlist_ad.conf` |
| **sr_top500_whitelist.conf** | Top 500 whitelist | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_top500_whitelist.conf` |
| **sr_top500_whitelist_ad.conf** | Top 500 whitelist + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/standard/sr_top500_whitelist_ad.conf` |

### 📋 2. WireGuard Enhanced URLs (`wireguard/`)

| Rule Name | Features | Raw Subscription URL |
| :--- | :--- | :--- |
| **wg_lazy.conf** | Lazy config (No policy groups, WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_lazy.conf` |
| **wg_lazy_group.conf** | Lazy config (With policy groups, WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_lazy_group.conf` |
| **wg_sr_ad_only.conf** | Ad blocking only (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_ad_only.conf` |
| **wg_sr_adb.conf** | Ad + tracker blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_adb.conf` |
| **wg_sr_backcn.conf** | Mainland China direct / return (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_backcn.conf` |
| **wg_sr_backcn_ad.conf** | Mainland China direct + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_backcn_ad.conf` |
| **wg_sr_cnip.conf** | China IP Direct (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_cnip.conf` |
| **wg_sr_cnip_ad.conf** | China IP Direct + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_cnip_ad.conf` |
| **wg_sr_direct_banad.conf** | Direct mode + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_direct_banad.conf` |
| **wg_sr_proxy_banad.conf** | Global proxy + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_proxy_banad.conf` |
| **wg_sr_top500_banlist.conf** | Top 500 blocklist (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_top500_banlist.conf` |
| **wg_sr_top500_banlist_ad.conf** | Top 500 blocklist + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_top500_banlist_ad.conf` |
| **wg_sr_top500_whitelist.conf** | Top 500 whitelist (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_top500_whitelist.conf` |
| **wg_sr_top500_whitelist_ad.conf** | Top 500 whitelist + Ad blocking (WG Enhanced) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wireguard/wg_sr_top500_whitelist_ad.conf` |

### 📋 3. Tailscale Home Streaming URLs (`tailscale/`)

| Rule Name | Features | Raw Subscription URL |
| :--- | :--- | :--- |
| **ts_home_lazy.conf** | Lazy config (No policy groups, recommended) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_lazy.conf` |
| **ts_home_lazy_group.conf** | Lazy config (With policy groups) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_lazy_group.conf` |
| **ts_home_sr_ad_only.conf** | Ad blocking only | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_ad_only.conf` |
| **ts_home_sr_adb.conf** | Ad + tracker blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_adb.conf` |
| **ts_home_sr_backcn.conf** | Mainland China direct / return | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_backcn.conf` |
| **ts_home_sr_backcn_ad.conf** | Mainland China direct + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_backcn_ad.conf` |
| **ts_home_sr_cnip.conf** | China IP Direct | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_cnip.conf` |
| **ts_home_sr_cnip_ad.conf** | China IP Direct + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_cnip_ad.conf` |
| **ts_home_sr_direct_banad.conf** | Direct mode + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_direct_banad.conf` |
| **ts_home_sr_proxy_banad.conf** | Global proxy + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_proxy_banad.conf` |
| **ts_home_sr_top500_banlist.conf** | Top 500 blocklist | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_top500_banlist.conf` |
| **ts_home_sr_top500_banlist_ad.conf** | Top 500 blocklist + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_top500_banlist_ad.conf` |
| **ts_home_sr_top500_whitelist.conf** | Top 500 whitelist | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_top500_whitelist.conf` |
| **ts_home_sr_top500_whitelist_ad.conf** | Top 500 whitelist + Ad blocking | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/tailscale/ts_home_sr_top500_whitelist_ad.conf` |

### 📋 4. Legacy Home Streaming URLs (`legacy/`)

| Rule Name | Features | Raw Subscription URL |
| :--- | :--- | :--- |
| **wg_home_lazy.conf** | Legacy WG Home (No policy groups) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_lazy.conf` |
| **wg_home_lazy_group.conf** | Legacy WG Home (With policy groups) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_lazy_group.conf` |
| **wg_home_stream_ad.conf** | Legacy WG Home entry | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_stream_ad.conf` |
| **mesh_home_stream_ad.conf** | Legacy Mesh Home entry | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/mesh_home_stream_ad.conf` |
| **wg_home_sr_ad_only.conf** | Ad blocking only (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_ad_only.conf` |
| **wg_home_sr_adb.conf** | Ad + tracker blocking (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_adb.conf` |
| **wg_home_sr_backcn.conf** | Mainland China direct / return (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_backcn.conf` |
| **wg_home_sr_backcn_ad.conf** | Mainland China direct + Ad blocking (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_backcn_ad.conf` |
| **wg_home_sr_cnip.conf** | China IP Direct (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_cnip.conf` |
| **wg_home_sr_cnip_ad.conf** | China IP Direct + Ad blocking (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_cnip_ad.conf` |
| **wg_home_sr_direct_banad.conf** | Direct mode + Ad blocking (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_direct_banad.conf` |
| **wg_home_sr_proxy_banad.conf** | Global proxy + Ad blocking (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_proxy_banad.conf` |
| **wg_home_sr_top500_banlist.conf** | Top 500 blocklist (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_top500_banlist.conf` |
| **wg_home_sr_top500_banlist_ad.conf** | Top 500 blocklist + Ad blocking (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_top500_banlist_ad.conf` |
| **wg_home_sr_top500_whitelist.conf** | Top 500 whitelist (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_top500_whitelist.conf` |
| **wg_home_sr_top500_whitelist_ad.conf** | Top 500 whitelist + Ad blocking (Legacy WG Home) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/legacy/wg_home_sr_top500_whitelist_ad.conf` |

### Home Streaming Quick Start

1. Configure the controller and authentication key locally in Shadowrocket's built-in Tailscale. Enable subnet routes and leave forced DERP off.
2. Choose one subscription from `tailscale/` (recommended: `ts_home_lazy_group.conf`), with Config routing and HTTP proxy mode. No separate module or WG node is required.
3. Use `100.88.0.3` in Moonlight or VoidLink. The host route takes priority. Tailscale also handles `100.88.0.0/16`, `10.10.0.0/24` and `192.168.1.0/24`. The last two require approved subnet routes. Switch to your everyday profile on overlapping home networks.

GitHub Actions syncs daily at 00:30 UTC.
