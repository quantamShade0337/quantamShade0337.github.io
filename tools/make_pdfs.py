#!/usr/bin/env python3
"""Make the PDF of every published post, in blog/pdf/.

Run it after adding or editing a post:  python3 tools/make_pdfs.py
Only posts linked from blog.html are included, so drafts are left out.
Needs Google Chrome. The layout is the @media print block in blog.css.
Pass post names to do only those:       python3 tools/make_pdfs.py bcl6 iq-brain
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path
from urllib.parse import urljoin

ROOT = Path(__file__).resolve().parent.parent
BLOG = ROOT / "blog"
OUT = BLOG / "pdf"
SITE = "https://ethansoh.com/blog/"
CHROME_PATHS = [
    os.environ.get("CHROME", ""),
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
    shutil.which("google-chrome") or "",
    shutil.which("chromium") or "",
]

# Inter, kept in tools/fonts so the PDFs look the same whichever computer makes them.
FACES = "".join(
    f"@font-face {{ font-family: Inter; font-weight: {weight}; font-style: {style}; "
    f"src: url(../tools/fonts/inter-latin-{weight}-{style}.woff2); }}"
    for weight, style in [(400, "normal"), (400, "italic"), (500, "normal"), (600, "normal"), (700, "normal")]
)


def find_chrome():
    for path in CHROME_PATHS:
        if path and Path(path).exists():
            return path
    sys.exit("Google Chrome not found. Set CHROME to its path.")


def printable(html):
    """The post as it should print: every image loaded, every link pointing at the live site."""
    html = html.replace(' loading="lazy"', "")
    html = re.sub(r"<source [^>]*>", "", html)  # always the full-size cover
    html = html.replace("</head>", f"<style>{FACES}</style></head>", 1)

    def live(match):
        url = match.group(2)
        return match.group(0) if url.startswith("#") else match.group(1) + urljoin(SITE, url) + '"'

    return re.sub(r'(<a\b[^>]*?\bhref=")([^"]*)"', live, html)


def main():
    chrome = find_chrome()
    published = re.findall(r'href="blog/([\w-]+)\.html"', (ROOT / "blog.html").read_text("utf-8"))
    names = sys.argv[1:] or published
    unpublished = set(names) - set(published)
    if unpublished:
        sys.exit("Not linked from blog.html: " + ", ".join(sorted(unpublished)))

    OUT.mkdir(exist_ok=True)
    for name in names:
        html = printable((BLOG / f"{name}.html").read_text("utf-8"))
        # The page sits next to the real one for a moment, so its images and styles resolve.
        page = BLOG / f".print-{name}.html"
        with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
            pdf = Path(profile) / "post.pdf"
            try:
                page.write_text(html, "utf-8")
                subprocess.run(
                    [chrome, "--headless", "--disable-gpu", f"--user-data-dir={profile}",
                     "--no-pdf-header-footer", "--generate-pdf-document-outline",
                     "--virtual-time-budget=10000", f"--print-to-pdf={pdf}", page.as_uri()],
                    check=True, capture_output=True, timeout=120,
                )
            finally:
                page.unlink(missing_ok=True)
            shutil.copyfile(pdf, OUT / f"{name}.pdf")
        print(f"{name}.pdf  {(OUT / f'{name}.pdf').stat().st_size // 1024} KB")


if __name__ == "__main__":
    main()
