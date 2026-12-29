/* Einstellungen: vor dem Umzug der Domain ausfüllen */
  window.LP = {
    // Brevo-Formular-URL (Brevo > Kontakte > Formulare > Teilen > "Formular-URL", endet auf .../serve/...).
    // Leer = Vorschau: Eingaben werden nicht gespeichert.
    formEndpoint: "https://890eaa84.sibforms.com/serve/MUIFADBFo6Efs6YHSFBMXxQKTWIcsoRgmRCZpVs0Y7Vsf73yMczE0prXCdxrm1TqWvjrNgH2FoKeM_hRpQbD_YItatsTuHKmu0RLyf-dpm6uf_1aUqhJXiNXfZTAMElpfpPw-4gA0N5Vk582BgnTXEuplKePpXQbudEwGB4dSvmtmFHVGylpoNW6yqkAFy1XyBHUAqNHo9sgp8_MSQ==",
    // Status-Frage auf der Danke-Seite (EMAIL + PHASE) geht an dasselbe Brevo-Formular.
    tagEndpoint: "https://890eaa84.sibforms.com/serve/MUIFADBFo6Efs6YHSFBMXxQKTWIcsoRgmRCZpVs0Y7Vsf73yMczE0prXCdxrm1TqWvjrNgH2FoKeM_hRpQbD_YItatsTuHKmu0RLyf-dpm6uf_1aUqhJXiNXfZTAMElpfpPw-4gA0N5Vk582BgnTXEuplKePpXQbudEwGB4dSvmtmFHVGylpoNW6yqkAFy1XyBHUAqNHo9sgp8_MSQ==",
    // SMS-Bestätigung der Handynummer (Cloudflare Worker, Code in sms-verify/). Leer = aus, Formular wie bisher.
    // Gesetzt = Fahrplan-Formular auf der Startseite verlangt einen SMS-Code, erst dann geht der Kontakt an Brevo.
    verifyEndpoint: "",
    // Fahrplan per WhatsApp holen (Johannes 29.12.2026, gratis-Variante): WhatsApp-Business-Nummer nur mit Ziffern,
    // z. B. "41783210165". Gesetzt = Danke-Seite zeigt statt der Downloads einen Knopf, der eine fertige Nachricht an
    // diese Nummer öffnet; die Begrüssungsnachricht der WhatsApp-Business-App schickt den Fahrplan-Link.
    // Leer = aus. (Wenn verifyEndpoint gesetzt ist, hat die SMS-Bestätigung Vorrang.)
    whatsappVerify: "",
    telegramBot: "https://t.me/LEBENPLUS_BOT",
    // Nächstes Livewebinar (Schweizer Zeit). Startseite + Danke-Seite lesen es von hier.
    // Gleiches Datum auch in webinar/index.html (WEBINAR.start) und webinar/termin.ics eintragen.
    webinarStart: "2027-01-26T19:00:00+01:00",
    // Tracking läuft nur auf der echten Domain, nicht in der Vorschau.
    liveHost: "lebenplus-community.ch",
    metaPixel: "1052385937673207",
    analyticsSrc: "https://analytics.lebenplus-community.ch/script.js",
    analyticsId: "a550ebfa-5b46-4aa3-b21a-696e37d687cd"
  };
