/* Lebenplus SMS-Bestätigung (Cloudflare Worker)
   Ablauf: Startseite schickt Nummer + Formulardaten an /start -> 6-stelliger Code per Brevo-SMS.
   Besucher tippt den Code ein -> /verify prüft ihn und legt ERST DANN den Kontakt in Brevo an
   (Liste "Lebenplus Leads", TELEFON_BESTAETIGT = heute). Die Brevo-Automation verschickt danach
   wie bisher die Willkommens-Mail mit dem Fahrplan. Unbestätigte Nummern landen nie in Brevo.

   Einstellungen (Cloudflare > Worker > Einstellungen > Variablen):
     BREVO_API_KEY   (Secret)  Brevo > SMTP & API > API-Schlüssel. Nie in den Code schreiben.
     CODE_SECRET     optional (Secret), sonst wird BREVO_API_KEY als Salz genutzt
     CODES           (KV-Bindung) KV-Namespace für Codes und Zähler
     SMS_SENDER      optional, Standard "Lebenplus" (max. 11 Zeichen, in Brevo registriert)
     LIST_ID         optional, Standard 3 (Lebenplus Leads)
     MAX_SMS_PER_DAY optional, Standard 150 (Kostenbremse, danach keine SMS mehr bis morgen)
     ALLOWED_ORIGINS optional, Standard "https://lebenplus-community.ch,https://www.lebenplus-community.ch"
*/

const LAND = {
  '41': /^7[5-9]\d{7}$/,               // Schweiz, Handy
  '49': /^1(5\d{9}|[67]\d{8,9})$/,     // Deutschland, Handy
  '43': /^6[5-9]\d{7,11}$/,            // Österreich, Handy
  '352': /^6[2-9]1\d{6}$/              // Luxemburg, Handy
};
const CODE_TTL = 600;        // Code gilt 10 Minuten
const MAX_TRIES = 5;         // Falsche Eingaben pro Code
const RESEND_WAIT = 30;      // Sekunden bis "Code erneut senden"
const PER_PHONE_HOUR = 3;    // SMS pro Nummer und Stunde
const PER_IP_HOUR = 5;       // SMS pro Besucher (IP) und Stunde

function mobile(v) {
  const d = String(v || '').replace(/[^\d+]/g, '');
  if (!/^\+\d{8,15}$/.test(d)) return null;
  const n = d.slice(1);
  const cc = n.startsWith('352') ? '352' : n.slice(0, 2);
  const re = LAND[cc];
  return re && re.test(n.slice(cc.length)) ? '+' + n : null;
}

async function sha(s) {
  const b = await crypto.subtle.digest('SHA-256', new TextEncoder().encode(s));
  return [...new Uint8Array(b)].map(x => x.toString(16).padStart(2, '0')).join('');
}
function newCode() {
  const a = new Uint32Array(1); crypto.getRandomValues(a);
  return String(a[0] % 1000000).padStart(6, '0');
}
const clip = (v, n = 200) => String(v == null ? '' : v).slice(0, n);

async function bump(kv, key, ttl) {
  const n = parseInt(await kv.get(key) || '0', 10) + 1;
  await kv.put(key, String(n), { expirationTtl: ttl });
  return n;
}

export default {
  async fetch(req, env) {
    const allowed = (env.ALLOWED_ORIGINS || 'https://lebenplus-community.ch,https://www.lebenplus-community.ch').split(',').map(s => s.trim());
    const origin = req.headers.get('Origin') || '';
    const cors = {
      'Access-Control-Allow-Origin': allowed.includes(origin) ? origin : allowed[0],
      'Access-Control-Allow-Methods': 'POST, OPTIONS',
      'Access-Control-Allow-Headers': 'Content-Type',
      'Vary': 'Origin'
    };
    const out = (status, body) => new Response(JSON.stringify(body), { status, headers: { ...cors, 'Content-Type': 'application/json; charset=utf-8' } });
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: cors });
    if (req.method !== 'POST') return out(405, { ok: false, msg: 'Nur POST.' });
    if (!allowed.includes(origin)) return out(403, { ok: false, msg: 'Nicht erlaubt.' });

    let body; try { body = await req.json(); } catch (e) { return out(400, { ok: false, msg: 'Ungültige Anfrage.' }); }
    const path = new URL(req.url).pathname.replace(/\/+$/, '');
    const phone = mobile(body.phone);
    if (!phone) return out(400, { ok: false, msg: 'Bitte gib eine Handynummer aus der Schweiz, Deutschland, Österreich oder Luxemburg an.' });
    const kv = env.CODES, key = 'code:' + phone, now = Math.floor(Date.now() / 1000);

    if (path.endsWith('/start')) {
      if (body.company) return out(200, { ok: true, wait: RESEND_WAIT }); // Spam-Falle: still tun, nichts senden
      const email = clip(body.email, 120).trim().toLowerCase();
      if (!/^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(email)) return out(400, { ok: false, msg: 'Bitte prüfe deine E-Mail-Adresse.' });

      const old = await kv.get(key, 'json');
      if (old && now - old.sent < RESEND_WAIT) return out(429, { ok: false, msg: 'Bitte warte kurz, bevor du einen neuen Code anforderst.', wait: RESEND_WAIT - (now - old.sent) });
      const ip = req.headers.get('CF-Connecting-IP') || 'x', hour = Math.floor(now / 3600), day = new Date().toISOString().slice(0, 10);
      if (parseInt(await kv.get(`rl:ph:${phone}:${hour}`) || '0', 10) >= PER_PHONE_HOUR ||
          parseInt(await kv.get(`rl:ip:${ip}:${hour}`) || '0', 10) >= PER_IP_HOUR)
        return out(429, { ok: false, msg: 'Zu viele Versuche. Bitte probier es in einer Stunde nochmal.' });
      if (parseInt(await kv.get(`day:${day}`) || '0', 10) >= parseInt(env.MAX_SMS_PER_DAY || '150', 10))
        return out(503, { ok: false, msg: 'Die SMS-Bestätigung ist heute ausgelastet. Bitte schreib uns an team@lebenplus-consulting.ch.' });

      const code = newCode();
      const sms = await fetch('https://api.brevo.com/v3/transactionalSMS/send', {
        method: 'POST',
        headers: { 'api-key': env.BREVO_API_KEY, 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify({
          sender: env.SMS_SENDER || 'Lebenplus',
          recipient: phone.slice(1),
          content: `Dein Lebenplus-Code: ${code}\nGültig 10 Minuten. Falls du nichts angefordert hast, ignoriere diese SMS.`,
          type: 'transactional',
          tag: 'nummer-bestaetigen'
        })
      });
      if (!sms.ok) {
        console.log('Brevo SMS Fehler', sms.status, await sms.text());
        return out(502, { ok: false, msg: 'Die SMS konnte gerade nicht verschickt werden. Bitte prüfe die Nummer oder versuch es gleich nochmal.' });
      }
      await Promise.all([
        bump(kv, `rl:ph:${phone}:${hour}`, 3700), bump(kv, `rl:ip:${ip}:${hour}`, 3700), bump(kv, `day:${day}`, 90000)
      ]);
      const lead = {
        email, vorname: clip(body.vorname, 60), whatsapp_ok: !!body.whatsapp_ok, phase: clip(body.phase, 30),
        funnel: clip(body.funnel || 'freebie', 40), source: clip(body.source), medium: clip(body.medium),
        campaign: clip(body.campaign), content: clip(body.content), referrer: clip(body.referrer, 300)
      };
      await kv.put(key, JSON.stringify({ h: await sha(code + phone + (env.CODE_SECRET || env.BREVO_API_KEY)), tries: 0, sent: now, lead }), { expirationTtl: CODE_TTL });
      return out(200, { ok: true, wait: RESEND_WAIT });
    }

    if (path.endsWith('/verify')) {
      const rec = await kv.get(key, 'json');
      if (!rec) return out(410, { ok: false, msg: 'Der Code ist abgelaufen. Bitte fordere einen neuen an.' });
      const code = String(body.code || '').replace(/\D/g, '');
      if (code.length !== 6 || (await sha(code + phone + (env.CODE_SECRET || env.BREVO_API_KEY))) !== rec.h) {
        rec.tries++;
        if (rec.tries >= MAX_TRIES) { await kv.delete(key); return out(410, { ok: false, msg: 'Zu viele falsche Eingaben. Bitte fordere einen neuen Code an.' }); }
        await kv.put(key, JSON.stringify(rec), { expirationTtl: Math.max(60, CODE_TTL - (now - rec.sent)) });
        return out(400, { ok: false, msg: `Der Code stimmt nicht. Noch ${MAX_TRIES - rec.tries} Versuche.` });
      }
      const L = rec.lead, today = new Date().toISOString().slice(0, 10);
      const attributes = {
        VORNAME: L.vorname, TELEFON: phone, TELEFON_BESTAETIGT: today, FUNNEL: L.funnel, PHASE: L.phase,
        SOURCE: L.source, MEDIUM: L.medium, CAMPAIGN: L.campaign, CONTENT: L.content, REFERRER: L.referrer
      };
      if (L.whatsapp_ok) { attributes.WHATSAPP_OK = true; attributes.WHATSAPP_OK_AM = today; }
      Object.keys(attributes).forEach(k => { if (attributes[k] === '') delete attributes[k]; });
      const res = await fetch('https://api.brevo.com/v3/contacts', {
        method: 'POST',
        headers: { 'api-key': env.BREVO_API_KEY, 'Content-Type': 'application/json', 'Accept': 'application/json' },
        body: JSON.stringify({ email: L.email, attributes, listIds: [parseInt(env.LIST_ID || '3', 10)], updateEnabled: true })
      });
      if (!res.ok) {
        console.log('Brevo Kontakt Fehler', res.status, await res.text());
        return out(502, { ok: false, msg: 'Deine Nummer ist bestätigt, aber das Speichern hat nicht geklappt. Bitte versuch es gleich nochmal.' });
      }
      await kv.delete(key);
      return out(200, { ok: true });
    }
    return out(404, { ok: false, msg: 'Unbekannt.' });
  }
};
