from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
INSTITUTIONAL_TEMPLATE = ROOT / "templates" / "institutional" / "presentation.html"


def test_style_template_library_structure_exists():
    assert (ROOT / "templates" / "presentation.html").is_file()
    assert (ROOT / "templates" / "dark-purple" / "presentation.html").is_file()
    assert INSTITUTIONAL_TEMPLATE.is_file()
    assert (ROOT / "templates" / "institutional" / "STYLE.md").is_file()


def test_institutional_template_contains_complete_slide_engine():
    html = INSTITUTIONAL_TEMPLATE.read_text(encoding="utf-8")

    assert html.count('class="slide') >= 6
    assert 'class="progress" id="progress"' in html
    assert 'class="dots" id="dots"' in html
    assert 'class="controls"' in html
    assert "function goTo(idx)" in html
    assert "document.addEventListener('keydown'" in html
    assert "touchstart" in html


def test_institutional_template_uses_public_sector_visual_language():
    html = INSTITUTIONAL_TEMPLATE.read_text(encoding="utf-8")

    assert "--gov-red" in html
    assert "--gov-gold" in html
    assert "--ink-blue" in html
    assert "工作汇报" in html
    assert "政策解读" in html
    assert "重点任务" in html
    assert "font-family: 'Noto Serif SC'" in html


def test_documentation_mentions_template_library_and_institutional_style():
    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    skill = (ROOT / "SKIL.md").read_text(encoding="utf-8")
    style = (ROOT / "templates" / "institutional" / "STYLE.md").read_text(encoding="utf-8")

    assert "templates/institutional/presentation.html" in readme
    assert "templates/dark-purple/presentation.html" in readme
    assert "体制内风格" in skill
    assert "多风格模板库" in skill
    assert "政务红" in style
