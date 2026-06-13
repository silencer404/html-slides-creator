---
name: "html-presentation"
description: "生成视频分镜、HTML 演示文稿、PPT 风格 HTML、网页幻灯片、演示素材和视频封面式 HTML slides。"
---

# HTML Presentation

用于生成可在浏览器中播放的 HTML 演示文稿，适合视频分镜、B 站讲解视频素材、PPT 风格网页幻灯片、知识型内容展示。

## 多风格模板库

本仓库按风格组织 HTML 演示模板。生成内容前先判断用户指定的风格；如果未指定，优先询问适用场景，再选择合适模板。

当前模板：

- `templates/institutional/presentation.html` — 体制内风格，适合政务、机关汇报、政策解读、会议材料。
- `templates/dark-purple/presentation.html` — 深色紫黄风格，适合知识型视频、科技感讲解、B 站内容。
- `templates/presentation.html` — 默认兼容入口，保留原深色紫黄模板。

## 体制内风格

当用户要求“体制内风格”“政务风”“机关汇报”“正式会议材料”“政策解读”“工作汇报”时，使用 `templates/institutional/presentation.html`。

视觉规则：

- 背景：浅米白/纸张白 `#fffdf8`、`#f7f2e8`。
- 主色：政务红 `#b3261e`，用于标题重点、编号、顶栏。
- 点缀：金色 `#c8a45d`，只用于分割线、边框和少量装饰。
- 正文：墨蓝 `#1f2a44` 和黑灰 `#252525`。
- 字体：优先中文衬线字体，不使用外部字体链接。
- 气质：庄重、克制、清晰、有组织感。
- 禁止默认使用霓虹渐变、大面积发光、emoji 装饰、过度圆角、互联网发布会风格。

内容结构建议：封面、总体情况、阶段成效、重点任务、政策解读、推进路径、下一步安排、总结。

## 默认深色紫黄风格

除非用户明确指定其它风格，知识型视频和科技感讲解可使用深色紫黄模板：

- 背景：深黑 `#08090d`，封面页可单独使用 `#070609`（更纯粹的深黑）。
- 主色：紫色 `#b98eff`。
- 强调色：黄色 `#ffc402`。
- 文本：暖白 `#f6f2e8`、灰白 `#aaa59a`、中性灰 `#746f66`。
- 禁止默认使用青色、粉色、绿色、红色、多彩霓虹、彩虹渐变。
- 禁止渐变文字。
- 禁止渐变下划线或渐变分割线。
- 卡片圆角默认 8px，边框和背景要克制，不要大面积发光。

## 标题规则

- 封面页是例外：主标题可以用紫色 + 黄色 + 灰白灵活搭配。
  - 被否定的旧概念可用灰白 + 删除线（`.strikethrough`）。
  - 连接词（如"从""到"）用紫色，核心新概念用黄色，形成节奏感。
  - 封面页标题下不放分割线。
- 普通内容页：`h2` 标题必须保持纯紫色。
  - 即使标题里有 `.highlight` 或 `.accent`，在 `h2` 内也渲染为紫色。
  - 普通内容页标题下保留一条短的纯紫色 `.divider`。
- 正文中的关键词、数据、结论可以使用黄色强调。

## 删除线规则

- `.strikethrough` 用于表示被否定、被替换的旧概念。
- 删除线通过伪元素 `::after` 实现，颜色使用 `currentColor` 与文字完全一致。
- 线条微微倾斜（`rotate(-3deg)`），比普通 `text-decoration: line-through` 更有设计感。
- 只用于封面或特殊对比场景，正文不使用。

## 流程图/步骤卡规则

- 步骤编号只出现一次，使用 `01`、`02`、`03` 这种简单白色编号。
- 不要同时出现 `STEP 01` 和另一个 `01`。
- 默认不要使用 emoji 步骤图标，容易显得花哨。
- 步骤编号放在安静的圆形浅色边框里，文字为白色。
- 流程箭头用淡紫色或低对比灰紫，不要抢主标题。

## 封面页规则

- 封面主标题要强，副标题和标签要弱一点。
- 封面不使用标题分割线。
- 封面背景可单独设为 `#070609`，比内容页 `#08090d` 更纯粹。
- 封面 badge 可用更亮的紫色背景 `rgba(185,142,255,0.10)`，与默认 badge 区分。
- 如果同时出现 logo 和 badge，如"FOLO 高阶教程"，应放在同一个 `.cover-brand` 横向品牌组里，垂直居中对齐。
- 封面主标题颜色可灵活组合（紫、黄、灰白删除线），但不要拆得太碎，避免一行一个颜色造成廉价感。
- 封面去掉 glow 光晕，保持纯粹深黑。

## Slide Engine 技术规范

生成 HTML 时必须遵守以下规范，否则翻页会不可见或层级错乱。

### 层叠上下文（z-index）

```
z-index 层级（从低到高）：
  0   → 背景装饰（噪点、网格等伪元素）
  1   → 所有 .slide（包括非活跃的）
  2   → .slide.active（当前页，必须高于其它 slide）
  90  → 操作提示（.hint）
  100 → UI 控件（.progress / .dots / .controls）
```

- `.slide` 必须使用 `position: absolute`，不能用 `position: relative`（relative 配合 z-index 在某些浏览器不创建层叠上下文）。
- `.slide.active` 的 z-index 必须高于非活跃 slide，否则切换后新页被旧页挡住。
- `.progress`、`.dots`、`.controls` 使用 `position: fixed` + `z-index: 100`。

### 噪点/背景装饰

当前模板使用 SVG feTurbulence 实现微弱噪点（opacity 0.015），效果非常淡。如遇浏览器渲染异常，可替换为纯 CSS 方案。

安全实现方式：

```css
/* 方式一：CSS 伪元素 + 微弱 opacity */
body::before {
  content: '';
  position: fixed;
  inset: 0;
  opacity: 0.025;
  pointer-events: none;
  z-index: 0;
  background-image: url("data:image/svg+xml,..."); /* 简单 SVG，不带 filter */
}

/* 方式二：纯 CSS repeating pattern（最安全） */
body::before {
  content: '';
  position: fixed;
  inset: 0;
  opacity: 0.03;
  pointer-events: none;
  z-index: 0;
  background-image: repeating-linear-gradient(
    0deg, transparent, transparent 49px, rgba(255,255,255,0.03) 50px
  ),
  repeating-linear-gradient(
    90deg, transparent, transparent 49px, rgba(255,255,255,0.03) 50px
  );
}
```

**规则**：
- 背景装饰的 z-index 必须为 0，绝不能高于 slide。
- opacity 不超过 0.04，否则视觉上会"花"。
- 必须加 `pointer-events: none`。
- 禁止对伪元素使用 CSS filter（blur、feTurbulence 等）。

### 代码块

`.code-block` 必须设置 `white-space: pre`，否则 HTML 会把源码中的换行合并成空格，代码全部挤成一团。

```css
.code-block {
  white-space: pre;        /* 必须，保留换行和缩进 */
  overflow-x: auto;        /* 超长行横向滚动 */
}
```

代码块支持语法高亮，使用以下 class：
- `.kw` — 关键字/选择器，紫色（`var(--title)`）
- `.val` — 属性值，黄色（`var(--accent)`）
- `.cmt` — 注释，灰色（`#555`）

### Slide 显隐控制

- 翻页**只操作 class**（添加/移除 `.active` / `.exit-up`），不要用 inline style 控制显隐。
- 非活跃 slide 用 `opacity: 0; visibility: hidden;` 隐藏，不要用 `display: none`（会丢失 transition）。
- 切换动画用 CSS transition，不要用 JS 动画库。
- 当前 slide 切出时添加 `.exit-up`，实现向上退出的方向感；新 slide 进入时移除 `.exit-up`，添加 `.active`。

### 基础 HTML 结构

```html
<!-- 进度条 -->
<div class="progress" id="progress"></div>

<!-- 页码点 -->
<div class="dots" id="dots"></div>

<!-- 操作提示 -->
<div class="hint" id="hint">← → 或点击翻页</div>

<!-- 翻页按钮 -->
<div class="controls">
  <button id="prevBtn" title="上一页">‹</button>
  <span class="counter" id="counter">01 / 11</span>
  <button id="nextBtn" title="下一页">›</button>
</div>

<!-- 幻灯片容器 -->
<div class="deck" id="deck">
  <section class="slide active">
    <div class="content-wrapper">
      <!-- 内容 -->
    </div>
  </section>
  <!-- 更多 .slide ... -->
</div>
```

### 基础 CSS 结构

```css
*, *::before, *::after { margin: 0; padding: 0; box-sizing: border-box; }
html, body { width: 100%; height: 100%; overflow: hidden; background: #08090d; color: #f6f2e8; }

.slide {
  position: absolute;        /* 不能用 relative */
  inset: 0;
  display: flex;
  flex-direction: column;
  justify-content: flex-start;
  padding: 5vh 7vw;
  background: var(--bg);
  opacity: 0;
  visibility: hidden;
  transform: translateY(40px) scale(0.98);
  transition: opacity 0.7s cubic-bezier(.22,1,.36,1),
              transform 0.7s cubic-bezier(.22,1,.36,1),
              visibility 0.7s;
  z-index: 1;
}
.slide.active {
  opacity: 1 !important;
  visibility: visible !important;
  transform: translateY(0) scale(1) !important;
  z-index: 2;               /* 必须高于非活跃 slide */
}
.slide.exit-up {
  opacity: 0;
  visibility: hidden;
  transform: translateY(-40px) scale(0.98);
}

.content-wrapper {
  width: 100%;
  max-width: 1400px;
  margin: auto 0;            /* 垂直居中 */
  display: flex;
  flex-direction: column;
  justify-content: center;
  min-height: 100%;
}

.progress { position: fixed; top: 0; left: 0; height: 3px; background: #b98eff; transition: width 0.5s cubic-bezier(.22,1,.36,1); z-index: 100; }
.dots { position: fixed; right: 24px; top: 50%; transform: translateY(-50%); display: flex; flex-direction: column; gap: 10px; z-index: 100; }
.controls { position: fixed; bottom: 28px; left: 50%; transform: translateX(-50%); display: flex; align-items: center; gap: 12px; z-index: 100; }
.hint { position: fixed; bottom: 80px; left: 50%; transform: translateX(-50%); font-size: 11px; color: #746f66; z-index: 90; opacity: 1; transition: opacity 1s; pointer-events: none; letter-spacing: 1px; }
.hint.hidden { opacity: 0; }
```

### 基础 JS 翻页

```javascript
(function() {
  const slides = document.querySelectorAll('.slide');
  const total = slides.length;
  let current = 0;

  const counter = document.getElementById('counter');
  const prevBtn = document.getElementById('prevBtn');
  const nextBtn = document.getElementById('nextBtn');
  const progress = document.getElementById('progress');
  const dotsWrap = document.getElementById('dots');
  const hint = document.getElementById('hint');

  // 初始化 dots
  for (let i = 0; i < total; i++) {
    const d = document.createElement('div');
    d.className = 'dot' + (i === 0 ? ' active' : '');
    d.addEventListener('click', () => goTo(i));
    dotsWrap.appendChild(d);
  }
  const dots = dotsWrap.querySelectorAll('.dot');

  function pad(n) { return String(n).padStart(2, '0'); }

  function goTo(idx) {
    if (idx < 0 || idx >= total || idx === current) return;
    const prev = slides[current];
    const next = slides[idx];

    // 当前页向上退出
    prev.classList.remove('active');
    prev.classList.add('exit-up');

    // 新页面进入
    requestAnimationFrame(() => {
      next.classList.remove('exit-up');
      next.classList.add('active');
    });

    // 清理旧状态
    setTimeout(() => {
      prev.classList.remove('exit-up');
    }, 700);

    // 更新 UI
    dots[current].classList.remove('active');
    current = idx;
    dots[current].classList.add('active');
    counter.textContent = pad(current + 1) + ' / ' + pad(total);
    progress.style.width = ((current + 1) / total * 100) + '%';
    prevBtn.disabled = current === 0;
    nextBtn.disabled = current === total - 1;
  }

  function next() { goTo(current + 1); }
  function prev() { goTo(current - 1); }

  // 初始化状态
  slides[0].classList.add('active');
  prevBtn.disabled = true;
  progress.style.width = (1 / total * 100) + '%';

  prevBtn.addEventListener('click', prev);
  nextBtn.addEventListener('click', next);

  // 键盘翻页
  document.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowRight' || e.key === 'ArrowDown' || e.key === ' ') { e.preventDefault(); next(); }
    if (e.key === 'ArrowLeft' || e.key === 'ArrowUp') { e.preventDefault(); prev(); }
    if (e.key === 'Home') { e.preventDefault(); goTo(0); }
    if (e.key === 'End') { e.preventDefault(); goTo(total - 1); }
  });

  // 触摸滑动翻页
  let touchX = 0, touchY = 0;
  document.addEventListener('touchstart', (e) => {
    touchX = e.changedTouches[0].screenX;
    touchY = e.changedTouches[0].screenY;
  }, { passive: true });
  document.addEventListener('touchend', (e) => {
    const dx = e.changedTouches[0].screenX - touchX;
    const dy = e.changedTouches[0].screenY - touchY;
    if (Math.abs(dx) > Math.abs(dy) && Math.abs(dx) > 50) {
      dx < 0 ? next() : prev();
    }
  }, { passive: true });

  // 隐藏操作提示
  function hideHint() { hint.classList.add('hidden'); }
  document.addEventListener('keydown', hideHint, { once: true });
  document.addEventListener('click', hideHint, { once: true });
  setTimeout(() => hideHint(), 5000);
})();
```

## 模板

使用 `templates/presentation.html` 作为基础模板。模板包含：

- Slide engine（含 `.exit-up` 切出动画）
- 底部翻页 controls（居中，带 counter）
- 顶部 progress bar
- 右侧 dots
- 操作提示 hint（自动隐藏）
- 进入动画 `.anim`
- 内容容器 `.content-wrapper`
- 卡片 `.card` / `.card-grid`
- 徽章 `.badge`
- 高亮提示 `.highlight-bar`
- 对比布局 `.vs-row` / `.vs-col`
- 流程步骤 `.steps` / `.step`
- 引用块 `.quote-block`
- 提示词展示 `.prompt-box`
- 封面标签 `.cover-meta` / `.cover-tag`
- 删除线 `.strikethrough`
- 布局示意图 `.layout-demo` / `.layout-sidebar` / `.layout-content`
- 代码语法高亮 `.kw` / `.val` / `.cmt`

**如果模板文件不存在**，必须按照上方「Slide Engine 技术规范」中的 HTML/CSS/JS 结构从零生成，不能凭空引用不存在的模板。

## 生成工作流

1. 理解主题、受众、视频/演示目标。
2. 把内容拆成 8-15 页，每页只讲一个重点。
3. 规划结构：封面、引言、核心技巧/观点、案例或流程、总结。
4. 先套用模板组件，再按内容微调布局。
5. 生成后检查（见下方 checklist）。

## 生成后 Checklist

- [ ] 标题是否溢出了可视区域。
- [ ] 是否误用了渐变文字或彩色元素。
- [ ] 普通页标题是否纯紫色。
- [ ] 封面页是否没有分割线。
- [ ] 流程编号是否有重复。
- [ ] 卡片是否过于花哨或嵌套过深。
- [ ] **翻页是否正常工作**（左右键、点击、触摸滑动、Home/End）。
- [ ] **噪点/背景装饰是否透明**（不会遮挡内容）。
- [ ] **z-index 层级是否正确**（slide < active-slide < UI 控件）。
- [ ] `.slide` 是否使用了 `position: absolute`（不是 relative）。
- [ ] 背景伪元素是否使用了 `pointer-events: none`。
- [ ] `.exit-up` 切出动画是否正确添加/移除。
- [ ] counter 和 progress 是否随翻页正确更新。
- [ ] 代码块是否设置了 `white-space: pre`（换行是否正常）。

## 注意事项

- 每页内容控制在 3-5 个要点以内。
- 正文不要堆太多强调色。黄色只用于真正重要的关键词。
- 如果使用图片或 logo，注意和 badge、标题的视觉对齐。
- 默认不要使用外部字体链接，保证 `file://` 打开也稳定。
- JS 翻页只操作 class，不要用 inline style 控制 slide 显隐。
- **禁止对背景装饰使用 CSS filter**（会导致不可见遮罩）。
- **单文件输出**：所有 CSS 和 JS 内联在一个 HTML 文件中，不依赖外部资源。
