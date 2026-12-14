import pathlib
import sys

from playwright.sync_api import sync_playwright

src = sys.argv[1] if len(sys.argv) > 1 else "invoice.html"
out = sys.argv[2] if len(sys.argv) > 2 else "invoice.pdf"
with sync_playwright() as p:
    browser = p.chromium.launch()
    page = browser.new_page()
    page.goto(pathlib.Path(src).resolve().as_uri())
    page.pdf(path=out, format="A4")
    browser.close()
print("wrote", out)
