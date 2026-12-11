# Site web Yilga

Site de vente de Yilga (livraison et ménage à Ouagadougou) : il présente les deux applications et amène à les
télécharger. Pages HTML, CSS et JS sans framework, servies par GitHub Pages : https://hamdancoder.github.io/yilga/

Les APK sont publiés dans les *Releases* de ce dépôt ; les liens `releases/latest/download/yilga-client.apk`
et `releases/latest/download/yilga-pro.apk` pointent toujours sur la dernière version.

## Structure

| Chemin | Rôle |
|---|---|
| `outils/construire.py` | **Source des pages** : en-tête, pied et contenu. Écrit les `.html` de la racine |
| `index.html` | Accueil : accroche, promesses, avant et avec Yilga, livraison, ménage, sécurité, étapes, Yilga Pro, questions, appel final |
| `telecharger.html` | Les deux APK et les étapes d'installation ; le code QR de l'accueil y mène |
| `prestataires.html` | Devenir prestataire avec Yilga Pro |
| `confidentialite.html`, `supprimer-mon-compte.html` | Pages exigées par le Play Store, produites seulement quand les coordonnées de `outils/construire.py` sont renseignées |
| `404.html` | Page introuvable |
| `assets/site.css`, `assets/site.js` | Styles (couleurs en jetons dans `:root`) et menu sur téléphone |
| `assets/img/ecrans/` | Écrans des apps en WebP, 390 et 780 px de large |
| `assets/img/photos/` | Photos de la cliente et du livreur (Pexels, libres de droits), 800 et 1600 px |
| `assets/img/og.png` | Image d'aperçu 1200×630 pour WhatsApp et Facebook (source : `outils/og.html`) |
| `outils/` | `construire.py`, `verifier.py`, `rendre.sh`, `mesurer.mjs` |

Les fichiers `.html` de la racine sont produits par `outils/construire.py` : ne pas les modifier à la main.

## Coordonnées à renseigner

En tête de `outils/construire.py` : `RAISON_SOCIALE`, `ADRESSE`, `CONTACT`, `WHATSAPP`. Tant qu'elles sont vides, les
pages légales affichent des crochets et `outils/verifier.py` échoue : ne pas publier dans cet état.

## Modifier, vérifier

```bash
python3 outils/construire.py               # réécrit les pages
python3 outils/verifier.py --reseau        # métadonnées, navigation, liens, images, textes interdits, liens APK
outils/rendre.sh index.html 390 1280       # rendus dans outils/rendus/, à regarder
node outils/mesurer.mjs index.html 360 'document.documentElement.scrollWidth'   # 360 attendu
```

## Publier le site

```bash
git push origin main      # GitHub Pages reconstruit en une à deux minutes
```

## Publier une nouvelle version des APK

```bash
./publier.sh v2026.12.10 chemin/vers/client.apk chemin/vers/pro.apk
```

## Images

- Écrans : rendus des maquettes validées du canevas de design, à remplacer par de vraies captures des apps.
- Photos : https://www.pexels.com/photo/5711715/ (cliente) et https://www.pexels.com/photo/7362949/ (livreur), à
  remplacer par des photos prises à Ouagadougou.
- Code QR : `assets/img/qr-telecharger.svg`, vers `telecharger.html`. À régénérer si l'adresse du site change.
