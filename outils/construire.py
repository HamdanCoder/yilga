#!/usr/bin/env python3
"""Construit les pages HTML du site Yilga à la racine du dépôt.

    python3 outils/construire.py

L'en-tête, le pied et les métadonnées sont communs : on modifie le contenu ici, puis on relance.
Les fichiers .html de la racine sont le résultat, ne pas les éditer à la main.
"""
import os

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://hamdancoder.github.io/yilga/"
APK_CLIENT = "https://github.com/HamdanCoder/yilga/releases/latest/download/yilga-client.apk"
APK_PRO = "https://github.com/HamdanCoder/yilga/releases/latest/download/yilga-pro.apk"
MISE_A_JOUR = "20 décembre 2026"

# Coordonnées publiques de Yilga. Vides, les pages légales affichent un crochet « [à renseigner] »
# et outils/verifier.py refuse la publication.
RAISON_SOCIALE = "Hamadou Habiboulouye CISSE"
ADRESSE = "Somgandé, Ouagadougou"
CONTACT = "hamdancisse226@gmail.com"        # email ou numéro donné dans la politique de confidentialité
WHATSAPP = "+226 66 55 11 49"       # numéro WhatsApp affiché, ex. « 70 00 00 00 »
# Les pages légales ne sont produites et liées que lorsque les quatre coordonnées sont renseignées.
LEGAL = all([RAISON_SOCIALE, ADRESSE, CONTACT, WHATSAPP])
PAGES_LEGALES = ("confidentialite.html", "supprimer-mon-compte.html")


def ou_crochet(valeur, libelle):
    return valeur or f"[{libelle}]"


FLECHE = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 4v11M7 11l5 5 5-5M5 20h14"/></svg>'
COCHE = '<svg class="coche" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg>'
PORTRAIT = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 12a5 5 0 1 0 0-10 5 5 0 0 0 0 10zm0 2c-5 0-9 2.5-9 '
            '5.5V22h18v-2.5c0-3-4-5.5-9-5.5z"/></svg>')


def bouton(texte, href, classes=""):
    return f'<a class="{("bouton " + classes).strip()}" href="{href}">{FLECHE}{texte}</a>'


def puces(items):
    return '<ul class="puces">' + "".join(f"<li>{COCHE}<span>{i}</span></li>" for i in items) + "</ul>"


def ecran(nom, alt, tailles, classes="", paresseux=True):
    charge = ' loading="lazy" decoding="async"' if paresseux else ' fetchpriority="high"'
    return (f'<div class="{("tel " + classes).strip()}"><img src="assets/img/ecrans/{nom}-390.webp" '
            f'srcset="assets/img/ecrans/{nom}-390.webp 390w, assets/img/ecrans/{nom}-780.webp 780w" sizes="{tailles}" '
            f'width="390" height="844" alt="{alt}"{charge}></div>')


def photo(nom, alt, tailles, paresseux=True):
    charge = ' loading="lazy" decoding="async"' if paresseux else ' fetchpriority="high"'
    return (f'<img class="photo" src="assets/img/photos/{nom}-800.webp" srcset="assets/img/photos/{nom}-800.webp 800w, '
            f'assets/img/photos/{nom}-1600.webp 1600w" sizes="{tailles}" width="1600" height="1067" alt="{alt}"{charge}>')


CARTE_PRO = f'''<div class="carte-pro" aria-hidden="true"><div class="carte-pro__corps">
        <div class="carte-pro__haut"><span class="carte-pro__nom">YILGA <i>PRO</i></span><span class="carte-pro__etat">PRESTATAIRE VÉRIFIÉ</span></div>
        <div class="carte-pro__personne"><span class="carte-pro__portrait">{PORTRAIT}</span><div><strong>Awa<br>Ouédraogo</strong><span>Livraison · Ménage</span></div></div>
        <div class="carte-pro__bas"><span>N° <b>YP 26 00042</b></span><span>VALABLE JUSQU'AU <b>11/2027</b></span></div>
      </div></div>'''


def entete(page, sur_orange=False):
    def lien(href, texte):
        courant = ' aria-current="page"' if href == page else ""
        return f'<li><a href="{href}"{courant}>{texte}</a></li>'
    courant_accueil = ' aria-current="page"' if page == "index.html" else ""
    classe = "entete" if sur_orange else "entete entete--claire"
    return f'''<header class="{classe}">
  <nav class="entete__nav conteneur" aria-label="Navigation principale">
    <a class="marque" href="index.html"{courant_accueil}>YILGA</a>
    <button class="entete__menu" type="button" aria-expanded="false" aria-controls="menu" aria-label="Menu"><span></span><span></span><span></span></button>
    <ul class="entete__liens" id="menu">
      <li><a href="index.html#livraison">Livraison</a></li>
      <li><a href="index.html#menage">Ménage</a></li>
      <li><a href="index.html#securite">Sécurité</a></li>
      {lien("prestataires.html", "Devenir prestataire")}
      <li><a class="bouton bouton--blanc" href="telecharger.html"{' aria-current="page"' if page == "telecharger.html" else ""}>Télécharger l'app</a></li>
    </ul>
  </nav>
</header>'''


def pied():
    contact = f"<li>WhatsApp : {WHATSAPP}</li>" if WHATSAPP else ""
    legal = '<div><strong>Légal</strong><ul><li><a href="confidentialite.html">Politique de confidentialité</a></li><li><a href="supprimer-mon-compte.html">Supprimer mon compte</a></li></ul></div>' if LEGAL else ""
    return f'''<footer class="pied fond-encre sur-sombre">
  <div class="conteneur">
    <div class="pied__haut">
      <div class="pied__marque"><a class="marque" href="index.html">YILGA</a><p>Livraison et ménage à Ouagadougou, par des prestataires vérifiés.</p></div>
      <div class="pied__colonnes">
        <div><strong>Yilga</strong><ul><li><a href="index.html#livraison">Livraison</a></li><li><a href="index.html#menage">Ménage</a></li><li><a href="prestataires.html">Devenir prestataire</a></li><li><a href="telecharger.html">Télécharger</a></li></ul></div>
        {legal}
        <div><strong>Contact</strong><ul>{contact}<li>Ouagadougou, Burkina Faso</li></ul></div>
      </div>
    </div>
    <p class="pied__bas">© 2026 Yilga</p>
  </div>
</footer>'''


BARRE = f'''<div class="barre"><div><strong>Yilga</strong><span>Gratuit, sur Android</span></div><a class="bouton bouton--orange" href="telecharger.html">{FLECHE}Télécharger</a></div>'''


def document(page, titre, description, corps, sur_orange=False, barre=True, precharge=""):
    url = BASE + ("" if page == "index.html" else page)
    canon = "" if page == "404.html" else f'''<link rel="canonical" href="{url}">
<meta property="og:title" content="{titre}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="{BASE}assets/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:url" content="{url}">
<meta property="og:type" content="website">
<meta name="twitter:card" content="summary_large_image">
'''
    base404 = '<base href="/yilga/">\n' if page == "404.html" else ""
    haut = entete(page, sur_orange)
    if sur_orange:
        corps = corps.replace("<!--entete-->", haut)
        haut = ""
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{base404}<title>{titre}</title>
<meta name="description" content="{description}">
{canon}<meta name="theme-color" content="{"#FF4400" if sur_orange else "#FFFFFF"}">
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="assets/img/apple-touch-icon.png">
{precharge}<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap">
<link rel="stylesheet" href="assets/site.css">
</head>
<body>
{haut}
<main>
{corps}
</main>
{pied()}
{BARRE if barre else ""}
<script src="assets/site.js" defer></script>
</body>
</html>
'''


def accueil():
    promesses = ["Prix connu avant de commander", "Prestataires vérifiés en agence", "Suivi en direct sur la carte",
                 "Espèces, Orange Money ou Moov Money"]
    avant = [("« Le prix a changé en route. »", "Le prix est fixé avant.", "Il s'affiche à l'écran avant que vous confirmiez, et il ne bouge plus."),
             ("« J'arrive », et personne ne vient.", "Vous suivez la course en direct.", "La carte vous montre où se trouve votre prestataire, jusqu'à votre porte."),
             ("Un inconnu frappe à votre porte.", "Vous savez qui vient.", "Son nom, sa photo, sa note, et une carte Yilga que vous vérifiez avec votre téléphone.")]
    etapes = [("Téléchargez Yilga", "Créez votre compte avec votre numéro de téléphone. C'est gratuit."),
              ("Commandez", "Une livraison ou un ménage. Le prix s'affiche avant de confirmer."),
              ("Suivez, puis payez", "À la fin de la prestation, en espèces ou avec votre portefeuille.")]
    paiements = [("Espèces", "À la fin de la prestation"), ("Orange Money", "Pour recharger votre portefeuille"),
                 ("Moov Money", "Pour recharger votre portefeuille")]
    questions = [("L'application est-elle gratuite ?", "Oui. Le téléchargement et l'inscription sont gratuits : vous ne payez que vos commandes."),
                 ("Faut-il une carte bancaire ?", "Non. Un numéro de téléphone suffit. Vous payez en espèces, ou avec votre portefeuille rechargé par Orange Money ou Moov Money."),
                 ("Comment savoir si la personne est fiable ?", "Yilga vérifie son identité avant sa première course. À son arrivée, vous scannez sa carte et vous voyez sa note."),
                 ("Quand est-ce que je paie ?", "À la fin de la prestation, jamais avant."),
                 ("Où Yilga est-elle disponible ?", "À Ouagadougou pour le moment."),
                 ("Et sur iPhone ?", "Yilga fonctionne aujourd'hui sur Android. La version iPhone est en préparation.")]
    li = lambda xs: "".join(xs)
    return f'''<section class="accroche fond-orange sur-sombre" id="haut">
<!--entete-->
  <div class="accroche__grille conteneur">
    <div class="accroche__texte">
      <span class="accroche__lieu">Livraison et ménage à Ouagadougou</span>
      <h1>Vos colis livrés. Votre maison nettoyée.</h1>
      <p class="accroche__chapeau">Commandez en quelques touches. Le prix est connu d'avance, la personne qui vient est vérifiée, et vous payez en espèces ou par mobile money.</p>
      <div class="accroche__actions">
        {bouton("Télécharger Yilga", "telecharger.html", "bouton--grand")}
        <span class="accroche__qr"><img src="assets/img/qr-telecharger.svg" width="72" height="72" alt="Code QR vers la page de téléchargement">Ou scannez ce code avec votre téléphone</span>
      </div>
      <p class="accroche__note">Gratuit. Sans carte bancaire. Sans adresse email.</p>
    </div>
    <div class="scene">
      {photo("cliente", "Une cliente assise sur son canapé commande avec son téléphone", "(min-width:900px) 410px, 100vw", False)}
      {ecran("suivi", "Écran de suivi : Issa arrive dans 6 minutes, sa position sur la carte", "(min-width:900px) 234px, 164px", "", False)}
      <div class="pastille"><span class="pastille__point"></span><span>Issa arrive dans 6 min<small>Votre colis est en route</small></span></div>
    </div>
  </div>
</section>

<section class="promesses fond-encre" aria-label="Ce que Yilga garantit">
  <ul class="conteneur">{li(f"<li>{COCHE}<span>{p}</span></li>" for p in promesses)}</ul>
</section>

<section class="section" id="pourquoi">
  <div class="conteneur">
    <div class="avant__tete">
      <h2 class="titre-large">Fini le marchandage, l'attente et les inconnus.</h2>
      <p class="chapeau">Faire venir quelqu'un chez soi ne devrait pas être un pari. Yilga règle les trois soucis de tout service à domicile.</p>
    </div>
    <ul class="avant__cartes">{li(f"<li><s>{a}</s><h3>{b}</h3><p>{c}</p></li>" for a, b, c in avant)}</ul>
  </div>
</section>

<section class="duo duo--gauche fond-chaud" id="livraison">
  <div class="duo__grille conteneur">
    <div class="duo__texte">
      <span class="surtitre">Livraison</span>
      <h2>Envoyez un colis sans sortir de chez vous.</h2>
      <p class="chapeau">Un oubli à récupérer, un colis pour un proche, une commande à faire porter : indiquez le départ et l'arrivée, Yilga s'occupe du reste.</p>
      {puces(["Le prix et le trajet s'affichent avant de commander.", "Un prestataire proche vient chercher votre colis.", "Vous suivez la course sur la carte jusqu'à la remise."])}
      <div class="duo__actions">{bouton("Télécharger Yilga", "telecharger.html", "bouton--plein")}</div>
    </div>
    <div class="duo__visuel duo__visuel--prix">
      {ecran("trajet", "Écran du trajet de la livraison : 4,2 km par la route, environ 12 minutes", "(min-width:900px) 304px, 257px")}
      <div class="pastille"><span><small>Prix affiché avant de commander</small><strong>1 800 F</strong></span></div>
    </div>
  </div>
</section>

<section class="duo" id="menage">
  <div class="duo__grille conteneur">
    <div class="duo__texte">
      <span class="surtitre">Ménage</span>
      <h2>Un ménage à votre prix, par quelqu'un de confiance.</h2>
      <p class="chapeau">Vous dites ce qu'il y a à faire et ce que vous voulez payer. Plusieurs prestataires vous répondent en quelques minutes.</p>
      {puces(["Décrivez le travail et proposez votre prix.", "Les prestataires proches vous envoient leurs offres.", "Vous choisissez selon le prix, la note et la distance."])}
      <div class="duo__actions">{bouton("Télécharger Yilga", "telecharger.html", "bouton--plein")}</div>
    </div>
    <div class="duo__visuel">
      {ecran("offres", "Écran des offres de ménage : trois prestataires avec leur prix, leur note et leur distance", "(min-width:900px) 304px, 257px")}
    </div>
  </div>
</section>

<section class="duo duo--gauche duo--plein fond-encre sur-sombre" id="securite">
  <div class="duo__grille conteneur">
    <div class="duo__texte">
      <span class="surtitre">Sécurité</span>
      <h2>Avant d'ouvrir votre porte, vérifiez sa carte.</h2>
      <p class="chapeau">Chaque prestataire porte une carte Yilga à son nom. Vous scannez son code avec l'application : sa photo et son nom s'affichent. Si ce n'est pas la même personne, vous n'ouvrez pas.</p>
      {puces(["Identité vérifiée par Yilga", "Entretien passé en agence", "Référence confirmée"])}
    </div>
    <div class="duo__visuel duo__visuel--carte">
      {ecran("verification", "Écran de vérification : carte valide, photo et nom du prestataire", "257px", "tel--clair")}
      {CARTE_PRO}
    </div>
  </div>
</section>

<section class="section fond-doux" id="comment">
  <div class="conteneur">
    <h2 class="titre-large">Votre première commande en trois étapes.</h2>
    <ol class="etapes">{li(f"<li><strong>{t}</strong><p>{d}</p></li>" for t, d in etapes)}</ol>
    <ul class="paiements" aria-label="Moyens de paiement">{li(f"<li><strong>{t}</strong><span>{d}</span></li>" for t, d in paiements)}</ul>
  </div>
</section>

<section class="duo" id="prestataires">
  <div class="duo__grille conteneur">
    <div class="duo__texte">
      <span class="surtitre"><b>Yilga</b> <i>Pro</i></span>
      <h2>Une moto, ou le goût du travail bien fait ? Gagnez de l'argent avec Yilga Pro.</h2>
      <p class="chapeau">Yilga vous envoie des clients près de chez vous. L'inscription se fait dans l'application, avec votre CNIB.</p>
      {puces(["Vous recevez les demandes proches de vous.", "Vous voyez votre gain avant d'accepter.", "Vous travaillez quand vous voulez."])}
      <div class="duo__actions">{bouton("Télécharger Yilga Pro", "telecharger.html#pro", "bouton--orange bouton--plein")}<a class="lien" href="prestataires.html">Comment devenir prestataire</a></div>
    </div>
    <div class="duo__visuel duo__visuel--photo">
      {photo("livreur", "Un livreur souriant sur sa moto regarde une demande sur son téléphone", "(min-width:900px) 380px, 342px")}
      {ecran("demande-pro", "Écran Yilga Pro : une demande de ménage à 13 000 F, gain de 11 700 F", "195px")}
      <div class="pastille"><span><small>Votre gain sur cette demande</small><strong>11 700 F</strong></span></div>
    </div>
  </div>
</section>

<section class="section fond-doux" id="questions">
  <div class="conteneur">
    <h2 class="titre-large">Vos questions, nos réponses.</h2>
    <dl class="questions">{li(f"<div><dt>{q}</dt><dd>{r}</dd></div>" for q, r in questions)}</dl>
  </div>
</section>

<section class="appel fond-orange sur-sombre" id="telecharger">
  <div class="appel__grille conteneur">
    <div class="appel__texte">
      <h2>Votre premier colis peut partir aujourd'hui.</h2>
      <p>Téléchargez Yilga, créez votre compte en une minute et commandez.</p>
      <div class="appel__actions">{bouton("Télécharger Yilga", "telecharger.html", "bouton--grand")}{bouton("Télécharger Yilga Pro", "telecharger.html#pro", "bouton--grand bouton--contour")}</div>
    </div>
    <div class="appel__qr"><img src="assets/img/qr-telecharger.svg" width="236" height="236" alt="Code QR vers la page de téléchargement" loading="lazy">Scannez pour installer Yilga</div>
  </div>
</section>'''


def telecharger():
    return f'''<div class="page conteneur">
  <div class="page__tete">
    <span class="surtitre">Android</span>
    <h1>Téléchargez Yilga.</h1>
    <p class="chapeau">Les applications s'installent directement depuis ce site, en attendant leur arrivée sur Google Play.</p>
  </div>
  <div class="applis">
    <article id="client">
      <h2>Yilga</h2>
      <p>Pour commander une livraison ou un ménage, suivre votre commande et payer en espèces ou par mobile money.</p>
      {bouton("Télécharger Yilga", APK_CLIENT, "bouton--orange")}
      <small>Fichier APK pour téléphones Android. Gratuit.</small>
    </article>
    <article class="fond-encre sur-sombre" id="pro">
      <h2>Yilga <i>Pro</i></h2>
      <p>Pour recevoir des demandes près de vous, voir votre gain avant d'accepter et travailler quand vous voulez.</p>
      {bouton("Télécharger Yilga Pro", APK_PRO, "bouton--orange")}
      <small>Fichier APK pour téléphones Android. Gratuit.</small>
    </article>
  </div>
  <div class="texte">
    <h2>Installer l'application</h2>
    <ol class="numerotee">
      <li><span><strong>Téléchargez</strong> l'application sur le téléphone Android où vous voulez l'utiliser.</span></li>
      <li><span><strong>Ouvrez le fichier</strong> depuis la notification de téléchargement ou l'application Fichiers.</span></li>
      <li><span><strong>Autorisez l'installation</strong> si Android vous le demande : « Autoriser cette source » pour votre navigateur, puis revenez en arrière.</span></li>
      <li><span><strong>Appuyez sur Installer</strong>, puis ouvrez l'application.</span></li>
    </ol>
    <p>Si une version plus ancienne est déjà installée, la nouvelle la remplace et vous restez connecté.</p>
  </div>
</div>'''


def prestataires():
    return f'''<div class="page conteneur">
  <div class="page__tete">
    <span class="surtitre"><b>Yilga</b> <i>Pro</i></span>
    <h1>Des clients près de chez vous, quand vous êtes en ligne.</h1>
    <p class="chapeau">Livraison et ménage à Ouagadougou. Vous décidez de vos heures et des demandes que vous prenez, et vous voyez votre gain avant d'accepter.</p>
    <div class="duo__actions">{bouton("Télécharger Yilga Pro", "telecharger.html#pro", "bouton--orange bouton--plein")}</div>
  </div>
  <div class="texte">
    <h2>Trois étapes pour commencer</h2>
    <ol class="numerotee">
      <li><span><strong>Inscrivez-vous dans Yilga Pro.</strong> Choisissez vos services, prenez votre photo et celle de votre CNIB. Cela prend quelques minutes.</span></li>
      <li><span><strong>Yilga contrôle votre dossier.</strong> Vous suivez son avancement dans l'application.</span></li>
      <li><span><strong>Passez en ligne.</strong> Les demandes proches de vous arrivent sur votre téléphone, et vous acceptez celles qui vous conviennent.</span></li>
    </ol>
    <h2>Ce qu'il vous faut</h2>
    <ul>
      <li>Un téléphone Android</li>
      <li>Votre CNIB</li>
      <li>Pour la livraison, un moyen de transport</li>
    </ul>
    <h2>Votre carte Yilga</h2>
    <p>Chaque prestataire a une carte Yilga à son nom, avec sa photo et un code que le client scanne à l'arrivée. Elle prouve que Yilga vous connaît, et elle vous ouvre les portes.</p>
    <h2>Questions fréquentes</h2>
    <p><strong>Comment suis-je payé ?</strong> Le client vous règle en espèces, ou depuis son portefeuille Yilga. Votre gain s'affiche avant que vous acceptiez la demande.</p>
    <p><strong>Dois-je travailler à heures fixes ?</strong> Non. Vous passez en ligne quand vous voulez.</p>
    <p><strong>Puis-je proposer mon prix ?</strong> Pour un ménage, oui : vous acceptez le prix du client ou vous en proposez un autre.</p>
  </div>
</div>'''


def confidentialite():
    return f'''<div class="page conteneur">
  <div class="page__tete">
    <h1>Politique de confidentialité</h1>
    <p class="page__date">Applications Yilga et Yilga Pro. Dernière mise à jour : {MISE_A_JOUR}.</p>
  </div>
  <div class="texte">
    <p>Yilga met en relation des personnes qui ont besoin d'un service (livraison, ménage) avec des prestataires à Ouagadougou. Cette page explique quelles données nous recueillons, pourquoi, et comment les faire effacer.</p>
    <p>Responsable du traitement : {ou_crochet(RAISON_SOCIALE, "raison sociale")}, {ou_crochet(ADRESSE, "adresse")}, Burkina Faso. Contact : {ou_crochet(CONTACT, "email ou numéro")}.</p>
    <h2>Les données que nous recueillons</h2>
    <ul>
      <li><strong>Votre numéro de téléphone</strong>, pour créer votre compte et vous envoyer un code de vérification par SMS.</li>
      <li><strong>Votre prénom, votre nom et votre email</strong> si vous les renseignez.</li>
      <li><strong>Votre position précise</strong>, pour placer le point de départ et d'arrivée d'une commande.</li>
      <li><strong>Vos adresses</strong>, avec la description vocale que vous enregistrez pour aider le prestataire à vous trouver.</li>
      <li><strong>Les photos</strong> que vous joignez à une commande.</li>
      <li><strong>Vos commandes et vos paiements</strong> : montants, dates, références des dépôts par mobile money.</li>
      <li><strong>Votre appareil</strong> : modèle et identifiant de l'installation, pour la liste « Mes appareils » et les notifications.</li>
    </ul>
    <p>L'empreinte digitale et le code secret servent à déverrouiller l'application. L'empreinte ne quitte jamais votre téléphone.</p>
    <h2>En plus, pour les prestataires (Yilga Pro)</h2>
    <ul>
      <li><strong>Votre pièce d'identité et votre photo</strong>, pour vérifier votre dossier avant de vous confier des courses.</li>
      <li><strong>Votre position pendant une course, même quand l'application est fermée ou l'écran éteint</strong>, pour que le client suive votre arrivée. Ce suivi commence quand vous acceptez une course et s'arrête quand elle se termine. Une notification reste affichée tant qu'il est actif.</li>
      <li><strong>Votre position quand vous êtes en ligne</strong>, pour vous proposer les demandes proches.</li>
    </ul>
    <h2>Avec qui ces données sont partagées</h2>
    <ul>
      <li><strong>L'autre personne de la commande</strong> : le prestataire voit le prénom, le numéro, l'adresse et les photos du client ; le client voit le prénom, la photo et la position du prestataire pendant la course.</li>
      <li><strong>Nos fournisseurs techniques</strong> : l'hébergeur de nos serveurs, Google Firebase pour les notifications, les opérateurs téléphoniques pour les SMS, et des fournisseurs de fonds de carte qui reçoivent la zone affichée, sans votre identité.</li>
    </ul>
    <p>Nous ne vendons aucune donnée et nous ne faisons pas de publicité ciblée.</p>
    <h2>Combien de temps nous les gardons</h2>
    <p>Vos données sont gardées tant que votre compte existe. Après une suppression de compte, elles sont effacées sous 30 jours. Les reçus de commandes et de paiements sont gardés sans votre nom pendant la durée exigée par la loi.</p>
    <h2>Sécurité</h2>
    <p>Les échanges entre l'application et nos serveurs sont chiffrés. Votre code secret n'est jamais stocké en clair.</p>
    <h2>Vos droits</h2>
    <p>Vous pouvez consulter, corriger ou faire effacer vos données, conformément à la loi burkinabè sur la protection des données à caractère personnel. Pour supprimer votre compte, suivez les étapes de la page <a href="supprimer-mon-compte.html">Supprimer mon compte</a>. Pour toute autre demande, écrivez-nous à {ou_crochet(CONTACT, "email ou numéro")}. Vous pouvez aussi saisir la Commission de l'Informatique et des Libertés (CIL).</p>
    <h2>Enfants</h2>
    <p>Yilga s'adresse aux personnes majeures.</p>
    <h2>Modifications</h2>
    <p>Si cette politique change, la date en haut de la page est mise à jour et les changements importants sont annoncés dans l'application.</p>
  </div>
</div>'''


def supprimer():
    return f'''<div class="page conteneur">
  <div class="page__tete">
    <h1>Supprimer votre compte Yilga</h1>
    <p class="chapeau">Cette page concerne les applications Yilga et Yilga Pro.</p>
  </div>
  <div class="texte">
    <h2>Depuis l'application</h2>
    <ol class="numerotee">
      <li><span>Ouvrez l'onglet Profil.</span></li>
      <li><span>Touchez « Supprimer mon compte », en bas de la page.</span></li>
      <li><span>Confirmez avec votre code secret.</span></li>
    </ol>
    <h2>Sans l'application</h2>
    <p>Écrivez-nous sur WhatsApp au {ou_crochet(WHATSAPP, "numéro WhatsApp")}, depuis le numéro de votre compte. Votre compte est supprimé sous 7 jours.</p>
    <h2>Vos données</h2>
    <p>Votre nom, votre email, votre numéro, vos adresses et vos appareils sont effacés sous 30 jours. Les reçus de commandes et de paiements sont gardés sans votre nom, comme la loi le demande.</p>
    <p>Le détail figure dans notre <a href="confidentialite.html">politique de confidentialité</a>.</p>
  </div>
</div>'''


def introuvable():
    return f'''<div class="page conteneur">
  <div class="page__tete">
    <span class="surtitre">Erreur 404</span>
    <h1>Cette page n'existe pas.</h1>
    <p class="chapeau">L'adresse est peut-être incomplète, ou la page a été déplacée.</p>
    <div class="duo__actions">{bouton("Télécharger Yilga", "telecharger.html", "bouton--orange")}<a class="lien" href="index.html">Retour à l'accueil</a></div>
  </div>
</div>'''


PRECHARGE = ('<link rel="preload" as="image" href="assets/img/photos/cliente-800.webp" imagesrcset="assets/img/photos/cliente-800.webp 800w, '
             'assets/img/photos/cliente-1600.webp 1600w" imagesizes="(min-width:900px) 410px, 100vw">\n')
PAGES = [
    ("index.html", "Yilga · Livraison et ménage à Ouagadougou",
     "Faites livrer un colis ou nettoyer votre maison à Ouagadougou. Prix connu d'avance, prestataires vérifiés, paiement en espèces ou par mobile money.",
     accueil, dict(sur_orange=True, precharge=PRECHARGE)),
    ("telecharger.html", "Télécharger Yilga et Yilga Pro pour Android",
     "Installez Yilga pour commander une livraison ou un ménage à Ouagadougou, ou Yilga Pro pour recevoir des demandes près de vous.",
     telecharger, dict(barre=False)),
    ("prestataires.html", "Devenir prestataire avec Yilga Pro",
     "Livraison et ménage à Ouagadougou : recevez des demandes près de vous, voyez votre gain avant d'accepter et travaillez quand vous voulez.",
     prestataires, dict(barre=False)),
    ("confidentialite.html", "Politique de confidentialité · Yilga",
     "Les données que recueillent les applications Yilga et Yilga Pro, pourquoi, avec qui elles sont partagées et comment les faire effacer.",
     confidentialite, dict(barre=False)),
    ("supprimer-mon-compte.html", "Supprimer votre compte Yilga",
     "Comment supprimer votre compte Yilga ou Yilga Pro, depuis l'application ou sans elle, et ce que deviennent vos données.",
     supprimer, dict(barre=False)),
    ("404.html", "Page introuvable · Yilga",
     "Cette page du site Yilga n'existe pas. Revenez à l'accueil ou téléchargez l'application.",
     introuvable, dict(barre=False)),
]


def main():
    for page, titre, description, corps, options in PAGES:
        if page in PAGES_LEGALES and not LEGAL:
            if os.path.exists(os.path.join(RACINE, page)):
                os.remove(os.path.join(RACINE, page))
            continue
        with open(os.path.join(RACINE, page), "w", encoding="utf-8") as f:
            f.write(document(page, titre, description, corps(), **options))
        print(page)
    manquants = [n for n, v in [("RAISON_SOCIALE", RAISON_SOCIALE), ("ADRESSE", ADRESSE), ("CONTACT", CONTACT), ("WHATSAPP", WHATSAPP)] if not v]
    if manquants:
        print("Pages légales non produites, à renseigner : " + ", ".join(manquants))


if __name__ == "__main__":
    main()
