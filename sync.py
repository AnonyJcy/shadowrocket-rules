import ipaddress
import urllib.request
import urllib.parse
import json
import re
import os
import time

UPSTREAM_REPO = "Johnshall/Shadowrocket-ADBlock-Rules-Forever"
BRANCH = "release"
HOME_PROFILE_BASE = "lazy_group.conf"
HOME_PROFILE = "wg_home_stream_ad.conf"
MESH_PROFILE = "mesh_home_stream_ad.conf"
# Only route the selected overlay prefix, not the entire shared CGNAT range.
MESH_LAN = ipaddress.ip_network("100.88.0.0/16")
# True adds AdvertisingLite; False keeps the upstream profile's own ad filtering.
HOME_VARIANTS = {
    "lazy.conf": True,
    "lazy_group.conf": True,
    "sr_ad_only.conf": False,
    "sr_adb.conf": False,
    "sr_backcn.conf": True,
    "sr_backcn_ad.conf": False,
    "sr_cnip.conf": True,
    "sr_cnip_ad.conf": False,
    "sr_direct_banad.conf": False,
    "sr_proxy_banad.conf": False,
    "sr_top500_banlist.conf": True,
    "sr_top500_banlist_ad.conf": False,
    "sr_top500_whitelist.conf": True,
    "sr_top500_whitelist_ad.conf": False,
}
WG_LAN = ipaddress.ip_network("10.10.0.0/24")
HOME_LAN = ipaddress.ip_network("192.168.1.0/24")
AD_RULES = (
    "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/"
    "rule/Shadowrocket/AdvertisingLite/AdvertisingLite.list"
)
CUSTOM_PROXY_RULES = (
    "# Custom Proxy Rules\n"
    "DOMAIN-SUFFIX,priceai.cc,PROXY\n"
)
MUSIC_DIRECT_RULES = (
    "# LX Music & Domestic Music Platforms\n"
    "DOMAIN-SUFFIX,163.com,DIRECT\n"
    "DOMAIN-SUFFIX,126.net,DIRECT\n"
    "DOMAIN-SUFFIX,qq.com,DIRECT\n"
    "DOMAIN-SUFFIX,kuwo.cn,DIRECT\n"
    "DOMAIN-SUFFIX,kugou.com,DIRECT\n"
    "DOMAIN-SUFFIX,migu.cn,DIRECT\n"
    "DOMAIN-SUFFIX,gdstudio.xyz,DIRECT\n"
    "DOMAIN-SUFFIX,chksz.com,DIRECT\n"
    "DOMAIN-SUFFIX,chksz.top,DIRECT\n"
    "DOMAIN-SUFFIX,cenguigui.cn,DIRECT\n"
    "DOMAIN-SUFFIX,bugpk.com,DIRECT\n"
    "DOMAIN-SUFFIX,vkeys.cn,DIRECT\n"
    "DOMAIN-SUFFIX,haitangw.cc,DIRECT\n"
    "DOMAIN-SUFFIX,haitangw.net,DIRECT\n"
    "DOMAIN-SUFFIX,nianxinxz.com,DIRECT\n"
    "DOMAIN-SUFFIX,kxwa.top,DIRECT\n"
    "DOMAIN-SUFFIX,zddyr.top,DIRECT\n"
    "DOMAIN-SUFFIX,wwwweb.top,DIRECT\n"
    "DOMAIN-SUFFIX,s01s.cn,DIRECT\n"
    "DOMAIN-SUFFIX,lxmusic.xn--fiqs8s,DIRECT\n"
    "DOMAIN-SUFFIX,lerd.dpdns.org,DIRECT\n"
    "DOMAIN-SUFFIX,zrcdy.dpdns.org,DIRECT\n"
    "DOMAIN-SUFFIX,oiapi.net,DIRECT\n"
    "DOMAIN-SUFFIX,cyapi.top,DIRECT\n"
    "DOMAIN-SUFFIX,ffapi.cn,DIRECT\n"
    "DOMAIN-SUFFIX,nki.pw,DIRECT\n"
    "DOMAIN-SUFFIX,bzxhkj.com,DIRECT\n"
    "DOMAIN-SUFFIX,guoyue2010.cn,DIRECT\n"
    "DOMAIN-SUFFIX,shiqianjiang.cn,DIRECT\n"
    "DOMAIN-SUFFIX,nanorocky.top,DIRECT\n"
    "DOMAIN-SUFFIX,cunyuapi.top,DIRECT\n"
    "DOMAIN-SUFFIX,xunhuisi.store,DIRECT\n"
    "DOMAIN-SUFFIX,s0o1.com,DIRECT\n"
    "IP-CIDR,175.27.166.236/32,DIRECT,no-resolve\n"
    "IP-CIDR,101.200.224.166/32,DIRECT,no-resolve\n"
    "IP-CIDR,111.170.163.118/32,DIRECT,no-resolve\n"
    "IP-CIDR,103.79.184.97/32,DIRECT,no-resolve\n"
    "IP-CIDR,206.187.222.10/32,DIRECT,no-resolve\n"
    "IP-CIDR,23.254.145.153/32,DIRECT,no-resolve\n"
)

# Set up proxy if running locally in restricted network environment
proxy_url = os.environ.get("https_proxy") or os.environ.get("http_proxy")
if proxy_url:
    proxy_handler = urllib.request.ProxyHandler({'http': proxy_url, 'https': proxy_url})
    opener = urllib.request.build_opener(proxy_handler)
    urllib.request.install_opener(opener)

def fetch_tree():
    url = f"https://api.github.com/repos/{UPSTREAM_REPO}/git/trees/{BRANCH}?recursive=1"
    req = urllib.request.Request(url, headers={"User-Agent": "Shadowrocket-Rule-Syncer"})
    with urllib.request.urlopen(req, timeout=15) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return [item["path"] for item in data.get("tree", []) if item["type"] == "blob"]

def fetch_raw_content(path, retries=3):
    quoted_path = urllib.parse.quote(path)
    urls = [
        # 1. GitHub API (handles direct access reliably across regions)
        (f"https://api.github.com/repos/{UPSTREAM_REPO}/contents/{quoted_path}?ref={BRANCH}",
         {"User-Agent": "Shadowrocket-Rule-Syncer", "Accept": "application/vnd.github.v3.raw"}),
        # 2. Raw GitHub UserContent fallback
        (f"https://raw.githubusercontent.com/{UPSTREAM_REPO}/{BRANCH}/{quoted_path}",
         {"User-Agent": "Shadowrocket-Rule-Syncer"})
    ]

    for attempt in range(retries):
        for url, headers in urls:
            try:
                req = urllib.request.Request(url, headers=headers)
                with urllib.request.urlopen(req, timeout=20) as resp:
                    return resp.read()
            except Exception as e:
                pass
        time.sleep(1.5)
    
    raise RuntimeError(f"Failed to fetch content for: {path} after {retries} retries")

def inject_custom_proxy_rules(text, filename):
    if "backcn" in filename.lower():
        return text
    if "DOMAIN-SUFFIX,priceai.cc,PROXY\n" in text:
        return text
    text = text.replace("\r\n", "\n")
    for anchor in ("# LX Music & Domestic Music Platforms\n", "GEOIP,CN,DIRECT", "FINAL,"):
        m = re.search(rf"^{re.escape(anchor)}", text, flags=re.MULTILINE)
        if m:
            idx = m.start()
            return text[:idx] + CUSTOM_PROXY_RULES + text[idx:]
    return text


def inject_music_direct_rules(text, filename):
    text = inject_custom_proxy_rules(text, filename)
    if "backcn" in filename.lower():
        return text
    if "# LX Music & Domestic Music Platforms\n" in text:
        return text
    text = text.replace("\r\n", "\n")
    for anchor in ("GEOIP,CN,DIRECT", "FINAL,"):
        m = re.search(rf"^{re.escape(anchor)}", text, flags=re.MULTILINE)
        if m:
            idx = m.start()
            return text[:idx] + MUSIC_DIRECT_RULES + text[idx:]
    return text


def patch_conf(text):
    # 1. Remove 10.0.0.0/8 from skip-proxy and tun-excluded-routes
    def clean_item(match):
        key = match.group(1)
        val = match.group(2)
        items = [x.strip() for x in val.split(",") if x.strip()]
        items = [x for x in items if x != "10.0.0.0/8"]
        return f"{key} = {', '.join(items)}"

    text = re.sub(r"^(skip-proxy)\s*=\s*(.+)$", clean_item, text, flags=re.MULTILINE)
    text = re.sub(r"^(tun-excluded-routes)\s*=\s*(.+)$", clean_item, text, flags=re.MULTILINE)

    # 2. Add tun-included-routes = 10.10.0.0/24 (forces iOS routing table to capture 10.10.0.0/24 into TUN)
    if re.search(r"^tun-included-routes\s*=", text, flags=re.MULTILINE):
        text = re.sub(r"^tun-included-routes\s*=\s*(.*)$", r"tun-included-routes = 10.10.0.0/24, \1", text, flags=re.MULTILINE)
        text = text.replace("10.10.0.0/24, \n", "10.10.0.0/24\n")
    elif re.search(r"^#\s*tun-included-routes\s*=", text, flags=re.MULTILINE):
        text = re.sub(r"^#\s*tun-included-routes\s*=\s*.*$", "tun-included-routes = 10.10.0.0/24", text, flags=re.MULTILINE)
    else:
        text = text.replace("[General]\n", "[General]\ntun-included-routes = 10.10.0.0/24\n", 1)

    # 3. Pre-inject placeholder rule at the top of [Rule]
    placeholder_rule = (
        "[Rule]\n"
        "IP-CIDR,10.10.0.0/24,DIRECT,no-resolve\n"
    )
    if "[Rule]\n" in text:
        text = text.replace("[Rule]\n", placeholder_rule, 1)
    elif "[Rule]" in text:
        text = text.replace("[Rule]", placeholder_rule, 1)

    return text

def patch_home_profile(text, add_ad_rules=True, *, mesh=False):
    # Start with the existing WireGuard variant. Preserve bypasses for other LANs.
    text = text.replace("\r\n", "\n")
    if "[General]\n" not in text:
        text = text.replace("[Rule]", "[General]\n\n[Rule]", 1)
    text = patch_conf(text)
    before, header, rest = text.partition("[General]\n")
    general, next_section, tail = rest.partition("\n[")
    if not (header and next_section):
        raise ValueError("Home profile base must contain a General section")

    networks = (WG_LAN, HOME_LAN, MESH_LAN) if mesh else (WG_LAN, HOME_LAN)

    def keep_other_lans(match):
        key, value = match.groups()
        kept = []
        for item in filter(None, (s.strip() for s in value.split(","))):
            try:
                network = ipaddress.ip_network(item)
            except ValueError:
                kept.append(item)
                continue
            remaining = [network]
            for route in networks:
                remaining = [
                    subnet for current in remaining
                    for subnet in (
                        [current] if current.version != route.version or not current.overlaps(route)
                        else list(current.address_exclude(route)) if route != current and route.subnet_of(current)
                        else []
                    )
                ]
            kept.extend(map(str, remaining) if remaining != [network] else [item])
        return f"{key} = {', '.join(kept)}"

    general = re.sub(
        r"^(skip-proxy|tun-excluded-routes|bypass-tun)[ \t]*=[ \t]*([^\n]*)$",
        keep_other_lans, general, flags=re.MULTILINE,
    )
    def include_home(match):
        routes = [s.strip() for s in match.group(1).split(",") if s.strip()]
        return "tun-included-routes = " + ", ".join(dict.fromkeys([*routes, *map(str, networks[1:])]))

    general, count = re.subn(
        r"^tun-included-routes[ \t]*=[ \t]*([^\n]*)$",
        include_home, general, count=1, flags=re.MULTILINE,
    )
    if count != 1:
        raise ValueError("Home profile is missing tun-included-routes")
    text = before + header + general + next_section + tail
    groups = "[Proxy Group]\n"
    placeholder = "[Rule]\nIP-CIDR,10.10.0.0/24,DIRECT,no-resolve\n"
    if placeholder not in text:
        raise ValueError("Home profile base is missing Rule section")
    if groups not in text:
        text = text.replace(placeholder, groups + "\n" + placeholder, 1)
    text = text.replace(
        groups, groups + "LOCAL-SERVERS = select,REJECT,policy-regex-filter=^WG-DSH$\n", 1
    )
    mesh_rule = f"IP-CIDR,{MESH_LAN},TAILSCALE,no-resolve\n" if mesh else ""
    return text.replace(
        placeholder,
        f"[Rule]\n{mesh_rule}"
        f"IP-CIDR,{HOME_LAN},LOCAL-SERVERS,no-resolve\n"
        "IP-CIDR,10.10.0.0/24,LOCAL-SERVERS,no-resolve\n"
        + (f"RULE-SET,{AD_RULES},REJECT\n" if add_ad_rules else ""),
        1,
    )


def patch_tail_profile(text, add_ad_rules=True):
    # Keep the proven host route ahead of broader rules on iOS.
    home = patch_home_profile(text, add_ad_rules, mesh=True)
    targets = ("100.88.0.3/32", str(MESH_LAN), str(WG_LAN), str(HOME_LAN))
    home = home.replace("tun-included-routes = ", f"tun-included-routes = {targets[0]}, ", 1)
    home = home.replace("LOCAL-SERVERS = select,REJECT,policy-regex-filter=^WG-DSH$\n", "", 1)
    home = re.sub(r"^\[Proxy Group\]\n\s*(?=\[Rule\])", "", home, flags=re.MULTILINE)
    before, section, rules = home.partition("[Rule]\n")
    old = "".join(f"IP-CIDR,{network},{policy},no-resolve\n" for network, policy in (
        (MESH_LAN, "TAILSCALE"), (HOME_LAN, "LOCAL-SERVERS"), (WG_LAN, "LOCAL-SERVERS")
    ))
    if not section or not rules.startswith(old):
        raise ValueError("Unexpected Home routing block")
    routes = "".join(f"IP-CIDR,{target},TAILSCALE,no-resolve\n" for target in targets)
    return before + section + routes + rules[len(old):]


def main():
    tree_paths = fetch_tree()
    missing = HOME_VARIANTS.keys() - set(tree_paths)
    if missing:
        raise RuntimeError(f"Upstream is missing home profile bases: {', '.join(sorted(missing))}")
    print(f"Total upstream files found: {len(tree_paths)}")

    for path in tree_paths:
        if path.startswith(".github/"):
            continue
        
        dir_name = os.path.dirname(path)
        if dir_name:
            os.makedirs(dir_name, exist_ok=True)
            
        print(f"Processing: {path}")
        raw_bytes = fetch_raw_content(path)
        
        if path.endswith(".conf"):
            for folder in ("standard", "wireguard", "tailscale", "legacy"):
                os.makedirs(folder, exist_ok=True)

            # 1. Standard / Official Upstream Config (with music direct rules)
            text = raw_bytes.decode("utf-8")
            std_path = os.path.join("standard", dir_name, os.path.basename(path)) if dir_name else os.path.join("standard", path)
            os.makedirs(os.path.dirname(std_path), exist_ok=True)
            with open(std_path, "w", encoding="utf-8") as f:
                f.write(inject_music_direct_rules(text, path))
            
            # 2. WireGuard / TUN Patched Config (wg_ prefix)
            patched_text = inject_music_direct_rules(patch_conf(text), path)
            file_name = os.path.basename(path)
            wg_path = os.path.join("wireguard", dir_name, f"wg_{file_name}") if dir_name else os.path.join("wireguard", f"wg_{file_name}")
            os.makedirs(os.path.dirname(wg_path), exist_ok=True)
            with open(wg_path, "w", encoding="utf-8") as f:
                f.write(patched_text)
            if path in HOME_VARIANTS:
                home_text = inject_music_direct_rules(
                    patch_home_profile(text, HOME_VARIANTS[path]), path
                )
                with open(os.path.join("legacy", f"wg_home_{path}"), "w", encoding="utf-8") as f:
                    f.write(home_text)
                with open(os.path.join("tailscale", f"ts_home_{path}"), "w", encoding="utf-8") as f:
                    f.write(inject_music_direct_rules(
                        patch_tail_profile(text, HOME_VARIANTS[path]), path
                    ))
                if path == HOME_PROFILE_BASE:
                    with open(os.path.join("legacy", HOME_PROFILE), "w", encoding="utf-8") as f:
                        f.write(home_text)
                    with open(os.path.join("legacy", MESH_PROFILE), "w", encoding="utf-8") as f:
                        f.write(inject_music_direct_rules(
                            patch_home_profile(text, HOME_VARIANTS[path], mesh=True), path
                        ))
        elif path.lower() == "readme.md":
            continue
        else:
            with open(path, "wb") as f:
                f.write(raw_bytes)

    print("All upstream files synchronized and patched successfully.")

if __name__ == "__main__":
    main()
