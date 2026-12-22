# Webflow: sample reports and remaining Home/site copy

Staging: `https://veriterm.webflow.io/`. I cannot publish into your Webflow project from here. Upload the assets, then paste this copy.

Assets in this folder:

- `veriterm-sample-amendment-resolution.pdf`
- `veriterm-sample-lease-abstract.pdf`
- `veriterm-sample-cam-workpaper.pdf`
- `previews/veriterm-sample-amendment-resolution-preview.png`
- `previews/veriterm-sample-lease-abstract-preview.png`
- `previews/veriterm-sample-cam-workpaper-preview.png`

---

## 1. Sample reports (do this first)

**Asset Manager:** upload the three PDFs and the three preview PNGs.

**Home**, after the product screenshot, add a section `section-samples`:

1. Box, max width 1160, padding 88px / 56px / 40px.
2. Eyebrow `ONE LEASE. THREE PERSPECTIVES.` (12px, 600, uppercase, 0.18em, steel).
3. H2 `See what Veriterm delivers`
4. Body: `The same fictional 123 Main Street file, three ways: current terms, what changed, and the financial implications. Illustrative format — not a live export from the application.`
5. Row of three cards (Flex, horizontal, 24px gap; wrap on tablet). Order:

| Card | Preview image | Title | Sentence | Link |
| --- | --- | --- | --- | --- |
| 1 (featured) | amendment-resolution-preview | Amendment resolution | See which rent and area figures govern today after two amendments. | amendment PDF |
| 2 | lease-abstract-preview | Lease abstract | Current terms, source references, calculated rent, and dates that need a diary. | abstract PDF |
| 3 | cam-workpaper-preview | Financial & CAM workpaper | Landlord statement versus the lease, with a potential variance flagged for review. | CAM PDF |

Each card: 1px `--rule` border, 8px radius, preview image on top (16:10 crop, no cover page), title, sentence, one `button-secondary` **Download sample**. Link the PDF asset, open in new tab. The PDF *is* the preview.

6. Caption under the row: `All three reports use fictional information. They are not a legal opinion, audit, or accounting advice.`
7. Optional text link: `Request a personalized demo` → `/request-demo`.

**Product:** under the four deliverable cards, paste the same three Download sample links (no second preview row).

Do not iframe PDFs. Do not use three tall “Preview + Download” stacks. Do not put this band both above and below the amendment cards.

---

## 2. Larger clickable product screenshot

On Home, the product frame should be the largest image on the page.

- Desktop: at least ~560px wide in the left column (or full-width above the copy on tablet).
- Wrap the image in a Link Block → `/product`.
- Keep the existing caption: illustrative, not a live client file.
- Hover: 8% navy overlay or a steel “View product” label. No zoom animation.

---

## 3. How it works / pilot / provisioned access

`/how-it-works` step 4 is truncated on the live site. Finish it:

**H1:** How it works

1. **Request a demo** — We confirm fit. You do not upload a lease on the public site.
2. **Send the file** — After access is provisioned, upload a commercial lease PDF or ask Veriterm to process it.
3. **Extraction and review** — Terms, dates, rent, CAM, and options are pulled from the document. Ambiguities are flagged for a person.
4. **Deliverables in your login** — Abstracts and workpapers appear in the workspace Veriterm creates for you.

Add a short band under the steps:

**H3:** Pilot, then provisioned access  
**Body:** A working session uses a fictional file or a lease you choose. If we proceed, Veriterm creates a login for your team. There is no public signup.

CTA: Request a Demo → `/request-demo`.

On Home, you can reuse the same three sentences as a caption under the product screenshot if that band still implies a self-serve dashboard.

---

## 4. Demo form (`/request-demo` is currently 404)

Create the page. Max form width 560px.

**H1:** Request a demo  
**Body:** Tell us about your lease portfolio. We will follow up to schedule a working session focused on abstracts, CAM review, or both. Do not upload a lease here.  
**Next-step line (under the H1 or above Submit):** After you send this form, someone from Veriterm replies to schedule a session. Access is provisioned after that — not from this page.

| Field | Type | Required | Options |
| --- | --- | --- | --- |
| Full name | Text | Yes | |
| Work email | Email | Yes | |
| Company | Text | Yes | |
| Role | Select | Yes | Corporate occupier / tenant · Tenant-side property / facilities · Counsel · Accountant / finance · Other |
| What do you need? | Select | Yes | Lease abstracts · CAM / operating-expense review · Both · Not sure yet |
| Number of leases | Select | No | 1–10 · 11–50 · 51–200 · 200+ |
| Interests (checkboxes) | Checkbox group | No | Lease abstracts · Amendment resolution · CAM / operating costs · Critical dates · ASC 842 / IFRS 16 support |
| Message | Textarea | No | Placeholder: Timing, property type, or anything we should know. Do not upload documents here. |

**Success:** We received your request. Someone from Veriterm will reply to schedule a demo.  
No file upload. No card collection.

---

## 5. Security FAQ + CAM sentence

On `/security`, after the existing claims, add **Questions we can answer** (only these):

**Is access public?** No. Logins are provisioned after a demo. There is no open signup.

**Where are files stored?** In a private database and private object storage with access controls.

**Is traffic encrypted?** Yes. Traffic to the application is encrypted in transit (HTTPS).

**Do you publish client leases?** No. Documents are processed to deliver the work. They are not published.

**Is this a legal opinion?** No. Veriterm prepares tenant-side abstracts and calculation workpapers.

Do not add SOC 2, ISO, “never used for training,” or “data never leaves our systems.”

**Home financial band — add this sentence** under the H2 (or as the last bullet):

`On a year-end CAM statement, Veriterm lines the landlord’s billed share up against the lease: exclusions, proportionate share, and amounts that still need a person to review.`

---

## 6. Body type and footer

- Body: Manrope 16px, line-height 1.6, measure max ~640px. If any section is 14px, bump it.
- Footer Symbol: lockup (or mark + VERITERM) on the left; links **Security** · **Contact** · **Privacy** · **Terms**; `© 2026 Veriterm Contract Intelligence Inc. All rights reserved.` Vancouver, BC on the right or under the lockup. No LinkedIn until a URL exists.

---

## Publish checklist

1. Upload PDFs + preview PNGs.
2. Build the Home samples band.
3. Duplicate the three links on Product.
4. Publish to `veriterm.webflow.io` and click each Download sample on desktop and phone.
5. Then the remaining items 2–6 in this file.
