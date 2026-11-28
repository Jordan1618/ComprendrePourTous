# Schémas : mode d'emploi du générateur

Un schéma = un objet JSON. Les fichiers vont dans `assets/schemas/specs/<guide>-<NN>.json` (une liste d'objets).
Commande : `python tools/schema.py assets/schemas/specs/x.json --insert` (génère le SVG dans `assets/schemas/` et insère l'image dans le chapitre).

Champs communs : `name` (unique, `<guide>-<NN>-<sujet>`), `type`, `title` (court, 8 mots max), `subtitle` (optionnel), `note` (optionnel, une phrase sous le schéma), `source` (optionnel : « D'après X, chapitre N »), `accent` (turquoise, ambre, bleu, corail, violet : optionnel, sinon couleurs en rotation), `alt` (obligatoire, décrit le schéma pour un lecteur d'écran), `caption` (légende, une phrase), `chapter` (chemin du chapitre depuis la racine du dépôt), `before` (optionnel : texte d'un titre `##`/`###` avant lequel poser l'image ; par défaut après le premier paragraphe).

Types et `items` :
- `flow` : `items` = [{label, detail}] de 2 à 5 étapes, flèches de gauche à droite.
- `fork` : `root` (texte) + `items` = 2 à 4 branches [{label, detail}].
- `cycle` : `items` = [{label}] de 3 à 6 nœuds, `center` optionnel (boucle, cercle vicieux).
- `circles` : `items` = [{label, detail}] du plus large au plus petit (2 à 5 couches emboîtées).
- `venn` : `items` = 2 ou 3 ensembles [{label, detail}], `overlap` = texte de l'intersection.
- `timeline` : `items` = [{label, detail}] de 3 à 6 jalons (frise).
- `bars` : `items` = [{label, value, display}], `max` (optionnel), `unit` (optionnel).
- `curve` : `items` = [{x, y, note}] de 3 à 8 points, `ylabel`, `ymin`, `ymax` (courbe annotée).
- `hub` : `center` + `items` = 3 à 6 satellites [{label, detail}] (constellation).
- `layers` : `items` = 3 à 5 plaques [{label, detail}] du haut vers le bas.

Règles de contenu : n'utiliser que des chiffres, noms et faits présents dans le chapitre ; jamais de chiffre inventé ; textes courts (label 6 mots, detail 12 mots) ; pas d'italique ni de tiret cadratin ; varier les types d'un chapitre à l'autre ; viser un schéma qui apprend quelque chose que le texte seul fait moins bien voir (processus, comparaison, structure, chiffres).
