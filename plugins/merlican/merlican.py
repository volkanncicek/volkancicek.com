from pathlib import Path

from pelican import signals

# Pinned so a compromised or breaking upstream release cannot reach readers, and guarded with a subresource integrity hash so the CDN cannot serve anything else. To upgrade: bump the version, fetch the file, and recompute the hash with
#   openssl dgst -sha384 -binary mermaid.min.js | openssl base64 -A
MERMAID_VERSION = "11.16.0"
MERMAID_SRI = "sha384-T/0lMUdJpd2S1ZHtRiofG3htU3xPCrFVeAQ1UUE2TJwlEJSV5NUwn30kP28n238E"

MARKER = '<pre class="mermaid">'
CLOSING_BODY = "</body>"


def register():
    signals.content_written.connect(add_mermaid_script)


# Not deferred: the tags sit just before </body>, so they do not block first render, and `defer` measured no better.
def _script_tags(siteurl):
    return (
        f'<script src="https://cdn.jsdelivr.net/npm/mermaid@{MERMAID_VERSION}/dist/mermaid.min.js"'
        f' integrity="{MERMAID_SRI}" crossorigin="anonymous"></script>\n'
        f'<script src="{siteurl}/theme/js/mermaid-init.js"></script>\n'
    )


def add_mermaid_script(path, context):
    page = Path(path)
    content = page.read_text(encoding="utf-8")
    if MARKER in content:
        tags = _script_tags(context["SITEURL"])
        content = content.replace(CLOSING_BODY, tags + CLOSING_BODY, 1)
        page.write_text(content, encoding="utf-8")
