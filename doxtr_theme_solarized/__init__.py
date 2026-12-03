"""
Doxtr Brand Theme — Solarized (Ethan Schoonover's ``altercation/solarized``).

Verifies clean separation between color schemes/fonts/branding and layout/renderer
packages by configuring the Aubergine HTML, EPUB, and PDF renderers strictly
through :class:`~doxtr_theme_core.ThemeSpec` and theme defaults without redefining
boxes, spacing, or document geometry.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from doxtr_theme_core import (
    BrandConfig,
    ColorPalette,
    FontSpec,
    ThemeSpec,
    register_brand_theme,
    register_renderer,
    setup_brand_theme,
)

__version__ = "0.1.2"

PACKAGE_DIR = Path(__file__).resolve().parent
ASSETS_DIR = PACKAGE_DIR / "assets"
FONTS_DIR = PACKAGE_DIR / "fonts"

# ---------------------------------------------------------------------------
# Official 16-color Solarized Palette (https://github.com/altercation/solarized)
# ---------------------------------------------------------------------------
# Monotone background / content tones
SOLARIZED_BASE03 = "#002B36"
SOLARIZED_BASE02 = "#073642"
SOLARIZED_BASE01 = "#586E75"
SOLARIZED_BASE00 = "#657B83"
SOLARIZED_BASE0 = "#839496"
SOLARIZED_BASE1 = "#93A1A1"
SOLARIZED_BASE2 = "#EEE8D5"
SOLARIZED_BASE3 = "#FDF6E3"

# Accent tones (shared identically across light and dark modes by design)
SOLARIZED_YELLOW = "#B58900"
SOLARIZED_ORANGE = "#CB4B16"
SOLARIZED_RED = "#DC322F"
SOLARIZED_MAGENTA = "#D33682"
SOLARIZED_VIOLET = "#6C71C4"
SOLARIZED_BLUE = "#268BD2"
SOLARIZED_CYAN = "#2AA198"
SOLARIZED_GREEN = "#859900"

SOLARIZED_SWATCHES: dict[str, str] = {
    "base03": SOLARIZED_BASE03,
    "base02": SOLARIZED_BASE02,
    "base01": SOLARIZED_BASE01,
    "base00": SOLARIZED_BASE00,
    "base0": SOLARIZED_BASE0,
    "base1": SOLARIZED_BASE1,
    "base2": SOLARIZED_BASE2,
    "base3": SOLARIZED_BASE3,
    "yellow": SOLARIZED_YELLOW,
    "orange": SOLARIZED_ORANGE,
    "red": SOLARIZED_RED,
    "magenta": SOLARIZED_MAGENTA,
    "violet": SOLARIZED_VIOLET,
    "blue": SOLARIZED_BLUE,
    "cyan": SOLARIZED_CYAN,
    "green": SOLARIZED_GREEN,
}

SOLARIZED_LIGHT_PALETTE = ColorPalette(
    primary=SOLARIZED_BLUE,
    secondary=SOLARIZED_CYAN,
    info=SOLARIZED_VIOLET,
    success=SOLARIZED_GREEN,
    warning=SOLARIZED_YELLOW,
    danger=SOLARIZED_RED,
    page=SOLARIZED_BASE3,
    text=SOLARIZED_BASE00,
    text_muted=SOLARIZED_BASE01,
    surface=SOLARIZED_BASE2,
    surface_alt=SOLARIZED_BASE3,
    border=SOLARIZED_BASE1,
    accent=SOLARIZED_ORANGE,
    extra={
        "link": SOLARIZED_BLUE,
        "code_bg": SOLARIZED_BASE2,
        "code_fg": SOLARIZED_BASE01,
        **SOLARIZED_SWATCHES,
    },
)

SOLARIZED_DARK_PALETTE = ColorPalette(
    primary=SOLARIZED_BLUE,
    secondary=SOLARIZED_CYAN,
    info=SOLARIZED_VIOLET,
    success=SOLARIZED_GREEN,
    warning=SOLARIZED_YELLOW,
    danger=SOLARIZED_RED,
    page=SOLARIZED_BASE03,
    text=SOLARIZED_BASE0,
    text_muted=SOLARIZED_BASE1,
    surface=SOLARIZED_BASE02,
    surface_alt=SOLARIZED_BASE03,
    border=SOLARIZED_BASE01,
    accent=SOLARIZED_ORANGE,
    extra={
        "link": SOLARIZED_BLUE,
        "code_bg": SOLARIZED_BASE02,
        "code_fg": SOLARIZED_BASE1,
        **SOLARIZED_SWATCHES,
    },
)

SOLARIZED_FONTS = FontSpec(
    main_font="IBM Plex Serif",
    main_font_options="Ligatures=TeX",
    sans_font="IBM Plex Sans Condensed",
    sans_font_options="Scale=MatchLowercase",
    mono_font="IBM Plex Mono",
    mono_font_options="Scale=MatchLowercase",
    main_font_size="11pt",
    css_body_stack="'IBM Plex Serif', Georgia, serif",
    css_heading_stack="'IBM Plex Sans Condensed', 'IBM Plex Sans', system-ui, sans-serif",
    css_mono_stack="'IBM Plex Mono', ui-monospace, 'Cascadia Mono', monospace",
    fonts_dirs=(str(FONTS_DIR),),
    registered_families={
        "IBM Plex Serif": {
            "dir": str(FONTS_DIR),
            "upright": "IBMPlexSerif-Regular.ttf",
            "bold": "IBMPlexSerif-Bold.ttf",
            "italic": "IBMPlexSerif-Italic.ttf",
            "bold_italic": "IBMPlexSerif-BoldItalic.ttf",
            "options": "Ligatures=TeX",
        },
        "IBM Plex Sans Condensed": {
            "dir": str(FONTS_DIR),
            "upright": "IBMPlexSansCondensed-Regular.ttf",
            "bold": "IBMPlexSansCondensed-Bold.ttf",
            "italic": "IBMPlexSansCondensed-Italic.ttf",
            "bold_italic": "IBMPlexSansCondensed-BoldItalic.ttf",
            "options": "Scale=MatchLowercase",
        },
        "IBM Plex Mono": {
            "dir": str(FONTS_DIR),
            "upright": "IBMPlexMono-Regular.ttf",
            "bold": "IBMPlexMono-Bold.ttf",
            "italic": "IBMPlexMono-Italic.ttf",
            "bold_italic": "IBMPlexMono-BoldItalic.ttf",
            "options": "Scale=MatchLowercase",
        },
    },
    heading_fonts={
        "part": "IBM Plex Sans Condensed",
        "chapter": "IBM Plex Sans Condensed",
        "section": "IBM Plex Sans Condensed",
        "subsection": "IBM Plex Sans Condensed",
        "subsubsection": "IBM Plex Serif",
    },
)

SOLARIZED_BRANDING = BrandConfig(
    name="solarized",
    display_name="Doxtr Solarized",
    short_name="Solarized",
    logo_light=str(ASSETS_DIR / "solarized_logo_light.png"),
    logo_dark=str(ASSETS_DIR / "solarized_logo_dark.png"),
    favicon=str(ASSETS_DIR / "solarized_favicon.png"),
    tagline="Precision colors for machines and people",
    footer_text="Solarized Light & Dark color scheme on Aubergine layout.",
    repository_url="https://github.com/doxtr/doxtr-theme-solarized",
)

# ---------------------------------------------------------------------------
# Output Renderer Configurations (Aubergine HTML / EPUB / PDF + Swift tokens)
# ---------------------------------------------------------------------------
SOLARIZED_HTML_OPTIONS: dict[str, Any] = {
    "show_prev_next": True,
    "show_toc": True,
    "show_nav": True,
    "navigation_depth": 4,
    "navigation_expand": "current_subtree",
    "color_scheme_toggle": True,
    "show_full_width_toggle": True,
    "show_sidebar_toggles": True,
    "show_search_button": True,
    "search_shortcut": "k",
    "skip_link_label": "Skip to Solarized content",
    "repo_url": SOLARIZED_BRANDING.repository_url,
    "brand_name": SOLARIZED_BRANDING.display_name,
    "short_name": SOLARIZED_BRANDING.short_name,
    "logo": SOLARIZED_BRANDING.logo_light,
    "logo_light": SOLARIZED_BRANDING.logo_light,
    "logo_dark": SOLARIZED_BRANDING.logo_dark,
    "logo_alt": "Solarized geometric sun emblem",
    "tagline": SOLARIZED_BRANDING.tagline,
    "announcement_banner": "Solarized Light & Dark color scheme on Aubergine HTML layout",
    "header_links": [
        {"label": "Solarized Spec", "url": "https://ethanschoonover.com/solarized/"},
        {"label": "Doxtr", "url": SOLARIZED_BRANDING.repository_url},
    ],
}

SOLARIZED_EPUB_OPTIONS: dict[str, Any] = {
    "embed_fonts": True,
    "auto_cover": True,
    "dark_images": True,
    "image_brightness_threshold": 0.62,
    "cover_style": {
        "background_color": SOLARIZED_BASE03,
        "surface_color": SOLARIZED_BASE02,
        "accent_color": SOLARIZED_ORANGE,
        "title_color": SOLARIZED_BASE3,
        "muted_color": SOLARIZED_BASE1,
        "subtitle": SOLARIZED_BRANDING.tagline,
    },
}


def _solarized_admon(bg_token: str, icon_bg_expr: str | None = None) -> dict[str, str]:
    """Build color/font-only admonition overrides backed by Solarized tokens."""
    icon_bg = icon_bg_expr or f"dd:{bg_token}:darken:20"
    return {
        "title_background_color": f"dd:{bg_token}",
        "title_icon_box_background_color": icon_bg,
        "title_font_color": f"dd:{bg_token}:contrast:fg:page",
        "title_icon_color": "dd:this:title_icon_box_background_color:contrast:fg:page",
        "title_font": "IBM Plex Sans Condensed",
        "content_background_color": "dd:surface",
        "content_background_color_nested": "dd:surface_alt",
        "content_font_color": "dd:text",
        "content_font": "IBM Plex Serif",
    }


def _solarized_need_variant(token: str) -> dict[str, str]:
    """Build color/font-only need overrides backed by Solarized tokens."""
    return {
        "title_background_color": f"dd:{token}",
        "title_font_color": f"dd:{token}:contrast:fg:page",
        "title_color": f"dd:{token}:contrast:fg:page",
        "title_icon_color": f"dd:{token}:contrast:fg:page",
        "title_font": "IBM Plex Sans Condensed",
        "segmentation_color": f"dd:{token}",
        "metadata_background_color": "dd:surface",
        "metadata_key_color": f"dd:{token}",
        "metadata_key_font": "IBM Plex Sans Condensed",
        "metadata_font_color": "dd:text_muted",
        "metadata_font": "IBM Plex Sans Condensed",
        "content_background_color": "dd:page",
        "content_font_color": "dd:text",
        "content_font": "IBM Plex Serif",
    }


# Strictly colors, fonts, and branding — Aubergine supplies all box geometry & layout.
SOLARIZED_PDF_DEFAULTS: dict[str, Any] = {
    "semantic_palette": {
        **SOLARIZED_LIGHT_PALETTE.to_semantic_dict(),
        "dark": SOLARIZED_DARK_PALETTE.to_semantic_dict(),
    },
    "globals": {
        "light": {
            "main_font": SOLARIZED_FONTS.main_font,
            "main_font_options": SOLARIZED_FONTS.main_font_options,
            "sans_font": SOLARIZED_FONTS.sans_font,
            "sans_font_options": SOLARIZED_FONTS.sans_font_options,
            "mono_font": SOLARIZED_FONTS.mono_font,
            "mono_font_options": SOLARIZED_FONTS.mono_font_options,
            "main_font_size": SOLARIZED_FONTS.main_font_size,
            "footer_logo": SOLARIZED_BRANDING.logo_light,
            "wcag_level": 4.5,
        },
        "dark": {
            "footer_logo": SOLARIZED_BRANDING.logo_dark,
            "wcag_level": 4.5,
        },
    },
    "title_page": {
        "page_color": "dd:base02",
        "title_font": "IBM Plex Sans Condensed",
        "title_color": "dd:base3",
        "subtitle_font": "IBM Plex Sans Condensed",
        "subtitle_color": "dd:orange",
        "author_font": "IBM Plex Serif",
        "author_color": "dd:base2",
        "date_font": "IBM Plex Serif",
        "date_color": "dd:base1",
        "release_version_font": "IBM Plex Mono",
        "release_version_color": "dd:cyan",
    },
    "headings": {
        "chapter": {
            "font": "IBM Plex Sans Condensed",
            "color": "dd:primary",
            "line_color": "dd:orange",
            "number_font": "IBM Plex Sans Condensed",
            "number_color": "dd:primary",
        },
        "section": {
            "font": "IBM Plex Sans Condensed",
            "color": "dd:secondary",
            "number_font": "IBM Plex Sans Condensed",
            "number_color": "dd:secondary",
        },
        "subsection": {
            "font": "IBM Plex Sans Condensed",
            "color": "dd:primary",
            "number_font": "IBM Plex Sans Condensed",
            "number_color": "dd:primary",
        },
        "subsubsection": {
            "font": "IBM Plex Serif",
            "color": "dd:text_muted",
            "number_font": "IBM Plex Serif",
            "number_color": "dd:text_muted",
        },
    },
    "parts": {
        "font": "IBM Plex Sans Condensed",
        "color": "dd:primary",
        "number_font": "IBM Plex Sans Condensed",
        "number_color": "dd:accent",
        "number_part_font": "IBM Plex Sans Condensed",
        "number_part_color": "dd:text_muted",
        "number_number_font": "IBM Plex Sans Condensed",
        "number_number_color": "dd:accent",
    },
    "epigraphs": {
        "font": "IBM Plex Serif",
        "color": "dd:text_muted",
        "author_font": "IBM Plex Sans Condensed",
        "author_color": "dd:primary",
    },
    "draft": {
        "color": "dd:border",
        "font": "IBM Plex Sans Condensed",
    },
    "admonitions": {
        "generic": _solarized_admon("primary", "dd:primary:darken:25"),
        "note": _solarized_admon("info"),
        "tip": _solarized_admon("success"),
        "hint": _solarized_admon("cyan"),
        "important": _solarized_admon("primary"),
        "warning": _solarized_admon("warning"),
        "caution": _solarized_admon("orange"),
        "danger": _solarized_admon("danger"),
        "error": _solarized_admon("red", "dd:red:darken:25"),
        "attention": _solarized_admon("magenta"),
        "seealso": _solarized_admon("secondary"),
    },
    "tables": {
        "generic": {
            "title_background_fade_mask_color": "dd:page",
            "header_background_color": "dd:primary",
            "header_font_color": "dd:primary:contrast:fg:page",
            "header_font": "IBM Plex Sans Condensed",
            "row_color_odd": "dd:surface",
            "row_color_even": "dd:page",
            "title_background_color": "dd:primary",
            "title_font_color": "dd:primary:contrast:fg:page",
            "title_font": "IBM Plex Sans Condensed",
        },
    },
    "figures": {
        "generic": {
            "caption_background_color": "dd:surface",
            "caption_font_color": "dd:primary",
            "caption_font": "IBM Plex Sans Condensed",
        },
    },
    "code": {
        "generic": {
            "title_background_color": "dd:surface",
            "title_font_color": "dd:orange",
            "title_font": "IBM Plex Sans Condensed",
            "icon_color": "dd:orange",
            "content_background_color": "dd:code_bg",
            "content_font_color": "dd:code_fg",
            "content_font": "IBM Plex Mono",
            "border_color": "dd:border",
        },
        "bash": {
            "title_background_color": "dd:surface",
            "title_font_color": "dd:green",
            "icon_color": "dd:green",
            "border_color": "dd:border",
        },
        "sh": {
            "title_background_color": "dd:surface",
            "title_font_color": "dd:green",
            "icon_color": "dd:green",
            "border_color": "dd:border",
        },
        "python": {
            "title_background_color": "dd:blue",
            "title_font_color": "dd:blue:contrast:fg:page",
            "icon_color": "dd:blue:contrast:fg:page",
            "border_color": "dd:blue",
        },
    },
    "containers": {
        "default": {
            "title_font": "IBM Plex Sans Condensed",
            "title_color": "dd:blue",
            "title_font_color": "dd:blue:contrast:fg:page",
            "title_icon_color": "dd:blue:contrast:fg:page",
            "content_font": "IBM Plex Serif",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
        },
        "typewriter": {
            "title_font": "IBM Plex Mono",
            "title_color": "dd:surface_alt",
            "title_font_color": "dd:text",
            "title_icon_color": "dd:orange",
            "content_font": "IBM Plex Mono",
            "content_font_color": "dd:text",
            "content_background_color": "dd:page",
        },
        "highlight-section": {
            "title_font": "IBM Plex Sans Condensed",
            "title_color": "dd:blue",
            "title_font_color": "dd:blue:contrast:fg:page",
            "title_icon_color": "dd:yellow",
            "content_font": "IBM Plex Serif",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface_alt",
        },
        "alice": {
            "title_font": "IBM Plex Sans Condensed",
            "title_color": "dd:blue",
            "title_font_color": "dd:blue:contrast:fg:page",
            "title_icon_color": "dd:yellow",
            "content_font": "IBM Plex Serif",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
        },
        "bob": {
            "title_font": "IBM Plex Sans Condensed",
            "title_color": "dd:cyan",
            "title_font_color": "dd:cyan:contrast:fg:page",
            "title_icon_color": "dd:orange",
            "content_font": "IBM Plex Serif",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface_alt",
        },
        "folder": {
            "title_font": "IBM Plex Sans Condensed",
            "title_color": "dd:blue",
            "title_font_color": "dd:cyan:contrast:fg:page",
            "title_background_color": "dd:cyan",
            "content_font": "IBM Plex Serif",
            "content_font_color": "dd:text",
            "content_background_color": "dd:surface",
            "shadow_color": "dd:border",
        },
    },
    "needs": {
        "generic": _solarized_need_variant("blue"),
        "req": _solarized_need_variant("cyan"),
        "spec": _solarized_need_variant("violet"),
        "decision": _solarized_need_variant("green"),
        "risk": _solarized_need_variant("red"),
    },
    "sidebar": {
        "border_color": "dd:blue",
        "title_font": "IBM Plex Sans Condensed",
        "title_background_color": "dd:blue",
        "title_font_color": "dd:blue:contrast:fg:page",
        "title_icon_color": "dd:yellow",
        "subtitle_font": "IBM Plex Sans Condensed",
        "subtitle_font_color": "dd:cyan",
        "content_font": "IBM Plex Serif",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "highlights": {
        "title_font": "IBM Plex Sans Condensed",
        "title_font_color": "dd:blue",
        "border_color": "dd:orange",
        "content_font": "IBM Plex Serif",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "todo": {
        "title_font": "IBM Plex Sans Condensed",
        "title_font_color": "dd:orange:contrast:fg:page",
        "title_background_color": "dd:orange",
        "content_font": "IBM Plex Serif",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "topic": {
        "title_font": "IBM Plex Sans Condensed",
        "title_font_color": "dd:blue:contrast:fg:page",
        "title_icon_color": "dd:yellow",
        "title_background_color": "dd:blue",
        "border_color": "dd:border",
        "bottom_frame_color": "dd:blue",
        "cutaway_fill_color": "dd:page",
        "content_font": "IBM Plex Serif",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "contents": {
        "title_font": "IBM Plex Sans Condensed",
        "title_font_color": "dd:blue:contrast:fg:page",
        "title_icon_color": "dd:yellow",
        "title_background_color": "dd:blue",
        "border_color": "dd:border",
        "bottom_frame_color": "dd:blue",
        "cutaway_fill_color": "dd:page",
        "content_font": "IBM Plex Serif",
        "content_font_color": "dd:text",
        "content_background_color": "dd:surface",
    },
    "toc": {
        "title_font": "IBM Plex Sans Condensed",
        "title_color": "dd:primary",
        "chapter_font": "IBM Plex Sans Condensed",
        "chapter_color": "dd:primary",
        "section_font": "IBM Plex Serif",
        "section_color": "dd:secondary",
        "subsection_font": "IBM Plex Serif",
        "subsection_color": "dd:text_muted",
        "dot_leader_color": "dd:border",
        "page_number_font": "IBM Plex Mono",
        "page_number_color": "dd:accent",
    },
    "bibliography": {
        "title_font": "IBM Plex Sans Condensed",
        "title_color": "dd:primary",
        "entry_font": "IBM Plex Serif",
        "entry_color": "dd:text",
        "label_color": "dd:blue",
        "label_font": "IBM Plex Mono",
    },
    "index": {
        "title_font": "IBM Plex Sans Condensed",
        "title_color": "dd:primary",
        "entry_font": "IBM Plex Serif",
        "subentry_font": "IBM Plex Serif",
        "letter_group_font": "IBM Plex Sans Condensed",
        "letter_group_color": "dd:orange",
    },
    "glossary": {
        "term_font": "IBM Plex Sans Condensed",
        "term_color": "dd:primary",
        "definition_font": "IBM Plex Serif",
        "definition_color": "dd:text",
    },
    "links": {
        "inner_color": "dd:link",
        "outer_color": "dd:cyan",
    },
}

SOLARIZED_SWIFT_OPTIONS: dict[str, Any] = {
    "accent_color": SOLARIZED_BLUE,
    "secondary_accent": SOLARIZED_ORANGE,
    "background_light": SOLARIZED_BASE3,
    "background_dark": SOLARIZED_BASE03,
    "surface_light": SOLARIZED_BASE2,
    "surface_dark": SOLARIZED_BASE02,
    "text_light": SOLARIZED_BASE00,
    "text_dark": SOLARIZED_BASE0,
    "font_body": SOLARIZED_FONTS.main_font,
    "font_heading": SOLARIZED_FONTS.sans_font,
    "font_mono": SOLARIZED_FONTS.mono_font,
}

SOLARIZED_AI_GUIDANCE = (
    "Doxtr Solarized uses Ethan Schoonover's exact 16-color Solarized palette: "
    f"Light mode anchors on base3 ({SOLARIZED_BASE3}) / base2 ({SOLARIZED_BASE2}) "
    f"with base00/base01 typography; Dark mode anchors on base03 ({SOLARIZED_BASE03}) / "
    f"base02 ({SOLARIZED_BASE02}) with base0/base1 typography. "
    f"Accents use blue ({SOLARIZED_BLUE}), cyan ({SOLARIZED_CYAN}), "
    f"violet ({SOLARIZED_VIOLET}), green ({SOLARIZED_GREEN}), yellow ({SOLARIZED_YELLOW}), "
    f"orange ({SOLARIZED_ORANGE}), red ({SOLARIZED_RED}), and magenta ({SOLARIZED_MAGENTA}), "
    "enforced to WCAG AA (>= 4.5:1) against page and surface backgrounds with "
    "IBM Plex Serif, IBM Plex Sans Condensed, and IBM Plex Mono typography."
)

SOLARIZED_THEME_SPEC = ThemeSpec(
    name="solarized",
    light=SOLARIZED_LIGHT_PALETTE,
    dark=SOLARIZED_DARK_PALETTE,
    fonts=SOLARIZED_FONTS,
    branding=SOLARIZED_BRANDING,
    dark_strategy="auto",
    wcag_level=4.5,
    ai_guidance=SOLARIZED_AI_GUIDANCE,
    html_options=SOLARIZED_HTML_OPTIONS,
    pdf_defaults=SOLARIZED_PDF_DEFAULTS,
    epub_options=SOLARIZED_EPUB_OPTIONS,
    swift_options=SOLARIZED_SWIFT_OPTIONS,
    pygments_style="solarized-light",
    pygments_dark_style="solarized-dark",
)

register_brand_theme(SOLARIZED_THEME_SPEC)
register_renderer(
    "html",
    "solarized",
    "doxtr_html_theme_aubergine",
    html_theme_name="doxtr_aubergine",
)
register_renderer(
    "epub",
    "solarized",
    "doxtr_epub_theme_aubergine",
    html_theme_name="doxtr_epub_aubergine",
)
register_renderer(
    "pdf",
    "solarized",
    "doxtr_pdf_theme_aubergine",
)


def setup(app: Any) -> dict[str, Any]:
    """Sphinx extension entry point orchestrating Solarized across Aubergine renderers."""
    setup_brand_theme(app, "solarized")
    return {
        "version": __version__,
        "parallel_read_safe": True,
        "parallel_write_safe": True,
    }


__all__ = [
    "__version__",
    "PACKAGE_DIR",
    "ASSETS_DIR",
    "FONTS_DIR",
    "SOLARIZED_BASE03",
    "SOLARIZED_BASE02",
    "SOLARIZED_BASE01",
    "SOLARIZED_BASE00",
    "SOLARIZED_BASE0",
    "SOLARIZED_BASE1",
    "SOLARIZED_BASE2",
    "SOLARIZED_BASE3",
    "SOLARIZED_YELLOW",
    "SOLARIZED_ORANGE",
    "SOLARIZED_RED",
    "SOLARIZED_MAGENTA",
    "SOLARIZED_VIOLET",
    "SOLARIZED_BLUE",
    "SOLARIZED_CYAN",
    "SOLARIZED_GREEN",
    "SOLARIZED_SWATCHES",
    "SOLARIZED_LIGHT_PALETTE",
    "SOLARIZED_DARK_PALETTE",
    "SOLARIZED_FONTS",
    "SOLARIZED_BRANDING",
    "SOLARIZED_HTML_OPTIONS",
    "SOLARIZED_EPUB_OPTIONS",
    "SOLARIZED_PDF_DEFAULTS",
    "SOLARIZED_SWIFT_OPTIONS",
    "SOLARIZED_AI_GUIDANCE",
    "SOLARIZED_THEME_SPEC",
    "setup",
]
