# Fahrplan per WhatsApp (gratis-Variante, Johannes 29.12.2026)

Ablauf: Formular auf der Startseite → Danke-Seite zeigt statt der Downloads den Knopf «Fahrplan per WhatsApp holen»
→ WhatsApp öffnet sich mit «Hallo Lebenplus, bitte schick mir meinen Schweiz-Fahrplan. (E-Mail)» an die
Lebenplus-Nummer → Interessent tippt auf Senden → die WhatsApp-Business-App antwortet automatisch mit dem Fahrplan.
Weil die Nachricht von der Nummer des Interessenten kommt, ist die Nummer echt. Die E-Mail in der Nachricht
zeigt, welcher Brevo-Kontakt es ist.

## Einschalten
1. **WhatsApp-Business-App** auf dem Lebenplus-Handy → Einstellungen → Unternehmenstools → **Begrüssungsnachricht**
   → einschalten, Empfänger «Alle», Text unten einfügen. (Die Begrüssung geht an neue Chats und an Chats, die
   14 Tage still waren.)
2. In `community/config.js` `whatsappVerify: "41783210165"` (Nummer nur Ziffern) eintragen → committen.
3. Brevo-Willkommens-Mail (Template #23) auf «Hol dir deinen Fahrplan per WhatsApp» umstellen, damit der
   Fahrplan nicht mehr ungeprüft per Mail kommt.
4. Test: neu anmelden → Knopf → Nachricht senden → Antwort mit Fahrplan kommt.

## Text für die Begrüssungsnachricht
```
Hallo und willkommen bei Lebenplus! 🇨🇭

Hier ist dein Schweiz-Fahrplan:
👉 Online zum Abhaken: https://lebenplus-community.ch/fahrplan/
👉 Komplett als PDF: https://lebenplus-community.ch/fahrplan/Lebenplus_Schweiz-Fahrplan_2027.pdf

Nächstes Livewebinar: https://lebenplus-community.ch/webinar/
Fragen? Schreib uns einfach hier. Johannes & Eugen
```

## Grenzen
- Kein automatischer Haken «bestätigt» in Brevo; das Team sieht die Nachricht im WhatsApp-Chat.
- Die PDF-Links bleiben öffentlich (statische Seite); wer sie weitergibt, umgeht den Schritt.
- Wer kein WhatsApp hat, wird an team@lebenplus-consulting.ch verwiesen.
