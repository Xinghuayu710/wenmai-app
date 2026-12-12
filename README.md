# 文脉三明 · 校园文脉文创 App 原型

单页应用（HTML/CSS/JS），包含文脉、商城、共创、活动、我的五个模块。

- `index.html`：构建产物，可直接静态托管（Actions 自动更新）
- `tools/build.py`：从源页面抽取干净单页
- `.github/workflows/pages.yml`：自动构建并回写 index.html

## 开启 GitHub Pages

仓库 Settings → Pages → Source 选 `Deploy from a branch`，分支 `main`，目录 `/ (root)`。

之后地址：`https://xinghuayu710.github.io/wenmai-app/`
