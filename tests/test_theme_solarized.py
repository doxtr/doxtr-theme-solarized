"""Comprehensive verification suite for ``doxtr-theme-solarized``.

Verifies clean separation between Ethan Schoonover's Solarized Light/Dark color
scheme, bundled IBM Plex typography, and brand configuration versus the Atlas
HTML, EPUB, and PDF layouts.
"""

from __future__ import annotations

import dataclasses
import html
from io import StringIO
from pathlib import Path
import re
import shutil
import subprocess
import zipfile

from sphinx.application import Sphinx

from doxtr_theme_core import get_contrast_ratio
from doxtr_theme_solarized import (
    ASSETS_DIR,
    FONTS_DIR,
    SOLARIZED_AI_GUIDANCE,
    SOLARIZED_BASE0,
    SOLARIZED_BASE00,
    SOLARIZED_BASE01,
    SOLARIZED_BASE02,
    SOLARIZED_BASE03,
    SOLARIZED_BASE1,
    SOLARIZED_BASE2,
    SOLARIZED_BASE3,
    SOLARIZED_BLUE,
    SOLARIZED_BRANDING,
    SOLARIZED_CYAN,
    SOLARIZED_DARK_PALETTE,
    SOLARIZED_EPUB_OPTIONS,
    SOLARIZED_FONTS,
    SOLARIZED_GREEN,
    SOLARIZED_HTML_OPTIONS,
    SOLARIZED_LIGHT_PALETTE,
    SOLARIZED_MAGENTA,
    SOLARIZED_ORANGE,
    SOLARIZED_PDF_DEFAULTS,
    SOLARIZED_RED,
    SOLARIZED_SWATCHES,
    SOLARIZED_SWIFT_OPTIONS,
    SOLARIZED_THEME_SPEC,
    SOLARIZED_VIOLET,
    SOLARIZED_YELLOW,
)

_EXPECTED_SWATCHES = {
    "base03": "#002B36",
    "base02": "#073642",
    "base01": "#586E75",
    "base00": "#657B83",
    "base0": "#839496",
    "base1": "#93A1A1",
    "base2": "#EEE8D5",
    "base3": "#FDF6E3",
    "yellow": "#B58900",
    "orange": "#CB4B16",
    "red": "#DC322F",
    "magenta": "#D33682",
    "violet": "#6C71C4",
    "blue": "#268BD2",
    "cyan": "#2AA198",
    "green": "#859900",
}

_LAYOUT_BOX_KEYS = frozenset(
    {
        "style",
        "border_radius",
        "frame_width",
        "frame_arc",
        "show_mac_dots",
        "cutaway_depth",
        "before_skip",
        "after_skip",
        "headsep",
        "footskip",
        "headheight",
        "footheight",
    }
)


def _walk_keys(node: object) -> set[str]:
    found: set[str] = set()
    if isinstance(node, dict):
        for k, v in node.items():
            found.add(str(k))
            found.update(_walk_keys(v))
    return found


def _parse_css_vars(block: str) -> dict[str, str]:
    return {
        k.strip(): v.strip()
        for k, v in re.findall(r"(--dd-[a-z0-9-]+)\s*:\s*([^;]+);", block)
    }


def _extract_tex_rgb_colors(tex: str) -> dict[str, str]:
    out: dict[str, str] = {}
    for name, r_s, g_s, b_s in re.findall(
        r"\\definecolor\{([^}]+)\}\{rgb\}\{\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*\}",
        tex,
    ):
        r = max(0, min(255, round(float(r_s) * 255)))
        g = max(0, min(255, round(float(g_s) * 255)))
        b = max(0, min(255, round(float(b_s) * 255)))
        out[name] = f"#{r:02X}{g:02X}{b:02X}"
    return out


def test_solarized_spec_populates_all_options_and_swatches() -> None:
    assert SOLARIZED_SWATCHES == _EXPECTED_SWATCHES
    assert (
        SOLARIZED_BASE03,
        SOLARIZED_BASE02,
        SOLARIZED_BASE01,
        SOLARIZED_BASE00,
        SOLARIZED_BASE0,
        SOLARIZED_BASE1,
        SOLARIZED_BASE2,
        SOLARIZED_BASE3,
        SOLARIZED_YELLOW,
        SOLARIZED_ORANGE,
        SOLARIZED_RED,
        SOLARIZED_MAGENTA,
        SOLARIZED_VIOLET,
        SOLARIZED_BLUE,
        SOLARIZED_CYAN,
        SOLARIZED_GREEN,
    ) == tuple(_EXPECTED_SWATCHES.values())

    for field in dataclasses.fields(SOLARIZED_LIGHT_PALETTE):
        assert getattr(SOLARIZED_LIGHT_PALETTE, field.name), f"empty light.{field.name}"
        assert getattr(SOLARIZED_DARK_PALETTE, field.name), f"empty dark.{field.name}"
    for k in ("link", "code_bg", "code_fg", *_EXPECTED_SWATCHES):
        assert k in SOLARIZED_LIGHT_PALETTE.extra
        assert k in SOLARIZED_DARK_PALETTE.extra

    for field in dataclasses.fields(SOLARIZED_FONTS):
        assert getattr(SOLARIZED_FONTS, field.name), f"empty fonts.{field.name}"
    assert set(SOLARIZED_FONTS.heading_fonts) == {
        "part",
        "chapter",
        "section",
        "subsection",
        "subsubsection",
    }
    assert set(SOLARIZED_FONTS.registered_families) == {
        "IBM Plex Serif",
        "IBM Plex Sans Condensed",
        "IBM Plex Mono",
    }
    for field in dataclasses.fields(SOLARIZED_BRANDING):
        assert getattr(SOLARIZED_BRANDING, field.name), f"empty branding.{field.name}"
    assert Path(SOLARIZED_BRANDING.logo_light).is_file()
    assert Path(SOLARIZED_BRANDING.logo_dark).is_file()
    assert Path(SOLARIZED_BRANDING.favicon).is_file()
    assert (ASSETS_DIR / "solarized_logo_light.png").is_file()
    assert (FONTS_DIR / "OFL.txt").is_file()
    assert len(list(FONTS_DIR.glob("*.ttf"))) == 12

    for field in dataclasses.fields(SOLARIZED_THEME_SPEC):
        val = getattr(SOLARIZED_THEME_SPEC, field.name)
        assert val is not None and val != "" and val != {}, f"empty spec.{field.name}"

    assert SOLARIZED_AI_GUIDANCE == SOLARIZED_THEME_SPEC.ai_guidance
    assert SOLARIZED_HTML_OPTIONS is SOLARIZED_THEME_SPEC.html_options
    assert "short_name" not in SOLARIZED_HTML_OPTIONS
    assert "brand_name" not in SOLARIZED_HTML_OPTIONS
    assert "announcement_banner" in SOLARIZED_HTML_OPTIONS
    assert SOLARIZED_HTML_OPTIONS["announcement_banner"] == ""
    assert SOLARIZED_EPUB_OPTIONS is SOLARIZED_THEME_SPEC.epub_options
    assert SOLARIZED_SWIFT_OPTIONS is SOLARIZED_THEME_SPEC.swift_options

    # Solarized must not redefine Aubergine's boxes or layout geometry in PDF defaults.
    pdf_keys = _walk_keys(SOLARIZED_PDF_DEFAULTS)
    assert not (pdf_keys & _LAYOUT_BOX_KEYS), f"Unexpected layout keys: {pdf_keys & _LAYOUT_BOX_KEYS}"


def test_solarized_html_atlas_separation_tokens_and_wcag(tmp_path: Path) -> None:
    src = tmp_path / "html_src"
    out = tmp_path / "html_out"
    (src / "sub").mkdir(parents=True)
    (src / "conf.py").write_text(
        """
project = "Solarized Docs"
author = "Test Author"
release = "0.1.0"
extensions = ["doxtr_theme_solarized"]
doxtr_color_scheme = "auto"
""",
        encoding="utf-8",
    )
    (src / "index.rst").write_text(
        """
Solarized Documentation
=======================

Visit `Solarized <https://ethanschoonover.com/solarized/>`_.

.. note::

   Solarized admonition rendered inside Atlas HTML layout.

.. code-block:: python

   def greet(name: str) -> str:
       return f"Hello, {name}"

.. toctree::

   sub/guide
""",
        encoding="utf-8",
    )
    (src / "sub" / "guide.rst").write_text(
        "Sub Guide\n=========\n\nNested page content.\n",
        encoding="utf-8",
    )

    warn = StringIO()
    app = Sphinx(
        str(src),
        str(src),
        str(out),
        str(tmp_path / "html_dt"),
        buildername="html",
        status=None,
        warning=warn,
    )
    app.build()

    warnings_text = warn.getvalue()
    assert "unsupported theme option" not in warnings_text.lower(), warnings_text
    assert app.config.doxtr_active_brand == "solarized"
    assert app.config.html_theme == "doxtr_atlas"
    assert app.config.pygments_style == "solarized-light"
    assert "doxtr_html_layout_atlas" in app.extensions

    static_dir = out / "_static"
    tokens_css = (static_dir / "doxtr-tokens.css").read_text(encoding="utf-8")
    low_tokens = tokens_css.lower()
    for aub_hex in ("#5b21b6", "#772953", "#2c001e", "#111015"):
        assert aub_hex not in low_tokens
    assert "ubuntu" not in low_tokens
    assert "--dd-font-heading-part: 'IBM Plex Sans Condensed'" in tokens_css
    assert "--dd-font-heading-subsubsection: 'IBM Plex Serif'" in tokens_css
    assert "@font-face" in tokens_css
    for swatch, hex_val in _EXPECTED_SWATCHES.items():
        assert f"--dd-{swatch}: {hex_val};" in tokens_css

    fonts_dir = static_dir / "fonts"
    assert len(list(fonts_dir.glob("*.ttf"))) == 12

    root_m = re.search(r":root\s*\{(.*?)\}", tokens_css, re.DOTALL)
    dark_m = re.search(
        r"@media\s*\(prefers-color-scheme:\s*dark\)\s*\{\s*:root\s*\{(.*?)\}",
        tokens_css,
        re.DOTALL,
    )
    assert root_m is not None and dark_m is not None
    l_vars = _parse_css_vars(root_m.group(1))
    d_vars = _parse_css_vars(dark_m.group(1))

    assert l_vars["--dd-bg"] == SOLARIZED_BASE3
    assert l_vars["--dd-surface"] == SOLARIZED_BASE2
    assert d_vars["--dd-bg"] == SOLARIZED_BASE03
    assert d_vars["--dd-surface"] == SOLARIZED_BASE02

    for mode, m_vars in (("light", l_vars), ("dark", d_vars)):
        for bg_key in ("--dd-bg", "--dd-surface"):
            bg = m_vars[bg_key]
            for fg_key in (
                "--dd-primary",
                "--dd-secondary",
                "--dd-info",
                "--dd-success",
                "--dd-warning",
                "--dd-danger",
                "--dd-accent",
                "--dd-link",
                "--dd-text",
                "--dd-text-muted",
            ):
                ratio = get_contrast_ratio(m_vars[fg_key], bg)
                assert ratio >= 4.5, f"[{mode}] {fg_key} {m_vars[fg_key]} on {bg_key} {bg} = {ratio:.2f}"
        code_ratio = get_contrast_ratio(m_vars["--dd-code-fg"], m_vars["--dd-code-bg"])
        assert code_ratio >= 4.5

    assert (static_dir / "solarized_logo_light.png").is_file()
    assert (static_dir / "solarized_logo_dark.png").is_file()
    assert (static_dir / "solarized_favicon.png").is_file()

    idx_html = (out / "index.html").read_text(encoding="utf-8")
    assert "doxtr-atlas.css" in idx_html
    assert '<span class="doxtr-brand-name">Solarized Docs</span>' in idx_html
    assert "doxtr-announcement" not in idx_html
    assert "Solarized Light & Dark color scheme on Atlas HTML layout" not in idx_html
    assert "[Doxtr HTML Core] Ignoring" not in warnings_text
    assert html.escape(SOLARIZED_BRANDING.footer_text) in idx_html
    assert 'src="_static/solarized_logo_light.png"' in idx_html
    assert 'data-doxtr-dark-src="_static/solarized_logo_dark.png"' in idx_html
    assert 'href="_static/solarized_favicon.png"' in idx_html
    assert 'data-search-shortcut="k"' in idx_html or '<kbd class="doxtr-kbd">k</kbd>' in idx_html.lower()

    pyg_light = (static_dir / "pygments.css").read_text(encoding="utf-8")
    pyg_dark = (static_dir / "pygments_dark.css").read_text(encoding="utf-8")
    assert "var(--dd-code-bg, var(--dd-surface))" in pyg_light
    assert "var(--dd-code-bg, var(--dd-surface))" in pyg_dark
    assert "#5b21b6" not in pyg_light.lower()


def test_solarized_epub_atlas_auto_light_and_dark(tmp_path: Path) -> None:
    for scheme in ("auto", "light", "dark"):
        src = tmp_path / f"epub_src_{scheme}"
        out = tmp_path / f"epub_out_{scheme}"
        src.mkdir()
        (src / "conf.py").write_text(
            f"""
project = "Solarized EPUB"
author = "Jens Frey"
release = "0.1.0"
extensions = ["doxtr_theme_solarized"]
doxtr_color_scheme = {scheme!r}
epub_basename = "solarized_test"
""",
            encoding="utf-8",
        )
        (src / "index.rst").write_text(
            """
Solarized EPUB
==============

Link to `Solarized <https://ethanschoonover.com/solarized/>`_.

.. note::

   Admonition in EPUB.

.. code-block:: python

   print("solarized")
""",
            encoding="utf-8",
        )
        warn = StringIO()
        app = Sphinx(
            str(src),
            str(src),
            str(out),
            str(tmp_path / f"epub_dt_{scheme}"),
            buildername="epub",
            status=None,
            warning=warn,
        )
        app.build()

        assert "unsupported theme option" not in warn.getvalue().lower()
        assert app.config.epub_theme == "doxtr_epub_atlas"
        epub_path = out / "solarized_test.epub"
        assert epub_path.is_file()

        with zipfile.ZipFile(epub_path, "r") as zf:
            names = set(zf.namelist())
            assert "mimetype" in names
            assert "_static/doxtr-epub-tokens.css" in names
            assert "_static/doxtr-epub-atlas.css" in names
            assert "_static/doxtr-epub-cover.png" in names
            ttf_names = [n for n in names if n.startswith("_static/fonts/") and n.endswith(".ttf")]
            assert len(ttf_names) == 12

            tokens_css = zf.read("_static/doxtr-epub-tokens.css").decode("utf-8")
            assert "@font-face" in tokens_css
            assert "#5b21b6" not in tokens_css.lower()
            assert "#111015" not in tokens_css.lower()
            if scheme == "light":
                assert SOLARIZED_BASE3 in tokens_css
                assert "--dd-font-heading-part:" in tokens_css
            else:
                assert SOLARIZED_BASE03 in tokens_css
                assert SOLARIZED_BASE02 in tokens_css
            for swatch, hex_val in _EXPECTED_SWATCHES.items():
                assert f"--dd-{swatch}: {hex_val};" in tokens_css

            atlas_css = zf.read("_static/doxtr-epub-atlas.css").decode("utf-8")
            assert "background-color: var(--dd-bg, #242424);" in atlas_css
            assert "color: var(--dd-text, #DBDBDB);" in atlas_css
            assert "color: var(--dd-primary, #78B4F0);" in atlas_css
            assert "color: var(--dd-link, var(--dd-secondary, #78B4F0));" in atlas_css

            from io import BytesIO
            from PIL import Image

            with Image.open(BytesIO(zf.read("_static/doxtr-epub-cover.png"))) as cov_im:
                assert cov_im.width >= 600 and cov_im.height >= 900
                px = cov_im.getpixel((5, cov_im.height // 2))
                assert px != (44, 0, 30)

            if scheme == "dark":
                pyg = zf.read("_static/pygments.css").decode("utf-8")
                assert f"var(--dd-code-bg, {SOLARIZED_BASE02})" in pyg


def test_solarized_pdf_atlas_light_dark_and_lualatex(tmp_path: Path) -> None:
    lualatex = shutil.which("lualatex")
    pdfinfo = shutil.which("pdfinfo")

    for scheme in ("light", "dark"):
        src = tmp_path / f"pdf_src_{scheme}"
        out = tmp_path / f"pdf_out_{scheme}"
        src.mkdir()
        (src / "conf.py").write_text(
            f"""
project = "Solarized PDF Manual"
author = "Jens Frey"
release = "0.1.0"
extensions = ["doxtr_theme_solarized", "sphinx.ext.todo"]
todo_include_todos = True
doxtr_color_scheme = {scheme!r}
latex_toplevel_sectioning = "part"
""",
            encoding="utf-8",
        )
        (src / "index.rst").write_text(
            """
Solarized PDF Manual
====================

.. topic:: Overview Topic

   Testing Atlas topic container styled with Solarized colors.

.. contents:: Chapter Contents
   :local:
   :depth: 3

.. todo::

   Confirm todo styling matches Solarized without Core leaks.

Part One: Palette
-----------------

Chapter Title
^^^^^^^^^^^^^

Body paragraph with `Solarized Link <https://ethanschoonover.com/solarized/>`_.

Section Heading
+++++++++++++++

Subsection Heading
~~~~~~~~~~~~~~~~~~

Subsubsection Heading
.....................

.. note::

   Solarized info note box.

.. warning::

   Solarized yellow warning box.

.. danger::

   Solarized red danger box (must not leak Permanent Marker).

.. attention::

   Solarized magenta attention box.

.. sidebar:: Solarized Sidebar

   Floating sidebar inheriting Atlas geometry and Solarized tokens.

.. list-table:: Solarized Table
   :header-rows: 1

   * - Token
     - Role
   * - base03
     - Dark background
   * - base3
     - Light background

.. code-block:: python

   def solarized_palette() -> str:
       return "precision colors"

.. code-block:: bash

   echo "solarized shell"
""",
            encoding="utf-8",
        )

        warn = StringIO()
        app = Sphinx(
            str(src),
            str(src),
            str(out),
            str(tmp_path / f"pdf_dt_{scheme}"),
            buildername="latex",
            status=None,
            warning=warn,
        )
        app.build()

        warnings_text = warn.getvalue()
        assert "[Doxtr Core] Unknown keys" not in warnings_text, warnings_text
        assert "has both 'light'/'dark' wrapper keys" not in warnings_text, warnings_text
        assert "doxtr_pdf_layout_atlas" in app.extensions

        expected_pyg = "solarized-dark" if scheme == "dark" else "solarized-light"
        assert app.config.pygments_style == expected_pyg

        tex_files = list(out.glob("*.tex"))
        assert len(tex_files) == 1
        tex = tex_files[0].read_text(encoding="utf-8")
        c = _extract_tex_rgb_colors(tex)

        expected_bg = SOLARIZED_BASE03 if scheme == "dark" else SOLARIZED_BASE3
        expected_text = SOLARIZED_BASE0 if scheme == "dark" else "#5F747B"
        assert c["ddpagebackground"] == expected_bg
        assert c["ddbodytextcolor"] == expected_text
        assert "IBM Plex Serif" in tex
        assert "IBM Plex Sans Condensed" in tex
        assert "IBM Plex Mono" in tex
        assert "\\defaultfontfeatures+[IBM Plex Serif]" in tex
        assert "\\defaultfontfeatures+[IBM Plex Sans Condensed]" in tex
        assert "\\defaultfontfeatures+[IBM Plex Mono]" in tex
        assert len(list(out.glob("IBMPlex*.ttf"))) == 12

        expected_logo = "solarized_logo_dark.png" if scheme == "dark" else "solarized_logo_light.png"
        assert (out / expected_logo).is_file()
        assert expected_logo in tex

        # Verify zero leaked Aubergine/Core font commands or Aubergine brand hexes
        font_cmds = re.findall(
            r"\\(?:setmainfont|setsansfont|setmonofont|fontspec)\{([^}]+)\}",
            tex,
        )
        loaded_fonts = set(font_cmds)
        for forbidden_font in (
            "Ubuntu",
            "Ubuntu Mono",
            "Permanent Marker",
            "Cinzel",
            "Comfortaa",
            "Spectral",
            "Montserrat",
            "FiraCode Nerd Font",
            "Story Script",
            "Cabin Sketch",
            "Kranky",
            "Cormorant Garamond",
            "Merienda",
        ):
            assert forbidden_font not in loaded_fonts, f"[{scheme}] Leaked font: {forbidden_font}"

        resolved_hexes = {v.upper() for v in c.values()}
        for aub_hex in ("#5B21B6", "#772953", "#2C001E", "#77216F"):
            assert aub_hex not in resolved_hexes, f"[{scheme}] Leaked Aubergine hex {aub_hex}"

        if lualatex:
            for _ in range(2):
                res = subprocess.run(
                    [lualatex, "-interaction=nonstopmode", "-halt-on-error", tex_files[0].name],
                    cwd=out,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                assert res.returncode == 0, f"[{scheme}] lualatex failed:\n{res.stdout[-2000:]}"
            pdf_file = out / f"{tex_files[0].stem}.pdf"
            assert pdf_file.is_file()
            if pdfinfo:
                info = subprocess.run([pdfinfo, str(pdf_file)], capture_output=True, text=True, check=True)
                pages_m = re.search(r"Pages:\s+(\d+)", info.stdout)
                assert pages_m is not None and int(pages_m.group(1)) >= 2


def test_solarized_fallbacks_reverse_order_and_user_overrides(tmp_path: Path) -> None:
    # 1) doxtr_autoload_layouts = False -> falls back to core layouts cleanly
    src1 = tmp_path / "src_autoload_off"
    out1 = tmp_path / "out_autoload_off"
    src1.mkdir()
    (src1 / "conf.py").write_text(
        """
project = "Solarized Core Fallback"
extensions = ["doxtr_theme_solarized"]
doxtr_autoload_layouts = False
""",
        encoding="utf-8",
    )
    (src1 / "index.rst").write_text("Fallback\n========\n\nBody.\n", encoding="utf-8")
    warn1 = StringIO()
    app1 = Sphinx(str(src1), str(src1), str(out1), str(tmp_path / "dt1"), buildername="html", warning=warn1)
    app1.build()
    assert app1.config.html_theme == "doxtr_core"
    assert "doxtr_html_layout_atlas" not in app1.extensions
    assert "unsupported theme option" not in warn1.getvalue().lower()
    assert SOLARIZED_BASE3 in (out1 / "_static" / "doxtr-tokens.css").read_text(encoding="utf-8")

    # 2) Reverse extension loading order -> layout extension loaded first must not steal brand
    src2 = tmp_path / "src_reverse"
    out2 = tmp_path / "out_reverse"
    src2.mkdir()
    (src2 / "conf.py").write_text(
        """
project = "Solarized Reverse Order"
extensions = [
    "doxtr_html_layout_atlas",
    "doxtr_epub_layout_atlas",
    "doxtr_theme_solarized",
]
""",
        encoding="utf-8",
    )
    (src2 / "index.rst").write_text("Reverse\n=======\n\nBody.\n", encoding="utf-8")
    app2 = Sphinx(str(src2), str(src2), str(out2), str(tmp_path / "dt2"), buildername="html")
    app2.build()
    assert app2.config.doxtr_active_brand == "solarized"
    assert SOLARIZED_BASE03 in (out2 / "_static" / "doxtr-tokens.css").read_text(encoding="utf-8")

    # 3) User overrides win over brand defaults
    src3 = tmp_path / "src_override"
    out3 = tmp_path / "out_override"
    src3.mkdir()
    (src3 / "conf.py").write_text(
        """
project = "User Override"
extensions = ["doxtr_theme_solarized"]
doxtr_semantic_palette = {"primary": "#D33682"}
html_theme_options = {"search_shortcut": "/"}
pygments_style = "tango"
doxtr_wcag_level = 7.0
""",
        encoding="utf-8",
    )
    (src3 / "index.rst").write_text("Override\n========\n\n``x = 1``\n", encoding="utf-8")
    app3 = Sphinx(str(src3), str(src3), str(out3), str(tmp_path / "dt3"), buildername="html")
    app3.build()
    assert app3.config.doxtr_wcag_level == 7.0
    assert app3.config.pygments_style == "tango"
    html3 = (out3 / "index.html").read_text(encoding="utf-8")
    assert 'data-search-shortcut="/"' in html3 or '<kbd class="doxtr-kbd">/</kbd>' in html3.lower()
    tokens3 = (out3 / "_static" / "doxtr-tokens.css").read_text(encoding="utf-8")
    root3_m = re.search(r":root\s*\{(.*?)\}", tokens3, re.DOTALL)
    assert root3_m is not None
    vars3 = _parse_css_vars(root3_m.group(1))
    assert vars3["--dd-primary"] != SOLARIZED_BLUE
    assert get_contrast_ratio(vars3["--dd-primary"], vars3["--dd-bg"]) >= 7.0

    # 4) Foreign Sphinx html_theme builds with zero unsupported-option warnings
    src4 = tmp_path / "src_alabaster"
    out4 = tmp_path / "out_alabaster"
    src4.mkdir()
    (src4 / "conf.py").write_text(
        """
project = "Alabaster Foreign"
extensions = ["doxtr_theme_solarized"]
html_theme = "alabaster"
""",
        encoding="utf-8",
    )
    (src4 / "index.rst").write_text("Alabaster\n=========\n\nBody.\n", encoding="utf-8")
    warn4 = StringIO()
    app4 = Sphinx(str(src4), str(src4), str(out4), str(tmp_path / "dt4"), buildername="html", warning=warn4)
    app4.build()
    assert app4.config.html_theme == "alabaster"
    assert "unsupported theme option" not in warn4.getvalue().lower()


def test_solarized_sphinx_needs_tables_html_epub_pdf_wcag_and_no_leak(tmp_path: Path) -> None:
    import importlib.util

    if importlib.util.find_spec("sphinx_needs") is None:
        return

    src = tmp_path / "sol_needs_src"
    src.mkdir()
    rst_body = """
Solarized Needs Tables
======================

.. req:: Solarized Requirement One
   :id: SOLNT_001
   :status: implemented

   Cross-reference to :need:`SOLNT_002` and `Solarized <https://ethanschoonover.com/solarized/>`_.

.. spec:: Solarized Specification Two
   :id: SOLNT_002
   :status: open
   :links: SOLNT_001

   Open specification item.

.. req:: Solarized Requirement Three
   :id: SOLNT_003
   :status: in_progress

   In progress item.

.. needtable:: Interactive Solarized Needs
   :columns: id, title, status, outgoing
   :style: datatables
   :style_row: needs_[[copy('status')]]
   :show_filters:

.. needtable:: Static Solarized Needs
   :columns: id, title, status
   :style: table
   :style_row: needs_[[copy('status')]]
"""
    (src / "index.rst").write_text(rst_body, encoding="utf-8")

    # 1. HTML (auto light + dark)
    src_html = tmp_path / "sol_html_src"
    out_html = tmp_path / "sol_html_out"
    src_html.mkdir()
    (src_html / "index.rst").write_text(rst_body, encoding="utf-8")
    (src_html / "conf.py").write_text(
        """
project = "Solarized Needs HTML"
extensions = ["doxtr_theme_solarized", "sphinx_needs"]
doxtr_color_scheme = "auto"
""",
        encoding="utf-8",
    )
    Sphinx(str(src_html), str(src_html), str(out_html), str(tmp_path / "dt_sol_h"), buildername="html").build()
    idx_html = (out_html / "index.html").read_text(encoding="utf-8")
    assert idx_html.index("modern.css") < idx_html.index("doxtr-needs.css") < idx_html.index("doxtr-atlas-needs.css")
    aub_needs_css = (out_html / "_static" / "doxtr-atlas-needs.css").read_text(encoding="utf-8").lower()
    tokens_css = (out_html / "_static" / "doxtr-tokens.css").read_text(encoding="utf-8")
    for sheet in (aub_needs_css, tokens_css.lower()):
        for aub_hex in ("#5b21b6", "#772953", "#2c001e", "#111015", "#c4b5fd"):
            assert aub_hex not in sheet
        assert "ubuntu" not in sheet

    dark_m = re.search(
        r"@media\s*\(prefers-color-scheme:\s*dark\)\s*\{\s*:root\s*\{(.*?)\}",
        tokens_css,
        re.DOTALL,
    )
    root_m = re.search(r":root\s*\{(.*?)\}", tokens_css, re.DOTALL)
    assert root_m is not None and dark_m is not None
    for mode, block in (("light", root_m.group(1)), ("dark", dark_m.group(1))):
        vmap = _parse_css_vars(block)
        assert get_contrast_ratio(vmap["--dd-text"], vmap["--dd-surface"]) >= 4.5, mode
        assert get_contrast_ratio(vmap["--dd-on-primary"], vmap["--dd-primary"]) >= 4.5, mode
        for tk in ("--dd-tint-success", "--dd-tint-danger", "--dd-tint-warning", "--dd-tint-info"):
            assert get_contrast_ratio(vmap["--dd-text"], vmap[tk]) >= 4.5, f"{mode} {tk}"
            assert get_contrast_ratio(vmap["--dd-link"], vmap[tk]) >= 4.5, f"{mode} {tk}"

    # 2. EPUB (dark & auto)
    for scheme in ("dark", "auto"):
        src_ep = tmp_path / f"sol_ep_{scheme}"
        out_ep = tmp_path / f"sol_ep_out_{scheme}"
        src_ep.mkdir()
        (src_ep / "index.rst").write_text(rst_body, encoding="utf-8")
        (src_ep / "conf.py").write_text(
            f"""
project = "Solarized Needs EPUB"
extensions = ["doxtr_theme_solarized", "sphinx_needs"]
doxtr_color_scheme = {scheme!r}
epub_basename = "sol_needs"
""",
            encoding="utf-8",
        )
        Sphinx(str(src_ep), str(src_ep), str(out_ep), str(tmp_path / f"dt_sol_ep_{scheme}"), buildername="epub").build()
        with zipfile.ZipFile(out_ep / "sol_needs.epub", "r") as zf:
            ep_needs = zf.read("_static/doxtr-epub-needs.css").decode("utf-8")
            for forbidden in ("light-dark(", "color-mix(", ":has("):
                assert forbidden not in ep_needs
            for aub_hex in ("#5b21b6", "#111015", "#c4b5fd"):
                assert aub_hex not in ep_needs.lower()
            idx_x = zf.read("index.xhtml").decode("utf-8")
            assert idx_x.index("modern.css") < idx_x.index("doxtr-epub-needs.css")

    # 3. PDF (light & dark) + LuaLaTeX compile check
    lualatex = shutil.which("lualatex")
    for scheme in ("light", "dark"):
        src_pdf = tmp_path / f"sol_pdf_{scheme}"
        out_pdf = tmp_path / f"sol_pdf_out_{scheme}"
        src_pdf.mkdir()
        (src_pdf / "index.rst").write_text(rst_body, encoding="utf-8")
        (src_pdf / "conf.py").write_text(
            f"""
project = "Solarized Needs PDF"
extensions = ["doxtr_theme_solarized", "sphinx_needs"]
doxtr_color_scheme = {scheme!r}
latex_documents = [("index", "solneeds.tex", "Solarized Needs PDF", "Doxtr", "manual")]
""",
            encoding="utf-8",
        )
        Sphinx(str(src_pdf), str(src_pdf), str(out_pdf), str(tmp_path / f"dt_sol_pdf_{scheme}"), buildername="latex").build()
        tex = (out_pdf / "solneeds.tex").read_text(encoding="utf-8")
        c = _extract_tex_rgb_colors(tex)
        assert "ddtableborder" in c and "black!30" not in tex
        for tone in ("green", "red", "yellow", "blue", "gray"):
            assert f"ddneedrow@{tone}" in c
        assert r"\rowcolor{ddneedrow@green}%" in tex
        assert r"\rowcolor{ddneedrow@red}%" in tex
        assert r"\rowcolor{ddneedrow@yellow}%" in tex

        for link_key in ("InnerLinkColor", "OuterLinkColor"):
            m = re.search(
                rf"{link_key}=\{{rgb\}}\{{\s*([0-9.]+)\s*,\s*([0-9.]+)\s*,\s*([0-9.]+)\s*\}}",
                tex,
            )
            assert m is not None
            c[link_key] = "#{:02X}{:02X}{:02X}".format(*(int(round(float(x) * 255)) for x in m.groups()))

        for aub_hex in ("#5B21B6", "#772953", "#2C001E", "#111015", "#C4B5FD"):
            assert aub_hex not in {v.upper() for v in c.values()}

        body_fg = c["ddbodytextcolor"]
        for bg_key in (
            c["ddpagebackground"],
            "sphinxTableRowColorOdd",
            "sphinxTableRowColorEven",
            "ddneedrow@green",
            "ddneedrow@red",
            "ddneedrow@yellow",
            "ddneedrow@blue",
            "ddneedrow@gray",
        ):
            bg_hex = bg_key if bg_key.startswith("#") else c[bg_key]
            for fg_hex, lbl in ((body_fg, "body"), (c["InnerLinkColor"], "InnerLink"), (c["OuterLinkColor"], "OuterLink")):
                ratio = get_contrast_ratio(fg_hex, bg_hex)
                assert ratio >= 4.5, f"[{scheme}] {lbl} ({fg_hex}) on {bg_key} ({bg_hex}) = {ratio:.2f}"

        if scheme == "dark" and lualatex:
            for _ in range(2):
                res = subprocess.run(
                    [lualatex, "-interaction=nonstopmode", "-halt-on-error", "solneeds.tex"],
                    cwd=out_pdf,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                assert res.returncode == 0, f"Solarized dark needtable lualatex failed:\n{res.stdout[-2000:]}"
            assert (out_pdf / "solneeds.pdf").stat().st_size > 1000


def test_solarized_html_honors_conf_html_title_and_omits_announcement_bar(tmp_path: Path) -> None:
    # 1) conf.py html_title appears in the top-left header & drawer; no theme top bar is shown
    src1 = tmp_path / "sol_title_src"
    out1 = tmp_path / "sol_title_out"
    src1.mkdir()
    (src1 / "conf.py").write_text(
        """
project = "Internal Name"
html_title = "Acme Solarized Portal"
extensions = ["doxtr_theme_solarized"]
""",
        encoding="utf-8",
    )
    (src1 / "index.rst").write_text("Portal Home\n===========\n\nWelcome.\n", encoding="utf-8")

    warn1 = StringIO()
    app1 = Sphinx(
        str(src1),
        str(src1),
        str(out1),
        str(tmp_path / "dt_title_1"),
        buildername="html",
        status=None,
        warning=warn1,
    )
    app1.build()

    warnings1 = warn1.getvalue()
    assert "[Doxtr HTML Core] Ignoring" not in warnings1
    assert "unsupported theme option" not in warnings1.lower()

    idx1 = (out1 / "index.html").read_text(encoding="utf-8")
    header_m1 = re.search(r"<header\b.*?</header>", idx1, re.DOTALL)
    assert header_m1 is not None
    assert '<span class="doxtr-brand-name">Acme Solarized Portal</span>' in header_m1.group(0)
    assert '<span class="doxtr-brand-name">Solarized</span>' not in idx1
    assert '<span id="doxtr-drawer-title" class="doxtr-drawer-title">Acme Solarized Portal</span>' in idx1
    assert "doxtr-announcement" not in idx1
    assert "Solarized Light &amp; Dark color scheme on Atlas HTML layout" not in idx1
    assert "Solarized Light & Dark color scheme on Atlas HTML layout" not in idx1
    assert "Aubergine" not in idx1

    # 2) User-supplied announcement_banner in conf.py still works while html_title wins
    src2 = tmp_path / "sol_banner_src"
    out2 = tmp_path / "sol_banner_out"
    src2.mkdir()
    (src2 / "conf.py").write_text(
        """
project = "Internal Name"
html_title = "Acme Docs"
extensions = ["doxtr_theme_solarized"]
html_theme_options = {"announcement_banner": "Review Build"}
""",
        encoding="utf-8",
    )
    (src2 / "index.rst").write_text("Docs\n====\n\nBody.\n", encoding="utf-8")
    app2 = Sphinx(
        str(src2),
        str(src2),
        str(out2),
        str(tmp_path / "dt_title_2"),
        buildername="html",
        status=None,
        warning=StringIO(),
    )
    app2.build()

    idx2 = (out2 / "index.html").read_text(encoding="utf-8")
    assert '<span class="doxtr-brand-name">Acme Docs</span>' in idx2
    assert '<div class="doxtr-announcement-inner">Review Build</div>' in idx2

    # 3) CLI -D html_theme_options.announcement_banner override renders cleanly with zero warnings
    out3 = tmp_path / "sol_banner_cli_out"
    warn3 = StringIO()
    Sphinx(
        str(src1),
        str(src1),
        str(out3),
        str(tmp_path / "dt_title_3"),
        buildername="html",
        confoverrides={"html_theme_options.announcement_banner": "TEST VERSION — Review Only"},
        status=None,
        warning=warn3,
    ).build()
    assert "unsupported theme option" not in warn3.getvalue().lower()
    idx3 = (out3 / "index.html").read_text(encoding="utf-8")
    assert '<span class="doxtr-brand-name">Acme Solarized Portal</span>' in idx3
    assert '<div class="doxtr-announcement-inner">TEST VERSION — Review Only</div>' in idx3


def test_solarized_navigation_defaults_and_split_override(tmp_path: Path) -> None:
    assert SOLARIZED_HTML_OPTIONS["navigation_expand"] == "current"

    def _build(name: str, conf_extra: str) -> Path:
        src = tmp_path / f"{name}_src"
        out = tmp_path / f"{name}_out"
        (src / "eco").mkdir(parents=True)
        (src / "conf.py").write_text(
            f'project = "Solarized Nav"\nextensions = ["doxtr_theme_solarized"]\n{conf_extra}\n',
            encoding="utf-8",
        )
        (src / "index.rst").write_text("Root\n====\n\n.. toctree::\n   :maxdepth: 2\n\n   eco/index\n", encoding="utf-8")
        (src / "eco" / "index.rst").write_text("Bundled Ecosystem\n=================\n\n.. toctree::\n   :maxdepth: 2\n\n   needs\n", encoding="utf-8")
        (src / "eco" / "needs.rst").write_text("sphinx-needs\n============\n\nNeeds body.\n", encoding="utf-8")
        Sphinx(str(src), str(src), str(out), str(tmp_path / f"{name}_dt"), buildername="html", freshenv=True, warning=StringIO()).build()
        return out

    # Default Solarized: navigation_expand == "current", navigation_layout == "tree"
    out_def = _build("def", "")
    def_html = (out_def / "eco" / "needs.html").read_text(encoding="utf-8")
    assert 'data-nav-expand="current"' in def_html
    assert 'data-nav-layout="tree"' in def_html

    # Top-level doxtr_navigation_expand overrides brand SOLARIZED_HTML_OPTIONS + navigation_layout="split" works
    out_split = _build("split", 'doxtr_navigation_expand = "all"\ndoxtr_navigation_layout = "split"\n')
    split_eco = (out_split / "eco" / "index.html").read_text(encoding="utf-8")
    assert 'data-nav-expand="all"' in split_eco
    assert 'data-nav-layout="split"' in split_eco
    assert "doxtr-split-nav" in split_eco

