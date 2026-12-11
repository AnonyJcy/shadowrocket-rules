# Shadowrocket Rules：标准分流、WireGuard 与家庭串流

[中文](#-中文文档) | [English](#-english-documentation)

---

## 🇨🇳 中文文档

每日同步 [Johnshall 的 Shadowrocket 规则](https://github.com/Johnshall/Shadowrocket-ADBlock-Rules-Forever)，另提供适用于 iPhone / iPad 的 WireGuard 分流和家庭串流配置。三种配置可并存，不会互相覆盖。

### 怎么选？

| 场景 | 选哪版 |
| :--- | :--- |
| 日常分流，或者路由器已负责 WireGuard | **标准版**（如 `lazy.conf`） |
| 手机在外面，用 Shadowrocket 接入 `10.10.0.0/24`（SSH、ServerBox 等） | **WireGuard 增强版**（如 `wg_lazy.conf`） |
| 手机在外面，要用 Moonlight / Sunshine 串流家中的 `192.168.1.0/24`，同时保留 WG 和去广告 | **[家庭串流版](#家庭串流快速上手)** |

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
| **wg_home_stream_ad.conf** | 家庭串流 + WG + 去广告（按需启用） | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_stream_ad.conf` |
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

下面每一份都包含家庭串流、WireGuard 路由和广告拦截。第二列是它所保留的原版分流模式。

| 订阅 | 分流模式 |
| :--- | :--- |
| [`wg_home_lazy.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_lazy.conf) | 懒人配置（无策略组，推荐） |
| [`wg_home_lazy_group.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_lazy_group.conf) | 懒人配置（带策略组） |
| [`wg_home_sr_ad_only.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_ad_only.conf) | 仅广告拦截 |
| [`wg_home_sr_adb.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_adb.conf) | 广告与行为拦截 |
| [`wg_home_sr_backcn.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_backcn.conf) | 回国模式 |
| [`wg_home_sr_backcn_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_backcn_ad.conf) | 回国模式 + 去广告 |
| [`wg_home_sr_cnip.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_cnip.conf) | 国内 IP 直连 |
| [`wg_home_sr_cnip_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_cnip_ad.conf) | 国内 IP 直连 + 去广告 |
| [`wg_home_sr_direct_banad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_direct_banad.conf) | 直连模式 + 去广告 |
| [`wg_home_sr_proxy_banad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_proxy_banad.conf) | 全局代理 + 去广告 |
| [`wg_home_sr_top500_banlist.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_top500_banlist.conf) | Top500 常用黑名单 |
| [`wg_home_sr_top500_banlist_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_top500_banlist_ad.conf) | Top500 黑名单 + 去广告 |
| [`wg_home_sr_top500_whitelist.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_top500_whitelist.conf) | Top500 常用白名单 |
| [`wg_home_sr_top500_whitelist_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_top500_whitelist_ad.conf) | Top500 白名单 + 去广告 |

### Tailscale 与 WireGuard 双隧道版

[mesh_home_stream_ad.conf](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/mesh_home_stream_ad.conf)

启用小火箭内置 Tailscale，全局路由选「配置」，代理类型选 HTTP。仅 `100.88.0.0/16` 走 Tailscale。原有两个内网段继续使用 `LOCAL-SERVERS`，请手动选择 `WG-DSH`。保留原家庭版策略组与去广告规则。控制服务器、认证密钥及设备专用路由仅在本机配置。

### 家庭串流快速上手

1. **先确认 WireGuard 能访问家里电脑**。导入自己的 WireGuard 节点，节点备注设为 `WG-DSH`。本仓库只发布规则，不提供节点、服务器地址或密钥。
2. 导入 [家庭串流订阅 `wg_home_stream_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_stream_ad.conf)，全局路由选「配置」，在策略组 `LOCAL-SERVERS` 手动选 `WG-DSH`。默认是 `REJECT`，未选择节点前不会把内网流量送给公共代理。
3. 如果还没配对，先在家里同一 Wi-Fi 用 Moonlight 与 Sunshine 配对。然后关闭独立 WireGuard App 的隧道，开启 Shadowrocket，切到蜂窝网络测试。Moonlight 填电脑的 LAN IP，**不要加 `:47990`**；那是 Sunshine 管理后台端口。
4. 回家后可切回日常配置，用局域网直连，避免串流绕路。

**和普通 WG 版的区别：**普通版只把 `10.10.0.0/24` 纳入隧道路由；家庭版额外让 `192.168.1.0/24` 进入隧道，并把两个网段交给 `LOCAL-SERVERS`。其他 LAN 网段原有的旁路保持不变。原版已有去广告的模式保留其原规则；其余模式补上 [AdvertisingLite](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Shadowrocket/AdvertisingLite)，不要求安装 HTTPS 解密证书；需要解密的 URL 级规则不会因此生效。

**连不上时：**先用 Safari 访问 `https://<电脑的 LAN IP>:47990`，再看 Shadowrocket 日志里该 IP 是否命中 `WG-DSH`。后台能打开只说明这个 TCP 端口可达，不代表 UDP 串流已通。如果原生 WireGuard 能用而 Shadowrocket 不行，优先检查是否启用了家庭版，以及策略组是否选对节点。

---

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
| You stream from Sunshine on `192.168.1.0/24` and want WireGuard plus ad blocking | **[Home Streaming](#home-streaming-quick-start)** |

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
| **wg_home_stream_ad.conf** | Home streaming + WG + ad blocking (opt-in) | `https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_stream_ad.conf` |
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

Every profile below includes Home Streaming, WireGuard routing, and ad blocking. The second column identifies the original routing mode.

| Subscription | Routing mode |
| :--- | :--- |
| [`wg_home_lazy.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_lazy.conf) | Lazy config (No policy groups, recommended) |
| [`wg_home_lazy_group.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_lazy_group.conf) | Lazy config (With policy groups) |
| [`wg_home_sr_ad_only.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_ad_only.conf) | Ad blocking only |
| [`wg_home_sr_adb.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_adb.conf) | Ad + tracker blocking |
| [`wg_home_sr_backcn.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_backcn.conf) | Mainland China direct / return |
| [`wg_home_sr_backcn_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_backcn_ad.conf) | Mainland China direct + Ad blocking |
| [`wg_home_sr_cnip.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_cnip.conf) | China IP Direct |
| [`wg_home_sr_cnip_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_cnip_ad.conf) | China IP Direct + Ad blocking |
| [`wg_home_sr_direct_banad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_direct_banad.conf) | Direct mode + Ad blocking |
| [`wg_home_sr_proxy_banad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_proxy_banad.conf) | Global proxy + Ad blocking |
| [`wg_home_sr_top500_banlist.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_top500_banlist.conf) | Top 500 blocklist |
| [`wg_home_sr_top500_banlist_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_top500_banlist_ad.conf) | Top 500 blocklist + Ad blocking |
| [`wg_home_sr_top500_whitelist.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_top500_whitelist.conf) | Top 500 whitelist |
| [`wg_home_sr_top500_whitelist_ad.conf`](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_sr_top500_whitelist_ad.conf) | Top 500 whitelist + Ad blocking |

### Tailscale and WireGuard

[mesh_home_stream_ad.conf](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/mesh_home_stream_ad.conf)

Enable built-in Tailscale, Config routing and HTTP proxy mode. Only `100.88.0.0/16` uses Tailscale. Select `WG-DSH` in `LOCAL-SERVERS` for the original private networks. Keep the controller URL, auth keys and device-specific routes local.

### Home Streaming Quick Start

1. Confirm your own WireGuard tunnel can reach the Sunshine PC. Import the node into Shadowrocket and name it `WG-DSH`. This profile does not include a VPN server or keys.
2. Import the [Home Streaming profile](https://raw.githubusercontent.com/AnonyJcy/shadowrocket-rules/main/wg_home_stream_ad.conf). Set global routing to **Config**, then manually select `WG-DSH` under `LOCAL-SERVERS`. The group defaults to `REJECT`, not a public proxy.
3. Pair Moonlight and Sunshine on the same home Wi-Fi if needed. Turn off the standalone WireGuard App tunnel before testing over cellular with Shadowrocket. Enter the PC's LAN IP in Moonlight, without the Sunshine admin UI port `:47990`.
4. At home, switch back to your normal profile to avoid routing streams through WireGuard unnecessarily.

The standard WG profile only adds `10.10.0.0/24` to the tunnel. The Home Streaming profile adds `192.168.1.0/24` and routes both through `LOCAL-SERVERS`. Ad-blocking modes keep their existing filters; other modes add [AdvertisingLite](https://github.com/blackmatrix7/ios_rule_script/tree/master/rule/Shadowrocket/AdvertisingLite). HTTPS interception is not required. HTTPS URL rules that require decryption will not apply.

**Troubleshooting:** Check whether the PC's IP matches `WG-DSH` in Shadowrocket's connection log. Reaching the admin UI on port `47990` proves that TCP connection works, not that UDP streaming works. If the standalone WireGuard App can stream but Shadowrocket cannot, check the active profile and policy group first.

GitHub Actions syncs the upstream release daily at 00:30 UTC and regenerates the Home Streaming profiles from their respective base modes without modifying old subscription URLs.
