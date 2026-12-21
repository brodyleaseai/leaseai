# Veriterm website sample reports

Fictional 123 Main Street deliverables for the marketing site. Same facts as the Home amendment cards and dashboard screenshot.

Each file has a cover with the Veriterm stacked logo, a running header with the mark + wordmark, KPI strip, source vs calculated labels, and a footer stating it is an illustrative sample — not a client file and not a legal opinion.

| File | What it shows |
| --- | --- |
| `veriterm-sample-lease-abstract.pdf` | Current terms, source references, calculated rent, items for review |
| `veriterm-sample-amendment-resolution.pdf` | Original → Amendment 1 → Amendment 2 → current position |
| `veriterm-sample-cam-workpaper.pdf` | Landlord 2028 OpEx vs lease; $24,600 variance on excluded items |

Regenerate: `python3 docs/website-samples/generate_veriterm_sample_reports.py` (overwrites the PDFs in this folder).

## Where these go on the site

Do not embed the PDFs, and do not give each report its own tall card. Three downloads should read as a compact strip, not a gallery.

**Home** — one slim band after the product screenshot:

1. Heading: `Sample reports`
2. One sentence: `Fictional 123 Main Street file — the same facts as the cards above. Format only; not a client matter.`
3. A row of three text links (or small buttons) that download the PDFs:
   - Lease abstract
   - Amendment resolution
   - CAM workpaper
4. Optional: `What you receive` as a short sentence under the links, not a second band of cards.

Webflow: one Box, Flex, Direction Horizontal, Align X Space between (or Left + 16px gap). On tablet/mobile, wrap to a column. Asset Manager → upload the three PDFs → link each button to its asset (open in new tab).

**Product** — the same three links under deliverables. No iframe, no extra preview pages.
