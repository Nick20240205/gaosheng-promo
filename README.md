# 高省省钱返利指南 · 静态博客站点

邀请码：**208888**
定位：高省导购返利信息分享站点，面向百度搜索与 AI 搜索收录，纯静态 HTML，可全自动更新。

## 一、目录结构

```
gaosheng-site/
├── content/
│   ├── posts.json          # 文章元数据（标题、摘要、分类、标签、SEO、正文文件名）
│   └── posts/             # 每篇文章正文 HTML 片段
├── site/                  # 构建输出（部署到 GitHub Pages 的就是这个目录）
│   ├── index.html
│   ├── articles/
│   ├── categories/
│   ├── tags/
│   ├── assets/css/style.css
│   ├── sitemap.xml
│   └── robots.txt
├── build.py               # 内容 → 静态页 构建脚本
├── deploy.sh              # 一键初始化并推送 GitHub 脚本
└── README.md
```

## 二、本地构建

```bash
cd gaosheng-site
python3 build.py
```

构建完成后，`site/` 目录即为可部署的静态站点。用浏览器打开 `site/index.html` 即可预览。

## 三、部署到 GitHub Pages

### 方式 A：脚本推送（云端/本地一键上线）

1. 在 GitHub 新建或沿用仓库（例如 `nick20240205/gaosheng-promo`）。
2. 生成一个有 `repo` 权限的 Personal Access Token。
3. 执行部署脚本，按提示填入仓库地址与 token：

```bash
bash deploy.sh
```

脚本会初始化 git、提交 `site/` 内容并推送到 `main` 分支。
4. 仓库 **Settings → Pages** 中，Source 选择 `Deploy from a branch`，分支选 `main`、目录选 `/ (root)`。

### 方式 B：GitHub Actions 自动构建部署

仓库内置 `.github/workflows/deploy.yml` 时，Actions 检出源码后自动运行 `build.py`，再通过官方 Pages 动作发布。只需把源码推到仓库，站点自动更新，无需本地构建。

## 四、绑定独立域名

1. 购买独立域名后，在域名 DNS 控制台添加一条 **CNAME 记录**，指向 GitHub Pages 地址（用户名.github.io）。
2. 仓库 **Settings → Pages → Custom domain** 填入域名，等待 DNS 校验生效。
3. 把 `content/posts.json` 中 `site.domain` 替换为你的域名（例如 `https://www.example.com`），重新构建，使 sitemap、canonical、结构化数据中的地址一致。

> 注意：独立域名需要自行购买并完成解析；GitHub Pages 本身免费。

## 五、SEO / AI 收录已内置

- 每页独立 `title`、`description`、`keywords` 与 `canonical`；
- `sitemap.xml`、`robots.txt` 自动生成；
- 文章页带 Article 结构化数据，首页带 Organization 结构化数据；
- 正文采用小标题分段 + 问答（FAQ）结构，便于搜索引擎与 AI 抽取引用；
- 分类、标签、相关推荐、网站地图均为静态直出，不依赖前端脚本渲染。

## 六、每日新增文章的流程

1. 定时任务生成一篇文章：在 `content/posts/` 新增正文 HTML，并在 `content/posts.json` 的 `posts` 数组追加对应条目（slug、title、summary、category、tags、date、meta、body_file）。
2. 若出现新分类或新标签，需在 `build.py` 的 `CAT_SLUG` / `TAG_SLUG` 中补英文 slug。
3. 运行 `python3 build.py` 重建站点，列表、详情、标签、sitemap 自动更新。
4. 推送仓库后线上站点同步更新。

### 选题与内链规范

- **优先问答型、对比型长尾标题**，避开竞争过大的大词。
  - 问答型：「高省邀请码208888怎么填？」「高省靠谱吗？」「高省怎么赚钱？」「高省等级怎么晋升？」「返利是怎么到账的？」「高省适合什么人用？」
  - 对比型：「返利APP哪个更靠谱？」「高省和其他返利工具怎么选？」「自用省钱和分享收益分别适合谁？」「上班族、宝妈怎么起步？」
- **7 天选题轮盘**：周一 平台介绍/是什么，周二 邀请码注册教程，周三 赚钱逻辑/怎么赚钱，周四 等级制度与晋升，周五 对比选购，周六 省钱技巧与生活场景，周日 答疑复盘。
- 每篇聚焦一个核心长尾词，标题、首段、小标题、FAQ、正文自然覆盖，不堆砌关键词。
- 正文需自然嵌入 2 到 3 个指向已有文章的关键词锚文本链接（同目录用 `slug.html` 相对路径），链接文案用文章标题或核心关键词。

## 七、合规说明

站点内容为信息参考，不构成收入承诺；收益一律写成参考区间并标注“收益因人而异、以平台实际结算为准”。不使用绝对化用语，不做保证收益、稳赚躺赚等承诺性表述。
