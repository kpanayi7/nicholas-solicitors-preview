#!/usr/bin/env python3
"""Generate the core pages: about, people, fees, blog, contact."""
import json
import os

from generate_services import HEAD, FOOTER

OUT = os.path.dirname(os.path.abspath(__file__))
TEAM = json.load(open(os.path.join(OUT, "team.json")))

ROLE_GROUPS = [
    ("Partners", lambda r: "Director" in r or r == "Partner"),
    ("Solicitors & Legal Team", lambda r: any(k in r for k in ("Associate", "Solicitor", "FCILEx", "Consultant", "Trainee", "Paralegal"))),
    ("Practice & Support", lambda r: True),
]


def team_cards(members):
    out = ""
    for m in members:
        role = m["role"].replace("Director (known as Partner)", "Partner")
        out += (
            f'      <a class="team-card" href="people.html">'
            f'<img src="{m["img"]}" alt="{m["name"]}" loading="lazy">'
            f'<div class="t-name">{m["name"]}</div>'
            f'<div class="t-role">{role}</div></a>\n'
        )
    return out


def page_hero(crumb, title, lede):
    return f"""
<main id="main">
  <section class="page-hero">
    <div class="wrap">
      <p class="breadcrumb"><a href="index.html">Home</a> / {crumb}</p>
      <h1>{title}</h1>
      <p class="lede">{lede}</p>
    </div>
    <div class="watermark-amp" aria-hidden="true">&amp;</div>
  </section>
"""


CTA = """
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

pages = {}

# ---------------- ABOUT ----------------
pages["about.html"] = (
    HEAD.format(title="About Us — Nicholas &amp; Co Solicitors",
                desc="Since 1969 Nicholas & Co has grown into a respected West End practice, with offices in Fitzrovia and Finchley.")
    + page_hero("About", 'Established 1969 <span class="amp">&amp;</span> built on recommendation',
                "Since 1969 Nicholas &amp; Co has grown steadily to become the respected West End practice we are today.")
    + """
  <section class="section">
    <div class="wrap split reveal">
      <div class="split-img"><img src="images/photo-door.jpg" alt="A warm welcome at the Nicholas & Co office door" loading="lazy"></div>
      <div>
        <span class="eyebrow">Who we are</span>
        <h2>Two offices. One firm. Every kind of client.</h2>
        <p>Our extensive and diverse client base demonstrates the quality of service we provide — private individuals, small businesses and multinational organisations alike. We are proud that a great number of our clients are recommended to us, and we'd like to show you why they come to us and stay with us.</p>
        <p>Alongside our Fitzrovia home we have an office in Finchley, where the partners and staff of the former Barnett Alexander Conway Ingram continue to serve old and new clients — with many clients appreciating the seamless support of teams spanning both offices.</p>
      </div>
    </div>
  </section>

  <section class="section section-stone">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">How we work</span>
        <h2>We take time to understand — then we act</h2>
        <p class="lede">Whether acting in a private matter or for a large commercial organisation, we are still dealing with individuals.</p>
      </div>
      <div class="practice-groups reveal">
        <div class="practice-group">
          <h3>Clear</h3>
          <p>Practical legal advice in plain English, delivered in the style each client finds most comfortable. No jargon for jargon's sake.</p>
        </div>
        <div class="practice-group">
          <h3>Forward-thinking</h3>
          <p>You will find us always ready to use our experience and skill — and modern tools — to deliver the best outcome for our clients.</p>
        </div>
        <div class="practice-group">
          <h3>Accountable</h3>
          <p>Our Client Charter is our promise: a named solicitor, honest advice on costs, and updates you don't have to chase.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Credentials</span>
        <h2>Accredited, regulated <span class="amp">&amp;</span> highly rated</h2>
      </div>
      <div class="accred reveal">
        <div class="accred-item">
          <img src="images/badge-cqs.png" alt="Law Society Conveyancing Quality Scheme accreditation" loading="lazy">
          <div class="accred-text"><strong>CQS Accredited</strong>The Law Society's Conveyancing Quality Scheme</div>
        </div>
        <div class="accred-item">
          <img src="images/badge-lawnet.png" alt="LawNet Excellence Mark" loading="lazy">
          <div class="accred-text"><strong>LawNet Approved Firm</strong>Excellence Mark &amp; ISO 9001 quality standard</div>
        </div>
        <div class="accred-item review-score">
          <div class="score-num">5.0</div>
          <div class="accred-text"><span class="stars">★★★★★</span><strong>ReviewSolicitors</strong>Rated by our clients</div>
        </div>
        <div class="accred-item">
          <div class="accred-text"><strong>SRA Regulated</strong>Authorised &amp; regulated by the Solicitors Regulation Authority, no. 626022</div>
        </div>
      </div>
    </div>
  </section>
"""
    + CTA + FOOTER
)

# ---------------- PEOPLE ----------------
grouped = {label: [] for label, _ in ROLE_GROUPS}
for m in TEAM:
    for label, test in ROLE_GROUPS:
        if test(m["role"]):
            grouped[label].append(m)
            break

people_sections = ""
for label, _ in ROLE_GROUPS:
    if not grouped[label]:
        continue
    people_sections += f'      <div class="team-section-label reveal">{label}</div>\n'
    people_sections += '      <div class="team-grid reveal">\n'
    people_sections += team_cards(grouped[label])
    people_sections += "      </div>\n"

pages["people.html"] = (
    HEAD.format(title="Our People — Nicholas &amp; Co Solicitors",
                desc="Meet the partners, solicitors and support team at Nicholas & Co — partner-led service across every area of practice.")
    + page_hero("Our People", 'The people behind the <span class="amp">&amp;</span>',
                "Partner-led teams across every area of practice. You'll always know who is looking after your matter.")
    + f"""
  <section class="section">
    <div class="wrap">
{people_sections}    </div>
  </section>
"""
    + CTA + FOOTER
)

# ---------------- FEES ----------------
pages["fees.html"] = (
    HEAD.format(title="Our Legal Fees — Nicholas &amp; Co Solicitors",
                desc="Transparent legal fees at Nicholas & Co — fixed fees where possible, clear estimates always, and an instant conveyancing fee estimate.")
    + page_hero("Fees", 'Clear costs, agreed up front',
                "Fixed fees where possible. Clear, staged estimates everywhere else. No surprises — that's the promise.")
    + """
  <section class="section">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">How we charge</span>
        <h2>Transparency isn't a policy. It's a habit.</h2>
        <p class="lede">Before you instruct us you'll always know what the work should cost, what could change that, and when we'd tell you.</p>
      </div>
      <div class="practice-groups reveal">
        <div class="practice-group">
          <h3>Residential Property</h3>
          <p>Fixed-fee conveyancing with a full written quote — including disbursements — before you commit. Try the instant estimate below.</p>
        </div>
        <div class="practice-group">
          <h3>Probate</h3>
          <p>Clear pricing for grant-only applications and full estate administration, agreed with executors at the outset.</p>
        </div>
        <div class="practice-group">
          <h3>Debt Recovery</h3>
          <p>Staged fixed fees for undisputed debts up to £100,000 — you choose how far to take each stage.</p>
        </div>
        <div class="practice-group">
          <h3>Employment Disputes</h3>
          <p>Costs estimates banded by claim complexity, reviewed with you at every key decision point.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-stone">
    <div class="wrap reveal">
      <div id="fee-estimator" class="estimator"></div>
    </div>
  </section>
"""
    + CTA + FOOTER
)

# ---------------- BLOG ----------------
POSTS = [
    ("9 June 2026", "AI and Intellectual Property", "IP & IT",
     "Who owns what a machine creates? A practical look at how UK IP law is responding to generative AI — and what it means for your brand and content."),
    ("8 June 2026", "Artificial Intelligence in Business: The Legal Risks", "IP & IT",
     "Adopting AI tools without a paper trail is a risk hiding in plain sight. The contract, data and liability questions to ask before you deploy."),
    ("15 May 2026", "Is your trade mark portfolio still working for you?", "IP & IT",
     "Businesses evolve faster than their registrations. How to audit what you own against what you actually use — and where you trade."),
    ("13 April 2026", "Commercial Lease Renewal Changes: What Business Tenants Need to Know", "Property",
     "Reform of the Landlord and Tenant Act 1954 is on the way. What the proposed changes mean for security of tenure — and what to do now."),
    ("13 April 2026", "Lasting Powers of Attorney: The New Digital System and Why You Shouldn't Wait", "Private Client",
     "The digital LPA system is live. Why making one now is easier than ever — and why waiting is the costliest option of all."),
    ("13 April 2026", "What Happens If You Die Without a Will?", "Private Client",
     "The intestacy rules decide for you — and they rarely choose what you would have. Unmarried partners take note."),
    ("3 March 2026", "Companies House Verification 2026 and ACSP Compliance", "Regulatory",
     "Identity verification is now a legal requirement for directors. What the new regime demands, and the deadlines that matter."),
    ("24 February 2026", "UK Inheritance Tax: What You Need to Know", "Private Client",
     "Thresholds, exemptions and the planning steps that make the biggest difference — explained without the jargon."),
    ("17 February 2026", "The Renters' Rights Act — a short 'need to know' for Landlords", "Property",
     "Section 21 is going. Here's what replaces it, and how landlords can prepare their tenancies and processes."),
    ("10 February 2026", "What is your business risking by using AI?", "IP & IT",
     "From confidential data in prompts to ownership of outputs — the five questions every business should answer before rolling out AI."),
    ("3 February 2026", "Spire Technology Group — how we support a growing business", "Corporate",
     "A case study in what partner-led service looks like when a client scales: contracts, property, employment and deals, joined up."),
]

posts_html = ""
for date, title, tag, excerpt in POSTS:
    posts_html += f"""        <a class="insight-card" href="blog.html">
          <span class="i-date">{date}</span>
          <h3>{title.replace("&", "&amp;")}</h3>
          <p style="font-family:var(--sans);font-size:0.92rem;color:var(--slate);line-height:1.6">{excerpt.replace("&", "&amp;")}</p>
          <span class="i-tag">{tag.replace("&", "&amp;")} →</span>
        </a>
"""

pages["blog.html"] = (
    HEAD.format(title="Insights — Nicholas &amp; Co Solicitors",
                desc="Legal insights from Nicholas & Co — AI and IP, property law reform, private client planning and more.")
    + page_hero("Insights", 'Thinking worth sharing',
                "Plain-English commentary on the legal changes that affect our clients — written by the solicitors who advise on them.")
    + f"""
  <section class="section">
    <div class="wrap">
      <div class="insights-grid reveal">
{posts_html}      </div>
    </div>
  </section>
"""
    + CTA + FOOTER
)

# ---------------- CONTACT ----------------
pages["contact.html"] = (
    HEAD.format(title="Contact — Nicholas &amp; Co Solicitors",
                desc="Contact Nicholas & Co Solicitors — offices in Fitzrovia (020 7323 4450) and Finchley (020 8349 7680). Office hours 9.00am–5.30pm, Monday to Friday.")
    + page_hero("Contact", "Let&rsquo;s talk",
                "Call, email or send the form — we'll come back to you within one working day.")
    + """
  <section class="section">
    <div class="wrap">
      <div class="office-grid reveal">
        <div class="office-card">
          <span class="office-tag">West End</span>
          <h3>Fitzrovia</h3>
          <address>10–12 Bourlet Close,<br>Fitzrovia, London W1W 7BR</address>
          <div class="office-line">Tel: <a href="tel:02073234450">020 7323 4450</a></div>
          <div class="office-line">Email: <a href="mailto:info@nicholassolicitors.com">info@nicholassolicitors.com</a></div>
        </div>
        <div class="office-card">
          <span class="office-tag">North London</span>
          <h3>Finchley</h3>
          <address>Central House, 1 Ballards Lane,<br>London N3 1LQ</address>
          <div class="office-line">Tel: <a href="tel:02083497680">020 8349 7680</a></div>
          <div class="office-line">Email: <a href="mailto:info-finchley@nicholassolicitors.com">info-finchley@nicholassolicitors.com</a></div>
        </div>
        <div class="office-card">
          <span class="office-tag">Practical details</span>
          <h3>Visiting us</h3>
          <address>Office hours: 9.00am–5.30pm,<br>Monday to Friday</address>
          <div class="office-line">Please make an appointment if you wish to see someone in person.</div>
          <div class="office-line" style="margin-top:0.6rem;font-size:0.85rem;color:var(--slate)">We do not accept service by email or DX and do not use the DX service.</div>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-stone">
    <div class="wrap">
      <div class="section-head reveal">
        <span class="eyebrow">Make an enquiry</span>
        <h2>Tell us a little about your matter</h2>
      </div>
      <form class="contact-form reveal" onsubmit="event.preventDefault(); this.innerHTML='<p class=\\'lede\\'>Thank you — your enquiry has been received. We\\'ll come back to you within one working day. <em>(Demonstration only — no message has been sent.)</em></p>';">
        <div><label for="cf-name">Your name</label><input id="cf-name" type="text" required></div>
        <div><label for="cf-contact">Email or phone</label><input id="cf-contact" type="text" required></div>
        <div><label for="cf-area">What does it relate to?</label>
          <select id="cf-area">
            <option>Buying or selling property</option>
            <option>Commercial property</option>
            <option>Business or corporate matter</option>
            <option>A dispute</option>
            <option>Wills, probate or powers of attorney</option>
            <option>Employment</option>
            <option>Something else</option>
          </select>
        </div>
        <div><label for="cf-msg">A few details</label><textarea id="cf-msg" rows="5" placeholder="Just the outline — no need for the full story yet."></textarea></div>
        <p class="form-note">Sending this form does not create a solicitor–client relationship. Please don't include confidential detail at this stage.</p>
        <div><button class="btn btn-red" type="submit">Send enquiry</button></div>
      </form>
    </div>
  </section>
"""
    + CTA + FOOTER
)

for name, html in pages.items():
    with open(os.path.join(OUT, name), "w") as f:
        f.write(html)
    print("wrote", name)
print(f"\n{len(pages)} core pages generated.")
