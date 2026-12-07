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
HOME_LAN = ipaddress.ip_network("192.168.1.0/24")
AD_RULES = (
    "https://raw.githubusercontent.com/blackmatrix7/ios_rule_script/master/"
    "rule/Shadowrocket/AdvertisingLite/AdvertisingLite.list"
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

def patch_home_profile(text):
    # Start with the existing WireGuard variant. Preserve bypasses for other LANs.
    text = patch_conf(text.replace("\r\n", "\n"))
    before, header, rest = text.partition("[General]\n")
    general, next_section, tail = rest.partition("\n[")
    if not (header and next_section):
        raise ValueError("Home profile base must contain a General section")

    def keep_other_lans(match):
        key, value = match.groups()
        kept = []
        for item in filter(None, (s.strip() for s in value.split(","))):
            try:
                network = ipaddress.ip_network(item)
            except ValueError:
                kept.append(item)
                continue
            if network.version != HOME_LAN.version or not network.overlaps(HOME_LAN):
                kept.append(item)
            elif HOME_LAN != network and HOME_LAN.subnet_of(network):
                kept.extend(map(str, network.address_exclude(HOME_LAN)))
        return f"{key} = {', '.join(kept)}"

    general = re.sub(
        r"^(skip-proxy|tun-excluded-routes|bypass-tun)[ \t]*=[ \t]*([^\n]*)$",
        keep_other_lans, general, flags=re.MULTILINE,
    )
    def include_home(match):
        routes = [s.strip() for s in match.group(1).split(",") if s.strip()]
        return "tun-included-routes = " + ", ".join(dict.fromkeys([*routes, str(HOME_LAN)]))

    general, count = re.subn(
        r"^tun-included-routes[ \t]*=[ \t]*([^\n]*)$",
        include_home, general, count=1, flags=re.MULTILINE,
    )
    if count != 1:
        raise ValueError("Home profile is missing tun-included-routes")
    text = before + header + general + next_section + tail
    groups = "[Proxy Group]\n"
    placeholder = "[Rule]\nIP-CIDR,10.10.0.0/24,DIRECT,no-resolve\n"
    if groups not in text or placeholder not in text:
        raise ValueError("Home profile base is missing Proxy Group or Rule")
    text = text.replace(
        groups, groups + "LOCAL-SERVERS = select,REJECT,policy-regex-filter=^WG-DSH$\n", 1
    )
    return text.replace(
        placeholder,
        "[Rule]\n"
        f"IP-CIDR,{HOME_LAN},LOCAL-SERVERS,no-resolve\n"
        "IP-CIDR,10.10.0.0/24,LOCAL-SERVERS,no-resolve\n"
        f"RULE-SET,{AD_RULES},REJECT\n",
        1,
    )


def main():
    tree_paths = fetch_tree()
    if HOME_PROFILE_BASE not in tree_paths:
        raise RuntimeError(f"Upstream is missing home profile base: {HOME_PROFILE_BASE}")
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
            # 1. Standard / Official Upstream Config (Pure & untouched)
            with open(path, "wb") as f:
                f.write(raw_bytes)
            
            # 2. WireGuard / TUN Patched Config (wg_ prefix)
            text = raw_bytes.decode("utf-8")
            patched_text = patch_conf(text)
            file_name = os.path.basename(path)
            wg_path = os.path.join(dir_name, f"wg_{file_name}") if dir_name else f"wg_{file_name}"
            with open(wg_path, "w", encoding="utf-8") as f:
                f.write(patched_text)
            if path == HOME_PROFILE_BASE:
                with open(HOME_PROFILE, "w", encoding="utf-8") as f:
                    f.write(patch_home_profile(text))
        elif path.lower() == "readme.md":
            continue
        else:
            with open(path, "wb") as f:
                f.write(raw_bytes)

    print("All upstream files synchronized and patched successfully.")

if __name__ == "__main__":
    main()
