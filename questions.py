"""Édition du 2 décembre 2026 : 22 questions, sondages 2020–2026.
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

boards = six_boards
