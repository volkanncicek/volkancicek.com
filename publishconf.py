# Production settings: only used when named explicitly with `-s publishconf.py`.

import os
import sys

sys.path.append(os.curdir)
from pelicanconf import *  # noqa: F403

# If your site is available via HTTPS, make sure SITEURL begins with https://
SITEURL = "https://volkancicek.com"
# A preview deployment has to load its own files: the CSP in `_headers` allows only the page's own origin.
if os.environ.get("CF_PAGES_BRANCH", "main") != "main":
    SITEURL = os.environ["CF_PAGES_URL"]
RELATIVE_URLS = False

FEED_ALL_ATOM = "feeds/all.atom.xml"
CATEGORY_FEED_ATOM = "feeds/{slug}.atom.xml"

DELETE_OUTPUT_DIRECTORY = True

# Following items are often useful when publishing

# DISQUS_SITENAME = ""
# GOOGLE_ANALYTICS = ""
