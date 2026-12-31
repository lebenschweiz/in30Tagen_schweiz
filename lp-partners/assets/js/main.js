(function () {
  var LP = window.LP || {};

  // Mobiles Menü
  var header = document.querySelector(".site-header");
  var toggle = document.querySelector(".menu-toggle");
  if (header && toggle) {
    toggle.addEventListener("click", function () {
      var open = header.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }

  // E-Mail und Telefon aus der Konfiguration einsetzen
  document.querySelectorAll("[data-lp-email]").forEach(function (a) {
    if (!LP.email) return;
    a.href = "mailto:" + LP.email;
    if (a.hasAttribute("data-lp-text")) a.textContent = LP.email;
  });
  document.querySelectorAll("[data-lp-phone]").forEach(function (a) {
    if (!LP.phone) return;
    a.href = "tel:" + LP.phone.replace(/\s+/g, "");
    a.textContent = LP.phone;
  });

  // Einblenden beim Scrollen + Zähler
  function countUp(el) {
    var target = parseInt(el.getAttribute("data-count"), 10);
    var suffix = el.getAttribute("data-suffix") || "";
    var start = null, dur = 1600;
    function step(ts) {
      if (!start) start = ts;
      var p = Math.min(1, (ts - start) / dur);
      el.textContent = Math.round(target * (1 - Math.pow(1 - p, 3))) + suffix;
      if (p < 1) requestAnimationFrame(step);
    }
    requestAnimationFrame(step);
  }
  var reduce = window.matchMedia && window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  if ("IntersectionObserver" in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (!e.isIntersecting) return;
        e.target.classList.add("in");
        if (e.target.hasAttribute("data-count")) countUp(e.target);
        io.unobserve(e.target);
      });
    }, { threshold: 0.15 });
    document.querySelectorAll(".reveal, [data-count]").forEach(function (el) { io.observe(el); });
  } else {
    document.querySelectorAll(".reveal").forEach(function (el) { el.classList.add("in"); });
  }

  // YouTube erst nach Klick laden (Datenschutz)
  document.querySelectorAll(".yt button").forEach(function (b) {
    b.addEventListener("click", function () {
      var box = b.parentNode, id = box.getAttribute("data-id");
      var f = document.createElement("iframe");
      f.src = "https://www.youtube-nocookie.com/embed/" + id + "?autoplay=1&rel=0";
      f.title = box.getAttribute("data-title") || "YouTube-Video";
      f.allow = "accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture";
      f.allowFullscreen = true;
      box.innerHTML = "";
      box.appendChild(f);
    });
  });

  // Google Maps erst nach Klick laden
  var mapBtn = document.querySelector(".map button");
  if (mapBtn) {
    mapBtn.addEventListener("click", function () {
      var box = mapBtn.closest(".map");
      var f = document.createElement("iframe");
      f.src = box.getAttribute("data-src");
      f.title = "Karte: " + (box.getAttribute("data-title") || "");
      f.loading = "lazy";
      box.innerHTML = "";
      box.appendChild(f);
    });
  }

  // Formulare: Brevo, sonst E-Mail-Programm
  function status(form, ok, msg) {
    var s = form.querySelector(".form-status");
    if (!s) return;
    s.className = "form-status " + (ok ? "ok" : "err");
    s.textContent = msg;
  }
  function send(form, endpoint, fd, okMsg) {
    var btn = form.querySelector("button[type=submit]");
    if (btn) btn.disabled = true;
    fetch(endpoint, { method: "POST", body: fd, mode: "no-cors" })
      .then(function () { form.reset(); status(form, true, okMsg); })
      .catch(function () { status(form, false, "Das hat leider nicht geklappt. Bitte schreiben Sie uns an " + LP.email + "."); })
      .then(function () { if (btn) btn.disabled = false; });
  }

  var pf = document.getElementById("partner-form");
  if (pf) {
    pf.addEventListener("submit", function (ev) {
      ev.preventDefault();
      if (pf.querySelector(".hp").value) return; // Spam-Falle
      var name = pf.elements.name.value.trim(), email = pf.elements.email.value.trim(), msg = pf.elements.message.value.trim();
      var tel = pf.elements.phone; var c = window.LPPhone ? LPPhone.required(tel.value) : {ok:false,msg:"Die Nummernprüfung ist gerade nicht verfügbar. Bitte laden Sie die Seite neu."};
      if (!c.ok) { status(pf, false, c.msg); tel.focus(); return; } tel.value = c.value;
      if (!LP.partnerFormEndpoint) {
        var body = "Name: " + name + "\nE-Mail: " + email + "\nHandynummer: " + c.value + "\n\n" + msg;
        window.location.href = "mailto:" + LP.email + "?subject=" + encodeURIComponent("Partner-Anfrage über lp-partners.ch") + "&body=" + encodeURIComponent(body);
        status(pf, true, "Ihr E-Mail-Programm öffnet sich mit Ihrer Anfrage. Falls nicht, schreiben Sie uns an " + LP.email + ".");
        return;
      }
      var fd = new FormData();
      fd.append("EMAIL", email);
      fd.append("FIRSTNAME", name);
      fd.append("TELEFON", c.value);
      fd.append("NACHRICHT", msg);
      fd.append("email_address_check", "");
      fd.append("locale", "de");
      send(pf, LP.partnerFormEndpoint, fd, "Vielen Dank! Ihre Anfrage ist bei uns angekommen. Wir melden uns in Kürze.");
    });
  }

  document.querySelectorAll(".newsletter").forEach(function (box) {
    if (!LP.newsletterEndpoint) { box.hidden = true; return; }
    var f = box.querySelector("form");
    f.addEventListener("submit", function (ev) {
      ev.preventDefault();
      var fd = new FormData();
      fd.append("EMAIL", f.elements.email.value.trim());
      fd.append("email_address_check", "");
      fd.append("locale", "de");
      send(f, LP.newsletterEndpoint, fd, "Danke! Bitte bestätigen Sie Ihre Anmeldung in der E-Mail, die wir Ihnen gerade geschickt haben.");
    });
  });
})();
