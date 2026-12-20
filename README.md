# Kiddial — landing (kiddial.com)

Sito statico: `index.html` (italiano), una cartella per `en`, `es`, `pt` (Portogallo), `fr`, `de`, `style.css`, `assets/`, `robots.txt`, `sitemap.xml`. Nessun JavaScript (tranne `invite.js`, vedi sotto), nessun font o script di terzi, nessun cookie: non serve un banner di consenso.

- I testi stanno in `genera.py`; dopo una modifica: `python3 genera.py`. Non modificare a mano gli HTML.
- I testi devono restare coerenti con la scheda Play e con la tabella dei fatti nel repo dell'app (`docs/store/`, `docs/brand/BRAND.md`).
- Pagine legali (privacy, termini, eliminazione account) e contatto: stanno su `https://api.kiddial.com/` e `info@kiddial.com`; qui ci sono solo i link.
- La misura passa solo dai parametri `referrer=utm_…` nei link al Play Store, uno per posizione della CTA (`hero`, `steps`, `price`, `footer`, `sticky`).

## Inviti (`https://kiddial.com/invite?c=NNNNNNNN`)
- `.well-known/assetlinks.json`: associa il dominio all'app `com.kiddial` con lo SHA-256 della chiave con cui **Google Play** firma l'app (non la chiave di caricamento). Se il file manca o è sbagliato i link si aprono nel browser.
- `invite.html` + `invite.js` (scritti a mano, non da `genera.py`): per chi non ha l'app; il codice arriva al Play Store nel parametro `referrer`. Non spostare né rinominare: l'app crea link a `/invite`.

## Pubblicazione
La radice `kiddial.com` è libera. Due strade, a scelta di Luca:
- **GitHub Pages** (scelta di Luca): `CNAME` (`kiddial.com`) e `.nojekyll` sono già nel repo. Restano: creare il repo su GitHub e fare push di `main`, attivare Pages (Settings → Pages → ramo `main`, cartella `/`), record DNS di `kiddial.com` verso GitHub, poi «Enforce HTTPS».
- **VM dell'app**: copiare questa cartella sulla VM e aggiungere a Caddy un sito `kiddial.com` che la serve.

## Prima di pubblicare
- L'app non è ancora sul Play Store: i tasti portano a una scheda che non esiste (`com.kiddial`).
- La sezione «Quanto costa» descrive i pagamenti, che nell'app non esistono ancora: pubblicare insieme a una versione che li contiene, oppure togliere quella sezione.
- Il telefono disegnato in alto è un'illustrazione, non una cattura dell'app.
