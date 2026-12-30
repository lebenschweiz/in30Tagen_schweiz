# SMS-Bestätigung der Handynummer (Fahrplan-Formular)

Ablauf für Besucher: Formular auf der Startseite ausfüllen → SMS mit 6-stelligem Code → Code eingeben →
erst dann wird der Kontakt in Brevo angelegt (Liste «Lebenplus Leads», Feld `TELEFON_BESTAETIGT` = Datum)
und die Danke-Seite zeigt die Downloads. Die bestehende Brevo-Automation «Willkommen Schweiz-Fahrplan»
verschickt wie bisher die Mail mit dem Fahrplan. Unbestätigte Nummern kommen nie in Brevo.

Solange `verifyEndpoint` in `community/config.js` leer ist, läuft das Formular genau wie bisher.

## Einmalige Einrichtung (ca. 20 Minuten)

### 1. Brevo
1. **SMS-Guthaben kaufen:** Brevo → Abrechnung → Nachrichten-Guthaben. 1 SMS kostet nach Brevo-Preisliste
   etwa 6 Credits (CH), 6,5 (AT), 9 (DE), 9,3 (LU); 100 Credits = 1 € + MwSt.
2. **SMS-Absender registrieren:** Brevo → Einstellungen → Kampagnen → SMS-Absender-ID → «Lebenplus».
   Am 29.12.2026 für Schweiz, Deutschland, Luxemburg eingereicht. Österreich braucht einen eigenen Antrag mit
   Firmenadresse und unterschriebenem «Letter of Authorization» (PDF) und dauert bis zu 20 Tage; bis dahin
   können SMS an +43-Nummern scheitern.
3. **Kontakt-Attribut** `TELEFON_BESTAETIGT` (Datum): am 29.12.2026 angelegt.
4. **API-Schlüssel erstellen:** Einstellungen → SMTP & API → API-Schlüssel → «Lebenplus SMS-Worker».
   Den Schlüssel nirgends speichern ausser in Schritt 2.4 (Cloudflare-Secret).

### 2. Cloudflare (kostenlos)
1. Konto auf dash.cloudflare.com anlegen (Gratis-Plan reicht: 100'000 Aufrufe/Tag).
2. **Speicher → KV → Namespace erstellen:** Name `lebenplus-sms-codes`.
3. **Workers & Pages → Erstellen → Worker** «lebenplus-sms» → «Code bearbeiten» → Inhalt von
   `sms-verify/worker.js` komplett einfügen → Bereitstellen.
4. Worker → **Einstellungen → Variablen und Secrets:**
   - `BREVO_API_KEY` (Typ Secret) = Brevo-API-Schlüssel
   - optional `CODE_SECRET` (Typ Secret) = beliebiger langer Zufallstext (ohne wird der API-Schlüssel genutzt)
   - optional `MAX_SMS_PER_DAY` = 150 (Kostenbremse; danach bis Mitternacht UTC keine SMS mehr)
5. Worker → **Einstellungen → Bindungen → KV-Namespace:** Variablenname `CODES`, Namespace `lebenplus-sms-codes`.
6. Die Worker-Adresse kopieren, z. B. `https://lebenplus-sms.DEINNAME.workers.dev`.

### 3. Website einschalten
In `community/config.js` eintragen: `verifyEndpoint: "https://lebenplus-sms.DEINNAME.workers.dev"` → committen.

### 4. Test
Mit der eigenen Handynummer und einer neuen E-Mail-Adresse auf lebenplus-community.ch anmelden:
SMS kommt → Code eingeben → Danke-Seite mit Downloads → Willkommens-Mail kommt → in Brevo hat der Kontakt
`TELEFON_BESTAETIGT`. Probelauf ohne echte SMS: `node sms-verify/test.mjs`.

## Schutz gegen Missbrauch und Kosten
- Nur Handynummern aus CH/DE/AT/LU (gleiche Regeln wie `community/phone.js`).
- Pro Nummer max. 3 SMS/Stunde, pro Besucher (IP) max. 5/Stunde, 30 Sekunden bis «Code erneut senden».
- Tageslimit `MAX_SMS_PER_DAY` (Standard 150).
- Code gilt 10 Minuten, max. 5 Fehlversuche, wird nur gehasht gespeichert.
- Aufrufe nur von lebenplus-community.ch erlaubt.

## Grenzen
- Die PDFs unter `/fahrplan/` sind weiterhin über die direkte Adresse erreichbar (statische Seite).
  Das Formular und die Danke-Seite geben sie aber erst nach bestätigter Nummer heraus.
- Andere Formulare, die in die Liste «Lebenplus Leads» schreiben (z. B. 90-Tage-Seite), sind nicht betroffen.
- Datenschutzerklärung um «SMS-Bestätigung über Brevo» ergänzen, bevor es live geht.
