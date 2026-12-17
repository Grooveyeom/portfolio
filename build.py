#!/usr/bin/env python3
"""Builds index.html (AM default), am/index.html and ae/index.html from shared sections.
Edit text here, run `python3 build.py`, then commit and push.
Copy rules: short, precise sentences; every number that matters is shown as a chart or a big figure."""
import os

HEAD = """<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="color-scheme" content="light">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<title>Jeonghun Yeom, {title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{root}style.css">
</head>
<body>
<a class="skip-link" href="#main">Skip to content</a>
"""

def top(role_label, other_href, other_label):
    return f"""<header class="wrap">
  <div class="top">
    <div class="name">Jeonghun Yeom <span>· {role_label} · Melbourne</span></div>
    <div class="actions">
      <a class="btn" href="mailto:mickey.yeom@gmail.com?subject=Role%20conversation">Email me</a>
      <a class="btn ghost" href="https://www.linkedin.com/in/jhyeom" rel="noopener">LinkedIn</a>
    </div>
  </div>
"""

def hero(h1, sub, kpis, flow):
    k = "".join(f'<div class="kpi"><b>{b}</b><span>{s}</span><em>{e}</em></div>' for b, s, e in kpis)
    f = "".join(f'<a href="#{i}"><i>{n:02d}</i><b>{t}</b><span>{d}</span></a>' for n, (i, t, d) in enumerate(flow, 1))
    return f"""  <div class="hero">
    <h1>{h1}</h1>
    <p class="sub">{sub}</p>
    <div class="kpis">{k}</div>
    <nav class="toc" aria-label="On this page"><p class="toc-label">On this page</p><div class="flow" style="grid-template-columns:repeat({len(flow)},1fr)">{f}</div></nav>
  </div>
</header>
<main class="wrap" id="main">
"""

def sh(id_, step, h2, p=""):
    st = f'<div class="step">{step}</div>' if step else ""
    pp = f"<p>{p}</p>" if p else ""
    return f'<section id="{id_}" aria-labelledby="{id_}-h">\n  <div class="sh">{st}<h2 id="{id_}-h">{h2}</h2>{pp}</div>\n'

# ---------- shared blocks ----------

QUOTA = """<div class="card">
      <h3>Quota attainment</h3><p class="sub">Dashed line = 100% · blue = at or above</p>
      <div class="plot" role="img" aria-label="TeamViewer 2020 to 2024 above 100% every year; Nitro Q1 2026 106%, Q2 86%, Q3 97%">
        <div class="ref" style="bottom:80%"></div>
        <div class="b hi" style="--h:88%;flex:1.6"><span>100%+ every year</span></div>
        <div class="b hi" style="--h:84.8%"><span>106%</span></div>
        <div class="b" style="--h:68.8%"><span>86%</span></div>
        <div class="b" style="--h:77.6%"><span>97%</span></div>
      </div>
      <div class="xrow"><span style="flex:1.6">TeamViewer<br>2020–24</span><span>Nitro Q1<br>ramp</span><span>Nitro<br>Q2</span><span>Nitro<br>Q3</span></div>
      <p class="note">TeamViewer: personal net-new ARR quota. Nitro: quarterly expansion quota; Q2 is a CRM estimate.</p>
    </div>"""

RAMP = """<div class="card">
      <h3>Ramp at Nitro</h3><p class="sub">Incremental ACV per quarter, US$K, 2026</p>
      <div class="hbars" role="img" aria-label="Q1 36K, Q2 125K, Q3 159K">
        <div class="hb"><span class="t">Q1 (ramp)</span><div><div class="fill" style="--w:22.6%"></div></div><span class="n">36</span></div>
        <div class="hb"><span class="t">Q2</span><div><div class="fill" style="--w:78.6%"></div></div><span class="n">125</span></div>
        <div class="hb hi"><span class="t">Q3</span><div><div class="fill" style="--w:100%"></div></div><span class="n">159</span></div>
      </div>
      <div class="big"><b>4.4×</b><span>Q3 vs Q1 incremental ACV</span></div>
      <p class="note">57 deals won in my first 90 days.</p>
    </div>"""

SOURCE = """<div class="card">
    <h3>Closed transactions</h3><p class="sub">Nitro, 1 Jan to 5 Dec 2026</p>
    <div class="split" role="img" aria-label="206 closed renewals and 171 closed new orders and add-ons">
      <div style="flex:206;background:#9fb3e6"></div>
      <div style="flex:171;background:var(--accent)"></div>
    </div>
    <div class="mix">
      <div><p><i style="background:#9fb3e6"></i>Renewals</p><b>206</b></div>
      <div><p><i style="background:var(--accent)"></i>New orders and add-ons</p><b>171</b></div>
    </div>
  </div>"""

STYLE = """<div class="card">
    <h3>Where my style sits among renewal reps</h3><p class="sub">2026 to 5 Dec · bubble size = incremental ACV · peers anonymised</p>
    <svg viewBox="0 0 480 252" width="100%" role="img" aria-label="Renewal win rate by value against growth on won renewals, me and three anonymised peers. Me: 79% win, +23% growth. Peer A 91%, +15%. Peer B 84%, +19%. Peer C 81%, +23%." style="font-family:inherit"><line x1="48" x2="460" y1="198" y2="198" stroke="#ecece7"/><text x="42" y="202" font-size="11" fill="var(--muted)" text-anchor="end">+12%</text><line x1="48" x2="460" y1="151" y2="151" stroke="#ecece7"/><text x="42" y="155" font-size="11" fill="var(--muted)" text-anchor="end">+16%</text><line x1="48" x2="460" y1="103" y2="103" stroke="#ecece7"/><text x="42" y="107" font-size="11" fill="var(--muted)" text-anchor="end">+20%</text><line x1="48" x2="460" y1="56" y2="56" stroke="#ecece7"/><text x="42" y="60" font-size="11" fill="var(--muted)" text-anchor="end">+24%</text><text x="68" y="226" font-size="11" fill="var(--muted)" text-anchor="middle">75%</text><text x="166" y="226" font-size="11" fill="var(--muted)" text-anchor="middle">80%</text><text x="264" y="226" font-size="11" fill="var(--muted)" text-anchor="middle">85%</text><text x="362" y="226" font-size="11" fill="var(--muted)" text-anchor="middle">90%</text><text x="460" y="226" font-size="11" fill="var(--muted)" text-anchor="middle">95%</text><line x1="48" x2="460" y1="214" y2="214" stroke="var(--muted)"/><text x="254" y="246" font-size="11" fill="var(--muted)" text-anchor="middle">Renewals won, by value</text><text transform="translate(7 115) rotate(-90)" font-size="11" fill="var(--muted)" text-anchor="middle">Growth on won renewals</text><circle cx="146" cy="68" r="18" fill="var(--accent)" fill-opacity="1" stroke="#fff" stroke-width="2"/><text x="146" y="100" font-size="12" fill="var(--ink)" font-weight="600" text-anchor="middle">Me · 79% / +23%</text><circle cx="185" cy="68" r="9" fill="#c9ced6" fill-opacity="0.75" stroke="#fff" stroke-width="2"/><text x="200" y="72" font-size="12" fill="var(--ink)">Peer C · 81% / +23%</text><circle cx="244" cy="115" r="26" fill="#c9ced6" fill-opacity="0.75" stroke="#fff" stroke-width="2"/><text x="276" y="119" font-size="12" fill="var(--ink)">Peer B · 84% / +19%</text><circle cx="382" cy="162" r="15" fill="#c9ced6" fill-opacity="0.75" stroke="#fff" stroke-width="2"/><text x="361" y="166" font-size="12" fill="var(--ink)" text-anchor="end">Peer A · 91% / +15%</text></svg>
    <p class="t">I win fewer renewals by value than two of three peers, and grow the ones I win by more. This is the Challenger profile: teach with the customer's own usage, tailor the scope, take control of price. The cost is visible: above a 20% increase on accounts already near list, I lost 9 of 29.</p>
    <p class="note">My own reading of CRM data against the Challenger Sale framework, not a formal assessment.</p>
  </div>"""

ESIGN = """<div class="card">
    <h3>E-signature cross-sell</h3><p class="sub">My 12 largest expansions, 2026</p>
    <div class="dots" role="img" aria-label="8 of 12 largest expansions included e-signature">""" + '<i class="on"></i>' * 8 + "<i></i>" * 4 + """</div>
    <div class="big"><b>8 of 12</b><span>included e-signature</span></div>
  </div>"""

DEALS = [
 ("Retail group, New Zealand", "Expansion · US$43K ACV",
  [("Challenge", "SSO test running up to the renewal date; every original contact had left"),
   ("What I did", "Briefed the reseller six weeks before a licensing change; rebuilt the contact map"),
   ("Result", "Order roughly doubled, with SSO")]),
 ("Aerospace group", "Adobe replacement · 165 seats across two subsidiaries",
  [("Challenge", "Group-wide scope across subsidiaries and a reseller"),
   ("What I did", "Agreed quote, purchase order and licence dates with the reseller and reused the plan for a second subsidiary"),
   ("Result", "The first order arrived on schedule. Closed 165 replacement seats across two subsidiaries and renewed a third.")]),
 ("Risk-services firm", "New account · DocuSign replaced · 3-year",
  [("Challenge", "Evaluating DocuSign; needed a CRM integration"),
   ("What I did", "Reissued a lapsed trial within an hour and agreed a decision date"),
   ("Result", "3-year Enterprise contract, 7 days after the opportunity opened")]),
 ("Wealth manager", "Renewal · ~40% larger",
  [("Challenge", "CFO rejected the first offer"),
   ("What I did", "Changed the deal shape, not the price: a pooled e-signature plan sized from their usage"),
   ("Result", "Closed in 39 days; first e-signature Enterprise purchase")]),
]

def deals(order, deal_data=DEALS):
    out = []
    for i in order:
        n, tag, rows = deal_data[i]
        dl = "".join(f"<dt>{a}</dt><dd>{b}</dd>" for a, b in rows)
        out.append(f'<div class="deal"><div class="hd"><b>{n}</b><span>{tag}</span></div><dl>{dl}</dl></div>')
    return '<div class="g g-11">' + "".join(out) + "</div>"

FULL_CASE = """<div class="case">
    <h3>TeamViewer · self-service kiosk maker, Korea</h3>
    <p class="sub">Inbound lead to close, then expansion the next year · all stages mine</p>
    <div class="steps">
      <div><b>Qualify</b>Comparing products; needed remote access inside meal-ticket and booking kiosks.</div>
      <div><b>Demo</b>Presented the embedded use case.</div>
      <div><b>Trial</b>Ran the trial with regular check-ins.</div>
      <div><b>Close and expand</b>First deal about €7K. Added devices and upgraded the next year.</div>
    </div>
  </div>"""

TV_CASE = """<div class="case" style="margin-top:var(--gap)">
    <h3>TeamViewer · enterprise manufacturer · augmented reality</h3>
    <p class="sub">€189K enterprise opportunity I originated and developed</p>
    <div class="steps">
      <div><b>Source</b>Presented at SAP Sapphire Seoul; sourced and qualified the account.</div>
      <div><b>Discovery</b>Ran discovery; presented the business case to the CFO.</div>
      <div><b>Validate</b>Ran validation, then handed the technical evaluation to specialists.</div>
      <div><b>Close</b>Supported the commercial owner through to purchase order.</div>
    </div>
    <p class="note">I led the early stages; a specialist team ran the late stages.</p>
  </div>"""

def proc_step(n, title, desc, cap, ev):
    return f'<div class="st"><div class="num">{n}</div><div><h3>{title}</h3><p class="d">{desc}</p></div><div class="ev"><p class="cap">{cap}</p>{ev}</div></div>'

PROCESS = '<div class="proc">' + "".join([
  proc_step(1, "Start 90 days out",
    "First contact lands well before the renewal date, so there is time to fix usage, contacts and budget before a quote exists.",
    "Median first contact before renewal, days",
    """<div class="hbars" role="img" aria-label="Q1 2026 9 days, Q3 2026 63 days">
        <div class="hb"><span class="t">Q1 2026</span><div><div class="fill" style="--w:14.3%"></div></div><span class="n">9</span></div>
        <div class="hb hi"><span class="t">Q3 2026</span><div><div class="fill" style="--w:100%"></div></div><span class="n">63</span></div></div>"""),
  proc_step(2, "Check usage before quoting",
    "If usage is low, I speak to the user before any quote goes out. If the price is questioned, the usage report goes with my reply.",
    "Rule",
    '<p class="rule">No quote on a low-usage account until I have spoken to the user.</p>'),
  proc_step(3, "Price from value, not discount",
    "The price follows how far the account sits from list and what they actually use. I do not use promotions to close.",
    "Renewal win rate by size of price change",
    """<div class="hbars" role="img" aria-label="All renewals 80%, 10 to 20% change 90%, over 20% 69%">
        <div class="hb"><span class="t">All (215)</span><div><div class="fill" style="--w:80%"></div></div><span class="n">80%</span></div>
        <div class="hb hi"><span class="t">10–20%</span><div><div class="fill" style="--w:90%"></div></div><span class="n">90%</span></div>
        <div class="hb"><span class="t">Over 20%</span><div><div class="fill" style="--w:69%"></div></div><span class="n">69%</span></div></div>"""),
  proc_step(4, "Keep a direct line to every customer",
    "I sell direct and through resellers. On partner deals I brief the reseller first, then still speak to the end customer myself.",
    "Why: share of lost renewal value",
    '<div class="big" style="margin-top:0"><b>26%</b><span>came from partner-led renewals where no one at Nitro had spoken to the customer</span></div>'),
  proc_step(5, "Spend time where the value is",
    "Accounts over US$10K get my time every week. The rest run on sequences I review.",
    "2026 renewals, 256 accounts",
    """<div class="s100" style="margin-top:0" role="img" aria-label="Accounts over US$10K: 16% of accounts and 47% of renewal revenue">
        <div><p class="lab">Accounts</p><div class="bar"><div class="t1" style="flex:16">16%</div><div class="rest" style="flex:84">84%</div></div></div>
        <div><p class="lab">Renewal revenue</p><div class="bar"><div class="t1" style="flex:47">47%</div><div class="rest" style="flex:53">53%</div></div></div></div>
      <div class="legend"><span><i style="background:var(--accent)"></i>Over US$10K</span><span><i style="background:var(--context)"></i>All other</span></div>"""),
]) + "</div>"

OBJECTION = """<div class="case">
    <h3>"Your renewal is higher than last year"</h3>
    <p class="sub">The structure I use in my replies, from my 2026 sent emails</p>
    <div class="steps">
      <div><b>1 · Show the history</b>Attach the previous order form and explain what changed: fixed price ended, list price moved, usage changed.</div>
      <div><b>2 · Ask, don't offer</b>"Which price point would work for you?" No discount named.</div>
      <div><b>3 · Trade scope, not price</b>Fewer seats, a different tier, or a different term. Every change gets a fresh quote.</div>
      <div><b>4 · Match only on evidence</b>A published or competing price, and only after an internal check.</div>
    </div>
    <p class="outcome">When an objection resolved, it was usually through a seat, tier or term change, not a price cut. Example: the wealth manager deal below.</p>
  </div>"""

NEWBIZ = '<div class="proc">' + "".join([
  proc_step(1, "Research before outreach",
    "I map each account first: who buys, what they run today, and a reason to talk now.",
    "Atlassian · Jira Service Management and Rovo (AI)",
    '<div class="big" style="margin-top:0"><b>170 → 10</b><span>accounts researched → qualified opportunities. #2 in APJ.</span></div>'),
  proc_step(2, "Find the real need",
    "Discovery comes before the demo, so the demo answers their problem, not a feature list.",
    "Kiosk maker, Korea (TeamViewer)",
    '<p class="rule">They needed remote access inside their own meal-ticket and booking kiosks. The demo covered that use case.</p>'),
  proc_step(3, "Trial with a decision date",
    "I tie each trial to an agreed decision date, and act fast when it stalls.",
    "Risk-services firm, DocuSign replaced (Nitro)",
    '<div class="big" style="margin-top:0"><b>7 days</b><span>from opportunity to a 3-year Enterprise contract. Lapsed trial reissued within an hour.</span></div>'),
  proc_step(4, "A dated plan to the PO",
    "Quote, reseller, purchase order and licences each get a date in a written plan.",
    "Australian aerospace group (Nitro)",
    '<p class="rule">The first purchase order arrived on the planned day. I reused the plan to close the second subsidiary.</p>'),
  proc_step(5, "Land, then expand",
    "The first deal is the start, not the finish.",
    "Kiosk maker, Korea (TeamViewer)",
    '<div class="big" style="margin-top:0"><b>Year 2</b><span>added devices and upgraded, after a first deal of about €7K</span></div>'),
]) + "</div>"

NEWBIZ_RESULTS = """<div class="g g-11" style="margin-top:var(--gap)">
    <div class="card"><h3>Net-new quota, TeamViewer</h3><div class="big"><b>110%+</b><span>of personal net-new ARR quota in each of four years</span></div><p class="t">Personally closed deals up to €25K. As Sales Lead, achieved 110% of a €300K quota for Korea.</p></div>
    <div class="card"><h3>New business within a group</h3><div class="big"><b>US$22.9K</b><span>combined ACV from two new Australian customers</span></div><p class="t">Found the opportunity through an existing parent account and reused the procurement plan across both subsidiaries.</p></div>
  </div>"""

AE_DEALS = [
    ("Retail group, New Zealand", "Expansion · US$43K total ACV",
     [("Challenge", "Existing contacts had left; customer needed single sign-on"),
      ("What I did", "Briefed the reseller six weeks before a licensing change, re-engaged the security architect and ran an SSO evaluation"),
      ("Result", "150 to 265 seats with SSO; US$22.4K incremental ACV")]),
    ("Australian aerospace group", "New customers · US$22.9K combined ACV",
     [("Challenge", "A parent-account check-in uncovered an Adobe replacement opportunity across subsidiaries"),
      ("What I did", "Agreed dated quote, purchase-order and licence plans with the buyer and reseller; reused the plan for the second company"),
      ("Result", "95 seats (US$13.2K ACV) and 70 seats (US$9.6K ACV) at two subsidiaries; first order arrived on schedule")]),
    ("Risk-services firm", "Competitive e-signature win · three-year agreement",
     [("Challenge", "Customer was evaluating DocuSign and needed a CRM integration"),
      ("What I did", "Reissued a lapsed trial, agreed a decision date and supported testing of the customer’s own CRM integration"),
      ("Result", "Three-year Enterprise agreement, seven days after the opportunity opened")]),
    ("Wealth manager", "Account expansion · 41% higher order value",
     [("Challenge", "CFO rejected a 31% price increase"),
      ("What I did", "Sized a pooled enterprise e-signature plan from the customer’s usage and rebuilt the offer"),
      ("Result", "Closed in about 39 days; first enterprise e-signature purchase")]),
]

SERVICE_AUTOMATION = """<div class="g g-111">
    <div class="card"><h3>Service management and AI</h3><div class="big"><b>10</b><span>qualified opportunities at Atlassian</span></div><p class="t">Ranked #2 in APJ in a Jira Service Management and Rovo campaign, following targeted account research and outreach.</p></div>
    <div class="card"><h3>API and CRM workflows</h3><div class="big"><b>2</b><span>paid PDF Services API starter purchases</span></div><p class="t">Qualified document-processing use cases, partnered with a Sales Engineer on a two-week trial and supported the testing of a customer-built CRM integration in a separate e-signature deal.</p></div>
    <div class="card"><h3>AI-assisted territory planning</h3><p class="t">Built Claude Code workflows using Salesforce and Confluence to prioritise accounts, prepare customer meetings and capture deal lessons. I check the account record before acting on a recommendation.</p></div>
  </div>"""

AE_GROWTH = """<div class="card" style="margin-top:var(--gap)">
    <h3>Growth across existing and new accounts</h3><p class="sub">Nitro incremental ACV, 1 Jan to 5 Dec 2026</p>
    <div class="split" role="img" aria-label="US$242K incremental ACV from renewals; US$190K from new and add-on orders between renewals">
      <div style="flex:242;background:#9fb3e6"></div>
      <div style="flex:190;background:var(--accent)"></div>
    </div>
    <div class="mix">
      <div><p><i style="background:#9fb3e6"></i>Renewal growth</p><b>US$242K</b><span>206 renewals</span></div>
      <div><p><i style="background:var(--accent)"></i>New and add-on orders</p><b>US$190K</b><span>Between renewal cycles</span></div>
    </div>
  </div>"""

PEOPLE = """<div class="g g-111">
    <div class="card"><h3>Partners and other teams</h3><div class="mini"><div><b>Resellers and distributors</b>Briefed before the customer; PO chased with the partner</div><div><b>Solutions engineers</b>Trials, SSO and integration scoping, with a decision date</div></div></div>
    <div class="card"><h3>Peers and leadership</h3><div class="mini"><div><b>Led a team of five</b>1:1s, pipeline and performance reviews, hiring panels</div><div><b>Mentored 15 colleagues</b>on deal execution</div></div></div>
    <div class="card"><h3>Operating rhythm</h3><div class="mini"><div><b>Weekly</b>Tier review, forecast with my director, one status email per distributor</div><div><b>Own tools</b>Built Claude Code and Salesforce workflows for account prioritisation, outreach drafts and meeting briefs</div></div></div>
  </div>"""

CAREER = """<div class="tl">
    <div class="r"><span class="y">2026–now</span><div class="w"><b>Nitro · Customer Account Executive, APAC</b><span>Approximately 500 APAC accounts, including ANZ, direct and through partners</span></div><span class="k">US$432K</span></div>
    <div class="r"><span class="y">2025</span><div class="w"><b>Atlassian · Enterprise Development Rep, APAC</b><span>10 qualified opportunities from about 170 accounts</span></div><span class="k">#2 APJ</span></div>
    <div class="r"><span class="y">2020–24</span><div class="w"><b>TeamViewer · Account Executive → Senior Account Executive → Sales Lead (Player-Coach, APAC)</b><span>Personal net-new ARR quota above 100% every year; promoted twice; led five</span></div><span class="k">100%+</span></div>
    <div class="r"><span class="y">2018–20</span><div class="w"><b>Posway · Business Development Manager, Sydney</b><span>Cold calling, outbound and channel sales to SMB retail</span></div><span class="k"></span></div>
  </div>"""

def foot(root, other_href, other_label, additional_language="Bilingual: English and Korean (native)"):
    return f"""</main>
<footer class="wrap">
  <div class="contact">
    <div><h2>Open to Commercial AE and Account Manager roles</h2><p>Australia · References available on request</p><p class="lang">{additional_language}</p></div>
    <div class="actions"><a class="btn" href="mailto:mickey.yeom@gmail.com?subject=Role%20conversation">mickey.yeom@gmail.com</a><a class="btn ghost" href="https://www.linkedin.com/in/jhyeom" rel="noopener">LinkedIn</a></div>
  </div>
  <p class="fine">Figures are rounded. Nitro figures run from 1 January to 5 December 2026. Customer names are omitted. <span class="switch"><a href="{other_href}">{other_label}</a></span></p>
</footer>
</body>
</html>
"""

# ---------- AM page ----------

def am(root, other):
    out = HEAD.format(title="Account Manager", desc="Jeonghun Yeom, B2B software account manager in Melbourne. How I run renewals and handle price objections, with the numbers.", root=root)
    out += top("Account Manager", other, "AE version")
    out += hero("I sell on value, not discount.",
        "Customer Account Executive at Nitro: about 500 software accounts across APAC, including ANZ, sold direct and through partners. 7+ years in B2B sales at TeamViewer, Atlassian and Nitro.",
        [("206", "renewals closed", "Nitro, 1 Jan to 5 Dec 2026"),
         ("8 of 12", "largest expansions included e‑signature cross-sell", "Nitro, 2026"),
         ("US$432K", "incremental ACV added", "Nitro, 1 Jan to 5 Dec 2026"),
         ("100%+", "of personal quota, four years running", "TeamViewer, net-new ARR")],
        [("process", "Renewals", "My five-step process"), ("objection", "Objections", "Scope, not price"),
         ("grow", "Growth", "Renewals and new orders"), ("returns", "Results", "Quota and ramp"),
         ("deals", "Deals", "Four customer deals")])
    out += sh("process", "1 · Renewals", "How I run a renewal, step by step",
        "The rules I follow on each renewal, and the data behind them.")
    out += PROCESS + "\n</section>\n"
    out += sh("objection", "2 · Objections", "When price is challenged, I change the scope, not the price")
    out += OBJECTION + "\n</section>\n"
    out += sh("grow", "3 · Growth", "Renewals, new orders and add-ons")
    out += f'<div class="g g-21">{SOURCE}{ESIGN}</div>\n<div style="margin-top:var(--gap)">{STYLE}</div>\n</section>\n'
    out += sh("returns", "4 · Results", "Quota attainment and ramp at Nitro")
    out += f'<div class="g g-11">{QUOTA}{RAMP}</div>\n</section>\n'
    out += sh("deals", "5 · Deals", "Four deals: what I did and the result")
    out += deals([3, 0, 1, 2]) + "\n</section>\n"
    out += sh("people", "Working style", "How I work with people") + PEOPLE + "\n</section>\n"
    out += sh("career", "Experience", "Selected experience", "Full history on my CV and LinkedIn.") + CAREER + "\n</section>\n"
    return out + foot(root, other, "View the AE version")

# ---------- AE page ----------

def ae(root, other):
    quota = QUOTA.replace("above 100% every year", "110% or more each year").replace("100%+ every year", "110%+ every year")
    career = CAREER.replace("10 qualified opportunities from about 170 accounts", "10 qualified opportunities in a Jira Service Management and Rovo campaign").replace("Personal net-new ARR quota above 100% every year; promoted twice; led five", "Adelaide-based; personal net-new ARR quota for Korea, 110% or more each year; promoted twice; led five").replace('class="k">100%+', 'class="k">110%+')
    out = HEAD.format(title="Account Executive", desc="Jeonghun Yeom, B2B software Account Executive in Melbourne. New customer acquisition, account growth and technical evaluations across B2B software.", root=root)
    out += top("Account Executive", other, "AM version")
    out += hero("I win new customers and grow existing accounts through consultative selling.",
        "7+ years in B2B software sales. Four years carrying a personal net-new ARR quota for the Korean market at TeamViewer. I now own commercial account growth across APAC, including ANZ, at Nitro.",
        [("110%+", "of personal net-new ARR quota each year", "TeamViewer, 2020–2024"),
         ("€25K", "largest deal personally closed", "TeamViewer"),
         ("US$22.9K", "combined ACV from two new Australian customers", "Nitro, 165 Adobe replacement seats"),
         ("US$432K", "incremental ACV across new and existing customers", "Nitro, 1 Jan to 5 Dec 2026")],
        [("deals", "Deals", "Recent customer wins"), ("technology", "Service and AI", "Technical selling"),
         ("process", "New business", "My five-step process"), ("territory", "Results", "Quota and growth")])
    out += sh("deals", "1 · Customer wins", "Recent new customer and expansion deals")
    out += deals([1, 2, 0, 3], AE_DEALS) + "\n</section>\n"
    out += sh("technology", "2 · Service and AI", "How I sell and use service technology") + SERVICE_AUTOMATION + "\n</section>\n"
    out += sh("process", "3 · New business", "How I win a new account, step by step",
        "Each step with a deal where it made the difference.")
    out += NEWBIZ + "\n</section>\n"
    out += sh("case", "4 · Cases", "One sale end to end, one enterprise deal sourced") + FULL_CASE + TV_CASE + "\n</section>\n"
    out += sh("territory", "5 · Results", "Quota attainment and account growth")
    out += f'<div class="g g-11">{quota}{RAMP}</div>\n' + NEWBIZ_RESULTS + AE_GROWTH + "\n</section>\n"
    out += sh("people", "Working style", "How I work with people") + PEOPLE + "\n</section>\n"
    out += sh("career", "Experience", "Selected experience", "Full history on my CV and LinkedIn.") + career + "\n</section>\n"
    return out + foot(root, other, "View the AM version", "Additional language: Korean")

def write(path, html):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    open(path, "w").write(html)

if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    write(os.path.join(here, "index.html"), am("", "ae/"))
    write(os.path.join(here, "am", "index.html"), am("../", "../ae/"))
    write(os.path.join(here, "ae", "index.html"), ae("../", "../am/"))
    print("built index.html, am/index.html, ae/index.html")
