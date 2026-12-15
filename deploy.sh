#!/usr/bin/env bash
# 一键构建并推送站点到 GitHub Pages
# 用法：
#   GITHUB_TOKEN=xxx GITHUB_REPO=owner/name bash deploy.sh
# 或直接运行，按提示输入。
set -euo pipefail
cd "$(dirname "$0")"

if [ -z "${GITHUB_TOKEN:-}" ]; then
  read -rp "请输入 GitHub Personal Access Token（repo 权限）: " GITHUB_TOKEN
fi
if [ -z "${GITHUB_REPO:-}" ]; then
  read -rp "请输入仓库 owner/name（例如 nick20240205/gaosheng-promo）: " GITHUB_REPO
fi

echo "==> 重建静态站点"
python3 build.py

if [ ! -d .git ]; then
  git init -b main
fi
git remote remove origin 2>/dev/null || true
git remote add origin "https://x-access-token:${GITHUB_TOKEN}@github.com/${GITHUB_REPO}.git"

git add .
git commit -m "更新站点内容 $(date +%Y-%m-%d)" || echo "无新提交内容"
git push -u origin main

echo "==> 推送完成。请到仓库 Settings → Pages 确认发布分支与目录。"
