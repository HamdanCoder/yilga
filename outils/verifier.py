#!/usr/bin/env python3
"""Contrôleur des pages du site YILGA.

    python3 outils/verifier.py [--reseau] [--tout]

Vérifie chaque page HTML de la racine contre les règles du plan (métadonnées, navigation,
liens, images, textes interdits, mouvement). Code de sortie 1 au premier échec.
"""
import os
import re
import sys
import urllib.request
from html.parser import HTMLParser

RACINE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE_URL = "https://hamdancoder.github.io/yilga/"
PAGES_NAV = ["index.html", "prestataires.html", "telecharger.html"]
INTERDITS = ["à compléter", "todo", "lorem", "http://", "\u2014", "\u2192", "livreuse", "bon retour"]
ANCRES_ACCUEIL = ["haut", "pourquoi", "livraison", "menage", "securite", "comment", "prestataires", "questions", "telecharger"]
IMAGES = [f"ecrans/{n}-{l}.webp" for n in ("suivi", "trajet", "offres", "verification", "demande-pro") for l in (390, 780)] + \
         [f"photos/{n}-{l}.webp" for n in ("cliente", "livreur") for l in (800, 1600)]


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.lang = None
        self.title = ""
        self.metas = {}
        self.links = []          # (rel, href, attrs)
        self.hrefs = []          # href de <a>
        self.srcs = []           # src, srcset
        self.imgs = []           # attrs
        self.ids = set()
        self.classes = []        # (balise, classes, attrs)
        self.nav_entete = False
        self.nav_liens = []
        self.aria_current = 0
        self.pied = False
        self._dans_title = False
        self._dans_nav = 0
        self._dans_code = 0
        self.texte = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = (a.get("class") or "").split()
        self.classes.append((tag, cls, a))
        if a.get("id"):
            self.ids.add(a["id"])
        if tag == "html":
            self.lang = a.get("lang")
        if tag == "title":
            self._dans_title = True
        if tag == "meta":
            cle = a.get("name") or a.get("property")
            if cle:
                self.metas[cle] = a.get("content", "")
        if tag == "link":
            self.links.append((a.get("rel", ""), a.get("href", ""), a))
            if a.get("href"):
                self.srcs.append(a["href"])
        if tag == "a" and a.get("href"):
            self.hrefs.append(a["href"])
            if self._dans_nav:
                self.nav_liens.append(a["href"])
        if a.get("aria-current") == "page":
            self.aria_current += 1
        if tag in ("img", "script", "source") and a.get("src"):
            self.srcs.append(a["src"])
        if tag in ("img", "source") and a.get("srcset"):
            for part in a["srcset"].split(","):
                self.srcs.append(part.strip().split()[0])
        if tag == "img":
            self.imgs.append(a)
        if tag == "nav" and "entete__nav" in cls:
            self.nav_entete = True
            self._dans_nav = 1
        elif tag == "nav" and self._dans_nav:
            self._dans_nav += 1
        if tag == "footer" and "pied" in cls:
            self.pied = True
        if tag in ("script", "style"):
            self._dans_code += 1
        for cle in ("alt", "title", "content", "aria-label"):
            if a.get(cle):
                self.texte.append(a[cle])

    def handle_endtag(self, tag):
        if tag == "title":
            self._dans_title = False
        if tag == "nav" and self._dans_nav:
            self._dans_nav -= 1
        if tag in ("script", "style"):
            self._dans_code -= 1

    def handle_data(self, data):
        if self._dans_title:
            self.title += data
        if not self._dans_code:
            self.texte.append(data)


def lire(chemin):
    with open(chemin, encoding="utf-8") as f:
        return f.read()


def analyser(html):
    p = Page()
    p.feed(html)
    return p


def verifier_page(nom, html, p, options):
    e = []
    est_404 = nom == "404.html"
    if p.lang != "fr":
        e.append(("lang", f"attendu lang=fr, trouvé {p.lang!r}"))
    t = p.title.strip()
    if not t or len(t) > 60:
        e.append(("titre", f"{len(t)} caractères"))
    d = p.metas.get("description", "")
    if not 50 <= len(d) <= 160:
        e.append(("description", f"{len(d)} caractères"))
    canon = [h for r, h, _ in p.links if "canonical" in r.split()]
    attendu = BASE_URL + ("" if nom == "index.html" else nom)
    if not est_404 and canon != [attendu]:
        e.append(("canonical", f"attendu {attendu}, trouvé {canon}"))
    if not est_404:
        for cle in ("og:title", "og:description", "og:image", "og:url"):
            if not p.metas.get(cle):
                e.append(("og", f"{cle} manquant"))
        img = p.metas.get("og:image", "")
        if img and not img.startswith(BASE_URL + "assets/img/"):
            e.append(("og", f"og:image non absolue : {img}"))
        if p.metas.get("og:url") and p.metas["og:url"] != attendu:
            e.append(("og", f"og:url {p.metas['og:url']} ≠ canonical"))
    if not p.nav_entete:
        e.append(("nav", "nav.entete__nav absent"))
    else:
        for cible in PAGES_NAV:
            ok = any(h == cible or h.startswith(cible + "#") or (cible == "index.html" and h in ("./", "index.html"))
                     for h in p.nav_liens)
            if not ok:
                e.append(("nav", f"lien vers {cible} absent de la navigation"))
        if nom in PAGES_NAV and p.aria_current != 1:
            e.append(("nav", f"{p.aria_current} aria-current=page (attendu 1)"))
    if not p.pied:
        e.append(("pied", "footer.pied absent"))
    # liens et ressources relatifs (une page prévue par le plan mais pas encore écrite est signalée, pas comptée)
    avenir = set()
    for ref in dict.fromkeys(p.hrefs + p.srcs):
        if re.match(r"^(https?:|mailto:|tel:|data:)", ref):
            continue
        cible, _, ancre = ref.partition("#")
        page_cible = nom if cible in ("", "./") else cible
        chemin = os.path.join(RACINE, page_cible.lstrip("./"))
        if not os.path.exists(chemin):
            if page_cible in PAGES_NAV:
                avenir.add(page_cible)
            else:
                e.append(("liens", f"{ref} introuvable"))
            continue
        if not ancre:
            continue
        if page_cible == nom:
            cible_p = p
        elif chemin.endswith(".html"):
            cible_p = analyser(lire(chemin))
        else:
            continue
        if ancre in cible_p.ids:
            continue
        if page_cible == "index.html" and not cible_p.nav_entete:
            avenir.add(f"{page_cible}#{ancre}")  # ancienne page de téléchargement, remplacée à la tâche 3
        else:
            e.append(("liens", f"ancre #{ancre} introuvable dans {page_cible}"))
    if avenir:
        print(f"{nom}: à venir : {', '.join(sorted(avenir))}")
    for a in p.imgs:
        if "alt" not in a:
            e.append(("images", f"img {a.get('src')} sans alt"))
        elif a["alt"].strip() == "" and a.get("aria-hidden") != "true":
            e.append(("images", f"image {a.get('src')} avec alt vide"))
        if not (a.get("width") and a.get("height")):
            e.append(("images", f"img {a.get('src')} sans dimensions"))
    visible = " ".join(p.texte).lower()
    if len(re.findall(r"<h1\b", html)) != 1:
        e.append(("titres", "il faut exactement un h1"))
    crochets = sorted(set(re.findall(r"\[[^\]<>]{3,40}\]", " ".join(p.texte))))
    if crochets:
        e.append(("coordonnees", "à renseigner dans outils/construire.py : " + ", ".join(crochets)))
    for mot in INTERDITS:
        if mot == "http://":
            if mot in html.lower():
                e.append(("interdits", "« http:// » présent"))
        elif mot in visible:
            e.append(("interdits", f"« {mot} » présent dans le texte"))
    if options.get("reseau"):
        for h in p.hrefs:
            if h.startswith("https://github.com/HamdanCoder/yilga/releases/latest/download/"):
                try:
                    req = urllib.request.Request(h, method="HEAD")
                    with urllib.request.urlopen(req, timeout=20) as r:
                        code = r.status
                except Exception as ex:  # noqa: BLE001
                    code = getattr(ex, "code", str(ex))
                if code != 200:
                    e.append(("reseau", f"{h} → {code}"))
    return e


def verifier_accueil(html, p):
    e = []
    for ident in ANCRES_ACCUEIL:
        if ident not in p.ids:
            e.append(("accueil", f"id #{ident} absent"))
    if sum("telecharger.html" in h for h in p.hrefs) < 5:
        e.append(("accueil", "moins de cinq appels à télécharger"))
    total = len(html.encode())
    for ref in {r.split("#")[0] for r in p.srcs if not r.startswith(("http", "data:"))}:
        if ref.endswith(("-780.webp", "-1600.webp")):
            continue  # seules les petites variantes comptent pour un téléphone
        chemin = os.path.join(RACINE, ref)
        if os.path.exists(chemin):
            total += os.path.getsize(chemin)
    if total > 600_000:
        e.append(("poids", f"{total // 1000} Ko référencés par index.html (max 600)"))
    return e


def verifier_telechargement(p):
    return [("apk", f"lien vers {apk} absent") for apk in ("yilga-client.apk", "yilga-pro.apk")
            if not any(h.endswith(apk) for h in p.hrefs)]


def verifier_site():
    e = []
    css = lire(os.path.join(RACINE, "assets", "site.css"))
    if "@media (prefers-reduced-motion: reduce)" not in css:
        e.append(("assets/site.css", "pas de @media (prefers-reduced-motion: reduce)"))
    hors_jetons = [c for c in re.findall(r"#[0-9A-Fa-f]{3,8}\b", css.split("}", 1)[1])]
    if hors_jetons:
        e.append(("assets/site.css", f"couleur en dur hors des jetons : {sorted(set(hors_jetons))}"))
    for nom in IMAGES + ["qr-telecharger.svg", "og.png", "favicon.svg", "apple-touch-icon.png"]:
        if not os.path.exists(os.path.join(RACINE, "assets", "img", nom)):
            e.append(("assets/img", f"{nom} absent"))
    for page in ("confidentialite.html", "supprimer-mon-compte.html"):
        if not os.path.exists(os.path.join(RACINE, page)):
            e.append(("site", f"{page} absente (exigée par le Play Store)"))
    return e


def main(argv):
    options = {"reseau": "--reseau" in argv}
    echecs = 0
    pages = sorted(f for f in os.listdir(RACINE) if f.endswith(".html"))
    for nom in pages:
        html = lire(os.path.join(RACINE, nom))
        p = analyser(html)
        echecs_page = verifier_page(nom, html, p, options)
        if nom == "index.html":
            echecs_page += verifier_accueil(html, p)
        if nom == "telecharger.html":
            echecs_page += verifier_telechargement(p)
        for regle, detail in echecs_page:
            print(f"{nom}: {regle}: {detail}")
            echecs += 1
    for ou, detail in verifier_site():
        print(f"{ou}: {detail}")
        echecs += 1
    print(f"{len(pages)} page(s), {echecs} échec(s)")
    return 1 if echecs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
