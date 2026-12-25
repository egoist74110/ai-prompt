#!/usr/bin/env python3
"""Extract the artifact page (iframe document) from a Chrome MHTML snapshot.

Usage: python3 -I extract_mhtml.py <in.mhtml> <out.html> [--text <out.txt>]

Chrome's Page.captureSnapshot (format=mhtml) includes cross-origin iframes. Claude artifacts render
inside `*.frame.claudeusercontent.com`; that part is the artifact's own document. Blink splits its
stylesheets into `cid:` parts, so they are inlined back to produce one standalone file.
Payloads are decoded as UTF-8 explicitly (the part carries no charset; the default guess garbles CJK).
Only stdlib is used; nothing is executed from the input.
"""
import email
import re
import sys
from email import policy

FRAME_HOST = "frame.claudeusercontent.com"


def extract(src: str):
    msg = email.message_from_bytes(open(src, "rb").read(), policy=policy.default)
    css, html = {}, None
    for part in msg.walk():
        loc = part.get("Content-Location") or ""
        ctype = part.get_content_type()
        if ctype == "text/css":
            css[loc] = part.get_payload(decode=True).decode("utf-8", "replace")
        elif ctype == "text/html" and FRAME_HOST in loc:
            html = part.get_payload(decode=True).decode("utf-8", "replace")
    if html is None:
        raise SystemExit("no artifact iframe document in snapshot (page not loaded yet? not an artifact?)")

    def inline(mo):
        href = mo.group(1)
        return f"<style>{css[href]}</style>" if href in css else mo.group(0)

    return re.sub(r'<link[^>]*href="(cid:[^"]+)"[^>]*>', inline, html)


def to_text(html: str) -> str:
    t = re.sub(r"<style.*?</style>|<script.*?</script>", "", html, flags=re.S)
    t = re.sub(r"<[^>]+>", "\n", t)
    return re.sub(r"\n\s*\n+", "\n", t)


def main():
    args = sys.argv[1:]
    if len(args) < 2:
        raise SystemExit(__doc__)
    html = extract(args[0])
    open(args[1], "w", encoding="utf-8").write(html)
    print(f"html: {len(html)} chars -> {args[1]}")
    if "--text" in args:
        out = args[args.index("--text") + 1]
        txt = to_text(html)
        open(out, "w", encoding="utf-8").write(txt)
        print(f"text: {len(txt)} chars -> {out}")


if __name__ == "__main__":
    main()
