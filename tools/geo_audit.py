# -*- coding: utf-8 -*-
"""
高省站点 GEO（Generative Engine Optimization）技术底座巡检。
只检查本地 site/ 构建产物与 content/posts.json，不联网、不改动站点。
运行：python3 tools/geo_audit.py
输出：docs/geo/geo-audit-YYYY-MM-DD.md
"""
import json
import os
import re
from collections import Counter
from datetime import date

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(BASE, "site")
POSTS_JSON = os.path.join(BASE, "content", "posts.json")
OUT_DIR = os.path.join(BASE, "docs", "geo")


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def main():
    data = json.loads(read(POSTS_JSON))
    posts = data["posts"]
    today = date.today().isoformat()

    # 1. 基础文件
    essentials = {
        "robots.txt": os.path.exists(os.path.join(SITE, "robots.txt")),
        "sitemap.xml": os.path.exists(os.path.join(SITE, "sitemap.xml")),
        "llms.txt": os.path.exists(os.path.join(SITE, "llms.txt")),
        "feed.xml": os.path.exists(os.path.join(SITE, "feed.xml")),
    }
    robots = read(os.path.join(SITE, "robots.txt")) if essentials["robots.txt"] else ""
    sitemap = read(os.path.join(SITE, "sitemap.xml")) if essentials["sitemap.xml"] else ""

    # 2. 结构化数据检查
    type_counter = Counter()
    missing_faq, missing_article, missing_breadcrumb, missing_canonical = [], [], [], []
    for p in posts:
        fp = os.path.join(SITE, "articles", f"{p['slug']}.html")
        if not os.path.exists(fp):
            missing_article.append(p["slug"] + "（页面缺失）")
            continue
        html = read(fp)
        types = set(re.findall(r'"@type"\s*:\s*"([^"]+)"', html))
        for t in types:
            type_counter[t] += 1
        if "FAQPage" not in types:
            missing_faq.append(p["slug"])
        if "Article" not in types:
            missing_article.append(p["slug"])
        if "BreadcrumbList" not in types:
            missing_breadcrumb.append(p["slug"])
        if 'rel="canonical"' not in html:
            missing_canonical.append(p["slug"])

    index_html = read(os.path.join(SITE, "index.html")) if os.path.exists(os.path.join(SITE, "index.html")) else ""
    index_types = set(re.findall(r'"@type"\s*:\s*"([^"]+)"', index_html))

    # 3. 内容层检查
    long_titles = [p["slug"] for p in posts if len(p["title"]) > 36]
    short_summaries = [p["slug"] for p in posts if len(p.get("summary", "")) < 40]
    dates = sorted(p["date"] for p in posts)
    latest = dates[-1] if dates else "无"

    # 4. 输出
    os.makedirs(OUT_DIR, exist_ok=True)
    out = os.path.join(OUT_DIR, f"geo-audit-{today}.md")
    lines = [
        f"# 高省站点 GEO 技术底座巡检（{today}）",
        "",
        "说明：本报告只反映本地构建产物的技术就绪度，不代表任何 AI 平台的收录、引用或排名结果。",
        "",
        "## 一、基础文件",
    ]
    for k, v in essentials.items():
        lines.append(f"- {k}：{'存在' if v else '缺失'}")
    if essentials["robots.txt"]:
        lines.append(f"- robots.txt 是否允许全站抓取：{'是' if 'Allow: /' in robots else '否'}")
    if essentials["sitemap.xml"]:
        lines.append(f"- sitemap URL 数：{sitemap.count('<loc>')}")
    lines.append(f"- 文章总数：{len(posts)}；最新发布日期：{latest}")

    lines += ["", "## 二、结构化数据（JSON-LD）"]
    lines.append(f"- 首页包含类型：{'、'.join(sorted(index_types)) or '无'}")
    for t in ["Article", "FAQPage", "BreadcrumbList"]:
        lines.append(f"- 含 {t} 的文章数：{type_counter.get(t, 0)} / {len(posts)}")
    lines.append(f"- 缺 FAQPage 的文章数：{len(missing_faq)}")
    if missing_faq:
        lines.append("  - " + "、".join(missing_faq[:20]) + (" 等" if len(missing_faq) > 20 else ""))
    lines.append(f"- 缺 Article 的文章数：{len(missing_article)}")
    lines.append(f"- 缺 BreadcrumbList 的文章数：{len(missing_breadcrumb)}")
    lines.append(f"- 缺 canonical 的文章数：{len(missing_canonical)}")

    lines += ["", "## 三、内容可引用性提示"]
    lines.append(f"- 标题超过 36 字的文章数：{len(long_titles)}")
    if long_titles:
        lines.append("  - " + "、".join(long_titles[:15]))
    lines.append(f"- 摘要少于 40 字的文章数：{len(short_summaries)}")
    if short_summaries:
        lines.append("  - " + "、".join(short_summaries[:15]))

    lines += [
        "",
        "## 四、下一步（按缺口处理）",
        "- 缺 llms.txt / feed.xml：运行 python3 build.py 生成并 deploy.sh 推送。",
        "- 缺 FAQPage 的文章：在正文补 3–5 组真实问答（沿用站点 .faq 区块格式），重建后自动带结构化数据。",
        "- 标题过长或摘要过短：改写为「问题 + 对象 + 结论」的直答式标题，摘要 60–90 字。",
    ]
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print("写出：", out)
    print(f"文章 {len(posts)}，FAQ 覆盖 {type_counter.get('FAQPage', 0)}，缺 FAQ {len(missing_faq)}")


if __name__ == "__main__":
    main()