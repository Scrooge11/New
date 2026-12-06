# Cusano Building Advisory: Decisions and Launch Checklist

Prepared by Next Wave Digital Consulting, December 2026. `python3 tools/launch_check.py` lists what is still open on the site and exits non-zero until it is all filled in.

## 1. Decisions for Don (and Colin)

| # | Decision | Our recommendation | Why it matters |
|---|---|---|---|
| D1 | **Name** | **Cusano Building Advisory** (no "&"). Alternatives: Cusano Building Advisors; Don Cusano Building Advisory; Cusano Building & Advisory | No "Cusano Building/Advisory" business found in MA. Avoid "Cusano Construction": firms in Bradenton FL and Westchester NY/Fairfield CT already use it. TJ Cusano Remodeling (Raymond NH) is nearby but has a different name. |
| D2 | **Domain** | Register **cusanobuildingadvisory.com** now; also **cusanobuilding.com** and **doncusano.com** as redirects | All showed available in a live Wix check on 2026-12-06. Domains go fast, so buy them before announcing anything. |
| D3 | **Hourly rate** | **$250/hr**, reviewed yearly | Above generic consultants ($75–$200) and below national call-a-builder services ($350–$375). See `Pricing-Rationale.md`. |
| D4 | **Monthly plans** | $1,000 / $2,250 / $4,000, plus $1,500 Contractor Advisory | In line with residential owner's reps and contractor coaching |
| D5 | **Referral fees from subs** | **Take none**, and say so | A paid advisor taking undisclosed money from subs risks MA commercial-bribery law (c.271 §39), Chapter 93A and FTC rules. The site currently promises disclosure "before you hire them", which works either way. |
| D6 | **Bidding on advised projects** | Don't. The site says so on the FAQ and About pages. | Keeps Don clearly on the client's side. If he contracts or supervises work, HIC registration and a CSL apply, and the HIC number must appear in ads. |
| D7 | **Appraisals** | Sell "construction cost estimates" and "cost-to-complete", not appraisals, unless Don holds a current MA appraiser licence | Under M.G.L. c.112 §174, only licensed or certified appraisers may use the title "appraiser". |
| D8 | **Lender details** | Give the lender's legal name and licence or NMLS status, and have counsel approve the disclosure wording | Residential consumer construction loans need a MA mortgage lender licence. Business-purpose loans generally don't. Construction-to-permanent loans can bring in RESPA affiliated-business disclosure. |
| D9 | **Base town and site-visit radius** | Don's home base; 30 miles included | Drives travel fees and the contact-page map |
| D10 | **Hours and phone** | A dedicated business number (Google Voice or similar) | Keeps family and client calls separate |
| D11 | **Service levels** | Confirm the reply times the site promises: fit-call requests within one business day; Advisor on Call within two business days; Build Partner within one; Owner's Advisor same business day. Short written notes after each session, included in the price. | Published promises have to be kept (93A) |
| D12 | **Commercial work** | Residential only at launch (the form no longer offers "commercial") | Keeps the offer focused; add it later if Don wants it |
| D13 | **Buyer walk-through** | Keep it only as framed: for buyers who already have an inspection report, pricing their planned renovations, not judging the house's condition | Paid condition reporting on a 1–4 family home in a sale is licensed home inspection (M.G.L. c.112 §§221–222) |

## 2. Owner to supply

- [ ] Phone number for the site
- [ ] Base town
- [ ] Confirmed office hours (the site currently says Mon to Fri, 8am to 5pm)
- [ ] **Professional photo of Don**, ideally on a job site in natural light, plus 2–3 detail shots (hands, tools, plans). Replaces the dark "Founder" panels on Home and About.
- [ ] One or two sentences in Don's own words for the About page quote
- [ ] MA CSL and HIC numbers, if current; otherwise those lines come off the site
- [ ] Lender legal name and licence/NMLS wording

## 3. Set-up steps (NWDC can do these with your logins)

1. **Domain:** register cusanobuildingadvisory.com (plus the two redirects). Turn on privacy protection.
2. **Email:** create hello@ and don@ (Google Workspace or Microsoft 365). Then publish SPF, DKIM and DMARC records.
3. **Hosting:** deploy on Netlify (free tier works). New site from this repo, base directory `cusano-advisory`, publish directory `site`. Add the custom domain and HTTPS.
4. **Forms:** in Netlify, Forms, set notifications for the "fit-call" form to hello@. Send a test submission and confirm it arrives.
5. **Payments:** create Stripe (or Square) payment links for the first session ($250), the 5- and 10-hour packs, and each fixed fee. Set the monthly plans up as subscriptions. Email the links after the fit call.
6. **Scheduling (optional):** a Google Calendar appointment schedule or Calendly page for paid sessions. Keep fit calls request-only, as they are now.
7. **Google Business Profile:** set up as a service-area business with no public address. Category: "Construction consultant". Use the same name, phone and website as the site.
8. **Analytics:** privacy-friendly (Plausible) or GA4 with no advertising features. Add the snippet where the comment in `<head>` says.
9. **Search Console:** verify the domain and submit `sitemap.xml`.

## 4. Business set-up (recommended, outside NWDC's scope)

- [ ] Form an LLC (MA Secretary of the Commonwealth) and get an EIN. Open a business bank account.
- [ ] **Professional liability (errors and omissions) insurance** for advisory work, plus general liability for site visits. This is the most important protection for a paid advisor. Once it is in place, add "Insured for professional liability" to the About page.
- [ ] A Massachusetts attorney reviews `Engagement-Letter-Template.md`, the financing page and the disclaimers.
- [ ] An accountant sets up invoicing, sales-tax status (advisory services are generally not taxable in MA; confirm) and quarterly estimates.

## 5. Website copy rules (keep these when editing)

- Say "advisory", "consulting", "review", "walk-through", "cost estimate".
- Never say "inspection", "inspector", "appraisal", "certified", "code-approved" or "guaranteed to pass".
- Keep the footer disclaimer on every page. Don is not a building official, home inspector, architect, engineer or appraiser.
- Financing: name the lender and show its licence or NMLS ID if it is licensed. State that clients are never required to use it. Publish no rates unless Regulation Z disclosures go with them.
- Disclose any financial relationship with trade partners, or state that there are none.
- The free call is a "fit call: no technical advice". All consultations are paid.
- If Don works outside Massachusetts, recheck licensing, title and lending rules for each state.

## 6. Quality evidence for this build (NWDC standard)

Lighthouse mobile scores and measurements were taken in this build session; they are not asserted.

| Check | Result |
|---|---|
| Lighthouse, mobile (home, pricing, contact, about, services; 2 runs each) | Performance 100 · Accessibility 100 · Best practices 100 · SEO 100 |
| Lighthouse, financing and FAQ | 100 · 100 · 100 · 100 |
| Largest Contentful Paint (time until the main content shows) | about 1.1 s |
| Cumulative Layout Shift (how much the page jumps while loading) | 0.000 |
| axe accessibility, all 11 pages at 1280 and 390 px | 0 violations |
| NWDC `audit_runtime` at 320/360/390/768/1280 | PASS |
| Page weight | about 150–165 KB per page; fonts 50 KB (3 files, self-hosted); no third-party requests |
