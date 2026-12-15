"""Passages annotés de Bolon (2002), Grand N n°69, p. 63-82 (moteur : annoter.py)."""

SOURCE = "Bolon_2002_GrandN69_pedagogie_differenciee.pdf"
PREMIERE_PAGE = 63          # numéro dans la revue de la page 1 du PDF
NOTE_X0 = 535               # bord gauche des notes (le texte s'arrête vers x = 523)
MODE = "fils"               # notes reliées au passage par un trait

# (page de la revue, catégorie, premiers mots, derniers mots, commentaire ou None, essentiel)
PASSAGES = [
    # p. 63
    (63, "contexte", "Sollicitée par des conseillers", "différenciée en mathématiques",
     "Contexte : école élémentaire, en 2002. Les idées de didactique se transposent au lycée ; "
     "les dispositifs officiels décrits, non.", False),
    (63, "cle", "Du point de vue de l’élève", "(Rogalski, 1999).",
     "Deux cadres : la théorie des situations (Brousseau) pour l'élève, l'ergonomie (Rogalski) "
     "pour le travail de l'enseignant.", False),
    (63, "contexte", "« Grand N » n° 69", "p.82 , 2002",
     "Référence : Bolon, J. (2002). Pédagogie différenciée en mathématiques : mission impossible "
     "ou défi ? <i>Grand N</i>, n°69, p. 63-82. IREM de Grenoble.", False),
    # p. 64
    (64, "cle", "Les élèves n’apprennent pas", "“chemins” différents.",
     "Même idée que la définition d'Éduscol (cours du 01/12) : des objectifs communs, "
     "des chemins différents.", False),
    (64, "cle", "L’enseignant dispose de différents moyens", "tâches, contraintes...).",
     "Les leviers : variables didactiques, tâches, contraintes. Pour vos îlots : "
     "qu'est-ce qui varie d'un élève à l'autre ?", False),
    # p. 65
    (65, "contexte", "Nous avons étudié les textes suivants", "29-03-2001.",
     "§ 2.1 à 2.3 : textes officiels du primaire (1998-2001), périmés. "
     "Lecture rapide ; ne pas les citer comme textes actuels.", False),
    # p. 66
    (66, "cle", "L’organisation de la classe", "aidant leurs camarades)”.",
     "Seule mention des groupes hétérogènes : l'élève qui aide est lui-même « en situation "
     "d'approfondissement ». Argument contre le tuteur permanent : aider doit aussi "
     "le faire progresser.", True),
    (66, "cle", "On suggère des travaux individuels", "partir d’un même support.",
     "Différencier à partir d'un même support : consignes ou tâches différentes.", False),
    # p. 67
    (67, "contexte", "Elle a observé le passage progressif", "l’enseignement par cycle.",
     "Pour le lycée, l'appui institutionnel actuel est le référentiel de compétences de 2013 : "
     "« prendre en compte la diversité des élèves » (cadrage du portfolio, annexe 4).", False),
    # p. 68
    (68, "methode", "L’évaluation des élèves est le point de départ", "de la différenciation.",
     "Sur quoi fondez-vous la composition des îlots ? Une évaluation diagnostique rend "
     "leur hétérogénéité vérifiable.", False),
    # p. 69
    (69, "cle", "des élèves ayant de mauvais scores", "“compétences approfondies”.",
     "Argument pour donner à tous la même tâche riche, au lieu de réserver les exercices "
     "de base aux élèves fragiles.", False),
    # p. 70
    (70, "cle", "depuis les groupes de niveau", "pas si simples...",
     "Les groupes de niveau sont critiqués depuis longtemps (Legrand, 1977). "
     "Va dans le même sens que le CNESCO (2017).", False),
    (70, "cle", "Les textes ministériels ne différencient pas", "de ses finalités.",
     "Critique centrale : un dispositif (comme les îlots) ne suffit pas ; il faut penser "
     "la différenciation à partir du contenu mathématique.", True),
    (70, "methode", "ce n’est pas la réussite à tel problème", "plus en plus expertes.",
     "Critère pour l'analyse a posteriori : l'élève réussit-il seul un exercice du même type "
     "après le travail en îlot ?", True),
    (70, "vigilance", "comment terminer le programme officiel", "finalement peu fiable.",
     "D'où la « mission impossible » du titre. La faisabilité (temps, programme) "
     "est à discuter dans l'ouverture.", False),
    # p. 71
    (71, "cle", "Ces trois temps ne coïncident pas.", "itinéraires individuels d’apprentissage.",
     "Le temps de l'enseignement n'est pas celui de l'apprentissage : une progression commune, "
     "des chemins individuels.", False),
    (71, "cle", "les procédures admises", "la tâche.",
     "Les trois leviers d'ERMEL : une grille pour décrire ce que votre TD différencie "
     "(procédures acceptées, aides et ressources, tâche).", True),
    (71, "methode", "L’équipe insiste sur le fait", "acquis des élèves.",
     "Différencier dès le début suppose d'avoir repéré les acquis "
     "(évaluation diagnostique, questions flash).", False),
    # p. 72
    (72, "methode", "le recours quasi systématique", "l’état de savoir de ses élèves.",
     "Outil de recueil : un compte rendu écrit par îlot, en plus du rendu individuel. "
     "C'est une trace pour l'analyse a posteriori.", True),
    (72, "methode", "Ils suggèrent de revenir aux productions", "procédures utilisées",
     "Analyser les procédures dans les productions d'élèves, pas seulement le juste et le faux.",
     False),
    (72, "vigilance", "il identifie peu ou pas", "enjeux de l’apprentissage,",
     "Expliciter l'enjeu de la séance : ce que chacun devra savoir refaire seul.", False),
    (72, "vigilance", "il a une mauvaise image", "d’ordre affectif.",
     "Difficulté prévisible : l'élève fragile peut refuser le groupe et attendre "
     "l'aide du professeur.", False),
    (72, "vigilance", "l’enseignant fournit des “aides” successives", "“tuer le problème”,",
     "Risque n°1 en îlot : l'élève qui aide donne la réponse. Observable : le type d'aide "
     "(donne la réponse, montre, questionne).", True),
    (72, "vigilance", "il simplifie les énoncés", "presque identiques,",
     "Ne pas réduire la tâche des élèves fragiles : garder l'objectif commun.", False),
    (72, "vigilance", "il travaille de plus en plus en relation duelle", "dynamique collective.",
     "Risque pour le professeur qui circule : rester avec un seul élève. "
     "Aider l'îlot plutôt que l'élève.", False),
    # p. 73
    (73, "cle", "Ils soulignent l’importance de l’intégration", "démobilisation des élèves.",
     "Argument pour les îlots hétérogènes : aider dans la classe, pas dans un groupe "
     "« faible » à part.", False),
    (73, "vigilance", "Il s’interroge également", "ne les avaient pas trouvées.",
     "Le rendu individuel ne doit pas être la copie de la solution de l'îlot.", False),
    (73, "cle", "Il lui paraît, au contraire, capital", "sa réponse est bonne.",
     "Lien avec le sentiment d'efficacité personnelle (cours du 01/12).", False),
    (73, "cle", "La présentation conjointe de problèmes", "réussite des élèves.",
     "Multiprésentation : des exercices isomorphes au choix dans l'îlot "
     "(mêmes questions, valeurs ou contexte différents).", True),
    (73, "cle", "la présentation successive d’aides", "présentation d’une seule.",
     "Cumul des aides : des coups de pouce gradués et de natures différentes "
     "(schéma, exemple, rappel de cours), sur une table d'appui ou dans l'îlot.", True),
    (73, "cle", "La pédagogie différenciée est un but", "au sein même de la classe.",
     "Le « défi » du titre : prendre en compte la diversité au sein même de la classe.", False),
    # p. 74
    (74, "vigilance", "gestion individuelle / collective", "fixées par le ministère.",
     "Les tensions à nommer dans l'analyse a priori : individuel et collectif, "
     "plus faibles et plus forts, programme.", False),
    (74, "cle", "Nous préférons parler de", "globalement de “pédagogie différenciée”.",
     "Citation pour le cadre théorique : différencier à partir du contenu, pas seulement "
     "par l'organisation de la classe (Butlen et Masselot, 1998).", True),
    (74, "cle", "Nous disposons de ce que", "“théorèmes d’existence”.",
     "Des dispositifs de recherche ont marché dans certaines classes, sans garantie ailleurs : "
     "rester prudent dans les conclusions.", False),
    (74, "cle", "le rôle de l’enseignant est de mettre l’élève", "validation mathématique de ses réponses.",
     "Rôle du professeur et de l'îlot : faire valider par le groupe, ne pas trancher "
     "tout de suite.", True),
    (74, "cle", "les types d’intervention suggérés", "écarts entre les élèves...",
     "Critique des groupes de niveau, comme le CNESCO.", False),
    (74, "methode", "Il nous manque des travaux sur les coûts ergonomiques", "utilisés dans les recherches",
     "Ouverture possible : évaluer aussi le coût du dispositif pour l'enseignant "
     "(préparation des aides, gestion des îlots).", False),
    # p. 75
    (75, "cle", "nous tentons de déterminer leur", "développement professionnel”,",
     "La ZPD appliquée aux enseignants : utile pour le bilan individuel (CC14).", False),
    (75, "methode", "La prise en compte de la diversité des élèves suppose", "l’état de savoir des élèves,",
     "Observer en continu pendant la séance (grille d'observation).", False),
    (75, "methode", "les catégories d’erreurs sont constituées", "bribes de savoir...",
     "Grille de correction : prévoir des niveaux intermédiaires (« bribes de savoir »), "
     "pas seulement juste ou faux.", False),
    # p. 76
    (76, "cle", "concernant l’élève “en difficulté”", "l’année n - 2.",
     "Définition de l'élève « en difficulté » : notions de l'année n-2 non acquises.", False),
    (76, "cle", "permettrait de ne pas confondre", "d’entrer dans la tâche proposée.",
     "Préciser à qui s'adresse le dispositif : l'îlot aide l'élève « pas encore à l'aise » ; "
     "celui qui ne peut pas entrer dans la tâche a besoin d'autre chose.", True),
    (76, "methode", "Il serait plus juste de dire", "par rapport à eux-mêmes.",
     "Critère réaliste : le progrès de chaque élève par rapport à lui-même (avant / après).",
     False),
    (76, "cle", "Le ministère ne devrait-il pas", "pédagogie tout court...",
     "Formule de conclusion, citable dans l'ouverture.", False),
    # p. 78-79 : bibliographie
    (78, "source", "BUTLEN D. & PEZARD M.", "pp. 29-58.",
     "À lire : le dispositif complet de Butlen et Pezard (aides, gestion de la classe).", False),
    (78, "source", "CHARNAY R., DOUAIRE J.", "Paris: INRP.",
     "À lire : la brochure d'ERMEL sur la différenciation (« Chacun, tous... différemment »).",
     False),
    (78, "source", "BUTLEN D. & MASSELOT P.", "160- 173.",
     "À lire : la source de la citation-clé de la p. 74.", False),
    (79, "source", "JULO J. (2001)", "IREM de Grenoble.",
     "À lire : les aides à la résolution de problèmes (multiprésentation, cumul des aides).",
     False),
    (79, "source", "LEGRAND L. (1986)", "Le Scarabée.",
     "Ouvrage classique sur la différenciation pédagogique.", False),
    (79, "source", "PERRIN-GLORIAN M.-J. (1997)", "Paris VII.",
     "Sur les élèves en difficulté en mathématiques.", False),
    (79, "source", "ROCHEX J.-Y. (1997)", "pp. 105-116.",
     "Les « malentendus » sur ce qu'apprendre veut dire : utile pour la question des enjeux.",
     False),
    # p. 80-81 : annexe 1
    (80, "cle", "Différenciation des rôles", "d’une même activité.",
     "Annexe 1 : les termes surlignés sont des pistes pour votre dispositif "
     "(rôles, démarches, variables, aides, tutorat).", False),
    (80, "cle", "Situation commune et démarches", "différentes.", None, False),
    (80, "cle", "Une même activité où on fixe", "différentes pour les élèves.", None, False),
    (80, "cle", "Mêmes objectifs pour tous.", "pour tous.", None, False),
    (81, "cle", "Aides graduées et différenciées.", "différenciées.", None, False),
    (81, "cle", "Mettre en œuvre des dispositifs de tutorat", "élèves.", None, False),
]
