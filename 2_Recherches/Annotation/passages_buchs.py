"""Passages annotés de Buchs (2017), conférence de consensus du Cnesco (moteur : annoter.py)."""

SOURCE = "Buchs_2017_Cnesco_travail_cooperatif.pdf"
PREMIERE_PAGE = 1           # les pages du texte sont numérotées comme celles du PDF
NOTE_X0 = 537               # bord gauche des notes (le texte s'arrête vers x = 525)
MODE = "fils"               # notes reliées au passage par un trait

# (page, catégorie, premiers mots, derniers mots, commentaire ou None, essentiel)
PASSAGES = [
    # p. 1
    (1, "contexte", "TRAVAIL COOPÉRATIF ENTRE ET AVEC LES ÉLÈVES", "PAR PETITS GROUPES ?",
     "Référence : Buchs, C. (2017). <i>Travail coopératif entre et avec les élèves : comment "
     "organiser l'apprentissage des élèves par petits groupes ?</i> Conférence de consensus "
     "« Différenciation pédagogique », Cnesco, 7-8 mars 2017. Psychologie sociale (Genève) ; "
     "principes valables de la maternelle à l'université (p. 4).", False),
    (1, "vigilance", "Cependant, le travail de groupe n’est pas toujours efficace",
     "reste marginal dans les classes",
     "Point de départ : le travail de groupe n'est pas efficace en soi. Tout le texte porte "
     "sur la façon de le structurer.", False),
    # p. 2
    (2, "cle", "Le fait de résumer des informations pour leurs camarades",
     "d’approfondir la compréhension.",
     "Pourquoi l'entraide fait aussi progresser celui qui aide : résumer, expliquer ses "
     "procédures, se poser des questions. Même idée que Bolon (2002, p. 66).", True),
    (2, "methode", "Le fait de mettre les élèves en interactions permet à l’enseignant",
     "observé ou entendu.",
     "Pendant le travail en îlots, le professeur circule, observe et écoute : c'est aussi "
     "le moment du recueil de données (grille d'observation).", False),
    (2, "cle", "il s’agit pour les élèves d’apprendre (par) la coopération",
     "porteur d’apprentissages.",
     "Formule à citer : apprendre (par) la coopération ; le professeur « orchestre les "
     "conditions ». Visée : une participation égale de tous.", True),
    # p. 3
    (3, "cle", "Figure 1. Synthèse des principes", "adaptée de Buchs (2016).",
     "La figure résume le texte : préparer les élèves à coopérer (en haut), organiser les "
     "interactions (en bas). Utilisable sur une diapositive du cadre théorique, avec sa source.",
     False),
    (3, "vigilance", "si l’enseignant laisse les élèves s’organiser comme ils le souhaitent",
     "vont rester en retrait.",
     "Risque en îlot : sans structure, les mêmes élèves prennent toute la place. "
     "Observable : qui parle, qui écrit, qui aide, dans chaque îlot.", True),
    # p. 4
    (4, "cle", "Il ne s’agit pas de créer des situations spécifiques",
     "pour les rendre coopératives.",
     "Pas besoin d'une situation spéciale : on rend coopérative une séance d'exercices "
     "habituelle, comme votre TD.", False),
    (4, "methode", "Il est donc important de préparer les élèves à coopérer",
     "sachent comment le faire",
     "Préparer les élèves : une consigne d'entraide explicite (aider sans donner la réponse), "
     "présentée avant le TD.", True),
    (4, "cle", "orienter la motivation des élèves vers le développement", "(buts de performance).",
     "Buts de maîtrise (progresser) plutôt que buts de performance (être bien jugé) : lien avec "
     "le sentiment d'efficacité personnelle (cours du 01/12).", False),
    (4, "methode", "Le travail explicite des habiletés coopératives", "de manière concrète.",
     "Choisir une habileté coopérative à travailler (par exemple : expliquer sans faire "
     "à la place) et en parler concrètement avec les élèves.", False),
    # p. 5
    (5, "methode", "il est utile de faire réfléchir les élèves",
     "après chaque travail en petits groupes.",
     "Prévoir quelques minutes de retour en fin de séance : ce qui a aidé, ce qui peut être "
     "amélioré. Trace possible : la fiche de suivi ou un court questionnaire.", True),
    (5, "vigilance", "Cohen (1994) recommande de s’assurer que la tâche",
     "ne peut pas être réalisée individuellement.",
     "Critère de Cohen : une tâche qui demande l'apport de tous. Un plan de travail d'exercices "
     "individuels ne le remplit pas : l'entraide y est une aide, pas une coopération au sens "
     "strict. À préciser dans l'analyse a priori.", True),
    (5, "methode", "le nombre d’élèves dans les groupes doit", "ne semble pleinement satisfaisante",
     "Taille des îlots : 2 à 5 élèves. Aucune composition n'est idéale : justifier la vôtre.",
     False),
    (5, "cle", "L’hétérogénéité maximale préconisée par certains",
     "plus propices pour les élèves de niveau moyen.",
     "À citer : l'hétérogénéité maximale (forts et faibles ensemble) est remise en question. "
     "Les élèves moyens peuvent être exclus de la relation « enseignant-apprenant » entre fort "
     "et faible ; une hétérogénéité restreinte leur convient mieux. Composer les îlots avec "
     "soin, ou structurer le travail (p. 6).", True),
    (5, "cle", "L’interdépendance positive et la responsabilisation individuelle",
     "la participation de tous les élèves",
     "Les deux principes de la coopération : l'interdépendance positive (on a besoin des "
     "autres) et la responsabilisation individuelle (chacun doit apprendre et le montrer).",
     False),
    (5, "methode", "Un objectif commun formulé en termes d’apprentissage",
     "l’apprentissage des partenaires",
     "Formuler l'objectif de l'îlot en termes d'apprentissage (« que chacun sache refaire "
     "seul »), pas de production (« rendre la fiche »). Rejoint votre exercice final "
     "individuel.", True),
    (5, "vigilance", "Ajouter une interdépendance positive liée aux récompenses",
     "nécessite beaucoup de prudence",
     "Prudence avec les récompenses collectives (points bonus pour l'îlot).", False),
    (5, "methode", "L’enseignant peut aussi structurer l’interdépendance",
     "et/ou cognitifs) complémentaires.",
     "Moyens de structurer : ressources complémentaires, tâches différentes, rôles. "
     "Exemples de rôles en îlot : secrétaire, vérificateur, porte-parole.", False),
    # p. 6
    (6, "methode", "L’enseignant contribue à renforcer la responsabilisation individuelle",
     "rende visibles les apprentissages individuels.",
     "Rendre visibles les apprentissages individuels : c'est le rôle de l'exercice final "
     "fait seul.", False),
    (6, "cle", "Les élèves ont alors une double responsabilité", "aider leur camarade à faire de même.",
     "Double responsabilité : réussir soi-même et aider son camarade. Formulation utilisable "
     "dans la consigne donnée aux élèves.", False),
    (6, "cle", "nous avons voulu tester si un travail de groupe coopératif",
     "dans ces groupes hétérogènes.",
     "L'étude répond au risque de la p. 5 : en groupe hétérogène, structurer le travail "
     "aide-t-il les élèves moyens ?", False),
    (6, "methode", "Dans cette étude (Buchs, Wiederkehr", "l'interdépendance positive.",
     "Dispositif : 108 élèves de CM2, en trios faible-moyen-fort composés d'après un prétest, "
     "sur les fractions. Version structurée : chacun devient expert d'un exercice, puis les "
     "rôles tournent (une règle mathématique, une responsabilité sociale). Transposable : "
     "un « expert » par type d'exercice dans l'îlot.", True),
    (6, "cle", "Les résultats indiquent que le travail coopératif fortement structuré",
     "favorise l’apprentissage des élèves de niveau moyen.",
     "Résultats : tous progressent après une seule séance ; les élèves moyens progressent "
     "davantage quand le travail est structuré, les faibles et les forts autant dans les deux "
     "cas. Argument pour des îlots structurés (rôles, experts) plutôt que « travaillez "
     "ensemble ». Limites : primaire, une séance.", True),
    # p. 7
    (7, "cle", "Le travail en équipe structuré par l’enseignant",
     "(demander aux apprenants de travailler ensemble).",
     "Distinction à reprendre : un travail de groupe « minimaliste » ou structuré. "
     "Dans le TSNR, dire ce qui structure vos îlots.", True),
    (7, "vigilance", "Elle requiert une planification minutieuse", "organiser le travail en équipes.",
     "Coût de préparation, comme chez Bolon (2002, p. 74) : à discuter dans l'ouverture.", False),
    (7, "source", "Buchs, C. (2017). Apprendre ensemble", "Berne : Peter Lang.",
     "Version longue de ce texte (interdépendance, rôles).", False),
    # p. 8
    (8, "source", "Buchs, C., Lehraus, K., & Crahay, M. (2012)", "Bruxelles : De Boeck.",
     "En français : coopération et apprentissage, dans l'ouvrage de Crahay que cite aussi "
     "Feyfant (2016).", False),
    (8, "source", "Buchs, C., Wiederkehr, V.", "Teaching Innovation, 25, 15-35.",
     "L'étude sur les fractions de la p. 6 (en anglais).", False),
    (8, "source", "Cohen, E. G. (1994). Le travail de groupe", "Les Editions de la Chenelière.",
     "À lire : l'ouvrage de référence sur le travail de groupe dans la classe hétérogène "
     "(tâches qui demandent l'apport de tous, statut des élèves).", False),
    # p. 9
    (9, "source", "Saleh, M., Lazonder, A. W.", "32(3), 314-331.",
     "Sur la coopération structurée en groupes hétérogènes et les élèves moyens (en anglais).",
     False),
]
