#!/usr/bin/env python3
"""Generate the 14 Nicholas & Co practice-area pages (service-*.html)."""
import os

OUT = os.path.dirname(os.path.abspath(__file__))

SERVICES = {
    "real-estate-commercial-property": {
        "title": "Commercial Property",
        "group": "Property",
        "lede": "Acquisitions, disposals, leases and portfolio management for investors, landlords, occupiers and developers — handled with commercial common sense.",
        "sections": [
            ("Property advice that thinks like a business", [
                "Commercial property underpins almost every business decision — where you trade, what you pay, and what you can do next. Our team acts for investors, landlords, tenants and owner-occupiers across London and beyond, on everything from a first lease to a multi-let portfolio.",
                "We are known for being responsive and pragmatic: we tell you what matters, flag what doesn't, and keep transactions moving.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Freehold and leasehold acquisitions and disposals",
            "Commercial leases — grants, renewals, assignments and surrenders",
            "Portfolio and asset management for landlords and investors",
            "Pre-letting and agreement-for-lease arrangements",
            "Property aspects of business sales and purchases",
        ],
        "faqs": [
            ("Do you act for landlords or tenants?", "Both. Acting on each side of the market means we understand what the other party can — and can't — reasonably push for, which makes negotiations faster."),
            ("Can you handle transactions outside London?", "Yes. We act on commercial property matters across England and Wales from our Fitzrovia and Finchley offices."),
            ("How are your fees structured?", "Wherever possible we agree a fixed fee at the outset. For complex or open-ended matters we agree a clear estimate and keep you updated before any figure changes."),
        ],
    },
    "real-estate-residential-property": {
        "title": "Residential Property",
        "group": "Property",
        "lede": "Buying or selling a home is the biggest transaction most of us ever make. Our CQS-accredited team keeps it clear, calm and on schedule.",
        "estimator": True,
        "sections": [
            ("Conveyancing without the mystery", [
                "We hold the Law Society's Conveyancing Quality Scheme (CQS) accreditation — the recognised mark of a quality residential conveyancing practice. From first-time purchases to high-value prime London homes, we handle sales, purchases, remortgages and transfers of equity.",
                "You will have a named solicitor, direct contact details, and updates in plain English at every stage.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Sales and purchases — freehold and leasehold",
            "New-build purchases and off-plan contracts",
            "Remortgages and transfers of equity",
            "Auction purchases (including pre-auction reviews)",
            "Declarations of trust for joint owners",
        ],
        "faqs": [
            ("How long will my sale or purchase take?", "A typical freehold transaction completes in 8–12 weeks; leasehold can take longer. We'll give you a realistic timeline at the outset and flag anything that could affect it early."),
            ("Are you on my mortgage lender's panel?", "We act for buyers with mortgages from all major UK lenders. Tell us who your lender is and we'll confirm straight away."),
            ("What will it cost?", "Use the estimate tool on this page for an instant indication, and we'll confirm a full written quote — including all disbursements — before you instruct us."),
        ],
    },
    "real-estate-financing": {
        "title": "Real Estate Financing",
        "group": "Property",
        "lede": "Acting for borrowers and lenders on secured lending — from single-asset refinancing to development and portfolio facilities.",
        "sections": [
            ("Funding, secured properly", [
                "Property finance transactions succeed on detail and timing. We act for borrowers, banks and alternative lenders on facilities secured against residential, commercial and mixed-use property.",
                "Because our team also handles the underlying property work, due diligence and security are dealt with together — one team, fewer handoffs, faster completion.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Acquisition and investment facilities",
            "Development finance and staged drawdowns",
            "Refinancing and portfolio restructuring",
            "Bridging loans and short-term lending",
            "Security reviews, legal charges and intercreditor arrangements",
        ],
        "faqs": [
            ("Do you act for lenders as well as borrowers?", "Yes — we're regularly instructed by banks and alternative lenders, which means we know exactly what a lender's solicitors will ask for and can prepare borrowers accordingly."),
            ("Can you work to a completion deadline?", "Short deadlines are common in lending work, particularly bridging. Tell us the date and we'll tell you honestly whether it's achievable."),
            ("Do you handle the property work too?", "Usually, yes — combining the finance and property sides with one team saves time and duplicated cost."),
        ],
    },
    "real-estate-enfranchisement": {
        "title": "Enfranchisement",
        "group": "Property",
        "lede": "Lease extensions, collective freehold purchases and right-to-manage claims — for leaseholders and freeholders alike.",
        "sections": [
            ("Take control of your lease", [
                "A shortening lease erodes the value of your home. Our enfranchisement team acts for leaseholders extending their leases or joining together to buy their freehold, and for freeholders responding to claims.",
                "The law in this area is technical and changing — we keep track of the reforms so you don't have to, and we'll advise on whether to act now or wait.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Statutory and voluntary lease extensions",
            "Collective enfranchisement (buying your freehold)",
            "Right to manage claims",
            "Freehold house claims",
            "Acting for landlords and freeholders responding to claims",
        ],
        "faqs": [
            ("When should I extend my lease?", "Generally, the shorter the lease, the more expensive the extension — costs rise sharply as leases fall towards 80 years. If yours is approaching that mark, take advice promptly."),
            ("How many flat owners do we need to buy our freehold?", "Usually at least half of the qualifying flats in the building must participate in a collective claim. We can assess your building's position quickly."),
            ("Do you work with valuers?", "Yes — we work alongside specialist enfranchisement valuers and can recommend one suited to your building."),
        ],
    },
    "construction-development": {
        "title": "Construction & Development",
        "group": "Property",
        "lede": "From site acquisition to practical completion — advice across the full development lifecycle for developers, contractors and funders.",
        "sections": [
            ("Building on solid ground", [
                "Development projects bring together land, funding, planning, construction and sales — and a problem in one strand quickly affects the others. We advise developers, contractors, consultants and funders at every stage.",
                "Our approach is to structure projects so disputes are less likely — and to resolve the ones that do arise quickly and commercially.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Site acquisitions, options and conditional contracts",
            "Building contracts (JCT and bespoke), appointments and warranties",
            "Development agreements and joint ventures",
            "Plot sales and estate set-up",
            "Construction disputes and adjudication",
        ],
        "faqs": [
            ("Do you advise on JCT contracts?", "Yes — drafting, amending and negotiating JCT and bespoke building contracts, together with professional appointments and collateral warranties."),
            ("Can you help with a construction dispute?", "Yes. We advise on adjudication, arbitration and court proceedings, but always with an eye on the commercial outcome — most disputes settle, and settling well takes preparation."),
            ("Do you act for small developers?", "Absolutely. Much of our development work is for SME developers on schemes from single plots to multi-unit sites."),
        ],
    },
    "corporate-business-transactions": {
        "title": "Corporate & Business Transactions",
        "group": "Business",
        "lede": "Buying, selling, investing, restructuring — corporate advice that keeps deals moving and founders protected.",
        "sections": [
            ("Deals done properly", [
                "We act for founders, shareholders, family businesses and investors on the transactions that shape a company's life — from formation and investment through to exit.",
                "Corporate work at Nicholas & Co is partner-led: the person you meet is the person who does the work, supported by specialists in property, employment and IP where the deal needs them.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Business and company sales and purchases",
            "Shareholder and partnership agreements",
            "Investment rounds and shareholder exits",
            "Group reorganisations and demergers",
            "Franchising, joint ventures and commercial structures",
        ],
        "faqs": [
            ("How early should we involve you in a sale?", "Earlier than you'd think. Six to twelve months of preparation — tidying contracts, share registers and consents — routinely adds value and prevents price-chipping in due diligence."),
            ("Do you act on both sides of deals?", "We act for buyers and sellers (never on the same deal). Experience on both sides makes our negotiation advice sharper."),
            ("Can you support us after the deal?", "Yes — most corporate clients stay with us for their ongoing contracts, employment and property needs."),
        ],
    },
    "ip-and-it": {
        "title": "IP & IT",
        "group": "Business",
        "lede": "Trade marks, copyright, technology contracts and the legal side of AI — protecting the ideas your business runs on.",
        "sections": [
            ("Your ideas are assets. Treat them that way.", [
                "Brands, software, content and data are often a business's most valuable property — and the easiest to lose through informal arrangements. We help clients identify, protect, license and enforce their intellectual property.",
                "We also advise on the legal risks and opportunities of new technology, including practical guidance on adopting AI in your business — a subject our team writes about regularly.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Trade mark registration, portfolio reviews and enforcement",
            "Copyright, design rights and confidential information",
            "Software, SaaS and technology agreements",
            "IP licensing, assignment and exploitation",
            "AI adoption — contracts, risk and governance",
        ],
        "faqs": [
            ("Is my trade mark portfolio still working for me?", "Portfolios drift out of date as businesses evolve. We offer a fixed-fee portfolio review that maps what you own against what you actually use and where you trade."),
            ("Who owns work created by contractors?", "Usually the contractor, unless a written assignment says otherwise — one of the most common and costly IP surprises. We can fix it with the right paperwork."),
            ("Can you advise on using AI tools in our business?", "Yes — from supplier contracts and data protection to ownership of AI-generated output and internal usage policies."),
        ],
    },
    "trading-contracts-supply-chain": {
        "title": "Trading Contracts & Supply Chain",
        "group": "Business",
        "lede": "The agreements your business runs on — drafted to be used, not filed away.",
        "sections": [
            ("Contracts that work as hard as you do", [
                "Every trading relationship — with customers, suppliers, distributors and agents — is only as strong as the agreement behind it. We draft and negotiate contracts that are clear enough to prevent disputes and robust enough to win them.",
                "We take time to understand how your business actually operates, so your terms reflect real trading practice rather than boilerplate.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Terms and conditions of sale and purchase",
            "Supply, distribution and agency agreements",
            "Manufacturing and outsourcing arrangements",
            "Framework agreements and long-term supply deals",
            "Contract disputes and renegotiations",
        ],
        "faqs": [
            ("Our terms haven't been reviewed in years. Does it matter?", "Almost certainly. Legislation, case law and your own business change constantly — outdated terms are one of the most common sources of avoidable disputes we see."),
            ("Can you negotiate against a big company's standard terms?", "Yes. Even where bargaining power is unequal, targeted amendments to liability, termination and payment clauses can transform your risk position."),
            ("Do you offer fixed fees for contract work?", "For most standalone documents and reviews, yes — agreed before we start."),
        ],
    },
    "employment": {
        "title": "Employment",
        "group": "Business",
        "lede": "For employers and senior individuals — practical employment advice from recruitment to exit.",
        "sections": [
            ("People problems, handled properly", [
                "Employment issues are rarely just legal — they're human, commercial and urgent all at once. We advise employers on the full employment lifecycle, and senior executives on service agreements, exits and settlement agreements.",
                "Our advice is direct: what the law says, what a tribunal would think, and what we would actually do in your position.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Employment contracts, handbooks and policies",
            "Disciplinaries, grievances and performance management",
            "Redundancy and restructuring",
            "Settlement agreements (for employers and employees)",
            "Employment tribunal claims and defence",
        ],
        "faqs": [
            ("Do you act for employees too?", "We advise senior executives and employees on settlement agreements, exits and service agreements — though never against an existing employer client."),
            ("An employee has raised a grievance — what should we do first?", "Follow your own procedure, keep a written record, and take advice before responding substantively. Early missteps are what turn grievances into claims."),
            ("Can you provide ongoing HR support?", "Yes — many employer clients use us on a retainer basis for day-to-day employment queries."),
        ],
    },
    "regulatory": {
        "title": "Regulatory",
        "group": "Business",
        "lede": "Licensing, compliance and regulatory investigations — keeping your business on the right side of its obligations.",
        "sections": [
            ("Compliance, without the panic", [
                "Regulation touches every business — licensing, data protection, consumer law, health and safety, and sector-specific regimes. We help clients understand their obligations, put sensible compliance in place, and respond calmly when a regulator comes calling.",
                "Recent work includes advising clients on Companies House identity verification and ACSP compliance under the new regime.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Licensing applications, renewals and reviews",
            "Regulatory investigations and enforcement responses",
            "Data protection and UK GDPR compliance",
            "Consumer law and trading standards issues",
            "Companies House verification and corporate compliance",
        ],
        "faqs": [
            ("We've received a letter from a regulator. What now?", "Don't respond substantively before taking advice — early admissions and informal comments can shape the whole investigation. Call us first; the initial conversation costs nothing."),
            ("Can you carry out a compliance health check?", "Yes — a fixed-fee review of your key regulatory exposures with a prioritised action plan."),
            ("Do you advise on the new Companies House rules?", "Yes — including director identity verification and what the ACSP regime means for your filings."),
        ],
    },
    "litigation-dispute-resolution": {
        "title": "Litigation & Dispute Resolution",
        "group": "Disputes",
        "lede": "Commercial disputes resolved the commercial way — firmly, proportionately, and with the end in sight from day one.",
        "sections": [
            ("Resolution, not just litigation", [
                "Most disputes are ultimately about money, time and relationships. From the first meeting we assess your position honestly — strengths, weaknesses, likely costs and realistic outcomes — and build a strategy around what you actually want to achieve.",
                "That might mean firm correspondence, mediation, arbitration or court proceedings. Whichever route, you'll always know where you stand and what it's costing.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Contract and commercial disputes",
            "Debt recovery up to £100,000 and beyond",
            "Shareholder and partnership disputes",
            "Professional negligence claims",
            "Mediation, arbitration and settlement negotiation",
        ],
        "faqs": [
            ("Will my dispute end up in court?", "Statistically, probably not — the great majority of claims settle. But preparing as though it will go to trial is exactly what produces good settlements."),
            ("How much will it cost?", "We'll give you a staged costs estimate at the outset and revisit it at every key decision point, so spending always remains a choice rather than a surprise."),
            ("Is mediation worth it?", "Usually, yes — it's confidential, quick, and settles most disputes that reach it. We'll advise on timing; mediating too early can be as costly as too late."),
        ],
    },
    "property-litigation-commercial": {
        "title": "Property Litigation — Commercial",
        "group": "Disputes",
        "lede": "Landlord and tenant disputes, lease renewals and possession — protecting the value of commercial property interests.",
        "sections": [
            ("When property and business collide", [
                "Commercial premises disputes put revenue at risk on both sides of the landlord-and-tenant relationship. We act for landlords, tenants and investors on contested lease events, possession, arrears and dilapidations.",
                "With the rules on commercial lease renewal under active reform, early advice on your security of tenure position has rarely mattered more.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Contested and unopposed lease renewals (1954 Act)",
            "Rent arrears recovery and forfeiture",
            "Dilapidations claims and defence",
            "Break notices and their pitfalls",
            "Rights of light, boundaries and easements",
        ],
        "faqs": [
            ("My tenant isn't paying rent. What are my options?", "Options range from payment plans and rent deposits to CRAR, debt claims and forfeiture — each with different risks. The right choice depends on the tenant's covenant and your plans for the property."),
            ("Can my landlord refuse to renew my lease?", "Only on specific statutory grounds if your tenancy is protected by the Landlord and Tenant Act 1954. Check your position well before expiry — timing is everything."),
            ("What is a dilapidations claim?", "A landlord's claim for a tenant's failure to repair. Whether you're bringing or facing one, early expert evidence usually pays for itself many times over."),
        ],
    },
    "property-litigation-residential": {
        "title": "Property Litigation — Residential",
        "group": "Disputes",
        "lede": "Possession, leasehold and neighbour disputes — resolving residential property problems with a steady hand.",
        "sections": [
            ("Your home, or your investment — defended", [
                "Residential property disputes are personal. Whether you're a landlord navigating the Renters' Rights Act, a leaseholder challenging service charges, or an owner in a boundary dispute, we combine technical property law with a practical, humane approach.",
                "We act for private landlords, portfolio investors, leaseholders and homeowners.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Possession claims and tenancy disputes",
            "Renters' Rights Act advice for landlords",
            "Service charge and leasehold disputes",
            "Boundary, easement and neighbour disputes",
            "Disrepair claims and defence",
        ],
        "faqs": [
            ("How does the Renters' Rights Act affect me as a landlord?", "Significantly — including the end of section 21 'no-fault' evictions. We can review your tenancies and processes so you stay compliant and can still recover possession when you legitimately need to."),
            ("Can I challenge my service charges?", "Yes — leaseholders can challenge unreasonable charges at the First-tier Tribunal. We'll assess your prospects before you commit to proceedings."),
            ("My neighbour has built over the boundary. What now?", "Gather your title documents and photographs, avoid confrontation, and take advice early — boundary disputes escalate quickly and are far cheaper to resolve at the correspondence stage."),
        ],
    },
    "private-client": {
        "title": "Private Client",
        "group": "Private",
        "lede": "Wills, probate, powers of attorney and estate planning — clear advice for life's most important decisions.",
        "sections": [
            ("Planning ahead, properly", [
                "Nothing we do matters more to our clients personally. Our private client team advises on wills, estate administration, lasting powers of attorney and inheritance tax planning — always sensitively, and always in plain English.",
                "With the new digital LPA system now live and inheritance tax rules evolving, reviewing your arrangements has rarely been more worthwhile.",
            ]),
            ("How we help", [
                "Typical work includes:",
            ]),
        ],
        "bullets": [
            "Wills — from straightforward to complex estates",
            "Probate and estate administration",
            "Lasting powers of attorney (property & affairs, health & welfare)",
            "Inheritance tax planning and trusts",
            "Advice for executors and beneficiaries",
        ],
        "faqs": [
            ("What happens if I die without a will?", "The intestacy rules decide who inherits — and they rarely match what people would have chosen, especially for unmarried partners, who receive nothing automatically. A will puts you back in control."),
            ("Do I really need a lasting power of attorney?", "If you lose capacity without one, your family faces a slow, expensive court application to manage your affairs. An LPA is a fraction of the cost and now easier to make under the digital system."),
            ("How long does probate take?", "Straightforward estates typically take 6–12 months. We'll give you a realistic timeline at the outset and keep executors informed throughout."),
        ],
    },
}

RELATED = {
    "Property": ["real-estate-commercial-property", "real-estate-residential-property", "real-estate-financing", "real-estate-enfranchisement", "construction-development"],
    "Business": ["corporate-business-transactions", "ip-and-it", "trading-contracts-supply-chain", "employment", "regulatory"],
    "Disputes": ["litigation-dispute-resolution", "property-litigation-commercial", "property-litigation-residential"],
    "Private": ["private-client", "litigation-dispute-resolution"],
}

HEAD = """<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} — Nicholas &amp; Co Solicitors</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Newsreader:ital,opsz,wght@0,6..72,400;0,6..72,500;1,6..72,500&family=Jost:wght@400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
</head>
<body data-root="">
<a class="skip-link" href="#main">Skip to content</a>

<header class="site-header header-solid">
  <div class="wrap">
    <a class="logo" href="index.html">Nicholas <span class="amp">&amp;</span> Co<small>Solicitors · Est. 1969</small></a>
    <button class="nav-toggle" aria-label="Menu" aria-expanded="false"><span></span></button>
    <nav class="nav" aria-label="Main">
      <a href="about.html">About</a>
      <a href="index.html#services">Services</a>
      <a href="people.html">Our People</a>
      <a href="fees.html">Fees</a>
      <a href="blog.html">Insights</a>
      <a href="contact.html">Contact</a>
      <a class="nav-cta" href="tel:02073234450">020 7323 4450</a>
    </nav>
  </div>
</header>
"""

FOOTER = """
<footer class="site-footer">
  <div class="wrap">
    <div class="footer-main">
      <div class="footer-brand">
        <a class="logo" href="index.html">Nicholas <span class="amp">&amp;</span> Co<small>Solicitors · Est. 1969</small></a>
        <p>Authorised and regulated by the Solicitors Regulation Authority, number 626022.</p>
      </div>
      <div>
        <h4>Property</h4>
        <ul>
          <li><a href="service-real-estate-commercial-property.html">Commercial Property</a></li>
          <li><a href="service-real-estate-residential-property.html">Residential Property</a></li>
          <li><a href="service-real-estate-financing.html">Financing</a></li>
          <li><a href="service-real-estate-enfranchisement.html">Enfranchisement</a></li>
          <li><a href="service-construction-development.html">Construction</a></li>
        </ul>
      </div>
      <div>
        <h4>Business &amp; Disputes</h4>
        <ul>
          <li><a href="service-corporate-business-transactions.html">Corporate</a></li>
          <li><a href="service-ip-and-it.html">IP &amp; IT</a></li>
          <li><a href="service-trading-contracts-supply-chain.html">Trading Contracts</a></li>
          <li><a href="service-employment.html">Employment</a></li>
          <li><a href="service-regulatory.html">Regulatory</a></li>
          <li><a href="service-litigation-dispute-resolution.html">Litigation</a></li>
          <li><a href="service-property-litigation-commercial.html">Property Litigation — Commercial</a></li>
          <li><a href="service-property-litigation-residential.html">Property Litigation — Residential</a></li>
          <li><a href="service-private-client.html">Private Client</a></li>
        </ul>
      </div>
      <div>
        <h4>Offices</h4>
        <ul>
          <li>10–12 Bourlet Close, Fitzrovia, London W1W 7BR</li>
          <li><a href="tel:02073234450">020 7323 4450</a></li>
          <li style="padding-top:0.9rem">Central House, 1 Ballards Lane, London N3 1LQ</li>
          <li><a href="tel:02083497680">020 8349 7680</a></li>
          <li style="padding-top:0.9rem"><a href="mailto:info@nicholassolicitors.com">info@nicholassolicitors.com</a></li>
        </ul>
      </div>
    </div>
    <div class="footer-legal">
      <span>© 2026 Nicholas &amp; Co Solicitors. Redesign concept by AMP London Group.</span>
      <ul>
        <li><a href="contact.html">Privacy</a></li>
        <li><a href="contact.html">Cookies</a></li>
        <li><a href="contact.html">Complaints</a></li>
        <li><a href="contact.html">Terms</a></li>
      </ul>
    </div>
  </div>
</footer>

<script src="js/main.js"></script>
</body>
</html>
"""


def esc(s):
    return s.replace("&", "&amp;").replace("&amp;amp;", "&amp;")


def build(slug, s):
    title = esc(s["title"])
    body_html = ""
    for heading, paras in s["sections"]:
        body_html += f"      <h2>{esc(heading)}</h2>\n"
        for p in paras:
            body_html += f"      <p>{esc(p)}</p>\n"
    body_html += "      <ul>\n"
    for b in s["bullets"]:
        body_html += f"        <li>{esc(b)}</li>\n"
    body_html += "      </ul>\n"

    related = [r for r in RELATED[s["group"]] if r != slug][:4]
    related_html = "".join(
        f'        <li><a href="service-{r}.html">{esc(SERVICES[r]["title"])}</a></li>\n'
        for r in related
    )

    faq_html = ""
    for q, a in s["faqs"]:
        faq_html += (
            f'        <details>\n          <summary>{esc(q)}</summary>\n'
            f'          <div class="faq-a">{esc(a)}</div>\n        </details>\n'
        )

    estimator_html = ""
    if s.get("estimator"):
        estimator_html = """
  <section class="section section-stone">
    <div class="wrap reveal">
      <div id="fee-estimator" class="estimator"></div>
    </div>
  </section>
"""

    page = HEAD.format(title=title, desc=esc(s["lede"]))
    page += f"""
<main id="main">

  <section class="page-hero">
    <div class="wrap">
      <p class="breadcrumb"><a href="index.html">Home</a> / <a href="index.html#services">Services</a> / {title}</p>
      <h1>{title}</h1>
      <p class="lede">{esc(s["lede"])}</p>
    </div>
    <div class="watermark-amp" aria-hidden="true">&amp;</div>
  </section>

  <section class="section">
    <div class="wrap service-layout">
      <div class="service-body reveal">
{body_html}      </div>
      <aside class="service-aside reveal">
        <div class="aside-card aside-ink">
          <h3>Talk to us about {title.lower() if not title.isupper() else title}</h3>
          <p>Call <strong>020 7323 4450</strong> or send us a note — we'll come back to you within one working day.</p>
          <a class="btn btn-red" href="contact.html">Make an enquiry</a>
        </div>
        <div class="aside-card">
          <h3>The team</h3>
          <p>Meet the solicitors who handle this work — partner-led, always.</p>
          <a class="aside-team" href="people.html">
            <span class="t-name" style="color:var(--red);font-family:var(--sans);font-size:0.9rem;font-weight:600">Meet our people →</span>
          </a>
        </div>
        <div class="aside-card">
          <h3>Related services</h3>
          <ul class="practice-list" style="font-size:0.95rem">
{related_html}          </ul>
        </div>
      </aside>
    </div>
  </section>
{estimator_html}
  <section class="section">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Common questions</span>
        <h2>Asked <span class="amp">&amp;</span> answered</h2>
      </div>
      <div class="faq reveal">
{faq_html}      </div>
    </div>
  </section>

  <section class="section cta-band">
    <div class="wrap">
      <span class="eyebrow">Start a conversation</span>
      <h2>Tell us what you're facing. We'll tell you, plainly, how we can help.</h2>
      <p class="cta-phone"><a href="tel:02073234450">020 7323 4450</a></p>
      <div class="cta-actions">
        <a class="btn btn-red" href="contact.html">Make an enquiry</a>
        <a class="btn btn-ghost" href="mailto:info@nicholassolicitors.com">info@nicholassolicitors.com</a>
      </div>
    </div>
    <div class="watermark-amp" aria-hidden="true">&amp;</div>
  </section>

</main>
"""
    page += FOOTER
    return page


def main():
    for slug, s in SERVICES.items():
        path = os.path.join(OUT, f"service-{slug}.html")
        with open(path, "w") as f:
            f.write(build(slug, s))
        print(f"wrote service-{slug}.html")
    print(f"\n{len(SERVICES)} service pages generated.")


if __name__ == "__main__":
    main()
