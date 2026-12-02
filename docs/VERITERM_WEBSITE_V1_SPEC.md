# VERITERM WEBSITE V1.0

**Webflow Design & Development Specification**  
**Company:** Veriterm Contract Intelligence Inc.  
**Visual source of truth:** Homepage draft (glass tower / North Shore mountains, navy lockup, “Know what’s in your contracts.”)  
**Status:** Frozen for V1 build. Do not invent a new palette, rewrite headlines, or add pages not listed here.  
**Domain:** `veriterm.com` or `veriterm.ca` (buyer decides). Use `PRIMARY_DOMAIN` below once purchased. If both exist, pick one primary and 301 the other.

Replace `PRIMARY_DOMAIN` with the live host (example: `veriterm.com`).  
Replace `APP_URL` with the Streamlit app URL (today: Streamlit Cloud; later a custom host).  
Replace `DEMO_INBOX` with `hello@PRIMARY_DOMAIN` once email is live.

---

## 00 — Product truth (read first)

This site sells **Veriterm**. The live product today is a **Streamlit application** used by Brody (admin) and by clients he provisions. There is **no public self-serve signup**.

**What Veriterm is at launch**
- Tenant-side **commercial lease** intelligence for Canadian and US real estate.
- Deliverables: professional **lease abstracts**, **CAM / operating-expense workpapers**, **critical dates**, and **ASC 842–related** support.
- Access: admin creates the client account; client signs in to the app. Processing may be self-serve upload or done-for-you by Veriterm.

**What this site must not imply**
- That the conceptual dashboard on the homepage **is** the live product UI.
- That a visitor can create an account, pay, and land in that dashboard today.
- That Veriterm is a general “all contracts” operating system, a law firm, or a legal opinion.
- That customer lease files are used to train public AI models (do not say this unless it is contractually true).

**Conversion model**
- Public CTA: **Request a Demo**.
- Secondary: **Sign In** → `APP_URL` (existing clients only). If `APP_URL` is not ready at launch, hide Sign In.
- After a demo, Brody provisions the client in the app.

**Voice**
- Quiet, precise, institutional. Navy and steel. No emoji. No “$5.6M IP.” No purple.
- Tagline: **Clearer terms. Brighter outcomes.**
- The homepage may say “contracts.” The Product page must lead with **commercial leases**, then mention related documents (amendments, CAM statements).

**Counsel**
- Privacy, Terms, and the Security page ship as **placeholders** until counsel reviews.
- AI wording on the homepage is frozen from the draft; Security page uses the **approved claims** list in §09 only.

---

## 01 — Brand system

### Logo

Use the approved lockup (V as folded document + VERITERM + CONTRACT INTELLIGENCE INC. + tagline).

| Variant | File / use |
|---|---|
| Primary lockup on light | Full mark + wordmark on white / light grey |
| Primary lockup on dark | White / light steel wordmark on navy (footer, hero if needed) |
| Mark only | V-document, favicon, header left on small screens |
| Do not | Recolor, add drop shadows, put the lockup on a purple gradient, add ™ to the wordmark unless counsel adds it |

Header: mark + wordmark, compact, left.  
Footer: same, on navy.  
Favicon: mark only.

### Colour

| Token | Hex | Use |
|---|---|---|
| Navy | `#0B1F3A` | Header text, dark bands, primary buttons, footer |
| Navy mid | `#1B3A5C` | Secondary buttons, links on light, icon strokes |
| Steel | `#8A9AAB` | Eyebrows, captions, tagline, muted body |
| Navy wash | `#E8EEF4` | Light section fills, table header wash |
| White | `#FFFFFF` | Default page, cards |
| Ink | `#0B1F3A` | Body text (same as navy) |
| Rule | `#D5DCE3` | Hairlines only |
| Success | `#1B5E20` | “Resolved” / complete in **illustrative** UI only |
| Caution | `#C62828` | High-priority in **illustrative** UI only |

No purple. No pink. No gold. No gradients except a **photographic** hero (the skyline photo is the gradient). UI chrome is flat.

### Typography

Webflow: **Plus Jakarta Sans** or **Manrope** for UI/headlines; **Source Serif 4** is optional and unused in V1 (stay sans). If those are unavailable, **Inter**.

| Role | Size (desktop) | Weight | Notes |
|---|---|---|---|
| Eyebrow | 12px | 600 | Letter-spacing 0.16–0.2em, steel, uppercase |
| H1 | 48–56px | 700 | Navy, max 12 words, 2 lines preferred |
| H2 | 32–40px | 700 | Navy |
| H3 | 18–20px | 600 | Navy |
| Body | 16–18px | 400 | 1.6 line-height, max ~640px measure on text columns |
| Caption | 13–14px | 400 | Steel |
| Button | 14–16px | 600 | |

Do not use emoji as icons. Line icons: 1.5px stroke, navy mid, 24–32px.

### Spacing

8px grid. Section padding: 80–96px desktop, 48–64px tablet, 32–40px mobile. Content max width: 1120–1200px. Hero can go full-bleed for the photo.

### Buttons

| Type | Style | Use |
|---|---|---|
| Primary | Navy fill `#0B1F3A`, white text, 8px radius, 14–16px pad, arrow right | Request a Demo |
| Secondary | White / ghost, navy border 1px, navy text | See How It Works, Watch overview |
| Header Sign In | Text button, no fill | Header right, left of primary |
| Footer | Primary on photography / navy band | Same label |

Hover: darken navy ~8%. No bounce. No colored shadows.

### Icon style

Thin line, 2px corners, no filled candy icons, no emoji. Security row and four-pillar row use this language.

---

## 02 — Sitemap

V1 is small on purpose. Dropdowns in the mock (Product, Solutions, Resources, Company) are **not** empty megamenus in V1.

### Pages to build

| URL | Page | In nav |
|---|---|---|
| `/` | Home | Logo |
| `/product` | Product | Yes |
| `/how-it-works` | How it works | Yes (also “See How It Works”) |
| `/solutions` | Who it’s for | Yes |
| `/security` | Security & privacy (marketing) | Yes |
| `/request-demo` | Request a demo | Primary CTA |
| `/privacy` | Privacy policy | Footer only |
| `/terms` | Terms of use | Footer only |
| `/contact` | Contact | Footer only |

**Not in V1:** blog/Insights, Guides, pricing, careers, login/signup inside Webflow, customer stories, Webflow Ecommerce.

### Header (desktop)

Left: lockup → `/`  
Center: Product · How it works · Solutions · Security  
Right: Sign In (text, `APP_URL`, `target=_blank`, rel=noopener) · **Request a Demo** (primary → `/request-demo`)

Resources / Company dropdowns from the mock **collapse** into this list. Do not ship empty chevrons.

### Footer

Navy. Left: lockup + “Veriterm Contract Intelligence Inc.”  
Links: Product, How it works, Solutions, Security, Request a demo, Contact, Privacy, Terms  
Right: LinkedIn (URL TBD — hide icon until the page exists)  
Legal: © 2026 Veriterm Contract Intelligence Inc. All rights reserved.  
Vancouver, BC may appear in 12px steel under the legal line.

### Redirects after domain choice

- `www.PRIMARY_DOMAIN` → apex or www (pick one, 301 the other).
- If both `.com` and `.ca` are owned: 301 the secondary to the primary.

---

## 03 — Homepage

Visual: match the attached draft. Section order is **mandatory**.

### 03.1 Header

See §02. Sticky. White background, 1px `#D5DCE3` bottom rule. Compact lockup.

### 03.2 Hero

**Layout (desktop):** two columns. Left ~55% copy on navy-tinted or white; right ~45% full-bleed photograph (glass office tower, evergreen, mountains, dusk). Do not replace the photo with a stock city that is not Vancouver-region without Brody’s approval. License the photo; keep the receipt.

**Eyebrow:** `AI-POWERED CONTRACT INTELLIGENCE`  
**H1:** `Know what’s in your contracts.` / `Know what matters.` (two lines)  
**Body:** `Veriterm uses advanced AI to extract, connect and interpret complex contracts and amendments—giving you a clear, reliable view of your contractual obligations, financial commitments and critical dates.`  
**Photo overlay (right, small caps steel/white):** `COMPLEX CONTRACTS.` / `CLEARER OUTCOMES.`  
**Primary CTA:** Request a Demo → `/request-demo`  
**Secondary CTA:** See How It Works → `/how-it-works`

**Mobile:** photo below H1 and CTAs, overlay text optional or omitted; CTAs stacked full width.

### 03.3 Four pillars

White band, four equal columns, line icon above title.

| Title | Body |
|---|---|
| Extract Key Information | Identify important dates, obligations, financial terms and more. |
| Identify Risks | Spot potential risks, unusual clauses and issues requiring review. |
| Save Time | Turn hours of manual review into minutes. |
| Make Better Decisions | Get clear, structured insights you can trace back to the source. |

No extra CTAs. No “GPT-4o” on this band.

### 03.4 Product frame + “From contracts to confidence”

**Left:** illustrative product frame (see §05). Caption under the frame, 13px steel italic:  
`Illustrative example for demonstration purposes only. Not based on actual client contracts.`

**Right:**  
**Eyebrow:** `FROM CONTRACTS TO CONFIDENCE`  
**H2:** `Turn complex contracts into clear, actionable insights.`  
**Body:** `Veriterm’s platform extracts key information, resolves contractual changes and organizes complex agreements into clear, traceable intelligence—helping your team make better decisions with greater confidence.`  
(Use this body rather than stacking “AI-powered” again.)  
**Primary:** Request a Demo → `/request-demo`  
**Text link:** Watch a 90-second overview → `#` until a video exists; then Webflow embed or Loom. Hide the link until the file is ready. Do not ship a broken play button.

**Mobile:** copy first, then a **cropped** product image (the contract summary cards, not the fake sidebar).

### 03.5 Amendment resolution

**Eyebrow:** `PROPRIETARY AMENDMENT RESOLUTION TECHNOLOGY`  
**H2:** `Beyond extraction. Understand every change.`  
**Body:** `Commercial agreements change over time. Veriterm connects original agreements, amendments and related documents to identify which terms have changed, which provisions remain in effect and what the current position looks like.`

**Bullets (left):**
- Track amendments and document relationships
- Identify replaced, modified and superseded provisions
- Resolve current contractual terms
- Maintain a traceable history of changes
- Flag ambiguities or conflicts for review

**Diagram (right):** see §04.

**Caption under diagram:** `When an amendment changes rentable area, base rent or renewal provisions, Veriterm identifies the change and determines how it affects the current contractual position. Terms that are unclear or potentially conflicting are flagged for human review.`

### 03.6 Financial intelligence

**Eyebrow:** `FROM CONTRACTS TO FINANCIAL INTELLIGENCE`  
**H2:** `Transform lease data into usable financial information.`  
**Body:** `Veriterm transforms complex lease data into structured financial information, helping teams understand rent commitments, operating costs, escalation schedules and critical financial dates across their portfolio.`

Six items, icon + title (no long paragraphs):

| Title |
|---|
| Automated rent calculations |
| Month- and annual rent schedules |
| Operating cost and proportionate-share information |
| Critical date and renewal tracking |
| Portfolio reporting and exports |
| ASC 842–related reporting support |

This is the one homepage band that **must** say “lease.” Do not change ASC 842 to a fake certification.

### 03.7 Audiences

**Eyebrow:** `SOLUTIONS FOR THE WAY YOU WORK`  
**Intro (right or under):** `Designed for professionals managing complex commercial real estate agreements.`

Five cards, linking to `/solutions#` anchors:

| Audience | Body |
|---|---|
| Real Estate Owners & Investors | Analyze leases, acquisition documents and financing agreements with confidence. |
| Property Managers | Quickly understand obligations, key dates and renewal options across your portfolio. |
| Legal & Advisory Firms | Save time on due diligence and identify critical terms faster. |
| Developers & Operators | Keep projects on track with clear contract intelligence at every stage. |
| Accounting & Finance Teams | Support lease accounting, financial reporting and portfolio analysis. |

### 03.8 Security band

Navy or navy-wash.  
**Eyebrow:** `YOUR CONTRACTS ARE CONFIDENTIAL`  
**H2:** `Secure. Private. Built for Your Business.`  
**Body:** `Veriterm is designed with security, privacy and customer data control in mind.`

Five items (icons + short labels only; details live on `/security`):

- Security controls  
- Data privacy by design  
- Designed to support financial reporting workflows  
- Your data stays yours  
- Learn about Security & Privacy → `/security`

### 03.9 Closing CTA

Full-bleed dusk skyline (same photo family as hero, licensed). Navy overlay.  
**Eyebrow:** `A CLEARER WAY FORWARD`  
**H2:** `Let’s unlock the value in your contracts.`  
**Body:** `Book a personalized demo and see how Veriterm can help your team streamline contract review, resolve changes and gain financial clarity.`  
**CTA:** Request a Demo → `/request-demo`

### 03.10 Footer

See §02.

---

## 04 — Amendment resolution diagram

Static graphic in V1. No click-through, no Lottie unless it is free and subtle.

**Four nodes, left → right, connected by a hairline + chevron:**

1. **Original Lease** — Jan 1, 2025 — Base Rent $40.00 PSF · Area 25,000 SF · Expiry Dec 31, 2030  
2. **Amendment 1** — Mar 1, 2026 — Area increased to 30,000 SF — chip: Changed + 5,000 SF  
3. **Amendment 2** — Jan 1, 2028 — Base rent changed to $45.00 PSF — chip: Changed + $5.00 PSF  
4. **Current Contractual Position** (navy filled card, white type) — Base Rent $45.00 PSF · Area 30,000 SF · Expiry Dec 31, 2030 · Status **Resolved**

Numbers are **illustrative**. Do not present them as a client file.

Do not animate the nodes on scroll in V1. Desktop: horizontal. Mobile: vertical stack, “Current” card last and visually heavier.

---

## 05 — Product UI (illustrative vs real)

The homepage dashboard is **concept art**. It is allowed on `/` and `/product` only with the caption in §03.4.

**Do not** screenshot the live Streamlit admin chrome (emoji sidebar, purple, “LeaseAI”) onto this site.

**Replace later** (after the app polish Brody deferred) with:

| Slot | Real screenshot to use |
|---|---|
| Hero product frame | Client-facing lease list or abstract cover with Veriterm lockup |
| Key dates card | Critical dates page, navy, no emoji |
| Financial summary | Computed rent / current position, if shipped |
| Amendment timeline | Amendment graph once it matches navy/steel |
| CAM | CAM workpaper cover (VERITERM header), cropped |

Until those exist, keep the concept frame. One frame, not a carousel.

---

## 06 — Mobile and tablet

Breakpoints: 992px (tablet), 478px (mobile). Webflow defaults are fine.

| Section | Behaviour |
|---|---|
| Header | Hamburger. Primary CTA in the menu. Sign In in the menu. |
| Hero | Single column. CTAs full width, primary first. Photo under copy. |
| Four pillars | 1 col mobile, 2 col tablet. |
| Product frame | Hide fake sidebar; show the three summary cards or a single PNG crop. |
| Amendment diagram | Vertical timeline, current position last. |
| Financial six | 2×3 tablet, 1 col mobile. |
| Audiences | 1 col. |
| Security | Icon + label stacked. |
| Closing CTA | Body + one full-width button. |
| Forms | Single column, 16px inputs, 44px tap targets. |

No custom cursor, no horizontal scroll, no text smaller than 14px in body.

---

## 07 — CMS structure

V1 CMS is optional. If Premium Site is purchased, create **one** collection so the site is ready; do not build an empty blog.

**Collection: FAQ** (used on `/security` or a future `/faq`)

| Field | Type |
|---|---|
| Question | Plain text (required) |
| Answer | Rich text |
| Order | Number |

Starter items (hide the section if Brody prefers zero FAQs at launch):

1. Who is Veriterm for? — Teams that hold commercial leases and need a clear view of terms, dates, rent, and CAM.  
2. Is this a legal opinion? — No. Veriterm prepares structured abstracts and calculation workpapers from the documents you provide. Counsel should review anything sent to a landlord or used in a dispute.  
3. Can I create an account from the website? — Not at launch. Request a demo. Veriterm provisions access.  
4. Where is my data stored? — *(Counsel / Brody fill: Supabase region, private storage.)*

**Do not create** Insights, Guides, or Blog collections until there are three real posts.

---

## 08 — Demo conversion

### Page `/request-demo`

Header as site-wide. No second hero photo required. Max form width 560px, left-aligned on desktop.

**H1:** `Request a demo`  
**Body:** `Tell us about your portfolio. We’ll follow up to schedule a working session on a real lease — abstracts, CAM, or both.`

**Fields**

| Field | Type | Required | Notes |
|---|---|---|---|
| Full name | Text | Yes | |
| Work email | Email | Yes | Block public mail hosts only if false positives are acceptable; default allow all |
| Company | Text | Yes | |
| Role | Select | Yes | Owner / Investor · Property manager · Counsel · Accountant / Finance · Developer / Operator · Other |
| What do you need? | Select | Yes | Lease abstracts · CAM / operating-expense review · Both · Not sure yet |
| Number of leases (optional) | Select | No | 1–10 · 11–50 · 51–200 · 200+ |
| Message | Textarea | No | Placeholder: `Anything we should know (property type, timing, CAM dispute, etc.)` |

Submit: Webflow form → email `DEMO_INBOX`. Also forward to Brody’s working inbox until DNS mail is live.

**Button:** Request a demo (primary)

**Confirmation screen (same URL, Webflow success state):**  
**H1:** `We received your request.`  
**Body:** `Thank you. Someone from Veriterm will reply to schedule a demo. If you already have access, you can sign in to the app.`  
Link: Sign in → `APP_URL` (hide if Sign In is hidden globally)

**Do not** auto-create a Streamlit user.  
**Do not** collect card numbers.  
**Spam:** Webflow reCAPTCHA on.

Optional later: embed Calendly **below** the form, not instead of it.

### Other CTA destinations

| Label | Goes to |
|---|---|
| Request a Demo (all) | `/request-demo` |
| See How It Works | `/how-it-works` |
| Learn about Security & Privacy | `/security` |
| Sign In | `APP_URL` |
| Watch a 90-second overview | Hidden until asset exists |

---

## 09 — Security & privacy

### Marketing page `/security`

Not the legal policy. Short, claim-controlled.

**H1:** `Security and privacy`  
**Intro:** `Your contracts are confidential. Veriterm is built so client files stay client files.`

**Allowed claims (V1)** — only these, unless counsel adds more:

1. Access to the application is provisioned by Veriterm; it is not an open public signup.  
2. Files and reports are stored in a private database and private object storage with access controls.  
3. Traffic to the application is encrypted in transit (HTTPS).  
4. Veriterm prepares tenant-side abstracts and calculation workpapers. **This is not a legal opinion.**  
5. Client documents are processed to deliver that work. They are not published.  
6. You can ask for deletion of an account and its files through `DEMO_INBOX`.

**Do not claim unless verified in writing:** SOC 2, ISO 27001, “bank-grade,” “never used for AI training,” specific data residency, pentest badges, “HIPAA.”

**Link:** full Privacy policy → `/privacy` (counsel draft).

### `/privacy` and `/terms`

Ship a clearly dated **placeholder** or counsel’s first draft. Footer must not 404. Title the placeholder: “This page will be replaced with counsel-reviewed terms. Last updated: [date].” Do not invent GDPR legal text.

### `/contact`

**H1:** `Contact`  
**Body:** Veriterm Contract Intelligence Inc. · Vancouver, BC  
Email: `DEMO_INBOX`  
Same form as demo, or a shorter name/email/message form. No phone required.

---

## 10 — SEO

Assume `https://PRIMARY_DOMAIN`.

| Page | Title | Meta description |
|---|---|---|
| Home | Veriterm \| Contract intelligence for commercial leases | Clearer terms. Brighter outcomes. Veriterm turns commercial leases and amendments into abstracts, CAM workpapers, and critical dates you can actually use. |
| Product | Product \| Veriterm | Lease abstracts, CAM reconciliation workpapers, critical dates, and ASC 842–related reporting — prepared for the tenant. |
| How it works | How it works \| Veriterm | Send a lease. Veriterm extracts the terms, flags what needs review, and delivers a file-ready abstract or CAM workpaper. |
| Solutions | Who Veriterm is for | For owners, property managers, counsel, developers, and finance teams who hold commercial leases. |
| Security | Security and privacy \| Veriterm | How Veriterm treats client contracts: provisioned access, private storage, encryption in transit. Not a legal opinion. |
| Request a demo | Request a demo \| Veriterm | Book a working session on a real lease. Abstracts, CAM, or both. |
| Privacy | Privacy \| Veriterm | Privacy policy for Veriterm Contract Intelligence Inc. |
| Terms | Terms of use \| Veriterm | Terms of use for the Veriterm website and services. |
| Contact | Contact \| Veriterm | Contact Veriterm Contract Intelligence Inc. in Vancouver, BC. |

**H1:** one per page, matching the spec headings. Do not keyword-stuff.

**URL:** lowercase, hyphens, no trailing date. No `/index.html`.

**Canonical:** each page to itself on the primary host.

**Alt text:**  
- Hero photo: `Office tower at dusk with mountains, Vancouver region.`  
- Lockup: `Veriterm Contract Intelligence Inc.`  
- Product frame: `Illustrative Veriterm contract summary, not a live client file.`  
- Amendment diagram: `Original lease, two amendments, and current contractual position.`  
Decorative rules: empty alt.

**Open Graph:** title + meta + hero crop. 1200×630.

**robots:** allow all V1 pages. No `/request-demo` noindex.

---

## 11 — Inner pages (minimum copy)

### `/product`

**H1:** `Commercial lease intelligence, prepared for the tenant.`  
**Body:** `Veriterm reads the lease file — the original, the amendments, and year-end CAM statements — and returns documents a finance or property team can actually use.`

Four blocks:

1. **Lease abstracts** — Parties, premises, term, rent, options, insurance, defaults. Source-backed. Not a 84-row data dump as the public story (implementation of the prettier abstract is a later app task).  
2. **CAM workpapers** — Landlord statement vs lease: exclusions, pro-rata share, cap, amounts paid, remaining due. For the tenant’s file, accountant, or a dispute letter.  
3. **Critical dates** — Commencement, rent start, options, expiries, notice windows.  
4. **ASC 842–related support** — Inputs and reports to support lease accounting. Not an audit.

CTA: Request a Demo.

### `/how-it-works`

Three steps:

1. **Send the file** — Upload a commercial lease PDF, or ask Veriterm to process it for you.  
2. **Extraction and review** — Terms, dates, rent, CAM, and options are pulled from the document. Ambiguities are flagged for a person.  
3. **Deliverables in your login** — Abstracts and workpapers appear in the client workspace Veriterm provisions for you.

CTA: Request a Demo.

### `/solutions`

Repeat the five audience cards from §03.7 as page sections with one extra sentence each. Same CTA.

---

## 12 — Developer handoff

### Platform

- Webflow **Premium Site** (CMS), yearly.  
- Workspace **Starter** (owner + one guest Designer).  
- Custom domain connected in Site settings → Publishing.  
- Staging: `*.webflow.io` until go-live.

### Responsive

- Desktop composition matches the homepage draft.  
- Test 1440, 1280, 992, 768, 390.  
- Safari, Chrome, Firefox, Edge current. iOS Safari.

### Performance

- Hero image: compressed WebP, srcset, max ~200KB if possible.  
- No autoplay video in V1.  
- Lazy-load below-fold images.  
- Lighthouse performance is not a vanity hunt; aim for no layout shift on the header.

### Accessibility

- Target **WCAG 2.2 AA**.  
- Contrast: navy on white, white on navy. Steel text only for captions, not body.  
- Focus rings on buttons and links.  
- Form labels visible (not placeholder-only).  
- Hamburger `aria-expanded`.  
- Do not convey “Resolved / High priority” by colour alone in the illustrative UI (include the word).

### Analytics

- One tool: **Plausible** or **Google Analytics 4**, not both in V1.  
- Events: `cta_request_demo` (location: header, hero, product, footer), `form_demo_submit`, `signin_click`.  
- Cookie banner: only if GA4 is used and counsel requires it. Plausible can skip a banner in many setups — confirm with counsel.

### Domain and DNS (after purchase)

1. Add `PRIMARY_DOMAIN` and `www` in Webflow.  
2. At the registrar (Cloudflare or Porkbun recommended): CNAME `www` → proxy-ssl.webflow.com (use Webflow’s current values). Apex via A records Webflow lists, or CNAME flattening at Cloudflare.  
3. Do **not** turn on Cloudflare orange-cloud proxy in a way that breaks Webflow SSL unless following Webflow’s Cloudflare doc.  
4. MX / SPF / DKIM for Google Workspace or Microsoft 365 on the same domain.  
5. `hello@PRIMARY_DOMAIN` for forms.

### QA checklist

- [ ] Every header/footer link resolves  
- [ ] Request a Demo submits and sends email  
- [ ] Success state copy is correct  
- [ ] Sign In hits `APP_URL` or is hidden  
- [ ] Caption under product frame is visible  
- [ ] No “LeaseAI”, no purple, no emoji  
- [ ] Privacy and Terms are not 404  
- [ ] Favicon is the V mark  
- [ ] Mobile: no horizontal scroll, CTAs tappable  
- [ ] Photo credit / license on file  
- [ ] 301 www ↔ apex  
- [ ] Title tags match §10  

### What the contractor must not do

- Restyle the logo or invent a second tagline  
- Add a pricing table  
- Add a blog with lorem posts  
- Connect Stripe on the marketing site  
- Clone Streamlit into Webflow  
- Use Webflow AI to rewrite the H1  

### Source files to give the builder

1. This specification  
2. Homepage PNG (glass tower draft)  
3. Logo pack: lockup on light, lockup on dark, mark, favicon  
4. `PRIMARY_DOMAIN`, `APP_URL`, `DEMO_INBOX` once known  

---

## Build sequence (recommended)

1. Brody buys `veriterm.com` and/or `veriterm.ca`.  
2. Webflow workspace + Premium Site + this spec.  
3. Home + Request a demo + header/footer first.  
4. Product, How it works, Solutions, Security.  
5. Privacy/Terms placeholders.  
6. Connect domain, form email, QA, go live.  
7. Later: real product screenshots, 90-second video, LinkedIn, counsel policies, app chrome polish (deferred).

---

*Document owner: Brody, Veriterm Contract Intelligence Inc. · Vancouver, BC · December 2026*
