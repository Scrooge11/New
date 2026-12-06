"""Every business fact, price and placeholder for the Cusano Building Advisory site lives here.
Edit this file, then run:  python3 src/gen_site.py   (writes into site/).
Placeholders render as <span class="ph"> and are listed by tools/launch_check.py until filled.
"""

NAME = "Cusano Building Advisory"
PERSON = "Don Cusano"
SITE_URL = "https://www.cusanobuildingadvisory.com"   # domain verified available (Wix check 2026-12-06), not yet registered
EMAIL = "hello@cusanobuildingadvisory.com"            # live once the domain and mailbox exist
PHONE = None            # e.g. "(781) 555-0123". None renders a placeholder.
PHONE_E164 = None       # e.g. "+17815550123"
REGION = "Massachusetts"
AREA_LINE = "Waltham · Belmont · Westford"
AREA_SENTENCE = "Waltham, Belmont, Westford and the towns around them"
BASE_TOWN = None        # e.g. "Waltham". None renders a placeholder; site visits are measured from here.
VISIT_RADIUS = 30       # miles included in site-visit fees
YEARS = "40+"           # owner-stated: over 40 years as a general contractor
CSL = None              # MA Construction Supervisor License number, if current
HIC = None              # MA Home Improvement Contractor registration number, if current
LENDER_NAME = None      # legal name of the family's lending company
LENDER_LICENSE = None   # business-purpose statement or licence/NMLS wording agreed with counsel
HOURS = "Mon to Fri, 8am to 5pm"   # proposed; confirm with Don
HOURS_CONFIRMED = False
MOSCA_APPROVED = False  # Joe Mosca has agreed to be named on the site
MOSCA_QUOTE = None      # Joe's own words, once he provides them

# Owner-stated service area (Waltham / Belmont / Westford area and surrounding).
# (name, latitude, longitude, anchor) - anchors are drawn larger on the map.
TOWNS = [
    ("Westford", 42.579, -71.437, True), ("Waltham", 42.376, -71.236, True), ("Belmont", 42.396, -71.179, True),
    ("Chelmsford", 42.599, -71.367, False), ("Lowell", 42.633, -71.316, False), ("Tyngsborough", 42.667, -71.424, False),
    ("Littleton", 42.535, -71.488, False), ("Acton", 42.485, -71.433, False), ("Carlisle", 42.529, -71.349, False),
    ("Billerica", 42.558, -71.269, False), ("Bedford", 42.491, -71.276, False), ("Burlington", 42.504, -71.196, False),
    ("Concord", 42.460, -71.349, False), ("Lincoln", 42.426, -71.304, False), ("Lexington", 42.447, -71.225, False),
    ("Woburn", 42.479, -71.152, False), ("Arlington", 42.415, -71.157, False), ("Watertown", 42.371, -71.183, False),
    ("Weston", 42.367, -71.303, False), ("Newton", 42.337, -71.209, False), ("Wayland", 42.363, -71.361, False),
    ("Sudbury", 42.384, -71.416, False), ("Boxborough", 42.491, -71.505, False), ("Winchester", 42.452, -71.137, False),
]

# ---------------------------------------------------------------- Pricing (USD)
# Benchmarked Dec 2026 (business/Pricing-Rationale.md): seasoned builder consult calls $350-$375/hr;
# MA construction experts $295/hr; residential owner's reps $3,000-$8,000/month; contractor coaching $1,000-$4,000/month.
RATE = 250
FIRST_SESSION = "One-hour first session ($250), including up to 15 minutes reviewing anything you send ahead."
INCREMENTS = "After that, sessions have a 30-minute minimum and are billed in 15-minute increments."
PACKS = [
    ("5-hour pack", 1150, "$230 an hour, valid for 12 months"),
    ("10-hour pack", 2150, "$215 an hour, valid for 12 months"),
]

# Homeowners: basements and remodels
HOME_FIXED = [
    ("Basement & Remodel Plan", "950", "Don walks the space with you (up to 2 hours), then gives you a written plan: scope and sequence, a realistic budget range, what will need permits and licensed trades, and the questions to ask every contractor you interview.", "basement-plan"),
    ("Plan & Bid Review", "750", "Your drawings and up to three contractor bids compared line by line: scope gaps, allowances, exclusions and pricing. Written summary and a 60-minute call. Projects over $500k: $1,250.", "plan-bid-review"),
    ("Site Visit", "450", "Up to 90 minutes on site within 30 miles, with written notes. Useful before you sign, mid-job, or when something doesn't look right.", "site-visit"),
    ("Code & Permit Path Review", "595", "For one property in one town: zoning, building, conservation, board of health and historic triggers, the permit sequence and the licensed professionals the project needs. A planning roadmap, not a code determination.", "code-permit"),
    ("Renovation Planning Walk-Through", "550", "For buyers who already have a home inspection report. Don walks the house with you and prices the renovations you plan. It does not assess the condition of the house or its systems and is not a home inspection.", "renovation-walk"),
]

# Monthly plans (mostly homeowners and owner-builders)
RETAINERS = [
    {
        "name": "Advisor on Call", "price": 1000, "slug": "on-call",
        "for": "Smaller remodels and owner-builders who want a builder to call.",
        "items": ["4 hours a month of calls, video and document review",
                  "Questions by email or text, answered within two business days",
                  "Photo and drawing review between calls",
                  "Extra hours at $225"],
        "terms": "Month to month. Cancel with 30 days' notice.",
    },
    {
        "name": "Build Partner", "price": 2250, "slug": "build-partner", "rec": True,
        "for": "Basements, additions and major remodels from permit to punch list.",
        "items": ["8 hours a month, plus a 30-minute weekly check-in",
                  "2 site visits a month within 30 miles",
                  "Review of draws, change orders and schedule",
                  "Introductions to trades Don has worked with",
                  "Replies within one business day",
                  "Extra hours at $225"],
        "terms": "3-month minimum, then month to month.",
    },
    {
        "name": "Owner's Advisor", "price": 4000, "slug": "owners-advisor",
        "for": "Custom homes and large renovations, with Don involved every week.",
        "items": ["15 hours a month, plus a 45-minute weekly check-in",
                  "4 site visits a month within 30 miles",
                  "Bid leveling, draw and change-order review",
                  "Subcontractor and supplier sourcing",
                  "Same-business-day replies",
                  "Extra hours at $225"],
        "terms": "3-month minimum, then month to month.",
    },
]

# Builders, contractors and developers
BUILDER_PLANS = [
    {"name": "First Build Program", "price": "4,500", "unit": "per project", "slug": "first-build",
     "for": "Contractors buying or building their first house to break into real estate.",
     "items": ["Deal and budget review before you commit", "Permit path for your town", "Sub and supplier line-up from Don's network",
               "Schedule and draw plan", "3 site visits and 60 days of calls", "Construction loan application support"]},
    {"name": "Contractor Advisory", "price": "1,500", "unit": "a month", "slug": "contractor", "rec": True,
     "for": "General contractors running single-family, multi-family, multi-unit and condo projects.",
     "items": ["6 hours a month on live jobs", "Estimates and bids checked before they go out", "Sequencing, subs and town-board strategy",
               "Problem solving when a job goes sideways", "Month to month, 30 days' notice"]},
    {"name": "Growth Advisory", "price": "3,000", "unit": "a month", "slug": "growth",
     "for": "Trade businesses ready to grow: crews, pricing, equipment and new lines of work.",
     "items": ["10 hours a month plus a monthly strategy session", "Pricing, estimating and job costing", "Crews, subs and when to hire",
               "Equipment and seasonal lines like snow plowing", "A 12-month growth plan you can run", "3-month minimum"]},
]
BUILDER_FIXED = [
    ("Pre-Construction Kickoff", "1,500", "About half a day before you break ground: plans, budget, schedule, contracts, scope gaps and sub line-up, with one site visit.", "kickoff"),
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

# ---------------------------------------------------------------- What Don knows
TRADES = ["Plastering", "Carpentry", "Electrical", "Plumbing", "Landscaping", "Snow plowing", "General contracting", "Business development"]

HOME_HELP = [
    ("Basements", "Finishing a basement is mostly about what you can't see: water, drainage, egress, ceiling height, mechanicals and what the town will require. Don helps you plan it so the finished room stays dry and is ready for the town's inspections."),
    ("Remodels", "Kitchens, baths, additions and whole-house renovations in older homes, where every wall hides a surprise. Don helps you set the scope, sequence the trades and keep the budget honest."),
    ("Choosing a contractor", "Bids that don't describe the same job, allowances that are too low, payment schedules that front-load the money. Don reads them with you before you sign."),
    ("When something goes wrong", "A stalled job, a dispute over extras, work that doesn't look right. A site visit and a straight answer from someone who has seen it before."),
]

BUILDER_HELP = [
    ("Your first house", "Contractors who want to stop working for someone else's profit. Don has helped tradespeople with their first house so they can break into real estate."),
    ("Single and multi-family", "Single-family homes, two-families, multi-unit buildings and condos: budgets, sequencing, subs, town boards and the decisions that make or lose the margin."),
    ("Estimating and bids", "Estimates that cover the real job, bids that win without giving the work away, and change orders written so they get paid."),
    ("Growing the business", "Pricing, crews, equipment and new lines of work. Don helped Joe Mosca grow J. Mosca Landscape & Design in Waltham into a multi-million-dollar business."),
]

STEPS = [
    ("Fit call", "Fifteen minutes by phone to hear what you're building and confirm Don is the right person. No technical advice on this call.", True),
    ("Choose how to work", "Book an hour, buy a pack, pick a fixed-fee package or set up a monthly plan. You get a short engagement letter.", False),
    ("Prepay and send the details", "Pay online, then send drawings, bids, photos and questions ahead so your paid time goes to answers.", False),
    ("Build with Don on call", "Calls, site visits and reviews as the job moves, with short written notes after each session.", False),
]

FAQ = [
    ("Getting started", [
        ("Is the first call free?", "The 15-minute fit call is free. It's there to hear what you're building and decide whether Don is the right person, and to explain how paid sessions work. It isn't a consultation, so Don won't give technical advice or review documents on that call. Advice starts with a paid session."),
        ("Why don't you offer free consultations?", "Because the advice is the job. The first real conversation about a project is often the most useful one, so Don prepares for it. The fit call is free so you can check he's right for you before you pay."),
        ("What area do you cover?", "Waltham, Belmont, Westford and the towns around them, from Lowell and Chelmsford down to Newton and Weston. Site visits within 30 miles of our base are included; advice by phone and video works anywhere."),
        ("How do I book?", "Request a fit call on the contact page. After the call you'll get a link to book and pay for your first session or set up a plan."),
    ]),
    ("Homeowners", [
        ("Will Don build my basement or remodel?", "Cusano Building Advisory is an advisory service. Don's job is to be on your side of the table, so we don't bid on the projects we advise on. He'll help you plan the work and find, compare and hire the right contractor."),
        ("Is this a home inspection?", "No. Don is not a licensed home inspector, and nothing we provide is a home inspection. The Renovation Planning Walk-Through is for buyers who already have an inspection report and want help pricing the renovations they plan."),
        ("Can Don tell me whether my project meets code?", "He can tell you what the code and your town are likely to require, help you prepare and point out problems he sees. He is not a building official, and only your local building department can approve plans or pass an inspection."),
    ]),
    ("Builders and contractors", [
        ("I've never built a house to sell. Can Don help?", "Yes. That's what the First Build Program is for: the numbers, the permit path, the subs, the schedule and the construction loan, with Don on call for the first 60 days."),
        ("Do you work on multi-family and condo projects?", "Yes. Don advises general contractors on single-family homes, two-families, multi-unit buildings and condos."),
        ("Can you help me grow my business, not just one job?", "That's Growth Advisory: pricing, estimating, crews, equipment and new lines of work, with a 12-month plan. Don helped J. Mosca Landscape & Design grow into a multi-million-dollar business."),
        ("Do you get paid by the subcontractors you recommend?", "Not without telling you. If we would receive any referral fee or commission, we disclose it before you hire anyone we introduce, and you always hire and pay trades directly."),
    ]),
    ("Fees and financing", [
        ("What does an hour cost?", f"${RATE} an hour. The first session is a one-hour minimum and includes up to 15 minutes reviewing anything you send ahead. After that, sessions have a 30-minute minimum and are billed in 15-minute increments."),
        ("Can I cancel a monthly plan?", "Advisor on Call and Contractor Advisory are month to month with 30 days' notice. Build Partner, Owner's Advisor and Growth Advisory have a 3-month minimum, then run month to month."),
        ("Can you finance my project?", "Our family's lending company provides construction loans to builders and investors. Loans are subject to the lender's own underwriting and approval, and using it is never required to work with Don."),
        ("Do appraisals come with the loan?", "We provide construction cost estimates and budget reviews, not appraisals of market value. Where a lender needs an appraisal, it comes from a state-licensed or certified appraiser."),
    ]),
]

DISCLAIMER = ("Cusano Building Advisory provides construction and business advice and cost estimates. Don Cusano is not a building official, home inspector, licensed electrician or plumber, licensed architect, professional engineer or real estate appraiser, and our advice is not an inspection, permit approval, appraisal or certification of code compliance. Your local building official has final authority on the building code. Nothing on this site is legal, tax or investment advice. Construction loans are made by a separate family-owned lending company, subject to its approval.")
