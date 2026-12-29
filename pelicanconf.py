from datetime import datetime
from zoneinfo import ZoneInfo

AUTHOR = "Volkan Çiçek"
SITENAME = "Volkan Çiçek"
SITEURL = ""
JOB_TITLE = "Senior AI Engineer & Data Scientist"
SITE_DESCRIPTION = f"{AUTHOR} is a {JOB_TITLE} in Istanbul. Notes on LLM systems in production, AI agents and self-hosted inference."

PATH = "content"
OUTPUT_PATH = "output/"
THEME = "./theme"

PAGE_PATHS = ["pages"]
ARTICLE_PATHS = ["posts"]

TIMEZONE = "Europe/Istanbul"
DEFAULT_LANG = "en"
CURRENT_YEAR = datetime.now(ZoneInfo(TIMEZONE)).year

EMAIL = "volkanciicek@gmail.com"

INTRO_TEXT = f"{JOB_TITLE} at Logo Yazılım. I build AI agents and LLM systems and run them in production: an assistant that answers customers' questions from their own ERP data, the GPU platform my colleagues code with, and agents for teams outside engineering. On the data science side, I work on forecasting and anomaly detection. I write here about what I learn along the way."

STATIC_PATHS = ["images", "extra"]
EXTRA_PATH_METADATA = {
    "extra/cv.pdf": {"path": "cv.pdf"},
    "extra/robots.txt": {"path": "robots.txt"},
    "extra/_headers": {"path": "_headers"},
    "extra/_redirects": {"path": "_redirects"},
    "extra/favicon.ico": {"path": "favicon.ico"},
    "extra/favicon-16x16.png": {"path": "favicon-16x16.png"},
    "extra/favicon-32x32.png": {"path": "favicon-32x32.png"},
    "extra/apple-touch-icon.png": {"path": "apple-touch-icon.png"},
    "extra/og-image.png": {"path": "og-image.png"},
}

# Projects page. Entry schema, status vocabulary and ordering rule: see STANDARDS.md.
PROJECTS = (
    {
        "name": "Voice Dub Studio",
        "description": "AI-powered voice dubbing and translation platform for video content.",
        "url": "https://voicedubstudio.com",
        "status": "active",
    },
    {
        "name": "keyexec",
        "description": "Keeps MCP server tokens in the OS credential store and injects them only at launch, so they never sit in a config file in plaintext.",
        "url": "https://github.com/volkanncicek/keyexec",
        "status": "active",
    },
    {
        "name": "claude-code-workspaces",
        "description": "Save, restore and manage Claude Code sessions as named workspaces. Windows Terminal native.",
        "url": "https://github.com/volkanncicek/claude-code-workspaces",
        "status": "active",
    },
    {
        "name": "git-relay",
        "description": "Two-way git sync for a server that cannot reach your git remote, relayed through your workstation. Plain git over SSH, with no rsync and no agent to install.",
        "url": "https://github.com/volkanncicek/git-relay",
        "status": "active",
    },
    {
        "name": "xiaomi-lightbar",
        "description": "ESPHome light component for the Xiaomi monitor light bar (MJGJD01YL) over an nRF24 radio.",
        "url": "https://github.com/volkanncicek/xiaomi-lightbar",
        "status": "active",
    },
)

# URL settings — extensionless URLs, .html save paths (Cloudflare Pages serves both). Internal links / canonical / sitemap use the URL form that returns 200 directly, avoiding the 308 redirect Cloudflare Pages applies to *.html requests.
ARTICLE_URL = "blog/{slug}"
ARTICLE_SAVE_AS = "blog/{slug}.html"
# Without these two, Pelican adds the language to the URL of every post whose `Lang` is not DEFAULT_LANG.
ARTICLE_LANG_URL = ARTICLE_URL
ARTICLE_LANG_SAVE_AS = ARTICLE_SAVE_AS
PAGE_URL = "pages/{slug}"
PAGE_SAVE_AS = "pages/{slug}.html"

# Tag and category pages use extensionless URLs like the articles, so a click on a pill does not go through Cloudflare's 308 redirect. head.html marks them `noindex` and SITEMAP leaves them out while they hold too few posts; BACKLOG.md says when that ends.
CATEGORY_URL = "category/{slug}"
CATEGORY_SAVE_AS = "category/{slug}.html"
TAG_URL = "tag/{slug}"
TAG_SAVE_AS = "tag/{slug}.html"
AUTHOR_SAVE_AS = ""

# Direct templates — archives kept as the single navigable index; categories/tags cloud pages dropped (they link to the now-disabled per-item pages).
DIRECT_TEMPLATES = ["index", "archives", "projects"]
ARCHIVES_URL = "archives"
ARCHIVES_SAVE_AS = "archives.html"
PROJECTS_URL = "projects"
PROJECTS_SAVE_AS = "projects.html"

# Templates rendered straight to a page of their own
TEMPLATE_PAGES = {
    "404.html": "404.html",
}

# Feeds are off in development; publishconf.py turns the Atom ones on
FEED_ALL_ATOM = None
CATEGORY_FEED_ATOM = None
TRANSLATION_FEED_ATOM = None
AUTHOR_FEED_ATOM = None
AUTHOR_FEED_RSS = None

# Social profiles linked from the footer and the JSON-LD
SOCIAL = (
    ("GitHub", "https://github.com/volkanncicek"),
    ("LinkedIn", "https://linkedin.com/in/volkanncicek"),
    ("X", "https://x.com/volkanncicek"),
)

# Twitter username for meta tags (without @)
TWITTER_USERNAME = "volkanncicek"

# Open Graph locale (e.g. "en_US", "tr_TR")
OG_LOCALE = "en_US"

# Search engine verification: only the string inside content="..."
# Google Search Console → Settings → Ownership verification → HTML tag
GOOGLE_SITE_VERIFICATION = ""
# Bing Webmaster Tools → Site → Verify Ownership → Meta tag
BING_SITE_VERIFICATION = ""

DEFAULT_PAGINATION = 10

# Document-relative URLs, so the local build works from any address
RELATIVE_URLS = True

PLUGIN_PATHS = ["plugins"]
PLUGINS = [
    "sitemap",
    "neighbors",
    "series",
    "image_process",
    "plugins.llms",
    "plugins.merlican",
]

# Image derivatives. Source images stay untouched in content/images/<slug>/; the variants below are generated into output/images/<slug>/derivatives/<transform>/. See STANDARDS.md for which transform to put on which image.
#
# "article" feeds the body of a post. The prose column is 672px wide, so 672w covers 1x and 1344w covers 2x displays; WebP because every browser that matters reads it. "og" feeds the social preview, and deliberately stays JPEG: several social scrapers still do not decode WebP.
IMAGE_PROCESS = {
    "article": {
        "type": "responsive-image",
        "output-format": "webp",
        "sizes": "(min-width: 720px) 672px, 100vw",
        "srcset": [
            ("672w", ["scale_in 672 672 False"]),
            ("1344w", ["scale_in 1344 1344 False"]),
        ],
        "default": "672w",
    },
    "og": {
        "type": "image",
        "output-format": "jpeg",
        "ops": ["scale_in 1200 1200 False"],
    },
}

# Rewrite the `Image:` frontmatter field to its processed derivative, so the og:image and twitter:image tags in head.html point at the smaller file.
IMAGE_PROCESS_METADATA = {"image": "og"}

MARKDOWN = {
    "extension_configs": {
        "markdown.extensions.codehilite": {"css_class": "highlight"},
        "markdown.extensions.extra": {},
        "plugins.merlican.mermaid_markdown": {},
    },
    "output_format": "html5",
}

# Typography enhancements (smart quotes, etc.)
TYPOGRIFY = True

GOAT_COUNTER = "volkancicek"

# Sitemap settings — keep only content URLs (homepage, about page, blog posts). Plugin matches `exclude` regex against path-relative URLs (no leading slash for direct templates) and against obj.url for articles/pages. Nav-only index pages (archives, projects) are reached via internal links from every page — they don't need to be in the sitemap.
SITEMAP = {
    "format": "xml",
    "priorities": {"articles": 0.7, "indexes": 0.5, "pages": 0.8},
    "changefreqs": {"articles": "monthly", "indexes": "daily", "pages": "monthly"},
    "exclude": [
        r"^404\.html$",
        r"^archives\.html$",
        r"^projects\.html$",
        r"^author/",
        r"^tag/",
        r"^category/",
    ],
}
