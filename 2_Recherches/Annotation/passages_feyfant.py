"""Passages annotés de Feyfant (2016), Dossier de veille de l'IFÉ n°113 (moteur : annoter.py)."""

SOURCE = "Feyfant_2016_IFE113_differenciation_en_classe.pdf"
PREMIERE_PAGE = 1           # pages numérotées « n/32 », comme celles du PDF
NOTE_X0 = 575               # bord gauche des notes (texte jusqu'à x = 553, sommaire de la p. 1 à 566)
MODE = "numeros"            # deux colonnes et des encadrés : numéros plutôt que traits

# (page, catégorie, premiers mots, derniers mots, commentaire ou None, essentiel)
PASSAGES = [
    # p. 1
    (1, "contexte", "Par Annie Feyfant", "Annie Feyfant",
     "Référence : Feyfant, A. (2016). La différenciation pédagogique en classe. <i>Dossier de "
     "veille de l'IFÉ</i>, n°113. ENS de Lyon. Revue de la littérature de recherche, surtout "
     "sur le primaire et le collège.", False),
    # p. 2
    (2, "contexte", "Il existe néanmoins peu de données", "au secondaire inférieur (collège).",
     "Peu de données sur les effets de la différenciation : rester prudent dans les "
     "conclusions (voir aussi p. 25).", False),
    (2, "vigilance", "Enfin, pour certains (didacticiens)", "(Toullec-Théry, 2016).",
     "La remédiation à part, a posteriori, risque de couper les élèves fragiles du temps "
     "didactique de la classe. Argument pour différencier pendant le TD (voir p. 18).", False),
    # p. 4
    (4, "cle", "Elle met en garde contre la confusion", "(qui engendre des différences).",
     "Une pédagogie différenciée répond aux différences ; une pédagogie différenciatrice "
     "en crée. Vos chemins ne doivent pas creuser les écarts.", False),
    # p. 5
    (5, "contexte", "que les enseignant.e.s français.es utilisent moins",
     "enseignant.e.s de l’enquête.",
     "Contexte (TALIS 2013, collège) : 22 % des enseignants français différencient selon le "
     "niveau des élèves, contre 44 % en moyenne.", False),
    (5, "cle", "Une approche didactique considère que", "(Toullec-Théry & Marlot, 2012).",
     "Approche didactique : analyser le savoir et repérer les obstacles prévisibles aide toute "
     "la classe à progresser. C'est le rôle de l'analyse a priori sur votre thème "
     "mathématique commun.", True),
    # p. 7
    (7, "cle", "l’expression de pédagogie différenciée", "(Meirieu, 2000).",
     "Citation possible en introduction ou en conclusion.", False),
    (7, "cle", "Trop souvent l’amalgame a été fait", "d’un collectif.",
     "Différencier n'est pas individualiser : « accompagner l'individu au sein d'un "
     "collectif ». Va dans le sens des îlots et de l'entraide.", True),
    (7, "cle", "citant Makarenko et son système de rotation", "de manière tournante)",
     "Rôles tournants dans le groupe : même idée que Buchs (2017).", False),
    # p. 8
    (8, "vigilance", "Pour Meirieu, deux modèles", "(Meirieu, 2011).",
     "Deux visions : la « gestion technocratique » (l'élève est classé a priori dans un "
     "parcours fixé) et la « pédagogie de l'invention » (on ajuste aux besoins du moment). "
     "Des chemins tout prévus d'avance risquent la première : prévoir des ajustements "
     "pendant la séance.", True),
    (8, "cle", "Plus qu’une méthode d’enseignement, la pédagogie différenciée", "et d’appren-",
     "Définition de l'IGEN (1980), suite p. 9 : « atteindre par des voies différentes des "
     "objectifs communs ». C'est votre définition : mêmes apprentissages, chemins "
     "différents.", True),
    # p. 9
    (9, "cle", "tissage, afin de permettre", "(IGEN, 1980)", None, False),
    (9, "cle", "Du point de vue des pratiques enseignantes", "(Przesmycki, 1991, 2008).",
     "Chacun suit « son propre itinéraire dans une démarche collective » : formule proche de "
     "votre définition.", False),
    # p. 10
    (10, "cle", "les écrits de recherche déclinent quatre dispositifs",
     "les structures et les processus.",
     "Quatre dispositifs : contenus, productions, structures, processus. Grille pour situer "
     "ce que votre TD différencie (les îlots relèvent des structures, l'entraide des "
     "processus).", True),
    (10, "vigilance", "Pour autant, il ne s’agit pas de réduire les exigences",
     "disciplinaires attendues.",
     "Différencier sans baisser les exigences : le même objectif pour tous.", False),
    # p. 11
    (11, "vigilance", "On peut aussi considérer que si la différenciation curriculaire",
     "citée par Baluteau, 2014).",
     "Simplifier les tâches met l'élève en réussite, sans garantir qu'il apprenne.", False),
    (11, "contexte", "Prenons l’exemple publié sur le site", "de la notion de quotient",
     "L'exemple d'Éduscol vu en cours le 01/12 (puzzle de Brousseau) : on change les nombres "
     "selon les élèves (coefficient entier, décimal ou rationnel).", False),
    (11, "vigilance", "Un tel exemple de différenciation pédagogique en mathématiques",
     "un problème plus complexe ?",
     "Critique centrale pour votre sujet : faire varier les variables didactiques selon les "
     "élèves peut affaiblir l'apprentissage. Celui qui n'a traité que le cas facile saura-t-il "
     "traiter le cas complexe ? D'où l'exercice final commun, au niveau attendu pour tous, "
     "vers lequel mènent tous les chemins.", True),
    # p. 12
    (12, "vigilance", "Toullec-Théry ont identifié des situations", "(Marlot & Toullec-Théry, 2013).",
     "« Faire réussir » plutôt que « faire apprendre » : répéter ce type d'aide peut accroître "
     "les inégalités. Observable : l'élève aidé réussit-il seul ensuite ?", True),
    (12, "cle", "Le tutorat, le monitorat", "les rythmes d’apprentissage de l’élève.",
     "Le tutorat (l'entraide) est une différenciation des processus.", False),
    (12, "cle", "La différenciation consiste à accepter", "même laps de temps (Caron, 2003).",
     "Définition de Caron : des parcours différents dans un même laps de temps. "
     "Un plan de travail en îlots est de ce type.", False),
    (12, "methode", "offrir un niveau de soutien approprié", "(par l’adulte ou par les pairs)",
     "Soutien de l'adulte ou des pairs : c'est ce que relève votre fiche de suivi des aides "
     "(coup de pouce, camarade, professeur).", False),
    (12, "methode", "faire appel à la métacognition", "stratégies efficaces utilisées)",
     "Retour sur les apprentissages en fin de séance, comme chez Buchs (2017).", False),
    # p. 13
    (13, "cle", "Le fait de multiplier les dispositifs structurels", "(Gillig, 2001 ; Caron, 2003).",
     "Éviter tout excès d'homogénéité ou d'hétérogénéité : rejoint l'« hétérogénéité "
     "restreinte » de Buchs (2017).", True),
    (13, "cle", "On note un gain d’apprentissage", "que l’écart entre élèves soit réduit.",
     "Groupes de besoin ponctuels : un gain, mais l'écart ne se réduit pas (Galand, 2009).",
     False),
    (13, "cle", "Pour certains, « il est communément acquis", "s’avèrent positifs.",
     "Groupes de niveau : peu favorables aux élèves faibles et moyens, sauf s'ils sont "
     "ponctuels.", False),
    (13, "contexte", "Une organisation hétérogène des classes reste", "au nom de l’efficacité",
     "Tension entre égalité et efficacité : à nommer dans la discussion.", False),
    # p. 14
    (14, "cle", "ces ateliers évoquent des regroupements", "ou bien des tâches différentes.",
     "Les îlots servent à une tâche commune ou à des tâches différentes. Votre TD combine "
     "les deux : des chemins différents, un exercice final commun.", True),
    (14, "cle", "La littérature de recherche met d’ailleurs en évidence", "(Girouard-Gagné, 2015).",
     "Le sentiment d'efficacité à gérer la classe va de pair avec la différenciation. "
     "Pour le bilan individuel (CC14) : comment avez-vous vécu la gestion des îlots ?", False),
    (14, "methode", "Descampe et al. (2007) ont noté", "l’enseignant dans les rangs.",
     "20 % des activités déclarées différenciées ne l'étaient pas (simple aide au passage "
     "dans les rangs). Dans le TSNR, dire précisément ce qui est différencié, au-delà de "
     "l'aide du professeur qui circule.", True),
    # p. 15
    (15, "methode", "Avant de mettre au travail l’élève", "(Caron, 2003).",
     "Une évaluation diagnostique avant le TD sert à prévoir les chemins et à composer "
     "les îlots.", False),
    (15, "methode", "Ce sont les trois conditions d’opérationnalité", "régulatrice et planifiée.",
     "Trois conditions (Caron, 2003) : authentique, régulatrice, planifiée. Critères possibles "
     "pour analyser votre séance.", False),
    (15, "cle", "La différenciation peut être successive", "après une évaluation formative.",
     "Différenciation successive (plusieurs outils pour tous, l'un après l'autre) ou "
     "simultanée (chacun son travail : plan de travail). Votre TD est simultané. Même "
     "distinction que dans le cours du 01/12.", True),
    # p. 16
    (16, "contexte", "Les résultats de l’enquête (42 enseignant.e.s", "15 % après et 5 % avant.",
     "Source du chiffre du diaporama de Nice : 80 % différencient pendant, 15 % après, "
     "5 % avant (Forget et Lehraus, 2015 ; primaire).", False),
    (16, "cle", "Lorsque les élèves font simultanément", "ou exercices différents).",
     "Même tâche pour tous (aide, outils, tutorat) ou tâches différentes (groupes de besoin, "
     "plan de travail). Votre TD : des chemins différents vers un exercice final commun.",
     True),
    (16, "cle", "Pour différencier le travail des élèves, on doit actionner",
     "travail collectif et individuel)",
     "Les leviers de Grandserre (2013) : temps, difficulté, outils, quantité, aides (adulte ou "
     "camarades), autonomie, organisation. Grille pour décrire vos chemins : lesquels "
     "faites-vous varier ?", True),
    # p. 17
    (17, "cle", "Inverser l’idée qu’on se fait du travail collectif", "activités en autonomie",
     "Ceux qui ont fini approfondissent ou aident : une réponse au problème des élèves "
     "rapides.", False),
    (17, "cle", "aller aider les autres qui le demandent", "sans faire à leur place",
     "Consigne d'entraide de Grandserre : aider ceux qui le demandent, sans faire à leur "
     "place. À donner telle quelle aux élèves.", True),
    (17, "vigilance", "Les enseignant.e.s sachant pouvoir", "pendant l’activité collective.",
     "Effet pervers de l'aide après coup : on baisse ses exigences en classe.", False),
    # p. 18
    (18, "cle", "pour lesquels l’objectif de l’enseignement", "(Toullec-Théry, 2016).",
     "À citer : « connecter les élèves peu avancés au temps didactique collectif ». "
     "Argument pour différencier en classe, pendant le TD, sur la même notion.", True),
    # p. 19
    (19, "vigilance", "Cet accommodement relève", "voir Bautier & Goigoux, 2008).",
     "Deux écueils : le sur-ajustement (activités simplifiées) et le sous-ajustement "
     "(situations trop floues). Détaillés p. 23.", False),
    (19, "cle", "à savoir que les pratiques différenciées", "(Descampe et al., 2007).",
     "Pas seulement des procédures de base pour les élèves fragiles : les faire articuler "
     "dans une tâche nouvelle. Argument pour l'exercice final commun.", True),
    (19, "methode", "De même que la différenciation appellerait",
     "communauté de pratiques chez les enseignant.e.s.",
     "La collaboration entre enseignants facilite la différenciation : c'est le principe "
     "de votre TSNR à trois (lycée et collège).", False),
    (19, "vigilance", "majorité des enseignant.e.s interviewé.e.s", "anticipation et investissement.",
     "Coût en temps de préparation : à discuter dans l'ouverture.", False),
    # p. 20
    (20, "contexte", "L’enseignement des mathématiques ne semble pas", "didactique dominant.",
     "Les mathématiques sont peu étudiées sous cet angle ; les exemples du dossier portent "
     "sur le collège. Votre TSNR peut apporter un éclairage.", False),
    (20, "vigilance", "Cette mise en activité, qui peut amener", "(Cèbe et al., 2015).",
     "Réussir sans comprendre : la procédure marche tant que rien ne change. L'exercice final "
     "doit modifier un peu la situation pour vérifier l'apprentissage.", False),
    # p. 22
    (22, "cle", "Les élèves progressent en « collectif de pensée »", "cité par Toullec-Théry, 2016).",
     "Argument didactique pour l'îlot hétérogène : « ceux qui savent constituent le milieu "
     "favorable à l'apprentissage des autres » (Mercier, 2012).", True),
    (22, "cle", "qu’a contrario la mise en œuvre de la différenciation", "(Prud’homme et al., 2011).",
     "Une communauté d'apprentissage : confrontation d'idées, soutien mutuel, ressources "
     "variées.", False),
    (22, "methode", "De nombreux travaux de recherche montrent l’efficacité", "(Crahay, 2000).",
     "Pédagogie de maîtrise : efficace grâce à une exigence élevée et des évaluations "
     "formatives répétées. Forte progression des élèves en difficulté.", False),
    # p. 23
    (23, "vigilance", "Bautier et Goigoux (2004) ont observé", "consignes et/ou par l’enseignant",
     "Les deux écueils à éviter dans chaque chemin : sous-ajustement (tâches trop ouvertes, "
     "consignes floues) et sur-ajustement (tâches simplifiées, morcelées, de bas niveau). "
     "Grille pour l'analyse a priori. Article téléchargé, à lire.", True),
    (23, "cle", "Il s’agit du plan de travail individuel", "(Grandserre, 2013).",
     "Plan de travail : tâches obligatoires, ordre choisi par l'élève ; il « n'interdit pas, "
     "bien au contraire, l'entraide ». C'est votre dispositif : plan de travail en îlots, "
     "l'entraide comme un des chemins.", True),
    # p. 24
    (24, "vigilance", "Rochex et Crinon (2012) ont observé", "« pédagogie invisible »",
     "Deux différenciations qui produisent des inégalités (Rochex et Crinon, 2012) : "
     "« passive » (activités sans expliciter les savoirs) et « active » (tâches restreintes, "
     "morcelées, sans réel apprentissage). Chaque chemin doit expliciter l'enjeu et viser "
     "le même savoir.", True),
    (24, "vigilance", "selon Bernstein et qui consiste", "et compétences à mettre en œuvre.",
     None, False),
    (24, "vigilance", "Le deuxième type de différenciation", "s’en trouve brouillé.", None, False),
    # p. 25
    (25, "contexte", "De plus, les modèles de différenciation", "voire réfutation.",
     "Les modèles de différenciation sont peu validés par des expérimentations : rester "
     "modeste dans les conclusions.", False),
    (25, "cle", "Pour Galand, une première option", "(Galand, 2009).",
     "Trois options (Galand, 2009) : ajuster l'enseignement collectif ; transformer les "
     "pratiques (tutorat, apprentissage coopératif) ; centrer sur les différences "
     "individuelles. Votre dispositif relève surtout de la deuxième.", False),
    (25, "cle", "Les résultats des recherches ne mettent", "que soient les élèves.",
     "Aucune pratique n'est meilleure que les autres en soi : formule utile pour la "
     "discussion.", False),
    (25, "methode", "mais de s’étonner que les travaux", "pas forcément ce qu’ils font.",
     "Point de méthode : les recherches reposent surtout sur ce que les enseignants "
     "déclarent. Appuyez-vous sur des traces (productions, fiche de suivi, grille "
     "d'observation), pas seulement sur votre ressenti.", True),
    # p. 27-31 : bibliographie
    (27, "source", "Bautier Elisabeth & Goigoux Roland (2004)", "p. 89–100.",
     "À lire (téléchargé) : sous-ajustement et sur-ajustement, malentendus (p. 19 et 23).",
     False),
    (28, "source", "Galand Benoît (2009)", "n° 71, p. 1-29.",
     "Les trois options face à l'hétérogénéité (p. 25).", False),
    (28, "source", "Connac Sylvain (2010)", "Issy-les-Moulineaux : ESF.",
     "Pédagogies coopératives et plan de travail.", False),
    (28, "source", "Crahay Marcel & Wanlin Philippe (2012)", "p. 301-362.",
     "Comment gérer l'hétérogénéité des élèves ? Synthèse de recherches.", False),
    (29, "source", "Grandserre Sylvain (2013)", "n° 503, p. 12-13.",
     "Leviers, entraide et plan de travail (p. 16, 17 et 23).", False),
    (29, "source", "Marlot Corinne & Toullec-Théry Marie (2013)", "comment se construit l’inégalité scolaire",
     "« Faire réussir » ou « faire apprendre » (p. 12).", False),
    (30, "source", "Rochex Jean-Yves & Crinon Jacques", "Presses universitaires de Rennes.",
     "Différenciation passive et active (p. 24).", False),
    (31, "source", "Toullec-Théry Marie (2016)", "Paris : CNESCO.",
     "Rapport du Cnesco sur l'individualisation et le collectif (p. 2, 18 et 22).", False),
]
