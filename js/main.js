/* Nicholas & Co — shared behaviour: header, nav, reveals, assistant, fee estimator */
(function () {
  "use strict";

  document.documentElement.classList.add("js");

  /* ---------- header scroll state ---------- */
  var header = document.querySelector(".site-header");
  if (header && !header.classList.contains("header-solid")) {
    var onScroll = function () {
      header.classList.toggle("scrolled", window.scrollY > 40);
    };
    window.addEventListener("scroll", onScroll, { passive: true });
    onScroll();
  }

  /* ---------- mobile nav ---------- */
  var toggle = document.querySelector(".nav-toggle");
  if (toggle) {
    toggle.addEventListener("click", function () {
      var open = document.body.classList.toggle("nav-open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
    document.querySelectorAll(".nav a").forEach(function (a) {
      a.addEventListener("click", function () {
        document.body.classList.remove("nav-open");
      });
    });
  }

  /* ---------- reveal on scroll ---------- */
  var reveals = document.querySelectorAll(".reveal");
  if ("IntersectionObserver" in window && reveals.length) {
    var io = new IntersectionObserver(
      function (entries) {
        entries.forEach(function (e) {
          if (e.isIntersecting) {
            e.target.classList.add("visible");
            io.unobserve(e.target);
          }
        });
      },
      { threshold: 0.12 }
    );
    reveals.forEach(function (el) { io.observe(el); });
  } else {
    reveals.forEach(function (el) { el.classList.add("visible"); });
  }

  /* ---------- assistant widget ---------- */
  // Scripted, compliance-first: routes enquiries, never gives legal advice.
  var ROOT = (document.body.getAttribute("data-root") || "") ;

  var SCRIPT = {
    start: {
      msg: "Hello — welcome to Nicholas & Co. I can point you to the right team for your matter. What brings you here today?",
      options: [
        ["Buying, selling or leasing property", "property"],
        ["Something for my business", "business"],
        ["A dispute or disagreement", "dispute"],
        ["Wills, probate or family matters", "private"],
        ["I'd just like to speak to someone", "contact"]
      ]
    },
    property: {
      msg: "We hold the Law Society's Conveyancing Quality Scheme accreditation. Which best describes your matter?",
      options: [
        ["Buying or selling a home", "resi"],
        ["Commercial premises", "commercial"],
        ["Funding or refinancing property", "financing"],
        ["Lease extension / freehold purchase", "enfranchisement"],
        ["Building or development project", "construction"]
      ]
    },
    resi: {
      msg: "Our Residential Property team can help — and you can get an instant fee estimate on our website. See <a href='" + ROOT + "service-real-estate-residential-property.html'>Residential Property</a>, or call <strong>020 7323 4450</strong>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    commercial: {
      msg: "Our Commercial Property team acts for investors, landlords and occupiers. Read more on <a href='" + ROOT + "service-real-estate-commercial-property.html'>Commercial Property</a>, or call <strong>020 7323 4450</strong>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    financing: {
      msg: "Our Real Estate Financing team works with borrowers and lenders. See <a href='" + ROOT + "service-real-estate-financing.html'>Real Estate Financing</a>, or call <strong>020 7323 4450</strong>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    enfranchisement: {
      msg: "Lease extensions and collective freehold purchases are handled by our Enfranchisement specialists. See <a href='" + ROOT + "service-real-estate-enfranchisement.html'>Enfranchisement</a>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    construction: {
      msg: "Our Construction & Development team advises across the full project lifecycle. See <a href='" + ROOT + "service-construction-development.html'>Construction & Development</a>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    business: {
      msg: "Our commercial teams act for everyone from start-ups to multinationals. What does your business need?",
      options: [
        ["Buying, selling or restructuring a company", "corporate"],
        ["Contracts and supply chain", "trading"],
        ["Intellectual property or IT", "ipit"],
        ["Employment and HR", "employment"],
        ["Licensing or regulatory issues", "regulatory"]
      ]
    },
    corporate: {
      msg: "Our Corporate & Business Transactions team can help. See <a href='" + ROOT + "service-corporate-business-transactions.html'>Corporate & Business Transactions</a>, or call <strong>020 7323 4450</strong>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    trading: {
      msg: "Our Trading Contracts & Supply Chain team drafts and negotiates the agreements your business runs on. See <a href='" + ROOT + "service-trading-contracts-supply-chain.html'>Trading Contracts & Supply Chain</a>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    ipit: {
      msg: "From trade marks to technology contracts and AI, our IP & IT team has it covered. See <a href='" + ROOT + "service-ip-and-it.html'>IP & IT</a>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    employment: {
      msg: "Our Employment team acts for both employers and senior individuals. See <a href='" + ROOT + "service-employment.html'>Employment</a>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    regulatory: {
      msg: "Our Regulatory team helps businesses stay on the right side of their obligations. See <a href='" + ROOT + "service-regulatory.html'>Regulatory</a>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    dispute: {
      msg: "Disputes are best handled early — our litigation teams aim for commercial, proportionate outcomes. What kind of dispute is it?",
      options: [
        ["A business or contract dispute", "litigation"],
        ["A dispute about commercial property", "proplitcom"],
        ["A dispute about residential property", "proplitres"]
      ]
    },
    litigation: {
      msg: "Our Litigation & Dispute Resolution team can advise on your options. See <a href='" + ROOT + "service-litigation-dispute-resolution.html'>Litigation & Dispute Resolution</a>, or call <strong>020 7323 4450</strong>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    proplitcom: {
      msg: "Our Commercial Property Litigation team acts for landlords, tenants and investors. See <a href='" + ROOT + "service-property-litigation-commercial.html'>Property Litigation — Commercial</a>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    proplitres: {
      msg: "Our Residential Property Litigation team can help with possession, disrepair, boundary and leasehold disputes. See <a href='" + ROOT + "service-property-litigation-residential.html'>Property Litigation — Residential</a>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    private: {
      msg: "Our Private Client team advises on wills, probate, powers of attorney and estate planning — sensitively and clearly. See <a href='" + ROOT + "service-private-client.html'>Private Client</a>.",
      options: [["Back to start", "start"], ["How do I get in touch?", "contact"]]
    },
    contact: {
      msg: "You can call us on <strong>020 7323 4450</strong> (Fitzrovia) or <strong>020 8349 7680</strong> (Finchley), email <a href='mailto:info@nicholassolicitors.com'>info@nicholassolicitors.com</a>, or use our <a href='" + ROOT + "contact.html'>contact form</a>. Office hours are 9.00am–5.30pm, Monday to Friday.",
      options: [["Back to start", "start"]]
    }
  };

  function buildAssistant() {
    var launcher = document.createElement("button");
    launcher.className = "assistant-launcher";
    launcher.setAttribute("aria-label", "Open the Nicholas & Co assistant");
    launcher.innerHTML = "&amp;";

    var panel = document.createElement("div");
    panel.className = "assistant-panel";
    panel.setAttribute("role", "dialog");
    panel.setAttribute("aria-label", "Nicholas & Co assistant");
    panel.innerHTML =
      '<div class="assistant-head"><div class="a-title">Nicholas &amp; Co Assistant</div>' +
      '<div class="a-sub">Helps you find the right team — not legal advice</div></div>' +
      '<div class="assistant-body"></div>' +
      '<div class="assistant-foot">This assistant provides general signposting only and does not give legal advice. No solicitor–client relationship is created.</div>';

    document.body.appendChild(launcher);
    document.body.appendChild(panel);
    var body = panel.querySelector(".assistant-body");

    function goTo(key, userLabel) {
      var node = SCRIPT[key];
      if (!node) return;
      if (userLabel) {
        var u = document.createElement("div");
        u.className = "a-msg a-user";
        u.textContent = userLabel;
        body.appendChild(u);
      }
      var m = document.createElement("div");
      m.className = "a-msg a-bot";
      m.innerHTML = node.msg;
      body.appendChild(m);
      var opts = document.createElement("div");
      opts.className = "a-options";
      node.options.forEach(function (o) {
        var b = document.createElement("button");
        b.type = "button";
        b.textContent = o[0];
        b.addEventListener("click", function () {
          opts.remove();
          goTo(o[1], o[0]);
        });
        opts.appendChild(b);
      });
      body.appendChild(opts);
      body.scrollTop = body.scrollHeight;
    }

    var started = false;
    launcher.addEventListener("click", function () {
      var open = panel.classList.toggle("open");
      launcher.setAttribute("aria-expanded", open ? "true" : "false");
      if (open && !started) {
        started = true;
        goTo("start", null);
      }
    });
  }
  buildAssistant();

  /* ---------- conveyancing fee estimator ---------- */
  var est = document.getElementById("fee-estimator");
  if (est) {
    est.innerHTML =
      '<h3>Conveyancing fee estimate</h3>' +
      '<p class="est-note">An instant, indicative estimate for buying or selling a home in England &amp; Wales.</p>' +
      '<div class="est-controls">' +
      '  <div class="est-field"><label for="est-type">Transaction</label>' +
      '    <select id="est-type"><option value="buy">Buying</option><option value="sell">Selling</option></select></div>' +
      '  <div class="est-field"><label for="est-price">Property price (£)</label>' +
      '    <input id="est-price" type="number" min="50000" step="10000" value="500000"></div>' +
      '  <div class="est-field"><label for="est-tenure">Tenure</label>' +
      '    <select id="est-tenure"><option value="freehold">Freehold</option><option value="leasehold">Leasehold</option></select></div>' +
      '  <div class="est-field"><label for="est-mortgage">Mortgage involved?</label>' +
      '    <select id="est-mortgage"><option value="yes">Yes</option><option value="no">No</option></select></div>' +
      '</div>' +
      '<div class="est-results" aria-live="polite">' +
      '  <div class="est-row"><span>Legal fee (estimated)</span><span class="est-val" id="est-legal">—</span></div>' +
      '  <div class="est-row"><span>Leasehold supplement</span><span class="est-val" id="est-lease">—</span></div>' +
      '  <div class="est-row"><span>Mortgage handling</span><span class="est-val" id="est-mort">—</span></div>' +
      '  <div class="est-row"><span>Typical searches &amp; disbursements</span><span class="est-val" id="est-disb">—</span></div>' +
      '  <div class="est-row est-total"><span>Indicative total (excl. VAT &amp; SDLT)</span><span class="est-val" id="est-total">—</span></div>' +
      '</div>' +
      '<p class="est-disclaimer">Illustrative figures for demonstration only. Every transaction is different — we will always confirm a tailored written quote before you instruct us. Stamp Duty Land Tax, Land Registry fees and VAT are additional.</p>';

    var gbp = function (n) {
      return "£" + Math.round(n).toLocaleString("en-GB");
    };

    function calc() {
      var type = document.getElementById("est-type").value;
      var price = parseFloat(document.getElementById("est-price").value) || 0;
      var leasehold = document.getElementById("est-tenure").value === "leasehold";
      var mortgage = document.getElementById("est-mortgage").value === "yes";

      var legal;
      if (price <= 500000) legal = 1450;
      else if (price <= 1000000) legal = 1850;
      else if (price <= 2000000) legal = price * 0.0021;
      else legal = price * 0.0018;
      if (type === "sell") legal *= 0.9;

      var lease = leasehold ? 395 : 0;
      var mort = mortgage ? 175 : 0;
      var disb = type === "buy" ? 450 : 150;

      document.getElementById("est-legal").textContent = gbp(legal);
      document.getElementById("est-lease").textContent = lease ? gbp(lease) : "n/a";
      document.getElementById("est-mort").textContent = mort ? gbp(mort) : "n/a";
      document.getElementById("est-disb").textContent = gbp(disb);
      document.getElementById("est-total").textContent = gbp(legal + lease + mort + disb);
    }

    ["est-type", "est-price", "est-tenure", "est-mortgage"].forEach(function (id) {
      document.getElementById(id).addEventListener("input", calc);
    });
    calc();
  }
})();
