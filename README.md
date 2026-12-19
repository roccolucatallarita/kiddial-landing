# Kiddial — landing

Sito statico, una pagina in italiano (`index.html`) e una in inglese (`en/index.html`). Nessun JavaScript, nessun font o script di terzi, nessun cookie: non serve un banner di consenso.

- I testi stanno in `genera.py`; dopo una modifica: `python3 genera.py`. Non modificare a mano gli HTML.
- I testi devono restare coerenti con la scheda Play e con la tabella dei fatti nel repo dell'app (`docs/store/`, `docs/brand/BRAND.md`).
- La misura passa solo dai parametri `referrer=utm_…` nei link al Play Store, uno per posizione della CTA (`hero`, `steps`, `price`, `footer`, `sticky`).

## Da fare prima di pubblicare
- `PACKAGE` in `genera.py`: applicationId definitivo (oggi `app.kiddial`, l'app non è ancora sul Play Store: il link non porta a nulla).
- Tagli dei pacchetti di settimane (oggi segnaposto «da confermare»).
- Link del piè di pagina: privacy policy, eliminazione dell'account, contatti (oggi segnaposto).
- La frase «provare gli effetti è gratis» vale solo quando l'app avrà la prova degli effetti fuori dalla chiamata.
