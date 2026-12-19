#!/usr/bin/env python3
"""Genera index.html (IT) e en/index.html dai testi qui sotto. Uso: python3 genera.py
Nessun JavaScript, nessun font o script di terzi, nessun cookie: non serve un banner di consenso.
I testi devono restare coerenti con la scheda Play (repo dell'app: docs/store/) e con la tabella dei fatti (docs/brand/BRAND.md)."""
import html, pathlib

PACKAGE = "com.kiddial"  # confermato da Luca il 19/12/2026
SITE = "https://kiddial.com"
LEGAL = "https://api.kiddial.com"
def play(lang, placement):
    ref = f"utm_source%3Dlanding%26utm_medium%3D{placement}%26utm_campaign%3D{lang}"
    return f"https://play.google.com/store/apps/details?id={PACKAGE}&hl={lang}&referrer={ref}"

FACE = {
 "panda": '<circle cx="20" cy="24" r="13" fill="#2E2E36"/><circle cx="80" cy="24" r="13" fill="#2E2E36"/><circle cx="50" cy="56" r="36" fill="#fff"/><ellipse cx="35" cy="51" rx="9" ry="11" fill="#2E2E36"/><ellipse cx="65" cy="51" rx="9" ry="11" fill="#2E2E36"/><circle cx="35" cy="51" r="3.4" fill="#fff"/><circle cx="65" cy="51" r="3.4" fill="#fff"/><circle cx="36" cy="52" r="2.4" fill="#2B2230"/><circle cx="64" cy="52" r="2.4" fill="#2B2230"/><ellipse cx="50" cy="64" rx="5" ry="3.6" fill="#2B2230"/><path d="M43.5 71 Q50 77 56.5 71" fill="none" stroke="#2B2230" stroke-width="2.4" stroke-linecap="round"/><circle cx="29" cy="68" r="5" fill="#F4A3A3"/><circle cx="71" cy="68" r="5" fill="#F4A3A3"/>',
 "bear": '<circle cx="22" cy="26" r="13" fill="#6B4226"/><circle cx="78" cy="26" r="13" fill="#6B4226"/><circle cx="22" cy="26" r="6.5" fill="#E59A88"/><circle cx="78" cy="26" r="6.5" fill="#E59A88"/><circle cx="50" cy="56" r="35" fill="#A9714B"/><ellipse cx="50" cy="68" rx="14" ry="11" fill="#8A5A3A"/><circle cx="38" cy="50" r="4" fill="#2B2230"/><circle cx="62" cy="50" r="4" fill="#2B2230"/><ellipse cx="50" cy="63" rx="5" ry="3.6" fill="#2B2230"/><path d="M44 71 Q50 76 56 71" fill="none" stroke="#2B2230" stroke-width="2.4" stroke-linecap="round"/><circle cx="29" cy="64" r="5" fill="#E59A88"/><circle cx="71" cy="64" r="5" fill="#E59A88"/>',
 "chick": '<circle cx="50" cy="56" r="35" fill="#FFD84D"/><path d="M44 20 Q50 6 56 20 Z" fill="#F28A2E"/><circle cx="37" cy="50" r="4" fill="#2B2230"/><circle cx="63" cy="50" r="4" fill="#2B2230"/><path d="M42 62 L58 62 L50 72 Z" fill="#F28A2E"/><circle cx="28" cy="64" r="5" fill="#F4A25C"/><circle cx="72" cy="64" r="5" fill="#F4A25C"/>',
}
def avatar(kind, bg, ring, name):
    return f'<figure class="av"><svg viewBox="-8 -8 116 116" role="img" aria-label="{html.escape(name)}"><circle cx="50" cy="50" r="54" fill="{bg}" stroke="{ring}" stroke-width="6"/>{FACE[kind]}</svg><figcaption>{html.escape(name)}</figcaption></figure>'

T = {
"it": dict(
 lang="it", other=("en/", "English"), css="style.css", icon="assets/icona.png",
 title="Kiddial: le prime videochiamate di tuo figlio, solo con chi approvi tu",
 desc="Tuo figlio chiama e videochiama solo le persone che approvi tu. Senza numero, senza email, senza pubblicità, senza abbonamenti.",
 h1="Le prime videochiamate di tuo figlio. Solo con chi approvi tu.",
 sub="Kiddial è il suo primo telefono: tocca la faccia di papà, papà squilla. Nessun numero, nessuna email, nessuna pubblicità.",
 cta="Scarica da Google Play", under="Installare è gratis. Per chiamare: 1 € a settimana, senza abbonamento.",
 hello="Ciao Sofia", who="Chi vuoi chiamare?", names=("Papà", "Nonna Lia", "Zio Teo"),
 problem_h="Vuole sentire papà. Non vuoi dargli una chat da grandi.",
 problem="Un bambino che chiama da solo ha bisogno di poche cose: riconoscere le facce, un tasto grande, nessuno sconosciuto dall'altra parte. Le app dei grandi chiedono un numero, mostrano pubblicità e aprono la porta a chiunque. Kiddial fa solo chiamate, e solo verso chi hai scelto tu.",
 steps_h="Come si inizia",
 steps=[("Installa sul telefono del bambino", "Scegli il suo nome e la sua faccia, crea il tuo PIN."), ("Chi chiama installa Kiddial", "Papà, mamma o i nonni lo installano sul loro telefono e ti mostrano il loro codice: 8 cifre o un QR, valido 24 ore e una volta sola."), ("Lo aggiungi tu", "Dall'area genitori inquadri il QR o scrivi le 8 cifre. La sua faccia compare sullo schermo del bambino.")],
 pill_h="Tre cose, fatte bene",
 pills=[("Solo chi decidi tu", "Ogni contatto lo aggiungi tu, dall'area genitori protetta dal PIN. Nessuno può cercare tuo figlio: non c'è un elenco, un nome utente, un numero."), ("Lo usa da solo", "Grandi facce al posto dei nomi. La chiamata arriva a tutto schermo, anche a telefono bloccato."), ("Ride mentre chiama", "Occhiali, baffi, elmetto da pompiere, corona: in videochiamata gli effetti seguono il viso.")],
 rules_h="Decidi tu quando",
 rules=["Giorni e orari in cui si può chiamare, in entrata e in uscita.", "Video o solo voce, contatto per contatto.", "Area genitori protetta da un PIN che conosci solo tu."],
 two_h="Due case, un tasto per sentirsi",
 two="Se mamma e papà vivono in case diverse, Kiddial dà al bambino un modo suo di chiamare l'altro genitore e i nonni, negli orari che avete deciso, senza passare dal telefono di un adulto.",
 priv_h="La privacy, in chiaro",
 priv=["Audio e video viaggiano cifrati tra i due telefoni: il nostro server mette in contatto, non vede e non registra le chiamate.", "Il server non tiene un registro delle chiamate.", "Gli effetti sul viso sono calcolati sul telefono.", "Nessuna pubblicità e nessun identificativo pubblicitario.", "Puoi eliminare l'account dall'app quando vuoi."],
 price_h="Quanto costa",
 price="Installare Kiddial, prepararlo e provare gli effetti è gratis. Per chiamare serve una settimana attiva: <strong>1 € a settimana</strong>. Basta che la paghi uno dei due: tu, oppure chi chiama tuo figlio.",
 price_list=["Nessun abbonamento: non si rinnova da solo.", "Niente da disdire.", "4 settimane 4 €, 13 settimane 10 €, 52 settimane 35 €.", "Oppure 49 € una volta sola, per sempre."],
 faq_h="Domande frequenti",
 faq=[("Può chiamarlo uno sconosciuto?", "No. Chiama e riceve solo dai contatti che hai approvato."), ("Posso provarlo prima di pagare?", "Puoi preparare tutto e provare gli effetti sul tuo viso. Le chiamate partono con una settimana attiva."), ("Serve una SIM?", "No, basta una connessione a internet, per esempio il Wi-Fi di casa."), ("I nonni devono essere pratici?", "Devono installare l'app e mostrarti otto cifre."), ("Funziona su iPhone?", "Per ora solo su Android 9 o successivo: tutti i contatti devono avere un telefono Android."), ("E di sera?", "Imposti gli orari; fuori orario la chiamata non parte e non arriva.")],
 not_h="Kiddial non è una chat e non è un social: fa solo chiamate.",
 foot=[("Privacy", LEGAL + "/privacy.html"), ("Termini", LEGAL + "/termini.html"), ("Elimina l'account", LEGAL + "/elimina-account.html"), ("info@kiddial.com", "mailto:info@kiddial.com")], url=SITE + "/", alt_url=SITE + "/en/", og="assets/feature-it.png",
),
"en": dict(
 lang="en", other=("../", "Italiano"), css="../style.css", icon="../assets/icona.png",
 title="Kiddial: your child's first video calls, only with people you approve",
 desc="Your child calls and video calls only the people you approve. No phone number, no account, no ads, no subscription.",
 h1="Your child's first video calls. Only with people you approve.",
 sub="Kiddial is a first phone for kids: tap Dad's face and Dad rings. No Facebook account, no email, no phone number, no ads.",
 cta="Get it on Google Play", under="Free to install. Calls: $1 a week, no subscription.",
 hello="Hi Sofia", who="Who do you want to call?", names=("Dad", "Grandma", "Uncle Teo"),
 problem_h="They want to call Dad. You don't want them on a grown-up messenger.",
 problem="A child calling on their own needs very little: faces they recognise, one big button, and no strangers on the other end. Grown-up apps ask for a number or an account, show ads and let anyone in. Kiddial only makes calls, and only to people you picked.",
 steps_h="Get started",
 steps=[("Install on your child's phone", "Pick their name and face, set your PIN."), ("The caller installs Kiddial", "Dad, Mum or the grandparents install it on their phone and show you their code: 8 digits or a QR. It works once and expires after 24 hours."), ("You add them", "In the parents' area, scan the QR or type the 8 digits. Their face appears on your child's screen.")],
 pill_h="Three things, done well",
 pills=[("Only people you approve", "You add every contact yourself, in the parents' area behind your PIN. Nobody can look your child up: no directory, no username, no number."), ("Made for small hands", "Big faces instead of names. Calls ring full screen, even when the phone is locked."), ("Funny faces", "Glasses, moustache, firefighter helmet, crown: on video calls the effects follow your child's face.")],
 rules_h="Your rules",
 rules=["Days and hours when calls are allowed, both ways.", "Video or voice only, contact by contact.", "A parents' area behind a PIN only you know."],
 two_h="Two homes, one tap",
 two="When Mum and Dad live apart, Kiddial gives your child their own way to call the other parent and the grandparents, at the hours you agreed, without borrowing a grown-up's phone.",
 priv_h="Privacy, in plain words",
 priv=["Audio and video travel encrypted between the two phones. Our server connects the call; it does not see or record it.", "The server keeps no call history.", "Face effects are computed on the phone.", "No ads and no advertising ID.", "Delete the account from the app whenever you want."],
 price_h="Price",
 price="Installing Kiddial, setting it up and trying the face effects is free. Calling needs an active week: <strong>$1 a week</strong>. Only one of the two has to pay: you, or the person calling your child.",
 price_list=["No subscription: it never renews by itself.", "Nothing to cancel.", "4 weeks $4, 13 weeks $10, 52 weeks $35.", "Or $49 once, forever."],
 faq_h="Questions",
 faq=[("Can a stranger call my child?", "No. Calls go only to and from contacts you approved."), ("Can I try it before paying?", "You can set everything up and try the face effects on your own face. Calls start with an active week."), ("Does it need a SIM card?", "No. An internet connection is enough, such as your home Wi-Fi."), ("Do grandparents need to be good with phones?", "They install the app and show you eight digits."), ("Does it work on iPhone?", "Not yet. Android 9 or later only, for every contact."), ("What about bedtime?", "Set the hours. Outside them, calls don't go out and don't come in.")],
 not_h="Kiddial is not a chat and not a social network: it only makes calls.",
 foot=[("Privacy", LEGAL + "/privacy-en.html"), ("Terms", LEGAL + "/terms-en.html"), ("Delete account", LEGAL + "/delete-account-en.html"), ("info@kiddial.com", "mailto:info@kiddial.com")], url=SITE + "/en/", alt_url=SITE + "/", og="assets/feature-en.png",
),
}

def cta(t, placement, cls="cta"):
    return f'<a class="{cls}" href="{play(t["lang"], placement)}" data-placement="{placement}">{t["cta"]}</a>'

def page(t):
    e = html.escape
    phone = f'''<div class="phone" aria-hidden="true"><p class="hello">{e(t["hello"])}</p><p class="who">{e(t["who"])}</p><div class="faces">{avatar("panda", "#B5D4F4", "#378ADD", t["names"][0])}{avatar("bear", "#9FE1CB", "#1D9E75", t["names"][1])}{avatar("chick", "#F4C0D1", "#D4537E", t["names"][2])}</div></div>'''
    li = lambda xs: "".join(f"<li>{e(x)}</li>" for x in xs)
    return f'''<!DOCTYPE html>
<html lang="{t["lang"]}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t["title"])}</title>
<meta name="description" content="{e(t["desc"])}">
<link rel="icon" href="{t["icon"]}">
<link rel="canonical" href="{t["url"]}">
<link rel="alternate" hreflang="{t["lang"]}" href="{t["url"]}">
<link rel="alternate" hreflang="{"en" if t["lang"] == "it" else "it"}" href="{t["alt_url"]}">
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{t["url"]}">
<meta property="og:image" content="{SITE}/{t["og"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{t["css"]}">
</head>
<body>
<header class="top"><a class="brand" href="#"><img src="{t["icon"]}" alt="" width="40" height="40">Kiddial</a><a class="lang" href="{t["other"][0]}">{t["other"][1]}</a></header>
<main>
<section class="hero">
 <div class="copy"><h1>{e(t["h1"])}</h1><p class="sub">{e(t["sub"])}</p>{cta(t, "hero")}<p class="under">{e(t["under"])}</p></div>
 {phone}
</section>
<section><h2>{e(t["problem_h"])}</h2><p>{e(t["problem"])}</p></section>
<section class="alt"><h2>{e(t["pill_h"])}</h2><div class="cards">{"".join(f"<article><h3>{e(a)}</h3><p>{e(b)}</p></article>" for a, b in t["pills"])}</div></section>
<section><h2>{e(t["steps_h"])}</h2><ol class="steps">{"".join(f"<li><strong>{e(a)}</strong><span>{e(b)}</span></li>" for a, b in t["steps"])}</ol>{cta(t, "steps")}</section>
<section class="alt two"><div><h2>{e(t["rules_h"])}</h2><ul>{li(t["rules"])}</ul></div><div><h2>{e(t["two_h"])}</h2><p>{e(t["two"])}</p></div></section>
<section><h2>{e(t["priv_h"])}</h2><ul class="checks">{li(t["priv"])}</ul><p class="note">{e(t["not_h"])}</p></section>
<section class="alt price"><h2>{e(t["price_h"])}</h2><p>{t["price"]}</p><ul>{li(t["price_list"])}</ul>{cta(t, "price")}</section>
<section><h2>{e(t["faq_h"])}</h2>{"".join(f"<details><summary>{e(q)}</summary><p>{e(a)}</p></details>" for q, a in t["faq"])}</section>
<section class="last"><h2>{e(t["h1"])}</h2>{cta(t, "footer")}<p class="under">{e(t["under"])}</p></section>
</main>
<footer>{" · ".join(f'<a href="{h}">{e(n)}</a>' for n, h in t["foot"])}</footer>
<div class="bar">{cta(t, "sticky")}</div>
</body>
</html>
'''
root = pathlib.Path(__file__).parent
(root / "index.html").write_text(page(T["it"]), encoding="utf-8")
(root / "en" / "index.html").write_text(page(T["en"]), encoding="utf-8")
print("ok")
