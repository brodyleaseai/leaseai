# VERITERM WEBSITE V1.0

**Document type:** Webflow design and development specification (self-build)  
**Company:** Veriterm Contract Intelligence Inc.  
**Location:** Vancouver, BC  
**Visual source of truth:** Approved homepage draft for **layout and copy only**. Do not use the glass-tower photograph. V1 uses navy fields, type, and the lockup.  
**Status:** Version 1.1 — cleanup pass (December 2026). Ready to start in Webflow.  
**Primary domain:** `veriterm.ca` (purchased; do not point DNS at Webflow until Session 4)  
**Application URL:** TBD (`APP_URL`) — hide Sign In until this is set  
**Demo inbox:** intended `hello@veriterm.ca` once mail exists; until then use Brody’s working email for Webflow form notifications  

Staging can stay on `*.webflow.io`. Canonical after go-live: `https://veriterm.ca` (www redirects to apex).

---

## Who this is for

Brody (and a later agent) will build this in Webflow. A specialist is optional later. Follow this file in order. Do not invent a palette, rewrite the H1, add pages, or paste Cursor/editor CSS into Webflow.

**Send into Webflow (and nothing else):**

1. This specification  
2. Homepage desktop PNG — **layout reference only** (ignore the photo)  
3. Logo PNGs: `veriterm-logo.png`, `veriterm-logo-dark.png`, `veriterm-mark.png`  

Do not send Monaco, Cursor, KaTeX, or hashed CSS exports.

---

## 00 — Product truth and claim boundaries

The site sells **Veriterm**. The live product is a **Streamlit application**. Brody provisions client accounts. There is **no public self-serve signup**.

**What Veriterm is at launch**

- Tenant-side **commercial lease** intelligence (Canada and US).  
- Deliverables: **lease abstracts**, **CAM / operating-expense workpapers**, **critical dates**, **ASC 842–related** support.  
- Delivery model: **AI-assisted extraction with professional review.** The client may upload, or Veriterm processes the file. Access is provisioned after a demo.  

**What the site must not imply**

- That the conceptual dashboard is the live product UI.  
- That a visitor can create an account, pay, and land in that dashboard today.  
- That Veriterm is a law firm, a legal opinion, or a general “all contracts” operating system.  
- Landlord-side CAM audit as a product (the product is tenant-side).  
- “Your data never leaves our systems.” Extraction uses a third-party model (OpenAI API). See §09.  
- Speculative valuations, unsupported IP claims, or investment-promotion language.  

**Conversion**

- Public CTA: **Request a Demo** → `/request-demo`.  
- Secondary: **Sign In** → `APP_URL` (existing clients). Hide Sign In until `APP_URL` is set.  
- The demo form must **not** ask the visitor to upload a lease.  

**Voice**

- Quiet, precise, institutional. Navy and steel.  
- Tagline: **Clearer terms. Brighter outcomes.**  
- Homepage may say “contracts.” Product page leads with **commercial leases**.  
- No emoji. No purple. No pink. No gold.  

---

## 01 — Brand system

### Logo

Approved lockup: V as folded document + VERITERM + CONTRACT INTELLIGENCE INC. + tagline.

| Variant | File | Use |
|---|---|---|
| Lockup on light | `veriterm-logo.png` | White header, light sections |
| Lockup on dark | `veriterm-logo-dark.png` | Navy footer / hero if the lockup sits on navy (export a light-on-navy version if the PNG is dark-on-black; otherwise use the mark + white wordmark set in Webflow) |
| Mark only | `veriterm-mark.png` | Favicon, small header |

**Clear space:** keep empty margin on all sides equal to the height of the “E” in VERITERM (or the width of the V stem if using the mark).  
**Minimum header lockup:** 140px wide desktop, 112px tablet, mark-only under 478px if the wordmark wraps.  
**Minimum mark:** 24px.  
**Do not:** recolor, add drop shadows, place on purple, add ™ unless counsel says so.

SVG originals can replace PNGs later. PNG is enough to start.

### Colour (Webflow variables)

Create these as **Style variables** before any section.

| Variable | Hex | Use |
|---|---|---|
| `--navy` | `#0B1F3A` | Text, dark bands, primary buttons, footer, hero |
| `--navy-mid` | `#1B3A5C` | Secondary buttons, links, icon strokes |
| `--steel` | `#8A9AAB` | Eyebrows, captions, muted labels |
| `--navy-wash` | `#E8EEF4` | Light section fills |
| `--white` | `#FFFFFF` | Default page, cards |
| `--rule` | `#D5DCE3` | Hairlines |
| `--success` | `#1B5E20` | Illustrative “Resolved” label only |
| `--caution` | `#C62828` | Illustrative high-priority label only |

No photographs. No UI gradients. Hero and closing CTA are **flat navy**.

### Typeface (one choice)

**Primary:** Manrope (Google Fonts in Webflow).  
**Fallback:** Inter, Arial, sans-serif.

Weights: 400 body, 600 eyebrows/buttons, 700 H1–H2.

| Role | Desktop | Tablet | Mobile | Weight | Notes |
|---|---|---|---|---|---|
| Eyebrow | 12px | 12px | 11px | 600 | Uppercase, letter-spacing 0.18em, steel |
| H1 | 52px | 42px | 36px | 700 | Navy or white-on-navy, two lines |
| H2 | 36px | 32px | 28px | 700 | |
| H3 | 20px | 19px | 18px | 600 | |
| Body | 16px | 16px | 16px | 400 | Line-height 1.6; measure max 640px |
| Caption | 14px | 14px | 14px | 400 | Steel |
| Button | 15px | 15px | 15px | 600 | |

### Spacing

8px grid.  
Section padding: 88px desktop, 56px tablet, 40px mobile.  
Content max width: 1160px.  
Hero is full-bleed navy, inner content still 1160px.

### Buttons

| Type | Style | Use |
|---|---|---|
| Primary | `--navy` fill, white text, 8px radius, 14px 22px padding, arrow | Request a Demo (on light) |
| Primary on navy | White fill, `--navy` text, 8px radius | Request a Demo on hero / close |
| Secondary | Transparent, 1px `--navy` border, navy text | See How It Works (on light) |
| Secondary on navy | Transparent, 1px white border, white text | See How It Works on hero |
| Sign In | Text only, navy (or white on navy) | Header |

Hover: darken fill ~8%. No bounce. No shadows.  
Focus: 2px steel outline, 2px offset.  
Disabled: 40% opacity, not used on public CTAs.

### Icons

Line icons, 1.5–2px stroke, `--navy-mid`, 28px. Draw in Webflow or as original SVG. **Do not** download icon packs that require a license you have not accepted. Webflow’s basic line icons are acceptable if they match weight.

### Webflow class names

Use these (or Symbols that wrap them). Do not use hashed editor classes.

```
nav-main
button-primary
button-secondary
button-signin
eyebrow
section-hero
hero-content
hero-heading
hero-supporting-copy
section-pillars
pillar-item
section-product
product-frame
product-frame-caption
section-amendment
amendment-flow
amendment-card
amendment-card-current
section-financial
section-solutions
solution-card
section-security
cta-final
footer-main
form-demo
page-404
```

---

## 02 — Sitemap

Nine pages plus 404. No empty dropdowns.

| URL | Page | Nav |
|---|---|---|
| `/` | Home | Logo |
| `/product` | Product | Header |
| `/how-it-works` | How it works | Header |
| `/solutions` | Who it’s for | Header |
| `/security` | Security and privacy (marketing) | Header |
| `/request-demo` | Request a demo | Primary CTA |
| `/privacy` | Privacy (interim) | Footer |
| `/terms` | Terms of use (interim) | Footer |
| `/contact` | Contact | Footer |
| `/404` | Not found | — |

**Not in V1:** blog, Insights, Guides, pricing, careers, Webflow login, customer logos, Ecommerce, Calendly, video, LinkedIn (hide until a URL exists).

### Header

Sticky. White. 1px `--rule` bottom.  
Left: lockup → `/`  
Center: Product · How it works · Solutions · Security  
Right: Sign In (`APP_URL`, new tab, `rel="noopener"`) · Request a Demo → `/request-demo`  
Mobile: hamburger; both CTAs inside the menu. `aria-expanded` on the toggle.

### Footer

Navy. Lockup + “Veriterm Contract Intelligence Inc.” · Vancouver, BC  
Links: Product, How it works, Solutions, Security, Request a demo, Contact, Privacy, Terms  
© 2026 Veriterm Contract Intelligence Inc. All rights reserved.

---

## 03 — Homepage

Section order is mandatory. Layout follows the draft; **surfaces are navy or white, never a photo.**

### 03.1 Header

See §02.

### 03.2 Hero

**Layout:** one column of copy centered or left-aligned on a full-bleed `--navy` band. Optional right column: steel stacked line `COMPLEX CONTRACTS.` / `CLEARER OUTCOMES.` — type only, not an image.

**Eyebrow:**  
AI-POWERED CONTRACT INTELLIGENCE

**H1 (two lines):**  
Know what’s in your contracts.  
Know what matters.

**Body:**  
Veriterm uses advanced AI to extract, connect and interpret complex contracts and amendments—giving you a clear, reliable view of your contractual obligations, financial commitments and critical dates.

**Primary CTA:** Request a Demo → `/request-demo`  
**Secondary CTA:** See How It Works → `/how-it-works`

**Mobile:** stacked CTAs, full width. Overlay line can sit under the body or be omitted.

### 03.3 Four pillars

White. Four columns. Line icon + title + body.

| Title | Body |
|---|---|
| Extract Key Information | Identify important dates, obligations, financial terms and more. |
| Identify Risks | Surface unusual clauses, inconsistencies and items requiring review. |
| Save Time | Turn hours of manual review into minutes. |
| Make Better Decisions | Get clear, structured insights you can trace back to the source. |

Internal note: “Identify Risks” surfaces items for a person. It is not a legal conclusion.

### 03.4 Product frame

**Left:** one **flattened PNG** of the conceptual dashboard (crop from the homepage draft). Do **not** rebuild the fake app in Webflow divs.

| Asset | File | Notes |
|---|---|---|
| Desktop frame | `product-frame-desktop.png` | Crop of the draft’s product UI, ~16:10, export 2× |
| Mobile frame | `product-frame-mobile.png` | Crop to the three summary cards only; no fake sidebar. ~4:5, export 2× |

**Caption (13px steel italic):**  
Illustrative example for demonstration purposes only. Not based on actual client contracts.

**Alt:** Illustrative Veriterm contract summary, not a live client file.

**Right**

**Eyebrow:** FROM CONTRACTS TO CONFIDENCE

**H2:** Turn complex contracts into clear, actionable insights.

**Body:**  
Veriterm’s platform extracts key information, resolves contractual changes and organizes complex agreements into clear, traceable intelligence—helping your team make better decisions with greater confidence.

**Primary:** Request a Demo → `/request-demo`  
**Watch a 90-second overview:** hide until a video exists.

**Mobile:** copy first, then `product-frame-mobile.png`.

### 03.5 Amendment resolution

**Eyebrow:** AMENDMENT RESOLUTION

**H2:** Beyond extraction. Understand every change.

**Body:**  
Commercial agreements change over time. Veriterm connects original agreements, amendments and related documents to identify which terms have changed, which provisions remain in effect and what the current position looks like.

**Bullets:**

- Track amendments and document relationships  
- Identify replaced, modified and superseded provisions  
- Resolve current contractual terms  
- Maintain a traceable history of changes  
- Flag ambiguities or conflicts for review  

**Diagram:** §04.  
**Caption:** When an amendment changes rentable area, base rent or renewal provisions, Veriterm identifies the change and determines how it affects the current contractual position. Terms that are unclear or potentially conflicting are flagged for human review.

### 03.6 Financial intelligence

**Eyebrow:** FROM CONTRACTS TO FINANCIAL INTELLIGENCE

**H2:** Transform lease data into usable financial information.

**Body:**  
Veriterm transforms complex lease data into structured financial information, helping teams understand rent commitments, operating costs, escalation schedules and critical financial dates across their portfolio.

| Item |
|---|
| Automated rent calculations |
| Monthly and annual rent schedules |
| Operating cost and proportionate-share information |
| Critical date and renewal tracking |
| Portfolio reporting and exports |
| ASC 842–related reporting support |

This band must say “lease.” ASC 842 is support, not an audit or certification.

### 03.7 Audiences (tenant-side)

**Eyebrow:** SOLUTIONS FOR THE WAY YOU WORK

**Intro:** Designed for teams that occupy, manage, or advise on commercial leases.

Four cards → `/solutions#` anchors:

| Audience | Body |
|---|---|
| Corporate Occupiers & Tenants | See obligations, rent, CAM, and dates across the leases you occupy. |
| Tenant-Side Property & Facilities Teams | Track notice windows, renewals, and operating-cost exposure without hunting the PDF. |
| Legal & Advisory Firms | Speed due diligence and surface unusual clauses for human review. |
| Accounting & Finance Teams | Support lease accounting, CAM true-ups, and portfolio reporting. |

Do not use Developers & Operators or generic Owners & Investors on V1.

### 03.8 Security band

Navy wash or navy. White or navy type for contrast.

**Eyebrow:** YOUR CONTRACTS ARE CONFIDENTIAL

**H2:** Secure. Private. Built for Your Business.

**Body:**  
Veriterm is designed with security, privacy and customer data control in mind.

Items (labels only; detail on `/security`):

- Security controls  
- Data privacy by design  
- Designed to support financial reporting workflows  
- Customer data controls  
- Learn about Security & Privacy → `/security`

### 03.9 Closing CTA

Full-bleed `--navy`. Type + one button. No skyline.

**Eyebrow:** A CLEARER WAY FORWARD

**H2:** Let’s unlock the value in your contracts.

**Body:**  
Book a personalized demo and see how Veriterm can help your team streamline contract review, resolve changes and gain financial clarity.

**CTA:** Request a Demo → `/request-demo`

### 03.10 Footer

See §02.

---

## 04 — Amendment diagram

Build as **four Webflow cards** (not a photo). Static. No scroll animation.

Desktop: horizontal row, hairline + chevron between cards.  
Mobile: vertical stack; current card last and visually heavier (`amendment-card-current`, navy fill, white type).

1. **Original Lease** — Jan 1, 2025 — Base Rent $40.00 PSF · Area 25,000 SF · Expiry Dec 31, 2030  
2. **Amendment 1** — Mar 1, 2026 — Area increased to 30,000 SF — chip: Changed + 5,000 SF  
3. **Amendment 2** — Jan 1, 2028 — Base rent changed to $45.00 PSF — chip: Changed + $5.00 PSF  
4. **Current Contractual Position** — Base Rent $45.00 PSF · Area 30,000 SF · Expiry Dec 31, 2030 · Status **Resolved** (word + colour)

Numbers are illustrative. Alt (if the row is an image later): Original lease, two amendments, and current contractual position.

---

## 05 — Product UI

The dashboard is **concept art**. Caption required. Flattened image only.

Do not screenshot live Streamlit (emoji, purple, LeaseAI).

Replace later, after app chrome matches Veriterm: abstract cover, critical dates, CAM workpaper header, amendment graph.

---

## 06 — Responsive rules

Build on **Webflow’s native breakpoints**.  
Validate at **1440, 1280, 992, 768, and 390** CSS pixels. Add a custom breakpoint only if a named component fails.

| Band | Behaviour |
|---|---|
| Header | Hamburger; CTAs in menu |
| Hero | Single column; full-width buttons |
| Pillars | 1 col mobile, 2 col tablet |
| Product frame | `product-frame-mobile.png`; no fake sidebar |
| Amendment | Vertical; current last |
| Financial | 2×3 tablet, 1 col mobile |
| Audiences | 1 col |
| Security | Icon + label stacked |
| Close | Body + one full-width button |
| Forms | 16px inputs, 44px tap targets |

No horizontal scroll. Body not smaller than 16px. Captions 14px.

---

## 07 — CMS

**Defer FAQ collection** until the four answers are finalized and Brody wants them on `/security`.  
Do not create Insights, Guides, or Blog.

---

## 08 — Demo conversion

### `/request-demo`

Max form width 560px.

**H1:** Request a demo

**Body:**  
Tell us about your lease portfolio. We’ll follow up to schedule a working session focused on abstracts, CAM review or both.

| Field | Type | Required | Options |
|---|---|---|---|
| Full name | Text | Yes | |
| Work email | Email | Yes | |
| Company | Text | Yes | |
| Role | Select | Yes | Corporate occupier / tenant · Tenant-side property / facilities · Counsel · Accountant / finance · Other |
| What do you need? | Select | Yes | Lease abstracts · CAM / operating-expense review · Both · Not sure yet |
| Number of leases | Select | No | 1–10 · 11–50 · 51–200 · 200+ |
| Message | Textarea | No | Placeholder: Timing, property type, or anything we should know. Do not upload documents here. |

**Submit:** Webflow form → email `DEMO_INBOX` (Brody’s inbox until DNS mail exists).  
**Spam:** enable Webflow’s currently supported native spam protection. Test a real submit before launch.  
**Do not** create a Streamlit user. **Do not** collect cards. **Do not** attach file uploads.

**Success (Webflow success state):**

**H1:** We received your request.  
**Body:** Thank you. Someone from Veriterm will reply to schedule a demo. If you already have access, you can sign in to the app.  
Sign-in link only if Sign In is visible globally.

**Error state:** “Please check the highlighted fields and try again.” Keep entered values. Required fields show a 1px `--caution` border.

**Operations:** Demo submissions are visible only to Brody (and later authorized Veriterm staff). They live in Webflow form storage plus the notification email. Delete a submission from Webflow when the person requests deletion via `DEMO_INBOX`. Do not keep a shadow spreadsheet of form dumps.

### CTA map

| Label | Destination |
|---|---|
| Request a Demo (all instances) | `/request-demo` |
| See How It Works | `/how-it-works` |
| Learn about Security & Privacy | `/security` |
| Sign In | `APP_URL` or hidden |
| Watch overview | Hidden until asset exists |

---

## 09 — Security, privacy, terms, contact

### Internal: AI processing (do not invent a homepage line)

Lease text is sent to **OpenAI’s API** for extraction. Do not publish “data never leaves our systems.” Do not publish “never used for training” unless OpenAI’s **API** terms are verified in writing and counsel agrees. Public copy stays: processed to deliver the work, stored in private systems, not published, not a legal opinion.

### Internal claim register (not website copy)

| Claim | Owner | Evidence | Approved |
|---|---|---|---|
| Private database | Brody | Supabase project, not public | Yes/No before launch |
| Private object storage | Brody | Bucket not public | Yes/No |
| Access controls | Brody | Provisioned logins; RLS | Yes/No |
| HTTPS in transit | Brody | App and site TLS | Yes/No |
| Deletion on request | Brody | Written steps | Yes/No |
| OpenAI API usage | Brody | Which data is sent | Documented, not a homepage boast |

### `/security` (marketing)

**H1:** Security and privacy

**Intro:**  
Veriterm is designed to protect the confidentiality of client lease documents.

**Allowed public claims** (only these until counsel adds more):

1. Access to the application is provisioned by Veriterm; it is not an open public signup.  
2. Files and reports are stored in a private database and private object storage with access controls.  
3. Traffic to the application is encrypted in transit (HTTPS).  
4. Veriterm prepares tenant-side abstracts and calculation workpapers. This is not a legal opinion.  
5. Client documents are processed to deliver that work. They are not published.  
6. You can ask for deletion of an account and its files through `DEMO_INBOX`.  

**Do not claim:** SOC 2, ISO 27001, bank-grade, HIPAA, specific data residency, pentest badges, “never used for AI training,” “never leaves our systems.”

Link: Privacy policy → `/privacy`.

### `/privacy` — interim (publish this; do not label it a placeholder)

**H1:** Privacy  
**Last updated:** December 2026  
**Body (use this until counsel replaces it):**

This page describes how Veriterm Contract Intelligence Inc. (“Veriterm,” “we”) handles information collected on this website. It is not the policy for the leased application; that will be provided to clients when an account is provisioned.

**What we collect on this site.** If you submit Request a Demo or Contact, we receive the fields you enter (name, work email, company, role, what you need, optional lease-count range, and message). We do not ask you to upload lease files on this website.

**How we use it.** We use that information to reply, schedule a demo, and keep a record of the enquiry. We do not sell it.

**Where it goes.** Submissions are emailed to Veriterm and stored in our website host’s form inbox (Webflow). Only authorized Veriterm personnel should access them.

**Retention.** We keep enquiries as long as needed to respond and for a reasonable business record, then delete them on request.

**Analytics.** If we enable a site analytics tool, it will be listed here before it is turned on.

**Contact.** Email `DEMO_INBOX` (or Brody’s working address until that mailbox exists) to access, correct, or delete an enquiry.

### `/terms` — interim

**H1:** Terms of use  
**Last updated:** December 2026  

This website is provided by Veriterm Contract Intelligence Inc., Vancouver, BC, for information about our services. It is not legal advice. Abstracts and workpapers, when delivered through the application, are not a legal opinion. Do not upload confidential lease files through website forms. Use of this site does not create a client relationship. We may update these terms; the date above will change. Questions: `DEMO_INBOX`.

Counsel replaces both pages when ready. Do **not** put “this page will be replaced” on the public site.

### `/contact`

**H1:** Contact

Veriterm Contract Intelligence Inc.  
Vancouver, BC  
Tenant-side commercial lease intelligence: abstracts, CAM workpapers, critical dates, and ASC 842–related support.

Email: `DEMO_INBOX`

Optional short form: name, email, message (same handling as demo).

### `/404`

**H1:** Page not found  
**Body:** The page you’re looking for may have moved.  
Links: Return home · Request a demo

---

## 10 — SEO

Assume `https://veriterm.ca` after go-live. Staging: noindex the `webflow.io` host if Webflow allows.

| Page | Title | Meta description |
|---|---|---|
| Home | Veriterm \| Contract intelligence for commercial leases | Clearer terms. Brighter outcomes. Veriterm turns commercial leases and amendments into abstracts, CAM workpapers, and critical dates you can actually use. |
| Product | Product \| Veriterm | Lease abstracts, CAM reconciliation workpapers, critical dates, and ASC 842–related reporting — prepared for the tenant. |
| How it works | How it works \| Veriterm | Send a lease after a demo. Veriterm extracts terms, flags what needs review, and delivers a file-ready abstract or CAM workpaper. |
| Solutions | Who Veriterm is for | For occupiers, tenant-side property teams, counsel, and finance teams who hold commercial leases. |
| Security | Security and privacy \| Veriterm | How Veriterm treats client contracts: provisioned access, private storage, encryption in transit. Not a legal opinion. |
| Request a demo | Request a demo \| Veriterm | Book a working session to explore lease abstracts, CAM review and critical-date reporting. |
| Privacy | Privacy \| Veriterm | How Veriterm Contract Intelligence Inc. handles website enquiries. |
| Terms | Terms of use \| Veriterm | Terms of use for the Veriterm website. |
| Contact | Contact \| Veriterm | Contact Veriterm Contract Intelligence Inc. in Vancouver, BC. |
| 404 | Page not found \| Veriterm | | 

One H1 per page. Canonical to itself on the primary host once the domain is chosen.

**Open Graph image (1200×630, 2×):** navy background, horizontal lockup, the two-line H1 in white. No tiny body text. Safe margin 64px. File: `og-veriterm.png`. Build this in Figma or Webflow export; no stock photo.

**Alt:** lockup = Veriterm Contract Intelligence Inc. Product frame = as §03.4. Decorative rules empty.

---

## 11 — Inner pages

### `/product`

**H1:** Commercial lease intelligence, prepared for the tenant.

**Body:**  
Veriterm combines AI-assisted extraction with professional review. We read the lease file — the original, the amendments, and year-end CAM statements — and return documents a finance or property team can actually use. Access is provisioned after a demo; there is no public signup.

1. **Lease abstracts** — Parties, premises, term, rent, options, insurance, defaults.  
2. **CAM workpapers** — Landlord statement versus the lease: exclusions, share, cap, amounts paid, remaining due. For the tenant’s file, accountant, or a dispute letter.  
3. **Critical dates** — Commencement, rent start, options, expiries, notice windows.  
4. **ASC 842–related support** — Inputs and reports to support lease accounting. Not an audit.

CTA: Request a Demo.

### `/how-it-works`

**H1:** How it works

1. **Request a demo** — We confirm fit. You do not upload a lease on the public site.  
2. **Send the file** — After access is provisioned, upload a commercial lease PDF or ask Veriterm to process it.  
3. **Extraction and review** — Terms, dates, rent, CAM, and options are pulled from the document. Ambiguities are flagged for a person.  
4. **Deliverables in your login** — Abstracts and workpapers appear in the workspace Veriterm creates for you.

CTA: Request a Demo.

### `/solutions`

Repeat the four tenant-side cards from §03.7 as sections. Same CTA.

---

## 12 — Handoff, QA, and getting started in Webflow

### Accounts and plans

- Create a Webflow account. Keep the **free Starter Workspace** (do not buy a Workspace upgrade).  
- New **blank** site named Veriterm (no template, no Webflow AI rewrite of the H1).  
- **Session 1 can start on the free Starter Site plan.** That plan publishes only to `*.webflow.io` and allows **two static pages**. 404 is a utility page and does not count.  
- Buy a **Basic Site plan** (about **$15/month billed yearly** at Webflow’s current 2026 pricing) before you add the rest of the sitemap **or** connect `veriterm.ca` — whichever comes first. Basic gives custom domain, 300 pages, unlimited form submissions, and no CMS.  
- Do **not** buy **Premium Site** for V1 (CMS, form file uploads). We are not using CMS and we must not accept file uploads on the demo form.  
- Do **not** buy a domain from Webflow; `veriterm.ca` is already at Cloudflare.

### Session 1 (do this first, in order)

1. Site settings → Fonts → add **Manrope**.  
2. Create colour variables from §01.  
3. Create a **Nav** Symbol and a **Footer** Symbol.  
4. On free Starter, keep the site to **Home** (and 404 if Webflow created it). Add the other sitemap pages only after Basic is active.  
5. Build **Home hero** (navy, type, two buttons) and confirm it matches §03.2 with no image.  
6. Duplicate the primary button as a Symbol.  
7. Publish to `veriterm.webflow.io` (or whatever slug Webflow assigns) and look at it on your phone.

### Session 2

Home remaining sections (pillars → product frame image → amendment cards → financial → audiences → security → close). Crop `product-frame-desktop.png` / `product-frame-mobile.png` from the existing homepage draft.

### Session 3

Request a demo form (fields exactly as §08) → email to Brody. Success and error states. Then Product, How it works, Solutions, Security, Contact, Privacy, Terms, 404.

### Session 4 (after domain)

Connect `veriterm.ca` and `www.veriterm.ca`. Use **the DNS records Webflow shows at that time**. Do not change MX / SPF / DKIM / DMARC except as a mail host instructs when `hello@veriterm.ca` is set up. Point form notifications at Brody’s working email until that mailbox (or Cloudflare Email Routing) exists. Fill title tags. Analytics only after the launch checklist item is checked.

### Breakpoints and browsers

Webflow native breakpoints. QA 1440, 1280, 992, 768, 390. Current Safari, Chrome, Firefox, Edge, iOS Safari.

### Accessibility

WCAG 2.2 AA target. Navy on white / white on navy. Steel is captions only. Visible labels (not placeholder-only). Focus rings. Status words (“Resolved”) not colour alone.

### Analytics

One tool later: Plausible **or** GA4, not both. Events: `cta_request_demo` (with location), `form_demo_submit`, `signin_click`. **Launch gate:** analytics and consent approved before publishing tracking. Default V1: **no analytics** until that gate.

### Do not

- Restyle the logo or invent a second tagline  
- Add pricing, a blog, Stripe, or file uploads  
- Rebuild Streamlit in Webflow  
- Use Webflow AI to rewrite copy  
- Use stock photography or Unsplash  
- Paste Cursor CSS  

### QA checklist

- [ ] Header/footer links resolve  
- [ ] Every Request a Demo goes to `/request-demo`  
- [ ] Form submits to Brody; success and error states work  
- [ ] Sign In hidden or hits `APP_URL`  
- [ ] Product-frame caption visible  
- [ ] No LeaseAI, no purple, no emoji, no photos  
- [ ] Privacy and Terms are the interim copy, not “placeholder”  
- [ ] 404 works  
- [ ] Favicon is the V  
- [ ] Mobile: no horizontal scroll  
- [ ] Title tags match §10  
- [ ] Claim register in §09 reviewed before `/security` goes live  

### Pre-launch gates (not required to start building)

| Gate | Status |
|---|---|
| `PRIMARY_DOMAIN` | Done — `veriterm.ca` |
| `APP_URL` | Open — hide Sign In |
| `DEMO_INBOX` | Open — Brody’s working email until `hello@veriterm.ca` |
| Security claims evidenced | Open |
| Counsel Privacy/Terms | Interim copy is OK to start; replace before heavy promotion |
| Analytics/consent | Off until approved |
| Logo SVG | Optional |
| Photography | Not used |

---

## Asset register (V1)

| Asset | Source | Licence | Use |
|---|---|---|---|
| Homepage draft PNG | Brody / design mock | Original | Layout reference only |
| `veriterm-logo.png` | Brand kit | Original | Header |
| `veriterm-logo-dark.png` | Brand kit | Original | Dark surfaces |
| `veriterm-mark.png` | Brand kit | Original | Favicon / small nav |
| `product-frame-desktop.png` | Crop of original mock | Original | Home / product |
| `product-frame-mobile.png` | Crop of original mock | Original | Home mobile |
| `og-veriterm.png` | To make (navy + lockup + H1) | Original | Social |
| Line icons | Drawn in Webflow | Original | Pillars / security |
| Stock photography | **None** | — | — |

---

*Document owner: Brody, Veriterm Contract Intelligence Inc. · Vancouver, BC · Version 1.1 · December 2026*
