# CodeRings 代码年轮

把 git 提交历史画成一截树桩的横截面：**一圈 = 一个月**，圈越粗说明那个月提交越多，颜色是那个月最多的提交类型（feat / fix / docs …，按 Conventional Commits 前缀识别）。

仓库里自带一份示例 `web/data.json`，直接打开就能看到效果；跑一次导出脚本就会换成你自己的数据。

## 快速开始

```bash
# 1. 扫描你放代码的目录，导出 web/data.json
python export_commits.py ~/code

# 2. 本地起个静态服务器看效果
cd web && python -m http.server 8000
# 打开 http://localhost:8000
```

只依赖 Python 3 标准库和 git；前端用 CDN 加载 D3 v7。

## 路线图

- [x] 导出 git log → 按月 + 类型聚合
- [x] D3 同心环、仓库下拉切换、悬停提示
- [ ] 环边加手绘抖动，模拟木纹
- [ ] 导出 SVG（海报 / 贴纸）
- [ ] 部署到 GitHub Pages

## License

MIT
