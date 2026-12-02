"""Édition du 2 décembre 2026 : 40 questions, sondages 2020–2026.
Les points reprennent les pourcentages publiés, sans normalisation.
Six réponses retenues par manche ; les éventuels ex æquo à la limite sont documentés.
Les intitulés courts et synonymes sont adaptés au format du jeu.
"""
BANK_VERSION = "2026-12-02-v6"

def board(question, source, rows):
    if len(rows) != 6:
        raise ValueError("Six réponses exactement par manche")
    if len(set(label.casefold() for label, _, _ in rows)) != 6:
        raise ValueError("Les six réponses doivent être différentes")
    if any(len(label.split()) != 1 for label, _, _ in rows):
        raise ValueError("Réponses en un mot")
    if any(type(points) is not int or not 1 <= points <= 100 for _,points,_ in rows):
        raise ValueError("Les points doivent être des pourcentages")
    if any(rows[i][1] < rows[i+1][1] for i in range(5)):
        raise ValueError("Classement décroissant obligatoire")
    return dict(question=question,source=source,rows=rows)

six_boards = [
    board("Que font le plus souvent les Français lorsqu’ils séjournent au bord de la mer ?", ("Ipsos / CNDP · novembre 2023 · personnes qui vont à la mer · p. 51", "https://www.debatpublic.fr/sites/default/files/2023-12/Resultats-enquete-IPSOS-Les-Francais-et-la-mer-Version-longue.pdf#page=51"), [
        ("Promenade", 74, "balade|marcher|se promener|promenade sur la plage"),
        ("Baignade", 55, "nager|se baigner|natation"),
        ("Repos", 53, "bronzer|bronzage|farniente|se reposer"),
        ("Gastronomie", 35, "manger des fruits de mer|fruits de mer|poisson|manger du poisson"),
        ("Pêche", 9, "pecher|pêcher"),
        ("Nautisme", 7, "sports nautiques|sport nautique|plaisance|voile|jet ski|kayak"),
    ]),
    board("Quel cadeau de Noël ferait le plus plaisir aux Français ?", ("YouGov / Femina · novembre 2020 · 1 002 adultes", "https://www.femina.fr/article/quel-est-le-cadeau-de-noel-qui-plairait-le-plus-aux-francais"), [
        ("Argent", 29, "cash|billets|especes|espèces"),
        ("Voyage", 25, "vacances|sejour|séjour"),
        ("Parfum", 22, "parfums|eau de toilette"),
        ("High-tech", 21, "produit high tech|technologie|electronique|smartphone|telephone"),
        ("Carte-cadeau", 19, "bon cadeau|cheque cadeau|chèque cadeau|carte cadeau"),
        ("Vêtement", 16, "vetements|habits|habit|pull|tee shirt"),
    ]),
    board("Quels sont les parfums de glace préférés des Français ?", ("YouGov · juillet 2021 · 1 021 adultes", "https://yougov.com/fr-fr/articles/37025-les-francais-et-les-glaces"), [
        ("Vanille", 15, "glace vanille"),
        ("Chocolat", 12, "choco|glace chocolat"),
        ("Caramel", 9, "caramel beurre sale|caramel sale"),
        ("Pistache", 7, "pistaches"),
        ("Café", 7, "cafe|moka"),
        ("Citron", 5, "sorbet citron"),
    ]),
    board("Quels sports intéressent le plus les Français ?", ("Sociovision / Amaury Médias · 2023 · 1 500 personnes · rapport Afdas p. 184 · 6 réponses retenues, athlétisme ex æquo à 25 %", "https://observatoires.afdas.com/sites/default/files/document-ressource/Rapport%20prospectif%20intersectoriel%20Horizon%202035%20Sociovision%20Afdas.pdf#page=184"), [
        ("Football", 42, "foot|soccer"),
        ("Rugby", 37, "rugby a quinze"),
        ("Tennis", 32, "tennis sur gazon"),
        ("Vélo", 28, "cyclisme|vtt|bicyclette"),
        ("Natation", 27, "nage|nager"),
        ("Randonnée", 25, "rando|trek|marche"),
    ]),
    board("Quand leur valise est pleine, quels objets les Français regrettent-ils le plus de laisser à la maison ?", ("OpinionWay / Amazon · juin 2025 · 1 018 personnes · p. 27 · sport et matériel de plage ex æquo à 12 %, sport retenu", "https://www.opinion-way.com/wp-content/uploads/2025/07/OpinionWay-pour-Amazon-Les-Francais-et-leurs-bagages-pour-lete-Juin-2025.pdf#page=27"), [
        ("Vêtements", 32, "habits|pull|vetement de pluie|pulls"),
        ("Chaussures", 24, "baskets|sandales|tongs|chaussure"),
        ("Livres", 22, "livre|magazine|magazines|bouquin"),
        ("Accessoires", 14, "accessoires de mode|chapeau|bijoux|sac a main"),
        ("Électronique", 13, "appareils electroniques|ordinateur|tablette|chargeur|chargeurs"),
        ("Sport", 12, "equipement sportif|palmes|raquettes|masque de plongee"),
    ]),
    board("Quelles tâches ménagères les Français préfèrent-ils faire ?", ("Poll&Roll / Briochin · janvier 2024 · 800 adultes · p. 14", "https://e-publication.adocom-digital.fr/Harris-Briochin/2024/DP%20BRIOCHIN_Conf%20de%20presse_2fev24_val.pdf#page=14"), [
        ("Aspirateur", 22, "aspirer|passer aspirateur"),
        ("Rangement", 22, "ranger|mettre en ordre"),
        ("Linge", 17, "lessive|laver le linge|repasser|repassage"),
        ("Vaisselle", 11, "laver la vaisselle|faire la vaisselle"),
        ("Cuisine", 7, "nettoyer la cuisine|laver la cuisine"),
        ("Sols", 7, "nettoyer les sols|laver le sol|serpilliere|serpillere"),
    ]),
    board("Si une aide ménagère leur libérait deux à trois heures par semaine, que feraient les Français interrogés ?", ("Domaliance · septembre 2026 · enquête auprès de 3 102 personnes", "https://www.espacedatapresse.com/fil_datapresse/consultation_cp.jsp?idcp=2909917"), [
        ("Proches", 30, "famille|amis|enfants|passer du temps en famille"),
        ("Repos", 20, "dormir|se reposer|ne rien faire|sieste"),
        ("Sport", 14, "prendre soin de soi|faire du sport|fitness"),
        ("Corvées", 14, "taches domestiques|administratif|paperasse|menage"),
        ("Loisirs", 10, "passions|hobby|activites de loisirs"),
        ("Sorties", 5, "sortir|faire des sorties"),
    ]),
    board("À quels jeux de société ou de construction les joueurs français ont-ils le plus joué ?", ("Kantar Media TGI France 2026R1 · base : joueurs des 12 derniers mois · p. 29", "https://www.veillemag.com/attachment/2872346/#page=29"), [
        ("Uno", 39, "jeu uno"),
        ("Monopoly", 34, "monopoli"),
        ("Scrabble", 29, "jeu scrabble"),
        ("1000-Bornes", 28, "1000 bornes|mille bornes|1000borne|1000 bornes jeu"),
        ("Skyjo", 25, "sky jo"),
        ("Lego", 21, "legos|jeu de construction lego"),
    ]),
    board("Qu’ont déjà fait les propriétaires français pour faire plaisir ou s’occuper de leur animal ?", ("CRÉDOC / SAF · mars 2026 · 1 440 propriétaires · p. 12 · travail retenu parmi les ex æquo à 7 %", "https://saf.fr/wp-content/uploads/2026/04/20260424_SAF_CREDOC_obseques_animaliers-presentation.pdf#page=12"), [
        ("Jouets", 42, "jouet|jeux|acheter des jouets|jeux de stimulation"),
        ("Cadeaux", 34, "cadeau|cadeau de noel|offrir un cadeau"),
        ("Compagnie", 21, "pet sitter|garde|faire garder|tenir compagnie|dog sitter"),
        ("Toilettage", 18, "toiletteur|toiletter|faire toiletter"),
        ("Vêtements", 10, "habit|habits|accessoires de mode|manteau"),
        ("Travail", 7, "bureau|emmener au travail"),
    ]),
    board("Quels critères comptent le plus pour les Français quand ils choisissent un restaurant ?", ("Ipsos bva · mars 2026 · 1 000 adultes · p. 16", "https://www.ipsos.com/sites/default/files/ct/news/documents/2026-03/Enqu%C3%AAte%20Ipsos%20bva%20les%20Fran%C3%A7ais%20et%20la%20gastronomie%202026.pdf#page=16"), [
        ("Qualité-prix", 74, "rapport qualite prix|prix|tarif|budget|rapport prix qualite"),
        ("Saveurs", 67, "qualite culinaire|qualite des plats|gout|cuisine|qualite des produits"),
        ("Service", 41, "accueil|personnel|serveur|amabilite"),
        ("Ambiance", 36, "cadre|decoration|atmosphere"),
        ("Proximité", 30, "distance|localisation|proche|emplacement"),
        ("Écologie", 8, "environnement|circuits courts|zero dechet|ecologique"),
    ]),
    board("Quels réseaux sociaux les Français consultent-ils le plus chaque jour ?", ("Sociovision · Observatoire France 2025 · 2 200 personnes âgées de 15 à 74 ans · p. 225", "https://observatoires.afdas.com/sites/default/files/document-ressource/Rapport%20prospectif%20intersectoriel%20Horizon%202035%20Sociovision%20Afdas.pdf#page=225"), [
        ("Facebook", 58, "fb"),
        ("Instagram", 42, "insta|ig"),
        ("YouTube", 32, "you tube|yt"),
        ("Snapchat", 25, "snap"),
        ("TikTok", 23, "tik tok|tiktok"),
        ("X", 11, "twitter|x twitter"),
    ]),
    board("Quels plats régionaux les vacanciers français voudraient-ils absolument goûter en France ?", ("Ifop / Airbnb · 2025 · vacanciers en France · réponses spontanées · p. 17", "https://news.airbnb.com/wp-content/uploads/sites/4/2025/10/121821-Les-Francais-et-le-tourisme-gastronomique-Presentation-pour-publication.pdf#page=17"), [
        ("Cassoulet", 14, "cassoulet toulousain"),
        ("Choucroute", 14, "choucroute garnie|choucroute alsacienne"),
        ("Bouillabaisse", 10, "bouillabaisse marseillaise"),
        ("Aligot", 7, "aligot de aubrac"),
        ("Galette", 7, "galettes|galette bretonne|galette de sarrasin"),
        ("Fondue", 6, "fondue savoyarde|fondue au fromage"),
    ]),
    board("Quelles tâches du quotidien les Français interrogés refusent-ils le plus de déléguer, même s’ils en ont les moyens ?", ("Domaliance · septembre 2026 · enquête auprès de 3 102 personnes", "https://www.espacedatapresse.com/fil_datapresse/consultation_cp.jsp?idcp=2909917"), [
        ("Cuisine", 13, "cuisiner|preparer les repas|faire a manger"),
        ("Budget", 13, "administratif|gerer le budget|comptes|papiers"),
        ("Courses", 11, "faire les courses|achats alimentaires"),
        ("Coucher", 10, "coucher les enfants|histoire du soir|calins"),
        ("Ménage", 10, "nettoyer|faire le menage|nettoyage"),
        ("Devoirs", 9, "suivi scolaire|aider aux devoirs"),
    ]),
    board("Quels chefs cuisiniers les Français ayant un avis préfèrent-ils ?", ("Ipsos bva · mars 2026 · 765 répondants ayant un avis · p. 8", "https://www.ipsos.com/sites/default/files/ct/news/documents/2026-03/Enqu%C3%AAte%20Ipsos%20bva%20les%20Fran%C3%A7ais%20et%20la%20gastronomie%202026.pdf#page=8"), [
        ("Etchebest", 47, "philippe etchebest|chef etchebest"),
        ("Lignac", 46, "cyril lignac|chef lignac"),
        ("Ducasse", 27, "alain ducasse|chef ducasse"),
        ("Marx", 19, "thierry marx|chef marx"),
        ("Pic", 16, "anne sophie pic|anne-sophie pic"),
        ("Darroze", 15, "helene darroze|hélène darroze"),
    ]),
]

# Questions supplémentaires : les indices des anciennes manches restent inchangés.
six_boards.extend([
    board("Quels sujets provoquent le plus de disputes dans les couples ?", ("A2Micile / BuzzPress · octobre 2026 · 2 817 répondants ayant vécu en couple · trois réponses maximum", "https://www.espacedatapresse.com/fil_datapresse/consultation_cp.jsp?idcp=2910594"), [
        ("Ménage", 49, "rangement|corvees|taches menageres|repartition des taches"),
        ("Argent", 47, "budget|depenses|finances"),
        ("Enfants", 33, "education|education des enfants"),
        ("Temps", 27, "manque de temps|temps passe ensemble"),
        ("Écrans", 25, "telephone|portable|reseaux sociaux|ecran"),
        ("Jalousie", 22, "fidelite|infidelite|confiance"),
    ]),
    board("À part leur besoin naturel, que font les Français aux toilettes ?", ("OpinionWay / La Compagnie des Déboucheurs · septembre 2023 · 1 026 adultes · p. 9", "https://www.opinion-way.com/wp-content/uploads/2025/01/OpinionWay-pour-La-Compagnie-des-Deboucheurs-Les-Francais-et-les-toilettes-Septembre-2023.pdf#page=9"), [
        ("Penser", 41, "rever|penser a tout et a rien|songer"),
        ("Internet", 27, "surfer|naviguer sur internet|web"),
        ("Lire", 20, "lecture|livre|journal|magazine"),
        ("Messages", 19, "sms|mail|mails|repondre aux messages"),
        ("Réseaux-sociaux", 17, "reseaux sociaux|tiktok|instagram|facebook|scroller"),
        ("Planifier", 14, "programme de la journee|organiser sa journee|preparer sa journee"),
    ]),
    board("À part dormir, quelles activités les Français pratiquent-ils dans leur lit ?", ("OpinionWay / Parlons Literie · février 2026 · 1 035 adultes · proches retenus à égalité avec travail (10 %)", "https://parlonsliterie.com/etudes/les-francais-et-leur-lit/"), [
        ("Lecture", 51, "lire|livre|bouquin"),
        ("Séries", 43, "films|film|serie|television|netflix"),
        ("Réseaux-sociaux", 40, "reseaux sociaux|facebook|tiktok|instagram"),
        ("Appels", 25, "telephoner|telephone|appeler"),
        ("Animaux", 18, "animal|chien|chat|dormir avec son animal"),
        ("Proches", 10, "famille|amis|enfants|passer du temps avec ses proches"),
    ]),
    board("Quelles activités les Franciliens souhaitaient-ils faire pendant leurs vacances d’été 2024 ?", ("Enquête Salon Mondial du tourisme · 2024 · vacanciers franciliens", "https://www.infotravel.fr/actualites/enquete-les-vacances-des-franciliens-en-2024/"), [
        ("Culture", 51, "activites culturelles|visite culturelle|musee|musees"),
        ("Gastronomie", 49, "manger|cuisine locale|gastronomie locale"),
        ("Nature", 34, "observer la nature|observation de la nature"),
        ("Randonnée", 32, "rando|marcher"),
        ("Plage", 32, "aller a la plage|bord de mer"),
        ("Parcs", 31, "parc national|reserve naturelle|parcs nationaux"),
    ]),
    board("Quelles pâtisseries les Français préfèrent-ils ?", ("OpinionWay / Salon de la Pâtisserie · mai 2023 · 1 024 adultes · p. 10 · total des citations", "https://www.opinion-way.com/wp-content/uploads/2025/01/OpinionWay-pour-le-Salon-de-la-patisserie-Les-Francais-et-la-patisserie-Mai-2023.pdf#page=10"), [
        ("Tarte", 40, "tarte aux fruits|tarte aux pommes|tarte au citron|tarte aux fraises"),
        ("Fraisier", 40, "fraisiers"),
        ("Éclair", 36, "religieuse|eclairs|religieuses"),
        ("Mille-feuille", 31, "mille feuille|millefeuille"),
        ("Flan", 30, "flan patissier|flan parisien"),
        ("Paris-Brest", 30, "paris brest"),
    ]),
    board("Que prennent généralement les Français qui mangent un petit-déjeuner ?", ("Odoxa / Ferrero · septembre 2023 · personnes prenant un petit-déjeuner · p. 16", "https://www.odoxa.fr/wp-content/uploads/2023/09/Odoxa-pour-Ferrero-Les-Francais-et-le-petit-dejeuner.pdf#page=16"), [
        ("Boisson-chaude", 74, "cafe|the|chocolat chaud|boisson chaude"),
        ("Tartines", 62, "pain|baguette|brioche|tartine"),
        ("Laitage", 39, "produit laitier|lait|yaourt|fromage blanc"),
        ("Jus", 32, "jus de fruit|jus de fruits|jus orange"),
        ("Viennoiseries", 24, "viennoiserie|croissant|pain au chocolat|chocolatine"),
        ("Fruits", 22, "fruit|fruit frais|fruits secs"),
    ]),
    board("Quels plats salés les Français mangent-ils habituellement à l’extérieur ou en livraison ?", ("Speak Snacking 2025 / Strateg’eat · 2025 · p. 30", "https://www.snackshow.com/content/dam/sitebuilder/ref/sandwich-and-parizza/pdf/2025/Speak-Snacking-2025.pdf.coredownload.425688328.pdf#page=30"), [
        ("Pizza", 46, "pizzas"),
        ("Burger", 31, "hamburger|cheeseburger|burgers"),
        ("Sandwich", 28, "sandwichs|sandwiches"),
        ("Traditionnel", 27, "plat traditionnel|plats traditionnels"),
        ("Kebab", 24, "kebabs|grec"),
        ("Salade", 23, "salades|salade composee"),
    ]),
    board("Quels encas sucrés les Français consomment-ils habituellement à l’extérieur ou en livraison ?", ("Speak Snacking 2025 / Strateg’eat · 2025 · p. 32 · hors aucun en particulier", "https://www.snackshow.com/content/dam/sitebuilder/ref/sandwich-and-parizza/pdf/2025/Speak-Snacking-2025.pdf.coredownload.425688328.pdf#page=32"), [
        ("Chocolatine", 33, "pain au chocolat|pains au chocolat|chocolatines"),
        ("Croissant", 31, "croissants"),
        ("Crêpe", 22, "crepes"),
        ("Cookie", 21, "cookies"),
        ("Fruit", 21, "fruits"),
        ("Flan", 21, "flan patissier"),
    ]),
])


# Réserve supplémentaire : 18 questions, sans modifier les indices existants.
six_boards.extend([
    board("Quels genres de films les Français préfèrent-ils ?", ("Ipsos / CESI · février 2025 · p. 6", "https://www.cesi.fr/wp-content/uploads/2025/03/Ipsos-CESI_Cesars_2025_francais_et_cinema_28_fev_2025.pdf#page=6"), [
        ("Comédie", 53, "comedies|humour|film comique"),
        ("Action", 48, "aventure|action aventure|film action"),
        ("Thriller", 32, "thrillers|suspense"),
        ("Science-fiction", 31, "science fiction|sf"),
        ("Drame", 22, "drames|dramatique"),
        ("Romance", 16, "romantique|film romantique|amour"),
    ]),
    board("Quels styles de musique les Français aiment-ils écouter ?", ("Verian / Crédit Mutuel · avril 2025 · 2 001 répondants · p. 27", "https://www2.creditmutuel.com/partage/fr/CNCM/telechargements/communique-de-presse/resultat-barometre-credit-mutuel-musique-vie-francais-2025.pdf#page=27"), [
        ("Variété", 50, "variete francaise|chanson francaise|varietes"),
        ("Pop", 34, "pop music"),
        ("Rock", 30, "rock and roll"),
        ("Classique", 16, "musique classique"),
        ("Disco", 15, "disco funk"),
        ("Rap", 14, "hip hop|hip-hop"),
    ]),
    board("Quels cadeaux d’occasion les Français ayant déjà offert de la seconde main ont-ils offerts ?", ("Ifop / Leboncoin · 2024 · base : personnes ayant déjà offert un cadeau d’occasion", "https://www.ifopgroup.com/?p=75187"), [
        ("Livres", 57, "livre|bouquins"),
        ("Jouets", 54, "jouet|jeux"),
        ("Vêtements", 48, "vetement|habits"),
        ("Décoration", 34, "deco|objet decoratif"),
        ("Bijoux", 22, "bijou|collier|bracelet"),
        ("Électroménager", 19, "appareil electromenager"),
    ]),
    board("Quels types de loisirs les Français pratiquent-ils ?", ("OpinionWay / Wecandoo · juillet 2024 · 1 026 adultes · p. 7", "https://www.opinion-way.com/wp-content/uploads/2025/04/OpinionWay-pour-Wecandoo-Les-Francais-et-les-loisirs-Juillet-2024.pdf#page=7"), [
        ("Cuisine", 61, "cuisiner|patisserie"),
        ("Écrans", 61, "television|tv|jeux video|internet"),
        ("Culture", 58, "loisirs culturels"),
        ("Sport", 57, "activite sportive"),
        ("Art", 37, "activite artistique|arts"),
        ("Bricolage", 34, "diy|activites manuelles|loisirs creatifs"),
    ]),
    board("Quels moyens de transport les Français prévoient-ils pour leurs vacances ?", ("Ipsos / Alliance France Tourisme · 2025 · 768 vacanciers potentiels · p. 9", "https://www.biscagrandslacs.com/sites/default/files/eck-files/rapport-aft-quelles-vacances-pour-les-francais-en-2025.pdf#page=9"), [
        ("Voiture", 61, "voiture personnelle|auto|automobile"),
        ("Avion", 28, "vol"),
        ("Train", 18, "tgv|ter"),
        ("Bus", 6, "autocar|car"),
        ("Location", 5, "voiture de location|louer une voiture"),
        ("Covoiturage", 4, "blablacar|co voiturage"),
    ]),
    board("Où les Français prévoient-ils de dormir lors d’un court séjour ?", ("Ipsos / Alliance France Tourisme · 2025 · p. 11 · catégories regroupées", "https://www.biscagrandslacs.com/sites/default/files/eck-files/rapport-aft-quelles-vacances-pour-les-francais-en-2025.pdf#page=11"), [
        ("Location", 41, "airbnb|gite|location saisonniere"),
        ("Hôtel", 31, "hotels"),
        ("Proches", 22, "amis|famille|chez des amis|residence secondaire"),
        ("Camping", 18, "camping car|tente|mobil home"),
        ("Club", 6, "club vacances|village vacances"),
        ("Habitant", 3, "chez habitant|chez un habitant"),
    ]),
    board("Qu’est-ce qui inquiète les Français pendant leurs vacances ?", ("Ipsos / Alliance France Tourisme · 2025 · p. 13", "https://www.biscagrandslacs.com/sites/default/files/eck-files/rapport-aft-quelles-vacances-pour-les-francais-en-2025.pdf#page=13"), [
        ("Vol", 54, "se faire voler|vols|vol affaires"),
        ("Logement", 41, "hebergement|probleme logement"),
        ("Maladie", 41, "sante|malade"),
        ("Météo", 35, "pluie|mauvais temps"),
        ("Budget", 21, "argent|depenses"),
        ("Bagages", 20, "valise perdue|perte bagages|valises"),
    ]),
    board("Si leurs vacances étaient offertes, quel type de séjour choisirait-on ?", ("Ipsos / Alliance France Tourisme · 2025 · p. 17", "https://www.biscagrandslacs.com/sites/default/files/eck-files/rapport-aft-quelles-vacances-pour-les-francais-en-2025.pdf#page=17"), [
        ("Plage", 28, "mer|bord de mer"),
        ("Nature", 23, "campagne|sejour nature"),
        ("Croisière", 20, "bateau|croisiere"),
        ("Antarctique", 7, "pole sud|expedition antarctique"),
        ("Fête", 7, "faire la fete|festif"),
        ("Ville", 4, "city trip|sejour urbain"),
    ]),
    board("Sur quelles dépenses les Français souhaitent-ils économiser pour l’été ?", ("Enquête dépenses estivales · 2025", "https://www.espacedatapresse.com/fil_datapresse/consultation_cp.jsp?idcp=2904192"), [
        ("Loisirs", 38, "activites de loisirs"),
        ("Sorties", 33, "restaurant|restaurants|sorties"),
        ("Alimentation", 32, "nourriture|courses alimentaires"),
        ("Vacances", 21, "voyages|sejours"),
        ("Transports", 17, "transport|essence"),
        ("Vêtements", 12, "vetement|habits"),
    ]),
    board("Quels objets à batterie possèdent les personnes interrogées ?", ("Calyxis / Fondation MAIF · 2024 · p. 11 · répondants de l’étude", "https://www.fondation-maif.fr/up/pj/BON-USAGE-BATTERIES-Resultats-etude-quantitaitve.pdf#page=11"), [
        ("Téléphone", 99, "portable|smartphone|mobile"),
        ("Ordinateur", 90, "pc|ordinateur portable"),
        ("Outils", 73, "perceuse|outillage|visseuse"),
        ("Tablette", 71, "ipad"),
        ("Écouteurs", 70, "casque|airpods"),
        ("Enceinte", 64, "enceinte bluetooth|enceintes"),
    ]),
    board("Quels produits les Français préfèrent-ils se faire livrer ?", ("OpinionWay / Shopopop · septembre 2025 · 1 027 adultes · p. 18", "https://www.opinion-way.com/wp-content/uploads/2025/10/OpinionWay-pour-Shopopop-Les-Francais-et-la-livraison-Septembre-2025.pdf#page=18"), [
        ("Électroménager", 44, "frigo|lave linge|machine a laver"),
        ("Culture", 41, "livres|jouets|jeux"),
        ("Vêtements", 35, "habits|vetement"),
        ("High-tech", 32, "informatique|ordinateur|telephone|high tech"),
        ("Meubles", 26, "mobilier|decoration"),
        ("Alimentation", 19, "courses|nourriture|boissons"),
    ]),
    board("Pourquoi les Français évitent-ils parfois de se faire livrer ?", ("OpinionWay / Shopopop · septembre 2025 · p. 21", "https://www.opinion-way.com/wp-content/uploads/2025/10/OpinionWay-pour-Shopopop-Les-Francais-et-la-livraison-Septembre-2025.pdf#page=21"), [
        ("Voir", 58, "voir le produit|essayer|toucher"),
        ("Prix", 53, "frais de livraison|cout|cher"),
        ("Casse", 31, "produit abime|dommage|casse"),
        ("Retours", 21, "retour|renvoyer|remboursement"),
        ("Accès", 17, "contraintes logistiques|acces livraison"),
        ("Écologie", 14, "environnement|pollution|impact ecologique"),
    ]),
    board("Quels critères comptent pour vivre dans une ville agréable ?", ("OpinionWay / Villes et Villages où il fait bon vivre · octobre 2025 · 1 014 adultes · p. 6", "https://www.opinion-way.com/wp-content/uploads/2026/02/OpinionWay-pour-Villes-et-Villages-ou-il-fait-bon-vivre-Les-Francais-et-les-criteres-dune-ville-ou-il-fait-bon-vivre-Octobre-2025.pdf#page=6"), [
        ("Cadre-de-vie", 80, "cadre de vie|qualite de vie"),
        ("Sécurité", 74, "securite"),
        ("Santé", 50, "medecin|hopital|soins"),
        ("Commerces", 47, "magasins|commerce"),
        ("Transports", 46, "transport|bus|metro"),
        ("Environnement", 37, "ecologie|espaces verts"),
    ]),
    board("Quels équipements possèdent les Français qui ont un espace extérieur ?", ("Franfinance · janvier 2026 · base : personnes disposant d’un extérieur", "https://franfinance.com/les-francais-et-leur-jardin-la-nouvelle-etude-du-barhometre-franfinance/"), [
        ("Barbecue", 67, "plancha|bbq"),
        ("Salon", 65, "salon de jardin|mobilier de jardin"),
        ("Transat", 55, "chaise longue|bain de soleil"),
        ("Compost", 47, "composteur"),
        ("Potager", 40, "jardin potager"),
        ("Abri", 29, "abri de jardin|cabane"),
    ]),
    board("Par quels moyens les Français écoutent-ils de la musique ?", ("Verian / Crédit Mutuel · avril 2025 · p. 18", "https://www2.creditmutuel.com/partage/fr/CNCM/telechargements/communique-de-presse/resultat-barometre-credit-mutuel-musique-vie-francais-2025.pdf#page=18"), [
        ("Radio", 71, "poste radio"),
        ("CD", 49, "vinyle|mp3|disque|cds"),
        ("Streaming-gratuit", 48, "streaming gratuit|musique gratuite en ligne"),
        ("Émissions", 40, "emission musicale|emissions musicales tele"),
        ("Clips", 34, "clip tele|clips tv|chaine musicale"),
        ("Streaming-payant", 32, "streaming payant|abonnement musical"),
    ]),
    board("Quelles plateformes les abonnés français au streaming musical payant utilisent-ils ?", ("Verian / Crédit Mutuel · avril 2025 · 634 utilisateurs payants · p. 20 · Qobuz retenu à égalité avec Tidal", "https://www2.creditmutuel.com/partage/fr/CNCM/telechargements/communique-de-presse/resultat-barometre-credit-mutuel-musique-vie-francais-2025.pdf#page=20"), [
        ("Spotify", 48, "spotify premium"),
        ("Deezer", 33, "deezer premium"),
        ("YouTube", 22, "youtube music|youtube premium"),
        ("Amazon", 22, "amazon music|amazon music unlimited"),
        ("Apple", 13, "apple music"),
        ("Qobuz", 4, "qobuz"),
    ]),
    board("Quelles émissions ou radios sont citées parmi les préférées pour la musique ?", ("Verian / Crédit Mutuel · avril 2025 · p. 23 · sélection des émissions et radios citées", "https://www2.creditmutuel.com/partage/fr/CNCM/telechargements/communique-de-presse/resultat-barometre-credit-mutuel-musique-vie-francais-2025.pdf#page=23"), [
        ("The-Voice", 8, "the voice|voice"),
        ("NRJ", 6, "energie|nrj radio"),
        ("Taratata", 5, "tara tata"),
        ("Nostalgie", 4, "radio nostalgie"),
        ("NOPLP", 4, "n oubliez pas les paroles|noubliez pas les paroles"),
        ("RTL2", 3, "rtl 2"),
    ]),
    board("Comment les Français découvrent-ils de nouvelles musiques ?", ("Verian / Crédit Mutuel · avril 2025 · p. 24 · clips regroupés", "https://www2.creditmutuel.com/partage/fr/CNCM/telechargements/communique-de-presse/resultat-barometre-credit-mutuel-musique-vie-francais-2025.pdf#page=24"), [
        ("Radio", 55, "radios"),
        ("Clips", 34, "clip|clips video|clips tv"),
        ("Proches", 24, "amis|famille|entourage"),
        ("Émissions", 20, "emission musicale|television"),
        ("Streaming", 20, "recommandations streaming|playlist"),
        ("Films", 15, "film|cinema|bande originale"),
    ]),
])

boards = six_boards
