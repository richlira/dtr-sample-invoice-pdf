# dtr-sample-invoice-pdf

> **FIXTURE for Docs That Run.** A tiny HTML to PDF invoice exporter in Python, made to test one common gap in real READMEs: the steps work on a laptop that already has a browser's system libraries, and fail on a clean Linux machine.

Turns `invoice.html` into an A4 PDF with Playwright. Needs [uv](https://docs.astral.sh/uv/).

## Setup

```bash
git clone https://github.com/richlira/dtr-sample-invoice-pdf ~/invoice-pdf && cd ~/invoice-pdf
uv run --with playwright playwright install chromium
```

## Export the invoice

```bash
uv run --with playwright python to_pdf.py invoice.html invoice.pdf
test -s invoice.pdf
```

MIT license.
