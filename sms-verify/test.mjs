// Probelauf ohne echte SMS: node sms-verify/test.mjs
import worker from './worker.js';
import assert from 'node:assert';
const store = new Map();
const kv = { get: async (k, t) => { const v = store.get(k); return v == null ? null : t === 'json' ? JSON.parse(v) : v; },
  put: async (k, v) => { store.set(k, v); }, delete: async k => { store.delete(k); } };
const env = { CODES: kv, BREVO_API_KEY: 'test', CODE_SECRET: 's' };
let sent = [], contacts = [];
globalThis.fetch = async (url, o) => {
  const b = JSON.parse(o.body);
  if (url.endsWith('/transactionalSMS/send')) { sent.push(b); return new Response('{"messageId":1}', { status: 201 }); }
  if (url.endsWith('/contacts')) { contacts.push(b); return new Response('{"id":1}', { status: 201 }); }
  throw new Error(url);
};
const call = (p, body, origin = 'https://lebenplus-community.ch', ip = '1.1.1.1') =>
  worker.fetch(new Request('https://w.example' + p, { method: 'POST', headers: { Origin: origin, 'CF-Connecting-IP': ip, 'Content-Type': 'application/json' }, body: JSON.stringify(body) }), env)
    .then(async r => ({ s: r.status, j: await r.json() }));

assert.equal((await call('/start', { phone: '+41441234567', email: 'a@b.ch' }, undefined, '9.9.9.9')).s, 400); // Festnetz
let r = await call('/start', { phone: '+41 79 123 45 67', email: 'a@b.ch' }, 'https://evil.example');
assert.equal(r.s, 403);
r = await call('/start', { phone: '+33612345678', email: 'a@b.ch' }); assert.equal(r.s, 400);
r = await call('/start', { phone: '+41791234567', email: 'Max@Muster.ch', vorname: 'Max', phase: 'planung', whatsapp_ok: true, source: 'instagram' });
assert.equal(r.s, 200); assert.equal(sent.length, 1); assert.equal(sent[0].recipient, '41791234567');
const code = sent[0].content.match(/\d{6}/)[0];
r = await call('/start', { phone: '+41791234567', email: 'max@muster.ch' }); assert.equal(r.s, 429); // zu schnell erneut
assert.equal(contacts.length, 0, 'vor Bestätigung nichts in Brevo');
const wrong = code === '000000' ? '111111' : '000000';
r = await call('/verify', { phone: '+41791234567', code: wrong }); assert.equal(r.s, 400); assert.match(r.j.msg, /Noch 4/);
r = await call('/verify', { phone: '+41791234567', code }); assert.equal(r.s, 200);
assert.equal(contacts.length, 1); const c = contacts[0];
assert.equal(c.email, 'max@muster.ch'); assert.deepEqual(c.listIds, [3]); assert.equal(c.attributes.TELEFON, '+41791234567');
assert.ok(c.attributes.TELEFON_BESTAETIGT); assert.equal(c.attributes.WHATSAPP_OK, true); assert.equal(c.attributes.SOURCE, 'instagram');
r = await call('/verify', { phone: '+41791234567', code }); assert.equal(r.s, 410); // Code nur einmal
// 5 falsche Versuche sperren den Code
r = await call('/start', { phone: '+4915123456789', email: 'x@y.de' }, undefined, '2.2.2.2'); assert.equal(r.s, 200);
for (let i = 0; i < 4; i++) assert.equal((await call('/verify', { phone: '+4915123456789', code: 'abc' })).s, 400);
assert.equal((await call('/verify', { phone: '+4915123456789', code: 'abc' })).s, 410);
// Tageslimit
env.MAX_SMS_PER_DAY = '2';
r = await call('/start', { phone: '+436641234567', email: 'z@y.at' }, undefined, '3.3.3.3'); assert.equal(r.s, 503);
console.log('Alle Tests bestanden.');
