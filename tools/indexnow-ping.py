#!/usr/bin/env python3
"""IndexNow 主动提交：读取 sitemap.xml 中的 URL，批量提交给 Bing/Yandex 等 IndexNow 端点。
运行：python3 tools/indexnow-ping.py
无需密钥以外的凭证；key 与 keyLocation 由 build.py 生成的 {key}.txt 校验。
"""
import json
import os
import sys
import urllib.request
import urllib.error
import xml.etree.ElementTree as ET

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NS = "{http://www.sitemaps.org/schemas/sitemap/0.9}"

with open(os.path.join(BASE, "content", "posts.json"), encoding="utf-8") as f:
    data = json.load(f)

site = data["site"]
key = site["indexnow_key"]
domain = site["domain"].rstrip("/")

sitemap = os.path.join(BASE, "site", "sitemap.xml")
root = ET.parse(sitemap).getroot()
urls = [loc.text for loc in root.iter(f"{NS}loc")]

payload = {
    "host": domain.replace("https://", ""),
    "key": key,
    "keyLocation": f"{domain}/{key}.txt",
    "urlList": urls,
}

req = urllib.request.Request(
    "https://api.indexnow.org/indexnow",
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json; charset=utf-8"},
    method="POST",
)

try:
    with urllib.request.urlopen(req, timeout=30) as resp:
        print(f"IndexNow 提交完成：HTTP {resp.status}，URL 数 {len(urls)}")
except urllib.error.HTTPError as e:
    print(f"IndexNow 返回错误：HTTP {e.code}，{e.read().decode('utf-8')[:200]}")
    sys.exit(1)
except urllib.error.URLError as e:
    print(f"网络请求失败：{e}")
    sys.exit(1)
