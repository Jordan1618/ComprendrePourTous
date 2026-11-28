---
type: "interne"
mis_a_jour_le: 2026-11-28
---

# Chantier : guide « L'amitié »

Fichier de suivi **non publié**, pensé pour qu'une autre session Claude reprenne ce chantier sans accès à la conversation d'origine.

## Demande d'origine (28/11/2026)

L'utilisateur veut un guide complet sur l'amitié, « autre facette de l'amour » (les Grecs les regroupaient), commençant par des explications. Élicitation validée : **tout intégrer** (les familles d'angles pertinentes + les deux exemples de 30 sous-thèmes), soit 25 chapitres. Renvois croisés **dans les deux sens** avec les guides où l'amitié est déjà mentionnée. Sources scientifiques récentes, témoignages réels sourcés, schémas informatifs (voir `Redaction2Chapitre`, section « Visuels »), nuance systématique sur les différences hommes/femmes (jamais universelles). Public : hommes et femmes.

Idées de l'utilisateur à intégrer : plaire (pourquoi, jusqu'où, vers quoi, se dépasser) ; amitié à travers les âges (enfant, adolescent, adulte) ; le bon et le mauvais (le copain qui prend la copine, le pote qui vole la petite amie, la trahison hommes et femmes) ; retrait de la vie sociale vu comme solitude ; rencontres adultes (travail, événements, appartenance à un groupe, oser) ; rupture amicale ; relations professionnelles ; limites et codes sociaux (être soi-même a des limites, on se permet plus avec le temps) ; **la valeur des gens** (le plus sympathique et bavard, ou celui qui est là quand ça va mal ? hiérarchiser temps et énergie) ; différences hommes/femmes (hommes plus directs, femmes plus de commérage et de conformisme : à traiter avec sources et nuance).

## Régulation des tokens (demandée par l'utilisateur)

| Tâche | Qui | Pourquoi |
|---|---|---|
| Comptage de mots, réciprocité des sources, index, build, liens cassés | **Script Python**, pas de modèle | gratuit et fiable |
| Formatage, tâches mécaniques courtes, vérifications simples | **Haiku** (sous-agent) | le moins cher |
| Recherche de sources + rédaction d'un lot de chapitres | **Sonnet** (sous-agent), 4 à 5 chapitres par agent | bon rapport qualité/prix |
| Relecture de sujets sensibles, arbitrage complexe | **Opus**, seulement sur accord de l'utilisateur | le plus cher |
| Petite correction | **Session principale**, sans sous-agent | un agent démarre à froid |

Règles : au plus 3 agents en parallèle (le plafond de session a déjà été atteint avec 4) ; chaque agent lit son contexte une seule fois ; aucun agent ne lance le build, ne commite, ni ne touche à `4 - Sources/`, `2 - Notions/`, aux README ou à `build.py` ; point d'étape à l'utilisateur après chaque vague.

## Règles pour les agents de rédaction

1. Lire `CLAUDE.md`, `MAINTENANCE.md`, `.claude/skills/Redaction2Chapitre/SKILL.md` en entier, puis **deux chapitres d'exemple** : `1 - Guides/Le sommeil/05 - Ce qui aide vraiment.md` et `1 - Guides/L amour/` (un chapitre au choix). Ne pas les relire ensuite.
2. Écrire chaque chapitre dans `1 - Guides/L amitie/NN - Titre.md`, **1 500 à 3 500 mots** (compter hors frontmatter), frontmatter identique à celui des autres guides (`guide: "L'amitié"`, `chapitre`, `titre`, `sujet: "commun"`, `angle`, `verifie_le: 2026-11-28`, `licence: "CC BY 4.0"`).
3. **Une vraie recherche** (WebSearch, WebFetch) pour chaque sous-partie `###` : au moins une source réelle et vérifiable, de préférence primaire (étude, revue à comité de lecture, institution : OMS, Inserm, Insee, HAS, Ministère, Santé publique France). **Jamais d'URL, de DOI ou de chiffre inventé.** Blogs de bien-être et Wikipédia proscrits comme source centrale. Si rien n'est trouvé : l'écrire dans le chapitre.
4. Le lien se pose sur l'affirmation (`[la phrase](url)`, une seule affirmation par lien, 25 mots maximum), jamais un tag « (source : ...) ». Chaque étude est expliquée avant d'être citée : ce que les chercheurs ont fait, ce qu'ils ont trouvé, pourquoi c'est intéressant.
5. Chaque chapitre : fil unique, objet défini en gras, analogie portée de bout en bout puis retournée en fin de chapitre, **un bloc ⚖️ Nuance**, bons réflexes en actions, section `## Sources vérifiables` en fin de chapitre (liste de liens, auteur ou organisme, date de vérification 28 novembre 2026). Pas de chapitre final de sources, pas de pied de page « La suite ».
6. **Témoignage réel** (🗣️) quand le sujet touche à un vécu fort : le chercher (presse, association, forum public) et le sourcer ; jamais l'inventer ; écrire « aucun témoignage publié et vérifiable retrouvé » sinon.
7. **Renvois** : inclure dans le texte les liens relatifs vers les chapitres existants listés dans la colonne « Renvois » (forme `[titre](<../Guide/NN - Titre.md>)`) ; ne pas modifier les autres guides.
8. Style : ton confiant et direct, jamais professoral, **pas d'italique, pas de tiret cadratin**, guillemets français, gras pour l'emphase. Nuance : « dans la plupart des cas », jamais une règle universelle sur le genre ou le couple.
9. À la fin, **rendre un compte rendu court** : liste des fichiers, nombre de mots par chapitre, sources introuvables, témoignages trouvés ou non, et pour chaque chapitre une ligne « schéma suggéré » (style parmi : courbe annotée, néon, isométrique, cercles, frise, trait anatomique, radial, flux, constellation).

## Plan des 25 chapitres

| # | Fichier | Titre | Angle | Contenu à couvrir | Renvois (chapitres existants) |
|---|---|---|---|---|---|
| 1 | `01 - Ce qu est un ami.md` | Ce qu'est un ami | repères | philia des Grecs et les trois amitiés d'Aristote (utilité, plaisir, vertu) ; définition de la recherche ; connaissance, camarade, ami, confident ; cercles de Dunbar | La rencontre 10 (Homogamie et réseau social) |
| 2 | `02 - Le lien dans le cerveau et l evolution.md` | Le lien dans le cerveau et dans l'évolution | physiologie | neurobiologie du lien (récompense, opioïdes, ocytocine avec prudence) ; coopération et réciprocité ; hypothèse du toilettage social de Dunbar | L'amour 1 (ocytocine, à nuancer) |
| 3 | `03 - Une histoire de l amitie.md` | Une histoire de l'amitié et ce qu'en ont dit les philosophes | histoire | Aristote, Épicure, Cicéron ; Montaigne et La Boétie ; Lumières ; amitié et amour chez les Grecs | L'amour (histoire) |
| 4 | `04 - Ce que l amitie fait a la sante.md` | Ce que l'amitié fait à la santé | prévention | solitude, isolement et mortalité (méta-analyses) ; rapports OMS ; étude de Harvard sur le développement adulte ; causalité et nuance | Psychologie de la personnalité 13 |
| 5 | `05 - Plaire pourquoi jusqu ou vers quoi.md` | Plaire : pourquoi, jusqu'où, vers quoi | psychologie | besoin d'appartenance ; gestion d'impression ; plaire et être aimé ; complaisance ; authenticité ; se dépasser | La rencontre (biais), notion Effet de halo |
| 6 | `06 - L enfance jouer ensemble.md` | L'enfance : jouer ensemble | psychologie | du jeu parallèle au jeu coopératif ; premier meilleur ami ; réciprocité chez l'enfant ; conflits et réparations | Psychologie de la personnalité 23 |
| 7 | `07 - L adolescence bande appartenance exclusion.md` | L'adolescence : bande, appartenance, exclusion | psychologie | cerveau social à l'adolescence ; cliques et popularité ; exclusion et harcèlement entre pairs (données OMS HBSC, ministère) | Réseaux sociaux (chapitres jeunes) |
| 8 | `08 - Apres les etudes se perdre de vue.md` | Après les études : se perdre de vue | société | transitions (déménagement, premier emploi, couple) ; pourquoi on perd ses amis de jeunesse ; entretenir sans se forcer | La rencontre 13 |
| 9 | `09 - Se faire des amis a l age adulte.md` | Se faire des amis à l'âge adulte | pratique | temps nécessaire pour passer de connaissance à ami (étude de Hall) ; où rencontrer (travail, associations, sport) ; oser inviter et relancer | La rencontre 10 |
| 10 | `10 - Vieillir perdre des amis.md` | Vieillir : perdre des amis | société | amitié et grand âge ; deuil d'amis ; solitude des personnes âgées en France (baromètres associatifs) | Pour Nous 11, Maladie grave et handicap 15 |
| 11 | `11 - Qui devient ami.md` | Qui devient ami : proximité, ressemblance, personnalité | psychologie | simple exposition ; homophilie ; personnalité et amitié | Psychologie de la personnalité 21, notion Homogamie |
| 12 | `12 - Amitie et attachement.md` | Amitié et attachement | psychologie | styles d'attachement chez l'adulte et leurs effets sur les amitiés ; sécurité acquise | notions Style d'attachement, Sécurité acquise |
| 13 | `13 - Groupes codes reciprocite et limites.md` | Groupes, codes, réciprocité et limites | relation | normes de réciprocité ; dette et services ; rites et loyauté ; dire non ; les limites (être soi-même a des limites) | Pour Elle 21, Pour Lui 19 |
| 14 | `14 - Conformisme statut et hierarchies.md` | Conformisme, statut et hiérarchies | psychologie | expériences d'Asch ; normes de groupe ; prestige et dominance ; popularité | notion Hiérarchies de dominance et de prestige |
| 15 | `15 - Hommes femmes et amitie.md` | Hommes, femmes et amitié | société | amitié mixte et attirance ; amitiés masculines côte à côte ; amitiés féminines et agression relationnelle ; commérage ; ce que disent (et ne disent pas) les études sur les écarts | Pour Lui 14 et 15, Pour Elle 19 et 35, notions Côte à côte, Désert relationnel, Kinkeeping, Mankeeping |
| 16 | `16 - Genre classe age la sociologie de l amitie.md` | Genre, classe, âge : la sociologie de l'amitié | société | enquêtes de sociabilité en France (Insee, Fondation de France, Credoc) ; classe sociale et réseaux | Pour Lui 14 |
| 17 | `17 - Amitie et amour.md` | Amitié et amour : continuité et frontières | relation | amitié amoureuse ; ami devenu amant ; amitiés pendant la vie de couple ; jalousie du partenaire | L'amour, La rencontre, Pour Nous |
| 18 | `18 - Trahisons et jalousies.md` | Trahisons et jalousies | psychologie | trahison entre amis ; l'ami qui prend le ou la partenaire ; confidence répétée ; jalousie ; comparaison sociale | notion Comparaison sociale ascendante, Pour Elle 35 |
| 19 | `19 - L ami toxique et la rupture amicale.md` | L'ami toxique et la rupture amicale | relation | signaux d'une amitié nocive ; comment les amitiés se terminent ; ghosting ; pardon et réparation | Questions et communication 28 |
| 20 | `20 - Solitude retrait et isolement.md` | Solitude, retrait et isolement | psychologie | solitude et isolement ; mécanismes (rumination, hypervigilance) ; retrait choisi ou subi | Psychologie de la personnalité 13, notions Rumination, Désert relationnel, Hypervigilance |
| 21 | `21 - La valeur des gens.md` | La valeur des gens : qui est là quand ça va mal | pratique | qualité contre quantité ; soutien social ; l'ami des beaux jours et l'ami fidèle ; hiérarchiser son temps et son énergie | Pour Lui 14 |
| 22 | `22 - Amis et travail.md` | Amis et travail | travail | amitié entre collègues ; hiérarchie et limites ; quand l'ami devient le patron | Questions et communication 33, Psychologie de la personnalité 15, Les émotions 14 |
| 23 | `23 - Ecrans distance et communautes en ligne.md` | Écrans, distance et communautés en ligne | société | amitié en ligne ; maintien à distance ; réseaux sociaux : amis ou audience | Réseaux sociaux, notion Enfermement algorithmique |
| 24 | `24 - Quand la vie bouscule le reseau.md` | Quand la vie bouscule le réseau | société | neurodivergence et amitié ; migration et déracinement ; deuil et maladie | La rencontre 16, Maladie grave et handicap 15 |
| 25 | `25 - Construire ses amities.md` | Construire ses amitiés : phrases et gestes | pratique | phrases exactes (inviter, relancer, dire non, réparer, demander) ; plan sur quatre semaines ; lutter contre l'isolement (initiatives et associations vérifiées) | tous les chapitres du guide |

## Répartition en agents (Sonnet, 3 en parallèle par vague)

| Agent | Chapitres | Vague |
|---|---|---|
| A | 1 à 4 | 1 |
| B | 5 à 8 | 1 |
| C | 9 à 12 | 1 |
| D | 13 à 16 | 2 |
| E | 17 à 20 | 2 |
| F | 21 à 25 | 2 |

## État

| Étape | Statut |
|---|---|
| Structure du guide (dossier, README, enregistrement dans build.py) | fait le 28/11/2026 |
| Vague 1 (chapitres 1 à 12, agents A, B, C, Sonnet) | **fait le 28/11/2026** : 12 chapitres, 31 639 mots, environ 225 000 tokens par agent |
| Vague 2 (chapitres 13 à 25, agents D, E, F Sonnet) | **fait le 28/11/2026** : 13 chapitres, environ 34 000 mots ; total 66 400 mots |
| Consolidation (sources, 12 notions, README, 21 renvois depuis les autres guides, FULL_GUIDE_ORDER, build, liens, reformulation des phrases « je ») | **fait le 28/11/2026**, commit et push faits. Reste : contrôler les chiffres lus en résumé seulement (voir listes ci-dessous), Solitud'écoute et horaires du chat SOS Amitié |
| Schémas (un par chapitre, montrés à l'utilisateur avant intégration) | à faire |

## Comment reprendre
Lire ce fichier, vérifier `1 - Guides/L amitie/` (chapitres présents, mots), reprendre à la première étape non faite du tableau d'état. Mettre ce tableau à jour avant chaque commit.

## Bilan de la vague 1 (28/11/2026) et points à reprendre

- **Mesures** : 12 chapitres de 2 159 à 3 153 mots ; contrôles automatiques passés (aucun tiret cadratin, aucun tag « (source : ») ; coût réel environ 225 000 tokens par agent de 4 chapitres, soit environ 56 000 par chapitre.
- **Lecture limitée des sources** : PubMed, education.gouv.fr, Slate et plusieurs PDF bloquent la lecture complète ; beaucoup de sources n'ont été lues que par leur résumé ou un communiqué. À contrôler à la consolidation : DEPP 2023 (ch. 7), horaires du 3020 (ch. 7), chiffre Fondation de France (ch. 4 et 8), Anderson 1968 (ch. 5), Hartup (ch. 6).
- **Chapitre 6** : 5 liens pour 7 sous-parties, sous la règle « une source par sous-partie » : à compléter.
- **Voix du mainteneur dans le texte publié** : environ 35 phrases à la première personne (« je n'ai pas pu lire l'article complet ») dans les chapitres 3 à 12. À reformuler sans « je » à la fin de la rédaction, par un agent Haiku (tâche mécanique), pour respecter la règle « rien de mainteneur dans le contenu publié ».
- **Liens relatifs à créer** : les chapitres 3, 4 et 8 renvoient aux chapitres 17, 19 et 21, non encore écrits.
- **Témoignages trouvés** : ch. 3 (Montaigne sur La Boétie), ch. 4 (lettre de lectrice, Slate), ch. 7 (harcèlement, Sud Radio), ch. 9 (Vanessa Duchel, Noovo Moi), ch. 10 (Daniel L., L'Info durable). Aucun pour 1, 2, 5, 6, 8, 11, 12 (dit dans les chapitres).
- **Schémas suggérés** : 1 cercles (couches 5, 15, 50, 150 et paliers de Hall) ; 2 flux (contact, opioïdes, envie de se revoir) ; 3 frise (d'Aristote à l'Encyclopédie) ; 4 barres de rapports de cotes ou courbe annotée ; 5 cercles (vitrine, salle, arrière-boutique) ; 6 frise (stades de jeu de Parten) ; 7 radial ou néon (radar social) ; 8 courbe annotée qualitative ; 9 courbe annotée (seuils de Hall) ; 10 cercles (tablée qui se réduit) ; 11 isométrique (trois couches) ; 12 flux (un silence lu à travers trois verres).


## Bilan de la vague 2 (28/11/2026)

- Sources lues en résumé seulement (chapitres 13 à 25) : Clark et Mills, Bond et Smith, Gardner et Steinberg, Hall 2011 (DOI non ouvert), Dunbar 1997, Mehl 2007, Fondation de France (communiqué), Argyle et Henderson, Holt-Lunstad 2003 (communiqué), Bleske-Rechek 2012 (BPS), Crédoc « Veux-tu être mon ami ? » (91 % et 90 % via extrait), Uchino (ambivalence : auteurs à contrôler), Solitud'écoute (numéro vu via AG2R), horaires du chat SOS Amitié.
- Témoignages : ch. 13 (Slate), 15 (ELLE Belgique), 18 (Noovo Moi, Démotivateur), 19 (Slate x2), 20 (Slate), 21 (Irish Times), 22 (Welcome to the Jungle), 23 (Xbox Wire), 24 (podcast Murmures atypiques). Aucun pour 14, 16, 17, 25.
- Schémas suggérés : 13 flux (service rendu, deux voies) ; 14 courbe annotée (Asch) ; 15 néon (deux cloches qui se chevauchent) ; 16 courbe annotée (Insee, amis chaque semaine par âge) ; 17 cercles (frontière amitié/amour) ; 18 flux (compte de confiance) ; 19 frise (la porte) ; 20 radial (cercle vicieux de la solitude) ; 21 cercles (trois listes) ; 22 flux (de collègue à ami) ; 23 constellation ; 24 constellation (réseau routier) ; 25 frise (quatre semaines).
- Notions créées : Soutien social, Lien ambivalent, Isolement relationnel, Amitié amoureuse, Détournement de partenaire, Norme de réciprocité, Agression relationnelle, Conformisme, Relation parasociale, Double empathie, Effet d'écart de sympathie, Homophilie.
- Renvois ajoutés depuis 21 chapitres des guides Pour Lui, Pour Elle, Psychologie, La rencontre, Questions et communication, Maladie grave, Pour Nous, Les émotions, L'amour, Réseaux sociaux.
