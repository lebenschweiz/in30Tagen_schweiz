/* Meta-Pixel und eigene Web-Analyse nur auf der echten Domain laden (nicht in der GitHub-Vorschau). */
(function () {
  var LP = window.LP || {};
  var h = location.hostname.replace(/^www\./, "");
  if (!LP.liveHost || h !== LP.liveHost) return;
  if (LP.metaPixel) {
    !function (f, b, e, v, n, t, s) { if (f.fbq) return; n = f.fbq = function () { n.callMethod ? n.callMethod.apply(n, arguments) : n.queue.push(arguments); };
      if (!f._fbq) f._fbq = n; n.push = n; n.loaded = !0; n.version = "2.0"; n.queue = []; t = b.createElement(e); t.async = !0; t.src = v;
      s = b.getElementsByTagName(e)[0]; s.parentNode.insertBefore(t, s); }(window, document, "script", "https://connect.facebook.net/en_US/fbevents.js");
    fbq("init", LP.metaPixel); fbq("track", "PageView");
    if (document.documentElement.dataset.lead === "1") fbq("track", "Lead");
  }
  if (LP.analyticsSrc && LP.analyticsId) {
    var s = document.createElement("script"); s.defer = true; s.src = LP.analyticsSrc; s.setAttribute("data-website-id", LP.analyticsId);
    document.head.appendChild(s);
  }
})();
