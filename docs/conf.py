"""Sphinx configuration for Wojciech Rajtar's resume and portfolio site.

Two outputs come from the same sources:

* the HTML site (default build), and
* the resume PDF (build with ``-t pdf``), which renders only ``resume.md``
  as a single HTML page that WeasyPrint then turns into a PDF.
"""

from datetime import date

# -- Project information -----------------------------------------------------

project = "Wojciech Rajtar"
author = "Wojciech Rajtar"
copyright = f"{date.today().year}, Wojciech Rajtar"
release = "1.1.0"

SITE_URL = "https://wojtekrajtar.github.io/resume/"

# -- General configuration ---------------------------------------------------

extensions = [
    "myst_parser",
    "sphinx_design",
    "sphinx_copybutton",
    "sphinx_sitemap",
    "sphinxext.opengraph",
]

PDF_BUILD = tags.has("pdf")  # noqa: F821  (``tags`` is injected by Sphinx)

if not PDF_BUILD:
    # Markdown copies of every page plus llms.txt, for AI agents and tools.
    extensions.append("sphinx_llm.txt")

# The Markdown export can't render page metadata or sphinx-design card titles.
# Both are cosmetic for llms.txt, so don't let them fail the strict build.
llms_txt_suppress_unknown_node_warnings = ["meta", "PassthroughTextElement"]
llms_txt_description = (
    "Resume, case studies and portfolio of Wojciech Rajtar, a technical writer "
    "working with docs-as-code and agentic documentation workflows."
)

source_suffix = {".md": "markdown"}

myst_enable_extensions = [
    "attrs_block",
    "attrs_inline",
    "colon_fence",
    "deflist",
    "fieldlist",
    "smartquotes",
]
myst_heading_anchors = 3

exclude_patterns = [
    "_build",
    "**/_template.md",
]

if PDF_BUILD:
    # The PDF contains the resume only.
    root_doc = "resume"
    exclude_patterns += [
        "index.md",
        "changelog.md",
        "about-this-site.md",
        "how-i-work/**",
        "portfolio/**",
    ]
else:
    root_doc = "index"

# Variables available in pages as {{ name }}.
myst_substitutions = {
    "release": release,
}

# Fail-on-warning builds (-W) should not trip over external redirects.
nitpicky = False

# -- HTML output -------------------------------------------------------------

html_theme = "furo"
html_title = "Wojciech Rajtar · Technical Writer"
html_short_title = "Wojciech Rajtar"
html_baseurl = SITE_URL
html_static_path = ["_static"]
html_css_files = ["custom.css"]
html_extra_path = []
html_copy_source = False
html_show_sourcelink = False
html_last_updated_fmt = "%d %B %Y"

BRAND = "#c8186f"
BRAND_DARK = "#ff5ca8"

html_theme_options = {
    "source_repository": "https://github.com/wojtekrajtar/resume/",
    "source_branch": "main",
    "source_directory": "docs/",
    "light_css_variables": {
        "color-brand-primary": BRAND,
        "color-brand-content": BRAND,
        "font-stack": "Inter, system-ui, -apple-system, 'Segoe UI', sans-serif",
    },
    "dark_css_variables": {
        "color-brand-primary": BRAND_DARK,
        "color-brand-content": BRAND_DARK,
    },
    "footer_icons": [
        {
            "name": "GitHub",
            "url": "https://github.com/wojtekrajtar/resume",
            "html": (
                '<svg stroke="currentColor" fill="currentColor" stroke-width="0" '
                'viewBox="0 0 16 16" aria-hidden="true"><path fill-rule="evenodd" '
                'd="M8 0C3.58 0 0 3.58 0 8c0 3.54 2.29 6.53 5.47 7.59.4.07.55-.17'
                ".55-.38 0-.19-.01-.82-.01-1.49-2.01.37-2.53-.49-2.69-.94-.09-.23-"
                ".48-.94-.82-1.13-.28-.15-.68-.52-.01-.53.63-.01 1.08.58 1.23.82.72 "
                "1.21 1.87.87 2.33.66.07-.52.28-.87.51-1.07-1.78-.2-3.64-.89-3.64-"
                "3.95 0-.87.31-1.59.82-2.15-.08-.2-.36-1.02.08-2.12 0 0 .67-.21 2.2"
                ".82.64-.18 1.32-.27 2-.27.68 0 1.36.09 2 .27 1.53-1.04 2.2-.82 2.2"
                "-.82.44 1.1.16 1.92.08 2.12.51.56.82 1.27.82 2.15 0 3.07-1.87 3.75-"
                "3.65 3.95.29.25.54.73.54 1.48 0 1.07-.01 1.93-.01 2.2 0 .21.15.46"
                '.55.38A8.013 8.013 0 0016 8c0-4.42-3.58-8-8-8z"></path></svg>'
            ),
            "class": "",
        },
    ],
}

if PDF_BUILD:
    # A plain theme gives the print stylesheet full control of the layout.
    html_theme = "basic"
    html_theme_options = {}
    html_css_files = ["pdf.css"]
    html_sidebars = {"**": []}
    html_permalinks = False

# -- Sitemap and Open Graph --------------------------------------------------

sitemap_url_scheme = "{link}"
sitemap_excludes = ["search.html", "genindex.html"]

ogp_site_url = SITE_URL
ogp_site_name = "Wojciech Rajtar · Technical Writer"
ogp_description_length = 200
ogp_enable_meta_description = True

# -- Link check --------------------------------------------------------------

linkcheck_timeout = 20
linkcheck_retries = 2
linkcheck_anchors = False
linkcheck_ignore = [
    # LinkedIn blocks automated requests (HTTP 999).
    r"https://www\.linkedin\.com/.*",
    # The PDF is copied into the site after the HTML build (see `make site`).
    r"_static/Wojciech-Rajtar-CV\.pdf",
]
