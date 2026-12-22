# Veriterm website sample reports

Fictional 123 Main Street deliverables for the marketing site. Same facts as the Home amendment cards.

These PDFs show **intended reporting format**. They are not live exports from the application. Cover, footer, and website copy must keep that distinction until the in-app PDF matches.

| File | What it shows |
| --- | --- |
| `veriterm-sample-amendment-resolution.pdf` | Featured: original → Amendment 1 → Amendment 2 → current position |
| `veriterm-sample-lease-abstract.pdf` | Current terms, source, extracted vs calculated, critical date, review items |
| `veriterm-sample-cam-workpaper.pdf` | Landlord 2028 OpEx vs lease; $24,600 **potential** variance |

Page-2 crops for Webflow cards: `previews/`.

Regenerate: `python3 docs/website-samples/generate_veriterm_sample_reports.py`

## Where they go (compact — not a gallery)

**Home** — one band after the product screenshot, before Financial Intelligence.

- Eyebrow: `ONE LEASE. THREE PERSPECTIVES.`
- H2: `See what Veriterm delivers`
- Body: `The same fictional 123 Main Street file, three ways: current terms, what changed, and the financial implications. Illustrative format — not a live export from the application.`
- Three compact cards in a row (Amendment first). Each: page-2 preview image, title, one sentence, one button **Download sample** (opens the PDF in a new tab). No iframe. No second Preview button.
- Caption: `All three reports use fictional information. They are not a legal opinion, audit, or accounting advice.`

**Product** — the same three links under deliverables.

Webflow steps: `WEBFLOW.md`.
