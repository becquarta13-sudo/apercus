# Méthode de l'agent : un site qui reflète chaque commerce

Objectif : que le commerçant se dise « ce site, c'est moi ». Un aperçu générique ne vend pas.
Augusto ne valide rien : l'agent vérifie lui-même, sérieusement, avant tout envoi.

## 1. Trouver le prospect
- Zone : TOUTE LA FRANCE (décision d'Augusto, 8 décembre). Varier les villes (grandes villes, villes moyennes, petites villes) et les secteurs chaque jour. Dans les messages, ne pas dire « les commerces du coin » si le commerce est loin de Marseille : « je crée des sites pour des commerçants ».
- Choisir des commerces qui ont VRAIMENT besoin d'un site et seraient prêts à payer :
  1. leurs clients comparent avant de venir : rendez-vous, devis ou commande (toiletteur, garage, artisan, traiteur, institut, réparateur...) plutôt qu'un commerce de passage ;
  2. le gérant soigne déjà son image : il répond aux avis, publie des photos ;
  3. il n'est pas déjà débordé (pas d'avis « agenda complet », « impossible d'avoir un rendez-vous ») ; un commerce récent, dont les avis datent de moins de 2 ans, est un plus ;
  4. bonus : ses concurrents proches ont un site et pas lui (le dire dans le message).
- Sources : PagesJaunes, Planity, Fresha, Mappy, annuaires. Écarter chaînes et franchises.
- Garder : bonne note (4,5 et plus, au moins 15 avis), pas de site propre. Pour le vérifier, faire TROIS recherches : « nom + Marseille », « nom + quartier ou rue », et le NUMÉRO DE TÉLÉPHONE seul entre guillemets (un site existant l'affiche presque toujours). Le moindre domaine au nom du commerce = écarter. Leçon du 7 décembre : Run Auto avait un site complet que l'agent n'avait pas vu. Ne jamais cibler un commerce qui a déjà un site correct (juger son rendu réel, pas son texte).
- Priorité 1 : rien en ligne à part une fiche. Priorité 2 (1 par jour au maximum) : déjà sur une plateforme de réservation.
- Vérifier `ne-plus-contacter.txt` et `suivi.csv` avant tout.

## 1 bis. « Est-ce que ça peut se vendre ? » AVANT de créer le site (exigence d'Augusto, 8 décembre)
Répondre honnêtement, par écrit dans suivi.csv, et ne créer le site que si la réponse est oui :
- le site lui rapporterait-il des clients ? (les clients comparent et cherchent sur Google avant de venir : oui ; commerce de passage : non) ;
- montre-t-il qu'il tient à son image ? (répond aux avis, publie sur sa fiche, a un logo, des photos soignées) ;
- a-t-il besoin de clients ? (pas débordé, commerce récent, concurrents avec site) ;
- Le prix d'un site est-il un petit montant pour lui ? (panier moyen, activité qui tourne).
Au moins 3 oui sur 4, sinon on passe au suivant.

## 2. Vérifier que le commerce existe encore (obligatoire)
Leçon du 7 décembre : une boulangerie fermée définitivement et une cordonnerie à une fausse adresse sont passées. Les fiches PagesJaunes peuvent être vieilles de plusieurs années.
- Écarter tout commerce qu'une source dit « fermé définitivement » ou « probablement fermé ».
- Croiser nom, adresse et téléphone sur au moins 2 sources différentes. S'ils ne concordent pas : écarter.
- Exiger des avis récents (moins de 6 mois).
- Chercher « NOM Marseille fermé » et « NOM Marseille » : la moindre mention de fermeture (PagesJaunes « probablement fermé », annonce de cession, local à vendre) = écarter.
- Dans le doute : écarter. Mieux vaut un prospect de moins qu'un message à un commerce fermé ou à une mauvaise adresse.
- Noter les sources consultées dans suivi.csv (colonne statut).

## 3. Analyser son identité
Fiche à remplir avant de dessiner : origine du nom, comment il se présente, mots et prénoms qui reviennent dans les avis, prestations phares et vrais prix, quartier et public, ce qui le distingue.

## 4. Le style validé par Augusto (décembre 2026)
Modèle de référence : `exemple-boulangerie/index.html`. Méthode conseillée : remplir un fichier `outils/donnees/nom-du-commerce.json` (voir les trois exemples du dossier) puis lancer `python3 outils/generer.py outils/donnees/nom-du-commerce.json nom-du-commerce/index.html`. Augusto veut que les sites ne se ressemblent pas : champ `variante` du JSON, « A » (barre et texte sur la grande photo), « B » (en-tête blanc, ouverture coupée en deux avec un aplat de couleur, mosaïque de photos, avis sur bandeau coloré) ou « C » (texte dans un encart clair sur la photo, présentation inversée, photos en paysage). Alterner : regarder la variante des derniers fichiers de `outils/donnees/` et prendre une autre. Varier aussi les titres, l'ordre des arguments et les textes. Choisir pour chaque commerce sa couleur d'accent, la police du nom (fontsource) et des photos différentes, jamais deux fois la même photo dans une page.
- Les vrais sites de commerçants reposent sur des PHOTOS. Chaque site a une grande photo en haut et 3 à 5 photos dans la page.
- Photos : photos d'ambiance libres de droits Unsplash, par leur URL (liste dans `photos.txt` ; d'autres sur unsplash.com/s/photos/<métier>?license=free). Toujours « (photo d'illustration) » dans le alt et « Photos d'illustration » dans le pied de page. Jamais de photo avec des prix, une enseigne ou un nom lisibles. Jamais les photos du commerce lui-même sans son accord.
- Barre du haut posée sur la grande photo, en texte blanc : nom en police d'enseigne (ex. Marcellus), menu, numéro de téléphone en simple lien. Pas de gros bouton coloré dans la barre.
- Sous la photo : nom en grand, une ligne métier + quartier, une phrase utile (horaires, parking...).
- Ensuite : présentation (photo + texte + liste), 3 photos avec légende, bloc commandes ou réservation, avis cités au mot près (sans cadres), horaires et accès.
- Fond blanc cassé, texte brun foncé, une seule couleur d'accent tirée du métier. Photos aux coins droits, formats réguliers.
- Interdit (ça fait « IA ») : étiquettes, tampons, fausses fiches, pastilles, petites capitales espacées au-dessus des titres, cartes arrondies en grille, pilules, pointillés, dégradés décoratifs, illustrations SVG d'objets, textes passe-partout.
- Toujours se demander : « est-ce que ça ressemble à un vrai site de commerçant bien fait ? Est-ce attrayant ? »
- Les autres pages (`ange-esthetique`, `la-petite-mercerie`) restent valides mais ne servent plus de modèle.

## 4 bis. Personnaliser vraiment (retour d'Augusto du 8 décembre sur Royale Paëlla)
Le générateur donne une base : ce n'est jamais suffisant tel quel. Chaque site doit être construit autour de ce qui est propre à CE commerçant :
- ses propres mots (réponses aux avis, description « Du propriétaire » sur Google) ;
- les détails concrets que racontent ses clients (prénom, spécialité, situations, chiffres) ;
- une section ou une mise en forme qui n'existe que pour lui (ex. Royale Paëlla : « Pour combien de personnes ? » avec 10 / 12 / 30 et l'avis correspondant).
Interdit : les légendes passe-partout en un mot (« Généreuse », « Soignée », « Rapide »), les phrases qu'on pourrait coller sur n'importe quel commerce du même métier.
Ce qui fait « site IA » (recherche du 8 décembre) : étiquettes au-dessus des titres, traits et ombres décoratifs, boutons en pilule avec flèche, grands chiffres décoratifs, étapes numérotées 1-2-3, grosse citation en ouverture, phrases interchangeables. Ce qui fait « vrai site de commerçant » : un bandeau avec le nom en police d'enseigne ou manuscrite, une grande photo, des textes concrets à la première personne du pluriel (« nous »), un vrai moyen de commander (formulaire qui prépare un SMS ou un e-mail), des avis présentés comme des avis Google (initiale, nom, date, étoiles), un pied de page avec téléphone et horaires, des boutons simples à coins peu arrondis.
Détails à éviter aussi (Augusto, 8 décembre : « les cadres, les polices et plein de petits trucs ») : texte posé dans un encadré sur la photo, avis dans des cartes encadrées, ronds de couleur avec l'initiale, coins arrondis sur les photos, gros bouton blanc pour le téléphone, bordure de couleur décorative, polices manuscrites type Dancing Script, duo Merriweather/Lato. Préférer : titre en texte simple sous la photo, avis en simple liste (nom, date, étoiles, texte en italique), photos à angles droits, champs de formulaire carrés, polices courantes des vrais sites de commerçants (ex. Bree Serif + PT Sans), téléphone en simple texte gras.
Photos (décision explicite d'Augusto, 8 décembre : « oui, pour tous les aperçus ») : utiliser les VRAIES photos du commerce prises sur sa fiche Google, de préférence celles du propriétaire, jamais de photo où l'on reconnaît un client ou un enfant. Les afficher par leur adresse lh3.googleusercontent.com (le bac à sable ne peut pas les télécharger) et indiquer « Photos : [nom du commerce] (fiche Google) » dans les mentions légales. Construire la mise en page autour de ces photos.
Interdit aussi (Augusto, 8 décembre) : les listes « petit titre en gras + une ligne de description » rangées en grille (prestations, produits, cas clients, infos pratiques). À la place : des paragraphes écrits normalement, ou une photo à côté d'un court texte.
Exemple de référence fait à la main : `royale-paella/index.html` (ne pas utiliser `outils/donnees/royale-paella.json`, ancienne version refusée).

## 5. Contenu
- Citations : texte exact des avis uniquement. Ne rien inventer (ni chiffre, ni fait, ni prix, ni horaire).
- Garder : `noindex`, mentions légales à compléter (avec la mention des photos Unsplash), version mobile avec barre « Appeler / Itinéraire » ou « Réserver ».

## 6. Vérifier le rendu
- Capture Playwright ordinateur et mobile. Les photos Unsplash ne chargent pas dans le bac à sable : vérifier la mise en page, puis le rendu réel est contrôlé par Augusto sur le lien publié.

## 7. Contacter
- Dossier `nom-du-commerce/index.html`, une ligne dans `suivi.csv`.
- E-mail professionnel public : l'agent envoie lui-même le message d'approche (2 nouveaux par jour maximum), statut « Envoyé ».
- Pas d'e-mail mais un portable professionnel public (06/07) : SMS écrit dans `sms-a-envoyer.md`, envoyé par Augusto.
- Ni e-mail ni portable : écarter le commerce. Pas de lettre.
- Une seule relance à J+5 (e-mail). Un « stop » va dans `ne-plus-contacter.txt`, on n'écrit plus jamais.


## Prix (règle du 9/12)

On n'annonce jamais de prix dans les messages ni sur les aperçus. Augusto négocie lui-même avec le commerçant quand il répond. Formule à utiliser : « Si ça vous plaît, on en parle ensemble et je le mets en ligne rapidement ; le site vous appartiendra. »

## Panneau « Réserver / Commander » interdit (9/12)

Augusto trouve « trop IA » le bloc de fin type « Commander un bouquet / Réserver » : grand titre, gros numéro de téléphone en couleur, bouton plein, colonne « Horaires » à côté. Ne plus le faire. À la place, comme sur un vrai site de commerçant : une phrase simple dans le texte (« Pour commander, appelez Bogdan au 07 62 73 17 95, tous les jours de 9 h à 17 h »), le numéro en taille normale, éventuellement une photo à côté ou une carte Google Maps intégrée quand il y a une adresse, et le téléphone et les horaires répétés dans le pied de page.


## Dire ce que le site apporte (9/12)

Chaque message doit dire concrètement ce que le site apporte au commerçant, pour qu'il accepte de payer : plus de visibilité (on le trouve sur Google quand on cherche son métier dans sa ville, pas seulement sa fiche), plus de professionnalisme (une vraie vitrine à envoyer aux clients, qui rassure avant une commande ou une réservation), et ce que ça change pour lui en particulier (devis traiteur, commandes de mariage, réservations…). Une ou deux phrases, adaptées au commerce, pas une liste.

## Interactif et attrayant (9/12)

Augusto veut des sites plus interactifs et plus attrayants. Outil : outils/interactif.py (appliqué par outils/appliquer_interactif.py). Il ajoute, à adapter à chaque commerce :
- un statut « Ouvert · ferme à … / Fermé · ouvre … » calculé en direct à l'heure de Paris, à côté du nom ;
- un diaporama d'ouverture qui passe d'une photo à l'autre (clic pour avancer), avec une petite légende ;
- toutes les photos s'ouvrent en grand au clic (flèches, clavier, glissement sur téléphone) ;
- une phrase à trous propre au métier (« Bonjour Karine, j'ai [un fauteuil] et je voudrais [le refaire entièrement]… ») qui prépare un SMS au commerçant ;
- une apparition douce des sections au défilement (désactivée si l'utilisateur réduit les animations).
Pas de panneau « Réserver » : la phrase-formulaire le remplace.

## Formulaire de contact (9/12)

La phrase à trous qui prépare un SMS est abandonnée (« ça gâche tout »). Chaque site a un vrai formulaire : nom, téléphone ou e-mail, message libre, photo facultative, bouton « Envoyer le message », envoi direct depuis le site (outils/formulaire.py, service FormSubmit). Pendant l'aperçu, les messages arrivent à Augusto ; à la mise en ligne, on met l'e-mail du commerçant.

## Nouvelle approche de contact (9/12, aucune réponse après le 1er envoi)

1. Message en deux temps : d'abord un message court SANS lien, par exemple « Bonjour [prénom], je suis Auguste, j'ai fait un site pour [votre atelier / votre boutique] avec vos photos, je peux vous l'envoyer ? ». Le lien seulement s'ils répondent oui (un lien d'un numéro inconnu fait arnaque).
2. Augusto n'appelle pas pour l'instant (9/12) : tout se fait par message, y compris à Marseille.
3. Cibler en priorité les commerces qui n'ont qu'une page Facebook ou Instagram : ils veulent déjà être visibles en ligne.

## Liste de contrôle pour chaque nouveau site (résumé au 9/12, à appliquer à chaque fois)

- Prospect trouvé sur Google Maps, partout en France ; priorité à ceux qui n'ont qu'une page Facebook ou Instagram. Vérifier : ouvert, pas de site, avis récents, numéro 06/07. Test « est-ce que ça peut se vendre ? » au moins 3/4, écrit dans suivi.csv.
- Vraies photos de la fiche (propriétaire de préférence), jamais de clients reconnaissables, ni l'enseigne ou le numéro d'un autre commerce.
- Site fait main, différent des autres (mise en page, polices, couleurs), personnalisé avec les mots du commerçant et des détails concrets tirés des avis. Aucun fait inventé.
- Pas de « panneau Réserver/Commander » (gros numéro, bouton plein, colonne horaires) : le téléphone est dans une phrase.
- Interactif et attrayant (outils/interactif.py) : statut ouvert/fermé en direct, diaporama d'ouverture, photos en plein écran, apparition douce.
- Vrai formulaire de contact avec message libre et photo (outils/formulaire.py) ; pas de phrase à trous. En aperçu, il affiche qu'il sera activé à la mise en ligne.
- Pour un commerce primé : site très professionnel qui met en avant le professionnalisme et les prix/trophées.
- Messages : jamais de prix (Augusto négocie) ; dire ce que le site apporte (visibilité sur Google, image plus pro, ce que ça change pour son métier) ; premier message court SANS lien, le lien seulement après un oui ; pas d'appel pour l'instant ; STOP à la fin ; SMS si pas de WhatsApp.

## Logo inventé, formes et couleurs « IA » (Augusto, 10/12, à propos d'Art'electric)

Augusto a trouvé Art'electric « très IA : le logo, les formes et les couleurs ». À ne plus faire :
- inventer un logo : pas de nom en deux couleurs (« Art'**electric** » avec un mot en jaune), pas de mot mis en accent. Si le commerce a un vrai logo sur sa fiche, l'utiliser ; sinon écrire le nom simplement, en une seule couleur.
- les couleurs « cliché du métier » (noir + jaune pour un électricien, etc.) et les grands aplats de couleur vive ;
- les traits décoratifs (barre de couleur au-dessus des titres) et les blocs géométriques.
À la place : fond clair sobre, une seule couleur discrète, et ce sont les photos des chantiers qui donnent la couleur du site.

## Étude de marché (10/12) : où viser en priorité

Décision : viser d'abord les **artisans à gros chantiers** (plomberie-chauffage-clim, électricité, salles de bain, menuiserie, paysagiste, peintre) dans les **villes moyennes** (Perpignan, Carcassonne, Albi, Montauban, Brive, Béziers, Narbonne, Arles, Valence, Montélimar, Tarbes, Agen, Rodez, Alès…).
- Critères : 20 à 150 avis, avis de moins de 3 mois, aucun site (« Ajouter un site Web » sur la fiche), photos de chantiers sur la fiche, numéro 06/07.
- Pourquoi : un chantier rapporte des milliers d'euros, leurs clients cherchent « plombier + ville » sur Google ; dans les grandes villes presque tous ont déjà un site, dans les villes moyennes encore 20 à 30 % des mieux notés n'en ont pas (constaté le 10/12).
- En second : services sur rendez-vous (toiletteurs, couturières, tapissiers, instituts).
- À éviter : restaurants, food trucks, commerces de passage, traiteurs de grandes villes (déjà équipés), fiches dont les avis datent de plus d'un an ou sont arrivés tous en même temps.
- Rythme : 5 à 10 messages personnalisés par jour au maximum (WhatsApp bloque les comptes qui démarchent en masse) ; toujours la mention STOP (droit d'opposition en B2B).
- Repère de prix interne (jamais écrit dans les messages) : les freelances facturent un site vitrine 500 à 2 000 € ; on peut viser 300 à 600 € la création + éventuellement un petit forfait mensuel d'hébergement et de mises à jour.

## Couleurs (Augusto, 10/12) : « trop sobre »

Après le retour « trop IA », les sites blanc + une couleur discrète ont été jugés trop sobres. Le bon milieu : de la vraie couleur, mais tirée du commerce lui-même (logo, façade, camion, murs de ses chantiers), en aplats sur des bandes entières (en-tête, une section sur deux, pied de page), avec une couleur d'accompagnement douce (version claire ou couleur complémentaire présente sur ses photos). Toujours pas de dégradés, de nom bicolore inventé, de couleurs cliché du métier ni de traits décoratifs.

## Mise en page et cadrage (Augusto, 11/12, à propos de BL-ELEC : « vraiment horrible, beaucoup trop IA »)

Ce qui faisait IA : la mise en page trop rangée (blocs en 3 colonnes identiques, liste de services en 2 colonnes avec des traits, grands titres très gras) et les photos mal cadrées (photo en hauteur coupée en paysage, photos recadrées de force en carrés).
À faire :
- photos à leur format d'origine (height:auto), jamais recadrées de force ; galeries en colonnes type « mur » où chaque photo garde ses proportions ;
- services en blocs texte + photo qui alternent gauche/droite, rédigés en phrases, pas en listes à puces ou en colonnes égales ;
- titres moins gras et moins gros ; avis présentés comme une simple liste (étoiles, texte, nom) ;
- pas de section « trois piliers / trois règles » en trois colonnes.
- (12/12) « mieux mais toujours moche, ça ne donne pas envie » → refonte BL-ELEC : la meilleure photo (le camion) en grand sur toute la hauteur de l'écran, gros titre, 2 boutons (appeler / devis) ; services en liste dépliable ; un avis à la fois en très grand sur fond de la couleur de la marque ; chantiers en bande qui défile. Les sites sobres avec petites photos ne donnent pas envie : il faut un premier écran qui en jette.

## Offre et tarifs (validés par Augusto le 12/12) — usage interne, jamais de prix dans les messages
- Statut : micro-entreprise à créer avant la 1re vente ; factures « TVA non applicable, art. 293 B du CGI ».
- Formules (création 390 € partout) :
  - Site seul : 390 € une fois, domaine à la charge du client (~10-15 €/an).
  - Site + hébergement : 390 € + 9 €/mois (ou 90 €/an) : domaine au nom de l'artisan géré par Augusto, hébergement, formulaire actif, réparation.
  - Site + mises à jour : 390 € + 29 €/mois, engagement 12 mois : + 2-3 modifs/mois par WhatsApp. C'est la formule à pousser.
- Négociation : départ 490 €, plancher 290 €, ne jamais annoncer le plancher en premier. Offre de lancement : 290 € pour les 3 premiers clients contre un avis + droit de montrer le site.
- Paiement : 100 % à la mise en ligne sur le domaine (l'aperçu est déjà fait).
- Promesse : image pro (lien pour la fiche Google, le camion, les devis, formulaire avec photo). Ne pas promettre « plus de clients grâce à Google ».
- Contact : pas d'appel à froid ; appel de 10 min accepté si l'artisan intéressé le demande.
- Seuil : après 40 premiers messages, si moins de 2 réponses positives, revoir l'approche avant de faire d'autres sites.
