# HTML Presentation Template Library

用于生成可在浏览器中播放的 HTML 演示文稿，适合视频分镜、B 站讲解视频素材、PPT 风格网页幻灯片、知识型内容展示。现在仓库按风格组织模板，适合作为个人 HTML 展示模板库长期扩展。

## 特点

- **多风格模板库**：不同视觉风格放在 `templates/<style-name>/` 下，方便按场景复制使用
- **单文件输出**：每个模板都是完整 HTML，CSS 和 JS 内联，不依赖外部资源
- **Slide Engine**：支持键盘翻页（← → / Home / End）、点击翻页、触摸滑动
- **一键截图**：配套 Python 脚本可将幻灯片逐页导出为 16:9 PNG 图片，直接用于视频剪辑
- **可持续扩展**：后续可继续新增商务风、课程风、技术分享风、数据报告风等模板目录

## 文件结构

```
.
├── README.md
├── SKIL.md
├── templates/
│   ├── presentation.html                  # 默认兼容入口，保留原深色紫黄模板
│   ├── dark-purple/
│   │   └── presentation.html              # 深色紫黄风格模板
│   └── institutional/
│       ├── presentation.html              # 体制内风格模板
│       └── STYLE.md                       # 体制内风格规则
├── references/
│   └── folo-advanced-guide.html           # 参考范例
├── screenshot_html_slides.py              # 截图工具：将 HTML 幻灯片逐页导出为 16:9 PNG
├── requirements.txt
└── tests/
    └── test_template_library.py           # 模板库结构与文档校验
```

## 可用模板

### 1. 体制内风格

路径：`templates/institutional/presentation.html`

适合中文政务、机关单位工作汇报、政策解读、会议材料、年度总结、专项推进会等场景。

视觉关键词：浅色纸张背景、政务红、金色点缀、深蓝标题、庄重克制、规整网格。

```bash
cp templates/institutional/presentation.html my-report.html
```

### 2. 深色紫黄风格

路径：`templates/dark-purple/presentation.html`

适合知识型视频、B 站讲解、科技感主题、信息效率类内容。

```bash
cp templates/dark-purple/presentation.html my-presentation.html
```

兼容旧用法：

```bash
cp templates/presentation.html my-presentation.html
```

## 快速开始

### 1. 选择并复制模板

```bash
# 体制内风格
cp templates/institutional/presentation.html my-report.html

# 深色紫黄风格
cp templates/dark-purple/presentation.html my-presentation.html
```

用任意文本编辑器打开复制后的 HTML 文件，替换标题、页面内容和组件文本，然后用浏览器直接打开即可播放。

### 2. 查看风格规范

- `SKIL.md` — 模板库通用规范、Slide Engine 技术规范、生成工作流
- `templates/institutional/STYLE.md` — 体制内风格规则
- `references/folo-advanced-guide.html` — 完整参考范例

### 3. 导出幻灯片图片

安装依赖：

```bash
pip install -r requirements.txt
playwright install chromium
```

导出图片：

```bash
python screenshot_html_slides.py my-report.html -o slides_out
```

体制内模板示例：

```bash
python screenshot_html_slides.py templates/institutional/presentation.html -o slides_out_institutional --mode standard --content-scale 1
```

导出的图片会保存在输出目录中，文件名格式为 `page_1.png`、`page_2.png`……可直接用于剪辑软件。

## 截图脚本常用参数

| 参数 | 说明 | 默认值 |
|------|------|--------|
| `-o, --output-dir` | 输出目录 | `slides_out` |
| `--prefix` | 文件名前缀 | `page` |
| `--mode` | 截图模式：`standard` 完整画布 / `balanced` 内容居中裁剪 / `compact` 紧凑裁剪 / `auto` 自动判断 | `standard` |
| `--device-scale` | 设备像素比，越高越清晰 | `2` |
| `--content-scale` | 页面内容缩放倍数 | `0`，会使用预设 |
| `--wait` | 初始加载等待时间（毫秒） | `1000` |

## 技术规范要点

- `.slide` 必须使用 `position: absolute`
- 翻页只操作 class（`.active` / `.exit-up`），不用 inline style
- `.slide.active` 层级必须高于普通 `.slide`
- 背景装饰不能遮挡 slide，必须 `pointer-events: none`
- 所有 CSS 和 JS 内联，不引用外部资源

完整规范请查看 `SKIL.md`。

## License

MIT
