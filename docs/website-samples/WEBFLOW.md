# Webflow: sample reports and remaining Home/site copy

Staging: `https://veriterm.webflow.io/`. I cannot publish into your Webflow project from here. Upload the assets, then paste this copy.

Assets in this folder:

- `veriterm-sample-amendment-resolution.pdf`
- `veriterm-sample-lease-abstract.pdf`
- `veriterm-sample-cam-workpaper.pdf`
- `previews/veriterm-sample-amendment-featured.png` — large Home image (page 2, readable)
- `previews/veriterm-sample-lease-abstract-preview.png`
- `previews/veriterm-sample-cam-workpaper-preview.png`

---

## 1. Sample reports — click by click

**Goal on Home:** visitors can *read* the Amendment story on the page (chain, $40→$45 PSF, 25k→30k SF, +$350k). Abstract and CAM are smaller downloads of the same fictional file.

**Where:** Home, **after** the existing four amendment cards (`Original Lease` / `Amendment 1` / `Amendment 2` / `Current`), **before** Financial Intelligence. Do not put this inside `amendment-flow` and do not rename `amendment-card`.

**Do not:** iframe a PDF, add a second Preview button, or make three equal-width cards.

### A. Upload assets

1. Open the Designer on Home.
2. **Assets** (left, image icon).
3. Upload all three PDFs and these three PNGs:
   - `veriterm-sample-amendment-featured.png`
   - `veriterm-sample-lease-abstract-preview.png`
   - `veriterm-sample-cam-workpaper-preview.png`
4. After each PDF lands, click it in Assets → confirm the name. You will link to these files, not to a URL on GitHub.

### B. New section (Navigator first)

1. **Navigator.** Select the Financial Intelligence section (the band whose H2 is about usable financial information).
2. **Add** (keyboard `A`) → **Div Block**. If the menu says **Box**, that is the same thing.
3. In Navigator, **drag** the new Div to sit **immediately above** Financial Intelligence (below the four amendment cards).
4. Select it. Selector: rename the class to `section-samples`. Do not type over `amendment-card`.
5. Style `section-samples`:
   - Background: white
   - Padding: 88px top / 88px bottom / 0 left / 0 right (tablet 56 / 56, mobile 40 / 40)
   - Border top: 1px `--rule` (optional hairline so it does not collide with the cards above)

6. Add a child Div. Class: `samples-inner`.
   - Max width: 1160px
   - Margin left/right: auto
   - Padding left/right: 24px

### C. Heading copy (inside `samples-inner`)

Add these **as new elements**, each with its own class. Paste the text exactly.

1. **Text Block** or **Paragraph**. Class: `eyebrow` (reuse the site eyebrow if it already exists).
   - Text: `ONE LEASE. THREE PERSPECTIVES.`
   - 12px, weight 600, uppercase, letter-spacing 0.18em, color `--steel`

2. **Heading** H2. Class: reuse Home H2.
   - Text: `See what Veriterm delivers`

3. **Paragraph**. Class: reuse body.
   - Text: `The same fictional 123 Main Street file as the cards above. This is the Amendment Resolution report — which figures govern today after two amendments. The abstract and CAM workpaper are the other two views of that file. Illustrative format only; not a live export from the application.`
   - Max width: 640px
   - Margin bottom: 32px

### D. Two-column layout

1. Inside `samples-inner`, add a Div. Class: `samples-layout`.
2. Display: **Flex**
   - Direction: **Horizontal** (row)
   - Align: **Top** (flex-start)
   - Align X / Justify: **Left** — then set **Gap** to 24px. Do not use Space between; the gap is 24px.
   - Wrap: **No wrap** on desktop

3. Inside `samples-layout`, add two Divs:
   - First: class `sample-feature` (the large Amendment)
   - Second: class `sample-side` (the two smaller downloads)

4. `sample-feature`: Flex child → **Grow 2**, Shrink 1, Basis 0 (or width 62%).
5. `sample-side`: Grow 1, Shrink 1, Basis 0 (or width 36%).
   - Display: Flex, Direction **Vertical**, Gap 16px.

**Tablet (991px and down):** `samples-layout` Direction **Vertical**. `sample-feature` and `sample-side` width 100%.

**Mobile:** same stack. Featured image first.

### E. Featured Amendment (left / top)

Inside `sample-feature`, in this order:

1. **Paragraph** (eyebrow-style, or reuse `eyebrow`): `FEATURED SAMPLE`
2. **Heading** H3: `Amendment resolution`
3. **Paragraph:** `Original lease → two amendments → current rent, area, and annual dollars. One item is flagged for a person.`
4. **Link Block** (not a Button, not an Image sitting loose):
   - Class: `sample-feature-link`
   - Link settings: **Asset** → `veriterm-sample-amendment-resolution.pdf`
   - Open in new tab: **on**
   - Style: display block, no underline
5. **Inside that Link Block**, add an **Image**.
   - Choose `veriterm-sample-amendment-featured.png`
   - Class: `sample-feature-img`
   - Width: 100%
   - Height: auto (do **not** use Cover / a fixed height that crops the table)
   - Border: 1px `--rule`, radius 8px
   - Alt: `Sample Amendment Resolution report for 123 Main Street, showing the document chain and current rent after two amendments`
6. **Still inside `sample-feature`, below the Link Block**, add a **Link** (text) or reuse `button-secondary`.
   - Text: `Download sample PDF`
   - Same asset, new tab
   - Margin top: 16px

The image click and the button must open the **same PDF**.

### F. Two smaller downloads (right / below)

Inside `sample-side`, add two Divs. Class on each: `sample-mini`. Do **not** apply `amendment-card`.

Style `sample-mini`:
- Border: 1px `--rule`
- Radius: 8px
- Padding: 20px
- Background: white

**Card 1**

- H3: `Lease abstract`
- Body: `Current terms, source clause, calculated rent, and the renewal notice date.`
- Link: `Download sample PDF` → `veriterm-sample-lease-abstract.pdf`, new tab
- Optional: small image `veriterm-sample-lease-abstract-preview.png` above the H3, width 100%, height auto, radius 4px. Skip the image if the column feels cramped.

**Card 2**

- H3: `Financial & CAM workpaper`
- Body: `Landlord billed share versus the lease. A $24,600 potential variance is flagged for review — not a confirmed overcharge.`
- Link: `Download sample PDF` → `veriterm-sample-cam-workpaper.pdf`, new tab

### G. Caption

Below `samples-layout`, still in `samples-inner`:

- Paragraph, 14px `--steel`:
  `All three reports use fictional information for 123 Main Street. They show intended report format. They are not a live export, a legal opinion, an audit, or accounting advice.`
- Optional text link after that: `Request a personalized demo` → `/request-demo` (create that page if it is still 404).

### H. Product page

On `/product`, under the four deliverable cards, add a paragraph plus three links (no images):

`Sample reports (fictional 123 Main Street, format only):`

1. Amendment resolution → amendment PDF, new tab
2. Lease abstract → abstract PDF, new tab
3. Financial & CAM workpaper → CAM PDF, new tab

### I. Check before publish

- Desktop: you can read `$45.00` and `+$350,000` on the large image without opening the PDF.
- Each of the three links opens the matching PDF in a new tab.
- Tablet/phone: featured image first, then the two mini cards, no horizontal scroll.
- The four conceptual amendment cards on Home are unchanged.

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

1. Upload PDFs + `previews/veriterm-sample-amendment-featured.png`.
2. Build the Home samples band (section 1). Featured Amendment must be readable at desktop.
3. Add the three links on Product.
4. Publish to `veriterm.webflow.io`. Click each download on desktop and phone.
5. Then remaining items 2–6 in this file.
