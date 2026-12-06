"""Every business fact, price and placeholder for the Cusano Building Advisory site lives here.
Edit this file, then run:  python3 src/gen_site.py   (writes into site/).
Placeholders render as <span class="ph"> and are listed by tools/launch_check.py until filled.
"""

NAME = "Cusano Building Advisory"
NAME_AMP = "Cusano Building Advisory"
PERSON = "Don Cusano"
SITE_URL = "https://www.cusanobuildingadvisory.com"   # domain verified available (Wix check 2026-12-06), not yet registered
EMAIL = "hello@cusanobuildingadvisory.com"            # live once the domain and mailbox exist
PHONE = None            # e.g. "(978) 555-0123". None renders a placeholder.
PHONE_E164 = None       # e.g. "+19785550123"
REGION = "Massachusetts"
BASE_TOWN = None        # e.g. "Westford". None renders a placeholder; site visits are measured from here.
VISIT_RADIUS = 30       # miles included in site-visit fees
YEARS = "40+"           # owner-stated: over 40 years as a general contractor
CSL = None              # MA Construction Supervisor License number, if current
HIC = None              # MA Home Improvement Contractor registration number, if current
LENDER_NAME = None      # legal name of the family's lending company
LENDER_LICENSE = None   # e.g. "MA Mortgage Lender License ML0000 · NMLS #000000", or the business-purpose-only statement agreed with counsel
HOURS = "Mon to Fri, 8am to 5pm"   # proposed; confirm with Don
HOURS_CONFIRMED = False
FOUNDED = "2026"

# ---------------------------------------------------------------- Pricing (USD)
# Benchmarked Dec 2026: seasoned builder consult calls $350-$375/hr; MA construction experts $295/hr;
# generic consultants and owner's reps $75-$200/hr; residential owner's reps $3,000-$8,000/month.
RATE = 250
FIRST_SESSION = "One-hour first session ($250), which includes up to 15 minutes reviewing anything you send ahead."
INCREMENTS = "After that, sessions have a 30-minute minimum and are billed in 15-minute increments."
PACKS = [
    ("5-hour pack", 1150, "$230 an hour, valid for 12 months"),
    ("10-hour pack", 2150, "$215 an hour, valid for 12 months"),
]
RETAINERS = [
    {
        "name": "Advisor on Call", "price": 1000, "slug": "on-call",
        "for": "Owner-builders, smaller renovations and contractors who want a sounding board.",
        "items": ["4 hours a month of calls, video and document review",
                  "Questions by email or text, answered within two business days",
                  "Photo and drawing review between calls",
                  "Extra hours at $225"],
        "terms": "Month to month. Cancel with 30 days' notice.",
    },
    {
        "name": "Build Partner", "price": 2250, "slug": "build-partner", "rec": True,
        "for": "Additions, major renovations and custom homes from permit to punch list.",
        "items": ["8 hours a month, plus a 30-minute weekly check-in",
                  "2 site visits a month within 30 miles",
                  "Review of draws, change orders and schedule",
                  "Introductions to Don's trade partners",
                  "Replies within one business day",
                  "Extra hours at $225"],
        "terms": "3-month minimum, then month to month.",
    },
    {
        "name": "Owner's Advisor", "price": 4000, "slug": "owners-advisor",
        "for": "Larger custom homes where you want Don in your corner every week.",
        "items": ["15 hours a month, plus a 45-minute weekly check-in",
                  "4 site visits a month within 30 miles",
                  "Bid leveling, draw and change-order review",
                  "Subcontractor and supplier sourcing",
                  "Same-business-day replies",
                  "Extra hours at $225"],
        "terms": "3-month minimum, then month to month.",
    },
]
CONTRACTOR_PLAN = ("Contractor Advisory", 1500, "6 hours a month of estimating, bid strategy and live-job problem solving, for general contractors and trade businesses.")
FIXED = [
    ("Plan & Bid Review", "750", "One plan set and up to three bids compared line by line: scope gaps, allowances, exclusions and unit pricing. Written summary and a 60-minute review call. Projects over $500k: $1,250.", "plan-bid-review"),
    ("Code & Permit Path Review", "595", "For one property in one town: zoning, building, conservation, board of health and historic triggers, the permit sequence, the documents you'll need and which licensed professionals the project requires. Checklist and a 60-minute call. A planning roadmap, not a code determination.", "code-permit"),
    ("Site Visit", "450", "Up to 90 minutes on site within 30 miles, with written notes. Extra time on site at $250 an hour.", "site-visit"),
    ("Pre-Construction Kickoff", "1,500", "About half a day: plan and budget check, schedule and contract review, scope gaps, one site visit and introductions to trade partners.", "kickoff"),
    ("Renovation Planning Walk-Through", "550", "For buyers who already have a home inspection report. Don walks the house with you and prices the renovations you're planning: what they take, in what order and roughly what they cost. It does not assess the condition of the house or its systems and is not a home inspection.", "renovation-walk"),
    ("Budget & Cost-to-Complete Estimate", "750+", "A line-item construction cost estimate for a planned project or a job in progress, from $750. Not an appraisal of market value.", "estimate"),
]
TERMS = [
    ("Prepaid", "Sessions, packs and fixed fees are paid when booked. Monthly plans bill on the 1st of each month. Card or bank transfer."),
    ("Rescheduling", "24 hours' notice for calls and 48 hours for site visits. Later cancellations are billed at 50%."),
    ("Rollover", "Unused monthly-plan hours roll over one month, up to half of the monthly allotment. Pack hours are valid for 12 months; if you end a pack early, unused hours are refunded."),
    ("Our promise", "If we cancel a session or can't deliver a service you've paid for, the unused fee is refunded in full."),
    ("Written notes", "Short written notes after each session are included: what was decided, what to watch and what to do next."),
    ("Travel", "Included within 30 miles. Beyond that, the IRS mileage rate plus travel time at half the hourly rate."),
    ("In writing", "Every engagement starts with a short letter setting out scope, fees and the limits of advice."),
    ("Rates", "Reviewed once a year. Monthly-plan clients keep their rate for the length of their build."),
]

# ---------------------------------------------------------------- Services
SERVICES = [
    {"slug": "hourly", "nav": "Hourly advice", "icon": "phone", "title": "Expert answers by the hour",
     "short": "Book Don's time for a specific question, a decision you're stuck on or a second opinion before you sign.",
     "body": "Bring the drawings, the bid, the photos or the problem. Don has spent more than forty years on job sites, starting with a trowel and then running whole projects as a general contractor. Many questions can be settled in a single session.",
     "points": ["Second opinions on bids, contracts and change orders", "What to build first, and what can wait", "Trade questions: framing, electrical, plumbing, plaster, drainage", "How to handle a problem with a contractor or sub", "Material and product choices that hold up", "Phone, video or on site"],
     "price": f"${RATE} an hour", "more": ("See hourly rates", "pricing.html#hourly")},
    {"slug": "monthly", "nav": "Monthly advisory", "icon": "calendar", "title": "Monthly advisory through your build",
     "short": "A 40-year builder on call from permit to punch list, with set hours, site visits and quick replies.",
     "body": "Most expensive mistakes happen between meetings. A monthly plan gives you hours to use as the job needs them, regular check-ins and site visits, and someone who reads every change order before you approve it.",
     "points": ["Set hours each month, used when you need them", "Weekly check-ins on the larger plans", "Site visits at the moments that matter", "Draw, schedule and change-order review", "Quick replies by email or text", "3-month minimum on the larger plans"],
     "price": "From $1,000 a month", "more": ("Compare monthly plans", "pricing.html#plans-h")},
    {"slug": "codes", "nav": "Codes and permits", "icon": "book", "title": "Town code and permit navigation",
     "short": "Every town reads the code a little differently. Know the permit path, the inspections and the local sticking points before you start.",
     "body": "Massachusetts runs one state building code, but every town has its own zoning, conservation commission, board of health and habits at the counter. Don maps what your project will trigger in your town, in what order, and which licensed professionals you'll need. He is not a building official; the local inspector always has the final word.",
     "points": ["Zoning, building, conservation and septic triggers", "Permit sequence and timing", "Inspection checkpoints and what gets flagged", "When you need a stamped plan or an engineer", "Preparing for a meeting with the building department", "Written checklist for your town"],
     "price": "From $595", "more": ("Code & Permit Path Review", "pricing.html#code-permit")},
    {"slug": "reviews", "nav": "Plan and bid review", "icon": "clipboard", "title": "Plan, bid and budget review",
     "short": "Compare bids line by line, find the gaps before they become change orders, and get a budget you can trust.",
     "body": "Bids rarely describe the same job. Don levels them line by line, flags allowances that are too low and exclusions that will come back as extras, and gives you a cost estimate built from four decades of real jobs.",
     "points": ["Up to three bids leveled side by side", "Scope gaps, allowances and exclusions", "Contract and payment-schedule review", "Line-item cost estimates", "Cost-to-complete on a job in progress", "Written summary and review call"],
     "price": "From $750", "more": ("Review packages", "pricing.html#fixed-h")},
    {"slug": "network", "nav": "Trusted trades", "icon": "network", "title": "Trusted trades and better pricing",
     "short": "Introductions to subcontractors and suppliers Don has worked with for years. Don can often get his clients better pricing.",
     "body": "Good subs are booked solid and don't advertise. Monthly clients get introductions to electricians, plumbers, framers, plasterers, landscapers and suppliers Don has worked with, and the benefit of relationships built over a career. Always confirm a contractor's license and insurance before you hire. We take no undisclosed payments: if we would receive any referral fee or commission, we tell you before you hire anyone we introduce.",
     "points": ["Subcontractors Don has worked with", "Supplier relationships and trade pricing", "Help scoping and hiring the right sub", "Introductions included in monthly plans", "Any payment to us disclosed before you hire", "You always hire and pay trades directly"],
     "price": "Included in monthly plans", "more": ("Monthly plans", "pricing.html#plans-h")},
    {"slug": "financing", "nav": "Financing", "icon": "bank", "title": "An introduction to our family's lender",
     "short": "The Cusano family also owns a separate lending company that provides construction loans. Clients can ask for an introduction.",
     "body": "Financing is not an advisory service. It is offered by a separate company owned by the Cusano family. Clients can ask to be introduced; rates and terms are discussed only with the lender. You are never required to use it, and you can finance with any lender you choose.",
     "points": ["Introduction on request", "Separate company, separate terms", "Rates and terms discussed only with the lender", "Never a condition of working with Don", "Any lender you choose", "Loans subject to the lender's approval"],
     "price": "Separate family company", "link": "financing.html", "affiliate": True},
]

AUDIENCES = [
    ("01", "Homeowners", "Building, adding on or renovating, and wanting someone experienced on their side of the table, not the contractor's."),
    ("02", "Owner-builders", "Running their own project and needing a builder to call before the expensive decisions: sequence, subs, budget and code."),
    ("03", "General contractors", "Who want a second set of eyes on an estimate, a tricky detail, a code question or a job that's gone sideways."),
]

STEPS = [
    ("Fit call", "Fifteen minutes by phone to hear what you're building and confirm Don is the right person. No technical advice on this call.", True),
    ("Choose how to work", "Book an hour, buy a pack, pick a fixed-fee review or set up a monthly plan. You get a short engagement letter.", False),
    ("Prepay and send the details", "Pay online, then send drawings, bids, photos and questions ahead so your paid time goes to answers.", False),
    ("Build with a builder on call", "Calls, site visits and reviews as the job moves, with short written notes after each session.", False),
]

TRADES = ["Plastering", "Carpentry", "Electrical", "Plumbing", "Landscaping", "General contracting"]

FAQ = [
    ("Getting started", [
        ("Is the first call free?", "The 15-minute fit call is free. It's there to hear what you're building and decide whether Don is the right person, and to explain how paid sessions work. It isn't a consultation, so Don won't give technical advice or review documents on that call. Advice starts with a paid session."),
        ("Why don't you offer free consultations?", "Because the advice is the job. The first real conversation about a project is often the most useful one, so Don prepares for it. The fit call is free so you can check he's right for you before you pay."),
        ("How do I book?", "Request a fit call on the contact page. After the call you'll get a link to book and pay for your first session or set up a monthly plan."),
        ("Do you work outside Massachusetts?", "Advice by phone and video works anywhere. Code and permit guidance is focused on Massachusetts towns. Site visits within 30 miles of our base are included in the price; travel beyond that is billed as shown on the pricing page."),
    ]),
    ("Working with Don", [
        ("Will Don build my project?", "Cusano Building Advisory is an advisory service. Don's job is to be on your side of the table, so we don't bid on the projects we advise on. He'll help you find, compare and hire the right builder and trades."),
        ("Is this a home inspection?", "No. Don is not a licensed home inspector, and nothing we provide is a home inspection. The Renovation Planning Walk-Through is for buyers who already have an inspection report and want help pricing the renovations they plan. Always hire a licensed home inspector."),
        ("Can Don tell me whether my project meets code?", "He can tell you what the code and your town are likely to require, help you prepare and point out problems he sees. He is not a building official, and only your local building department can approve plans or pass an inspection."),
        ("Do you do appraisals?", "We provide construction cost estimates, budget reviews and cost-to-complete estimates. These are not appraisals of market value. If your lender needs an appraisal, it must come from a state-licensed or certified appraiser."),
        ("Do you get paid by the subcontractors you recommend?", "Not without telling you. If we would receive any referral fee or commission, we disclose it before you hire anyone we introduce, and you always hire and pay trades directly. If your own contractor is someone Don has worked with, he'll tell you that too."),
    ]),
    ("Fees and billing", [
        ("What does an hour cost?", f"${RATE} an hour. The first session is a one-hour minimum and includes up to 15 minutes reviewing anything you send ahead. After that, sessions have a 30-minute minimum and are billed in 15-minute increments."),
        ("Do unused retainer hours roll over?", "Yes, for one month, up to half of the monthly allotment."),
        ("Can I cancel a monthly plan?", "Advisor on Call and Contractor Advisory are month to month with 30 days' notice. Build Partner and Owner's Advisor have a 3-month minimum, then run month to month with 30 days' notice."),
        ("Is travel included?", "Site visits within 30 miles are included in the price. Beyond that, we charge the IRS mileage rate plus travel time at half the hourly rate."),
    ]),
    ("Financing", [
        ("Do I have to use your lender?", "No. Our affiliated lender is a separate company. Using it is never a condition of working with Don, and you're free to finance with any lender you choose."),
        ("Does the lender pay you for referrals?", "Cusano Building Advisory receives no referral fee. The lender is owned by the Cusano family, so the family may benefit if you choose it. You're free to use any lender."),
    ]),
]

DISCLAIMER = ("Cusano Building Advisory provides construction advice and cost estimates only. Don Cusano is not a building official, home inspector, licensed electrician or plumber, licensed architect, professional engineer or real estate appraiser, and our advice is not an inspection, permit approval, appraisal or certification of code compliance. Your local building official has final authority on the building code. Nothing on this site is legal, tax or financial advice.")
