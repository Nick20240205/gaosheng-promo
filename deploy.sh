#!/usr/bin/env bash
# 一键构建并推送站点到 GitHub Pages（Actions 自动发布）
# 凭证从环境变量 GITHUB_TOKEN 读取；为空时读取工程外本地凭证文件，不写入仓库。
set -euo pipefail
cd "$(dirname "$0")"

REPO="Nick20240205/gaosheng-promo"
TOKEN_FILE="/home/user/Doubao/chats/38417584967037186/.gaosheng_gh_token"

TOKEN="${GITHUB_TOKEN:-}"
if [ -z "$TOKEN" ] && [ -f "$TOKEN_FILE" ]; then
  TOKEN="$(cat "$TOKEN_FILE")"
fi
if [ -z "$TOKEN" ]; then
  echo "未找到推送凭证，停止推送。"
  exit 1
fi

echo "==> 重建静态站点"
python3 build.py

if [ ! -d .git ]; then
  git init -b main
fi
git config user.name "Nick20240205"
git config user.email "Nick20240205@users.noreply.github.com"
git remote remove origin 2>/dev/null || true
git remote add origin "https://x-access-token:${TOKEN}@github.com/${REPO}.git"

git add -A
git commit -m "更新站点内容 $(date +%Y-%m-%d)" || echo "无新提交内容"
git push -u origin main

echo "==> 推送完成。GitHub Actions 将自动构建并发布到 Pages。"
