#!/usr/bin/env bash
# 将 site/public 发布到 gh-pages 分支（GitHub Pages 部署）
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_DIR"

BRANCH="gh-pages"
BUILD_DIR="site/public"
TMP_DIR="$(mktemp -d -t ghpages-XXXXXX)"

cleanup() { rm -rf "$TMP_DIR" 2>/dev/null || true; }
trap cleanup EXIT

echo "[1/4] 构建站点..."
python site/build_site.py

echo "[2/4] 准备 $BRANCH 分支内容..."
cp -r "$BUILD_DIR/." "$TMP_DIR/"
# GitHub Pages 不处理以下划线开头的目录
: > "$TMP_DIR/.nojekyll"

cd "$TMP_DIR"
git init -q -b "$BRANCH"
git config user.name "github-actions[bot]"
git config user.email "41898282+github-actions[bot]@users.noreply.github.com"
git remote add origin https://github.com/rdhuht/Home-Dumbbell-Training-Plan.git
git add -A
git commit -q -m "Deploy site: ${GITHUB_SHA:-local}"

echo "[3/4] 推送到 origin/$BRANCH ..."
git push -q origin "HEAD:$BRANCH"

echo "[4/4] 完成 -> https://rdhuht.github.io/Home-Dumbbell-Training-Plan/"
