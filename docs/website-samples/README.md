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

## Where they go

**Home** — one band after the existing four amendment cards, before Financial Intelligence.

- Large **Amendment** page-2 image (readable: chain, rent/area table, +$350k). Click or Download opens the full PDF.
- Two smaller downloads stacked beside it: Lease abstract, CAM workpaper.
- Same fictional 123 Main Street file. Copy must say illustrative format, not a live export.

**Product** — three text links under deliverables (Amendment first).

Webflow steps: `WEBFLOW.md`.
