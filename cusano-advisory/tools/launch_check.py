"""Launch checker for the Cusano Building Advisory site.
Lists every placeholder still on the site and every owner-confirmation item, and fails (exit 1)
while any remain. Run before every deploy:  python3 tools/launch_check.py
"""
import os, re, sys, glob
HERE = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(HERE, '..', 'site')
sys.path.insert(0, os.path.join(HERE, '..', 'src'))
import content as C

problems = []
where = {}
for f in sorted(glob.glob(os.path.join(SITE, '*.html'))):
    s = open(f, encoding='utf-8').read()
    for m in set(re.findall(r'data-ph="([^"]+)"', s)):
        where.setdefault(m, []).append(os.path.basename(f))
    if '{{' in s or 'TODO' in s:
        problems.append(f'{os.path.basename(f)}: template token or TODO left in page')
for m, pages in sorted(where.items()):
    shown = ', '.join(sorted(pages)) if len(pages) < 6 else f'{len(pages)} pages'
    problems.append(f'placeholder [{m}] on {shown}')

confirm = [
    (C.PHONE, 'Business phone number (content.PHONE / PHONE_E164)'),
    (C.BASE_TOWN, 'Base town for site-visit radius and map (content.BASE_TOWN)'),
    (C.HOURS_CONFIRMED, 'Office hours confirmed by Don (content.HOURS_CONFIRMED)'),
    (C.LENDER_NAME, "Affiliated lender's legal name (content.LENDER_NAME)"),
    (C.LENDER_LICENSE, 'Lender business-purpose / license wording approved by counsel (content.LENDER_LICENSE)'),
    (C.MOSCA_APPROVED, 'Joe Mosca approves being named, and the multi-million-dollar wording (content.MOSCA_APPROVED)'),
]
for val, label in confirm:
    if not val:
        problems.append('content.py: ' + label)

manual = [
    'Domain cusanobuildingadvisory.com registered and pointed at the host; hello@ mailbox working',
    'Real photo of Don replaces the portrait panel (about page)',
    'AI ambiance photos reviewed; swap in real project photos where Don has them (site/assets/img/IMAGE-LICENCE.md)',
    'Lender confirms it makes business-purpose loans only, or holds the licenses for consumer loans',
    'A line from Don in his own words (about page quote)',
    'CSL / HIC numbers shown only if current; removed from the page if not held',
    'Don confirms: no referral fees from trade partners, OR the disclosure wording is changed',
    'Don confirms: does not bid on projects he advises on (FAQ + about)',
    'Massachusetts attorney reviews the financing page, disclaimers and engagement letter',
    'Netlify form notifications set to the business inbox; a test submission received',
    'Payment links (Stripe or Square) created for sessions, packs and plans',
    'Analytics property created and snippet added (privacy-friendly, no ad cookies)',
]

print(f'Cusano Building Advisory launch check: {len(problems)} blocking item(s)\n')
for p in problems:
    print('  BLOCK  ' + p)
print('\nManual checks before launch:')
for m in manual:
    print('  [ ]    ' + m)
sys.exit(1 if problems else 0)
