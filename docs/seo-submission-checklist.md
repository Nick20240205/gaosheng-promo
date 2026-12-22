# 站点收录提交与 SEO 底盘清单（2026-12-22）

## 一、已完成的底盘动作
- 文章 40 篇、分类 6 个、标签 50 个；`sitemap.xml` 由 `build.py` 自动生成，`robots.txt` 已放行并指向 sitemap。
- 每篇文章带 Article、FAQPage、BreadcrumbList 结构化数据与 meta description/keywords。
- 正文内链 100+ 处，本轮已将详情页「相关推荐」改为同分类优先、其次共享标签、组内按日期倒序，强化主题内链簇。
- 访问统计：页脚已加载免登录计数兜底（不蒜子）；百度统计 `hm.js` 与 51.la `wlid` 在 `content/posts.json` 的 `analytics` 段预留占位，拿到 ID 后填入即可自动加载。

## 二、待人工在站长后台完成（浏览器操作，本轮未代登）
### 1. 百度搜索资源平台
- 进入 zhanzhang.baidu.com，添加站点 `https://nick20240205.github.io/gaosheng-promo/`。
- 选择验证方式：HTML 文件下载后放到站点根目录（`site/` 下），或 CNAME 验证；验证通过后提交 `sitemap.xml`。
- 获取主动推送 token：百度站长「普通收录—API 推送」生成链接，将 token 配置到部署流程，新文章构建后可主动 ping。当前尚未登录百度站长，登录态待确认。

### 2. 必应 Webmaster Tools
- 进入 bing.com/webmasters，添加同一站点，导入 sitemap。
- IndexNow：生成一把密钥（key），在 GitHub Pages 根目录放置 `{key}.txt`（内容为密钥本身），再通过 IndexNow 接口批量提交文章 URL。本轮已预留 URL 清单来源（sitemap），密钥文件待生成后入库。

### 3. Google Search Console（可选）
- 验证资源（HTML 标签或文件），提交 sitemap，观察收录与关键词展示。

## 三、图片素材整改待办（合规优先，本轮未上线图片）
- 案例截图：遮盖账户昵称、订单号；图中具体金额如非本人历史数据不要使用；如使用本人历史数据，需配「个人历史数据，以实际结算为准」说明。
- 资质/荣誉物料：去除「国家级、国家权威认证」等绝对化表述后再入库；荣誉名称、年份与数量以证书原件和官方公示为准，不追加未核实头衔。
- 整改完成后放入 `site/assets/images/`，在对应文章正文以 `<figure><img alt="中性描述">…</figure>` 插入，并补充 alt 文本；当前 CSS 图片样式已就位。

## 四、统计口径说明
- 不蒜子计数为免登录兜底，受网络与脚本可用性影响，只做趋势参考；正式流量分析以百度统计或 51.la 后台为准。
- 所有收益表述在站点内均为参考区间，并标注「收益因人而异，不构成收入承诺」；截图、案例、佣金比例不得虚构。
