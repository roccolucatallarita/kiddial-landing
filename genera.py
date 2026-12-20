#!/usr/bin/env python3
"""Genera index.html (IT), una cartella per ogni altra lingua e sitemap.xml dai testi qui sotto. Uso: python3 genera.py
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
 lang="it", css="style.css", icon="assets/icona.png",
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
 price_list=["Nessun abbonamento: non si rinnova da solo.", "Niente da disdire.", "4 settimane 4 €, 3 mesi 10 €, 1 anno 35 €.", "Oppure 49 € una volta sola, per sempre."],
 faq_h="Domande frequenti",
 faq=[("Può chiamarlo uno sconosciuto?", "No. Chiama e riceve solo dai contatti che hai approvato."), ("Posso provarlo prima di pagare?", "Puoi preparare tutto e provare gli effetti sul tuo viso. Le chiamate partono con una settimana attiva."), ("Serve una SIM?", "No, basta una connessione a internet, per esempio il Wi-Fi di casa."), ("I nonni devono essere pratici?", "Devono installare l'app e mostrarti otto cifre."), ("Funziona su iPhone?", "Per ora solo su Android 9 o successivo: tutti i contatti devono avere un telefono Android."), ("E di sera?", "Imposti gli orari; fuori orario la chiamata non parte e non arriva.")],
 not_h="Kiddial non è una chat e non è un social: fa solo chiamate.",
 foot=[("Privacy", LEGAL + "/privacy.html"), ("Termini", LEGAL + "/termini.html"), ("Elimina l'account", LEGAL + "/elimina-account.html"), ("info@kiddial.com", "mailto:info@kiddial.com")], url=SITE + "/", og="assets/feature-it.png",
),
"en": dict(
 lang="en", css="../style.css", icon="../assets/icona.png",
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
 price_list=["No subscription: it never renews by itself.", "Nothing to cancel.", "4 weeks $4, 3 months $10, 1 year $35.", "Or $49 once, forever."],
 faq_h="Questions",
 faq=[("Can a stranger call my child?", "No. Calls go only to and from contacts you approved."), ("Can I try it before paying?", "You can set everything up and try the face effects on your own face. Calls start with an active week."), ("Does it need a SIM card?", "No. An internet connection is enough, such as your home Wi-Fi."), ("Do grandparents need to be good with phones?", "They install the app and show you eight digits."), ("Does it work on iPhone?", "Not yet. Android 9 or later only, for every contact."), ("What about bedtime?", "Set the hours. Outside them, calls don't go out and don't come in.")],
 not_h="Kiddial is not a chat and not a social network: it only makes calls.",
 foot=[("Privacy", LEGAL + "/privacy-en.html"), ("Terms", LEGAL + "/terms-en.html"), ("Delete account", LEGAL + "/delete-account-en.html"), ("info@kiddial.com", "mailto:info@kiddial.com")], url=SITE + "/en/", og="assets/feature-en.png",
),
"es": dict(
 title="Kiddial: las primeras videollamadas de tu hijo, solo con quien tú apruebas",
 desc="Tu hijo llama y hace videollamadas solo con las personas que tú apruebas. Sin número, sin email, sin publicidad, sin suscripción.",
 h1="Las primeras videollamadas de tu hijo. Solo con quien tú apruebas.",
 sub="Kiddial es su primer teléfono: toca la cara de papá y papá recibe la llamada. Sin número, sin email, sin publicidad.",
 cta="Descargar en Google Play", under="Instalarla es gratis. Para llamar: 1 € a la semana, sin suscripción.",
 hello="Hola, Sofia", who="¿A quién quieres llamar?", names=("Papá", "Abuela Lia", "Tío Teo"),
 problem_h="Quiere hablar con papá. Tú no quieres darle un chat de mayores.",
 problem="Un niño que llama solo necesita pocas cosas: reconocer las caras, un botón grande y ningún desconocido al otro lado. Las apps de mayores piden un número, muestran publicidad y abren la puerta a cualquiera. Kiddial solo hace llamadas, y solo a quien tú has elegido.",
 steps_h="Cómo se empieza",
 steps=[("Instálala en el teléfono del niño", "Elige su nombre y su cara, y crea tu PIN."), ("Quien llama instala Kiddial", "Papá, mamá o los abuelos la instalan en su teléfono y te enseñan su código: 8 cifras o un QR, válido 24 horas y una sola vez."), ("Tú lo añades", "Desde la zona de padres escaneas el QR o escribes las 8 cifras. Su cara aparece en la pantalla del niño.")],
 pill_h="Tres cosas, bien hechas",
 pills=[("Solo quien tú decides", "Cada contacto lo añades tú, desde la zona de padres protegida con el PIN. Nadie puede buscar a tu hijo: no hay directorio, ni nombre de usuario, ni número."), ("Lo usa solo", "Caras grandes en lugar de nombres. La llamada aparece a pantalla completa, incluso con el teléfono bloqueado."), ("Se ríe mientras llama", "Gafas, bigote, casco de bombero, corona: en las videollamadas los efectos siguen la cara.")],
 rules_h="Tú decides cuándo",
 rules=["Días y horas en que se puede llamar, en ambos sentidos.", "Vídeo o solo voz, contacto por contacto.", "Zona de padres protegida con un PIN que solo conoces tú."],
 two_h="Dos casas, un botón para hablar",
 two="Si mamá y papá viven en casas distintas, Kiddial da al niño su propia forma de llamar al otro progenitor y a los abuelos, en el horario que hayáis decidido, sin depender del teléfono de un adulto.",
 priv_h="La privacidad, con claridad",
 priv=["El audio y el vídeo viajan cifrados entre los dos teléfonos: nuestro servidor conecta la llamada, no la ve ni la graba.", "El servidor no guarda un registro de llamadas.", "Los efectos en la cara se calculan en el teléfono.", "Sin publicidad y sin identificador publicitario.", "Puedes eliminar la cuenta desde la app cuando quieras."],
 price_h="Cuánto cuesta",
 price="Instalar Kiddial, prepararla y probar los efectos es gratis. Para llamar hace falta una semana activa: <strong>1 € a la semana</strong>. Basta con que la pague uno de los dos: tú o quien llama a tu hijo.",
 price_list=["Sin suscripción: no se renueva sola.", "Nada que cancelar.", "4 semanas 4 €, 3 meses 10 €, 1 año 35 €.", "O 49 € una sola vez, para siempre."],
 faq_h="Preguntas frecuentes",
 faq=[("¿Puede llamarle un desconocido?", "No. Solo llama y recibe llamadas de los contactos que has aprobado."), ("¿Puedo probarla antes de pagar?", "Puedes prepararlo todo y probar los efectos en tu cara. Las llamadas empiezan con una semana activa."), ("¿Hace falta una SIM?", "No, basta con una conexión a internet, por ejemplo el wifi de casa."), ("¿Los abuelos tienen que entender de móviles?", "Solo tienen que instalar la app y enseñarte ocho cifras."), ("¿Funciona en iPhone?", "Por ahora solo en Android 9 o posterior: todos los contactos deben tener un teléfono Android."), ("¿Y por la noche?", "Tú pones el horario; fuera de él, las llamadas no salen ni entran.")],
 not_h="Kiddial no es un chat ni una red social: solo hace llamadas.",
 legal=("Privacidad (en inglés)", "Términos (en inglés)", "Eliminar la cuenta (en inglés)"),
),
"pt": dict(
 title="Kiddial: as primeiras videochamadas do seu filho, só com quem aprovar",
 desc="O seu filho só faz chamadas e videochamadas com as pessoas que aprovar. Sem número, sem email, sem publicidade, sem subscrição.",
 h1="As primeiras videochamadas do seu filho. Só com quem aprovar.",
 sub="O Kiddial é o primeiro telefone dele: toca na cara do pai e o telefone do pai toca. Sem número, sem email, sem publicidade.",
 cta="Transferir no Google Play", under="Instalar é grátis. Para ligar: 1 € por semana, sem subscrição.",
 hello="Olá, Sofia", who="A quem queres ligar?", names=("Pai", "Avó Lia", "Tio Teo"),
 problem_h="Quer falar com o pai. Não lhe quer dar um chat de adultos.",
 problem="Uma criança que liga sozinha precisa de poucas coisas: reconhecer as caras, um botão grande e nenhum desconhecido do outro lado. As apps de adultos pedem um número, mostram publicidade e abrem a porta a qualquer pessoa. O Kiddial só faz chamadas, e só para quem escolheu.",
 steps_h="Como começar",
 steps=[("Instale no telemóvel da criança", "Escolha o nome e a cara, e crie o seu PIN."), ("Quem liga instala o Kiddial", "O pai, a mãe ou os avós instalam-no no telemóvel deles e mostram-lhe o código: 8 algarismos ou um QR, válido por 24 horas e uma só vez."), ("É o pai ou a mãe que adiciona", "Na área dos pais, lê o QR ou escreve os 8 algarismos. A cara aparece no ecrã da criança.")],
 pill_h="Três coisas, bem feitas",
 pills=[("Só quem decidir", "Cada contacto é adicionado por si, na área dos pais protegida por PIN. Ninguém pode procurar o seu filho: não há lista, nome de utilizador nem número."), ("Usa sozinho", "Caras grandes em vez de nomes. A chamada aparece em ecrã inteiro, mesmo com o telemóvel bloqueado."), ("Ri enquanto fala", "Óculos, bigode, capacete de bombeiro, coroa: nas videochamadas os efeitos seguem o rosto.")],
 rules_h="Decida quando",
 rules=["Dias e horas em que é possível ligar, nos dois sentidos.", "Vídeo ou só voz, contacto a contacto.", "Área dos pais protegida por um PIN que só os pais conhecem."],
 two_h="Duas casas, um botão para falar",
 two="Se a mãe e o pai vivem em casas diferentes, o Kiddial dá à criança uma forma própria de ligar ao outro progenitor e aos avós, no horário combinado, sem depender do telemóvel de um adulto.",
 priv_h="A privacidade, às claras",
 priv=["O áudio e o vídeo viajam cifrados entre os dois telemóveis: o nosso servidor estabelece a ligação, não vê nem grava as chamadas.", "O servidor não guarda um registo de chamadas.", "Os efeitos no rosto são calculados no telemóvel.", "Sem publicidade e sem identificador publicitário.", "Pode eliminar a conta na app quando quiser."],
 price_h="Quanto custa",
 price="Instalar o Kiddial, prepará-lo e experimentar os efeitos é grátis. Para ligar é precisa uma semana ativa: <strong>1 € por semana</strong>. Basta que um dos dois pague: você ou quem liga ao seu filho.",
 price_list=["Sem subscrição: não se renova sozinho.", "Nada para cancelar.", "4 semanas 4 €, 3 meses 10 €, 1 ano 35 €.", "Ou 49 € uma só vez, para sempre."],
 faq_h="Perguntas frequentes",
 faq=[("Um desconhecido pode ligar-lhe?", "Não. Só liga e recebe chamadas dos contactos que aprovou."), ("Posso experimentar antes de pagar?", "Pode preparar tudo e experimentar os efeitos no seu rosto. As chamadas começam com uma semana ativa."), ("É preciso um cartão SIM?", "Não, basta uma ligação à internet, por exemplo o Wi-Fi de casa."), ("Os avós têm de perceber de telemóveis?", "Só têm de instalar a app e mostrar-lhe oito algarismos."), ("Funciona no iPhone?", "Por enquanto só no Android 9 ou posterior: todos os contactos têm de ter um telemóvel Android."), ("E à noite?", "Define o horário; fora dele, as chamadas não saem nem entram.")],
 not_h="O Kiddial não é um chat nem uma rede social: só faz chamadas.",
 legal=("Privacidade (em inglês)", "Termos (em inglês)", "Eliminar a conta (em inglês)"),
),
"fr": dict(
 title="Kiddial : les premiers appels vidéo de votre enfant, avec les personnes que vous approuvez",
 desc="Votre enfant appelle uniquement les personnes que vous approuvez, en audio ou en vidéo. Sans numéro, sans e-mail, sans publicité, sans abonnement.",
 h1="Les premiers appels vidéo de votre enfant. Uniquement avec les personnes que vous approuvez.",
 sub="Kiddial est son premier téléphone : il touche le visage de papa, et papa reçoit l’appel. Pas de numéro, pas d’e-mail, pas de publicité.",
 cta="Télécharger sur Google Play", under="L’installation est gratuite. Pour appeler : 1 € par semaine, sans abonnement.",
 hello="Bonjour Sofia", who="Qui veux-tu appeler ?", names=("Papa", "Mamie Lia", "Tonton Teo"),
 problem_h="Il veut parler à papa. Vous ne voulez pas lui donner une messagerie d’adultes.",
 problem="Un enfant qui appelle seul a besoin de peu de choses : reconnaître les visages, un gros bouton et aucun inconnu au bout du fil. Les applis pour adultes demandent un numéro, affichent de la publicité et ouvrent la porte à n’importe qui. Kiddial ne fait que des appels, et uniquement vers les personnes que vous avez choisies.",
 steps_h="Pour commencer",
 steps=[("Installez-la sur le téléphone de l’enfant", "Choisissez son prénom et son visage, créez votre code PIN."), ("La personne qui appelle installe Kiddial", "Papa, maman ou les grands-parents l’installent sur leur téléphone et vous montrent leur code : 8 chiffres ou un QR, valable 24 heures et une seule fois."), ("C’est vous qui l’ajoutez", "Dans l’espace parents, vous scannez le QR ou saisissez les 8 chiffres. Son visage apparaît sur l’écran de l’enfant.")],
 pill_h="Trois choses, bien faites",
 pills=[("Uniquement qui vous voulez", "Vous ajoutez vous-même chaque contact, dans l’espace parents protégé par le code PIN. Personne ne peut chercher votre enfant : pas d’annuaire, pas de nom d’utilisateur, pas de numéro."), ("Il s’en sert tout seul", "De grands visages à la place des noms. L’appel s’affiche en plein écran, même quand le téléphone est verrouillé."), ("Il rit en appelant", "Lunettes, moustache, casque de pompier, couronne : pendant les appels vidéo, les effets suivent le visage.")],
 rules_h="C’est vous qui décidez quand",
 rules=["Les jours et les heures où l’on peut appeler, dans les deux sens.", "Vidéo ou audio seul, contact par contact.", "Un espace parents protégé par un code PIN que vous seul connaissez."],
 two_h="Deux maisons, un bouton pour se parler",
 two="Si maman et papa vivent dans deux maisons, Kiddial donne à l’enfant son propre moyen d’appeler l’autre parent et les grands-parents, aux horaires que vous avez décidés, sans passer par le téléphone d’un adulte.",
 priv_h="La vie privée, en clair",
 priv=["L’audio et la vidéo circulent chiffrés entre les deux téléphones : notre serveur établit l’appel, il ne le voit pas et ne l’enregistre pas.", "Le serveur ne conserve pas de journal des appels.", "Les effets sur le visage sont calculés sur le téléphone.", "Aucune publicité et aucun identifiant publicitaire.", "Vous pouvez supprimer le compte depuis l’appli quand vous voulez."],
 price_h="Combien ça coûte",
 price="Installer Kiddial, le préparer et essayer les effets est gratuit. Pour appeler, il faut une semaine active : <strong>1 € par semaine</strong>. Il suffit que l’un des deux la paie : vous, ou la personne qui appelle votre enfant.",
 price_list=["Pas d’abonnement : aucun renouvellement automatique.", "Rien à résilier.", "4 semaines 4 €, 3 mois 10 €, 1 an 35 €.", "Ou 49 € une seule fois, à vie."],
 faq_h="Questions fréquentes",
 faq=[("Un inconnu peut-il l’appeler ?", "Non. Les appels ne passent qu’avec les contacts que vous avez approuvés."), ("Puis-je essayer avant de payer ?", "Vous pouvez tout préparer et essayer les effets sur votre visage. Les appels démarrent avec une semaine active."), ("Faut-il une carte SIM ?", "Non, une connexion internet suffit, par exemple le Wi-Fi de la maison."), ("Les grands-parents doivent-ils s’y connaître ?", "Il leur suffit d’installer l’appli et de vous montrer huit chiffres."), ("Ça marche sur iPhone ?", "Pour l’instant, uniquement sur Android 9 ou version ultérieure : tous les contacts doivent avoir un téléphone Android."), ("Et le soir ?", "Vous fixez les horaires ; en dehors, les appels ne partent pas et n’arrivent pas.")],
 not_h="Kiddial n’est ni une messagerie ni un réseau social : il ne fait que des appels.",
 legal=("Confidentialité (en anglais)", "Conditions (en anglais)", "Supprimer le compte (en anglais)"),
),
"de": dict(
 title="Kiddial: die ersten Videoanrufe deines Kindes, nur mit Menschen, die du erlaubst",
 desc="Dein Kind telefoniert nur mit Menschen, die du erlaubst, mit oder ohne Video. Keine Nummer, keine E-Mail, keine Werbung, kein Abo.",
 h1="Die ersten Videoanrufe deines Kindes. Nur mit Menschen, die du erlaubst.",
 sub="Kiddial ist das erste Telefon für Kinder: Auf Papas Gesicht tippen, und bei Papa klingelt es. Keine Nummer, keine E-Mail, keine Werbung.",
 cta="Bei Google Play laden", under="Die Installation ist kostenlos. Anrufe: 1 € pro Woche, ohne Abo.",
 hello="Hallo Sofia", who="Wen möchtest du anrufen?", names=("Papa", "Oma Lia", "Onkel Teo"),
 problem_h="Dein Kind möchte mit Papa reden. Du möchtest ihm keinen Messenger für Erwachsene geben.",
 problem="Ein Kind, das allein anruft, braucht nur wenig: Gesichter, die es kennt, eine große Taste und keine Fremden am anderen Ende. Apps für Erwachsene wollen eine Nummer, zeigen Werbung und lassen jeden herein. Kiddial kann nur anrufen, und nur die Menschen, die du ausgesucht hast.",
 steps_h="So geht es los",
 steps=[("Installiere es auf dem Handy des Kindes", "Such Namen und Gesicht aus und leg deine PIN fest."), ("Wer anruft, installiert Kiddial", "Papa, Mama oder die Großeltern installieren es auf ihrem Handy und zeigen dir ihren Code: 8 Ziffern oder ein QR-Code, 24 Stunden und nur einmal gültig."), ("Du fügst sie hinzu", "Im Elternbereich scannst du den QR-Code oder gibst die 8 Ziffern ein. Das Gesicht erscheint auf dem Bildschirm des Kindes.")],
 pill_h="Drei Dinge, gut gemacht",
 pills=[("Nur wen du erlaubst", "Jeden Kontakt fügst du selbst hinzu, im Elternbereich hinter deiner PIN. Niemand kann dein Kind suchen: kein Verzeichnis, kein Benutzername, keine Nummer."), ("Für kleine Hände", "Große Gesichter statt Namen. Anrufe erscheinen im Vollbild, auch bei gesperrtem Handy."), ("Lachen beim Telefonieren", "Brille, Schnurrbart, Feuerwehrhelm, Krone: Bei Videoanrufen folgen die Effekte dem Gesicht.")],
 rules_h="Du entscheidest, wann",
 rules=["Tage und Uhrzeiten, zu denen Anrufe erlaubt sind, in beide Richtungen.", "Video oder nur Ton, für jeden Kontakt einzeln.", "Ein Elternbereich mit einer PIN, die nur du kennst."],
 two_h="Zwei Zuhause, eine Taste",
 two="Wenn Mama und Papa getrennt wohnen, gibt Kiddial dem Kind einen eigenen Weg, den anderen Elternteil und die Großeltern anzurufen, zu den vereinbarten Zeiten und ohne das Handy eines Erwachsenen.",
 priv_h="Datenschutz, klar gesagt",
 priv=["Ton und Bild werden verschlüsselt zwischen den beiden Handys übertragen: Unser Server stellt die Verbindung her, er sieht und speichert die Anrufe nicht.", "Der Server führt keine Anrufliste.", "Die Gesichtseffekte werden auf dem Handy berechnet.", "Keine Werbung und keine Werbe-ID.", "Du kannst das Konto jederzeit in der App löschen."],
 price_h="Was es kostet",
 price="Kiddial installieren, einrichten und die Effekte ausprobieren ist kostenlos. Zum Anrufen braucht ihr eine aktive Woche: <strong>1 € pro Woche</strong>. Nur einer von euch muss zahlen: du oder wer dein Kind anruft.",
 price_list=["Kein Abo: keine automatische Verlängerung.", "Nichts zu kündigen.", "4 Wochen 4 €, 3 Monate 10 €, 1 Jahr 35 €.", "Oder einmalig 49 €, für immer."],
 faq_h="Häufige Fragen",
 faq=[("Können Fremde mein Kind anrufen?", "Nein. Anrufe gehen nur an Kontakte und kommen nur von Kontakten, die du erlaubt hast."), ("Kann ich es vor dem Bezahlen testen?", "Du kannst alles einrichten und die Effekte an deinem Gesicht ausprobieren. Anrufe starten mit einer aktiven Woche."), ("Braucht es eine SIM-Karte?", "Nein, eine Internetverbindung reicht, zum Beispiel das WLAN zu Hause."), ("Müssen sich die Großeltern auskennen?", "Sie installieren die App und zeigen dir acht Ziffern."), ("Läuft es auf dem iPhone?", "Noch nicht. Nur ab Android 9: Alle Kontakte brauchen ein Android-Handy."), ("Und abends?", "Du legst die Zeiten fest. Außerhalb davon gehen keine Anrufe raus und es kommen keine an.")],
 not_h="Kiddial ist kein Chat und kein soziales Netzwerk: Es kann nur anrufen.",
 legal=("Datenschutz (auf Englisch)", "Nutzungsbedingungen (auf Englisch)", "Konto löschen (auf Englisch)"),
),
}
# Lingue aggiunte: le pagine legali esistono solo in italiano e inglese, quindi rimandano a quelle in inglese.
NAMES = {"it": "Italiano", "en": "English", "es": "Español", "pt": "Português", "fr": "Français", "de": "Deutsch"}
for k, v in T.items():
    if "legal" in v:
        v.update(lang=k, css="../style.css", icon="../assets/icona.png", url=f"{SITE}/{k}/", og="assets/feature-en.png",
                 foot=list(zip(v["legal"], (LEGAL + "/privacy-en.html", LEGAL + "/terms-en.html", LEGAL + "/delete-account-en.html"))) + [("info@kiddial.com", "mailto:info@kiddial.com")])

def cta(t, placement, cls="cta"):
    return f'<a class="{cls}" href="{play(t["lang"], placement)}" data-placement="{placement}">{t["cta"]}</a>'

def page(t):
    e = html.escape
    phone = f'''<div class="phone" aria-hidden="true"><p class="hello">{e(t["hello"])}</p><p class="who">{e(t["who"])}</p><div class="faces">{avatar("panda", "#B5D4F4", "#378ADD", t["names"][0])}{avatar("bear", "#9FE1CB", "#1D9E75", t["names"][1])}{avatar("chick", "#F4C0D1", "#D4537E", t["names"][2])}</div></div>'''
    alternates = "\n".join(f'<link rel="alternate" hreflang="{k}" href="{v["url"]}">' for k, v in T.items()) + f'\n<link rel="alternate" hreflang="x-default" href="{T["en"]["url"]}">'
    up = "" if t["lang"] == "it" else "../"
    langs = " ".join(f'<a class="lang" href="{(up or "./") if k == "it" else up + k + "/"}" lang="{k}" hreflang="{k}" title="{n}"{" aria-current=\"page\"" if k == t["lang"] else ""}>{k.upper()}</a>' for k, n in NAMES.items())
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
{alternates}
<meta property="og:type" content="website">
<meta property="og:title" content="{e(t["title"])}">
<meta property="og:description" content="{e(t["desc"])}">
<meta property="og:url" content="{t["url"]}">
<meta property="og:image" content="{SITE}/{t["og"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="{t["css"]}">
</head>
<body>
<header class="top"><a class="brand" href="#"><img src="{t["icon"]}" alt="" width="40" height="40">Kiddial</a><nav class="langs">{langs}</nav></header>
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
for k, t in T.items():
    out = root if k == "it" else root / k
    out.mkdir(exist_ok=True)
    (out / "index.html").write_text(page(t), encoding="utf-8")
(root / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{t['url']}</loc></url>\n" for t in T.values()) + "</urlset>\n", encoding="utf-8")
print("ok")
