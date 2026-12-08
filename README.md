# doxtr-theme-solarized

Solarized Light and Solarized Dark color-scheme brand package for the
[Doxtr](https://github.com/doxtr) documentation framework, built directly on
Ethan Schoonover's official 16-color
[Solarized](https://github.com/altercation/solarized) palette.

## Architecture & Separation Proof

`doxtr-theme-solarized` defines **only** the Solarized color palettes,
bundled IBM Plex typography (`IBM Plex Serif`, `IBM Plex Sans Condensed`,
`IBM Plex Mono`), brand assets, and layout options. It reuses the Atlas
structural layouts verbatim across all formats:

- HTML: `doxtr_html_layout_atlas` (`html_theme = "doxtr_atlas"`)
- EPUB: `doxtr_epub_layout_atlas` (`epub_theme = "doxtr_epub_atlas"`)
- PDF: `doxtr_pdf_layout_atlas`

## Quick Start

In your Sphinx `conf.py`:

```python
extensions = ["doxtr_theme_solarized"]
```

Light mode (`doxtr_color_scheme = "light"`), dark mode (`doxtr_color_scheme = "dark"`),
and adaptive `auto` mode switch seamlessly between Solarized Light (`#FDF6E3` / `#EEE8D5`)
and Solarized Dark (`#002B36` / `#073642`) across HTML, EPUB3, and LuaLaTeX PDF.

## Preview

Rendered from [doxamples](https://github.com/doxtr/doxamples) with its default Atlas layouts across HTML, EPUB3, and light/dark PDFs.

- **Live Browseable Showcase (HTML + Downloads):** https://doxtr.github.io/doxtr-theme-solarized/
  - Direct Downloads: [PDF Light](https://doxtr.github.io/doxtr-theme-solarized/_static/downloads/doxamples-light.pdf) · [PDF Dark](https://doxtr.github.io/doxtr-theme-solarized/_static/downloads/doxamples-dark.pdf) · [EPUB3 Adaptive](https://doxtr.github.io/doxtr-theme-solarized/_static/downloads/doxamples.epub) · [EPUB3 Light](https://doxtr.github.io/doxtr-theme-solarized/_static/downloads/doxamples-light.epub) · [EPUB3 Dark](https://doxtr.github.io/doxtr-theme-solarized/_static/downloads/doxamples-dark.epub)

| Light Mode | Dark Mode |
| --- | --- |
| ![Solarized HTML Light](previews/doxamples-solarized-html-light.png) | ![Solarized HTML Dark](previews/doxamples-solarized-html-dark.png) |
| ![Solarized EPUB Light](previews/doxamples-solarized-epub-light.png) | ![Solarized EPUB Dark](previews/doxamples-solarized-epub-dark.png) |

- **PDF (Light):** [`previews/doxamples-solarized-light.pdf`](previews/doxamples-solarized-light.pdf)
- **PDF (Dark):** [`previews/doxamples-solarized-dark.pdf`](previews/doxamples-solarized-dark.pdf)
- **EPUB3 (Auto light/dark):** [`previews/doxamples-solarized.epub`](previews/doxamples-solarized.epub)

