"""Passages annotés de Baudrit (2005), Revue française de pédagogie n°153, p. 121-149 (moteur : annoter.py)."""

SOURCE = "Baudrit_2005_RFP153_apprentissage_cooperatif_entraide.pdf"
PREMIERE_PAGE = 119         # page 1 du PDF = couverture Persée, page 3 du PDF = p. 121 de la revue
NOTE_X0 = 562               # bord gauche des notes (texte jusqu'à x = 535 ; en-tête Persée jusqu'à 555)
MODE = "fils"               # notes reliées au passage par un trait

# (page de la revue, catégorie, premiers mots, derniers mots, commentaire ou None, essentiel)
PASSAGES = [
    # p. 121
    (121, "contexte", "En général, la coopération a pour mérite", "très favorable à l’entraide.",
     "Référence : Baudrit, A. (2005). Apprentissage coopératif et entraide à l'école. <i>Revue "
     "française de pédagogie</i>, 153, 121-149. <b>Note de synthèse</b> : revue de recherches "
     "surtout américaines et australiennes, de la maternelle au collège. Pas d'expérimentation de "
     "l'auteur. Plusieurs études portent sur les mathématiques.", False),
    (121, "cle", "Tout d’abord, les groupes d’apprentissage coopératif", "issus de cultures",
     "Trois traits de l'apprentissage coopératif : des groupes hétérogènes, l'interdépendance "
     "(p. 122), parfois une compétition entre groupes, que beaucoup d'auteurs rejettent.", False),
    # p. 122
    (122, "cle", "peuvent atteindre leurs objectifs d’apprentissage si, et seulement si",
     "atteignent les leurs",
     "Définition de l'interdépendance (Johnson et Johnson, 1980, cités p. 122). Notre plan de "
     "travail n'en crée pas : chacun a sa fiche et peut réussir seul. C'est de l'<b>entraide</b>, "
     "pas de la coopération au sens strict (même remarque chez Buchs, p. 5).", True),
    (122, "cle", "Il y a d’abord aide et aide.", "donner simplement la réponse à un",
     "<b>Distinction centrale</b> : aide <i>élaborée</i> (explications, précisions) ou <i>non "
     "élaborée</i> (donner la réponse). Observée en mathématiques par Webb et Farivar (1994).",
     True),
    # p. 123
    (123, "methode", "Il peut s’agir d’explications, de pointage d’erreurs",
     "Gillies & Ashman, 1998)",
     "Trois formes d'aide utiles : expliquer, pointer l'erreur, donner une information. Elles "
     "peuvent servir de catégories pour la grille d'observation.", False),
    (123, "cle", "De nombreux éléments portent ainsi à croire", "nécessaire mais non suffisante.",
     "Thèse de départ : la coopération incite à l'entraide, mais ne suffit pas à la produire. "
     "L'auteur la révise en conclusion (p. 144).", False),
    # p. 125
    (125, "vigilance", "des aides substitutives au sens où l’aidant", "dans l’exécution de l’activité.",
     "Aide « substitutive » : l'aidant fait à la place, l'aidé reste passif. Observée en "
     "maternelle, mais le risque est le même au lycée (Bolon, p. 72).", False),
    (125, "methode", "Certains pratiquent également une aide dite", "acquière indépendance et maîtrise",
     "Aide « régressive » : l'aidant en fait de moins en moins. C'est l'aide à décrire aux "
     "élèves comme modèle.", False),
    # p. 126
    (126, "cle", "Les premiers tirent parti de leurs interventions", "Guichard, 2003)",
     "<b>Effet-tuteur</b> : expliquer oblige l'aidant à réorganiser ses connaissances. Argument "
     "pour les bons élèves : aider n'est pas perdre son temps. Même idée chez Buchs (p. 2) et "
     "Bolon (p. 66).", True),
    (126, "cle", "Les groupes d’apprentissage coopératif présentent souvent l’avantage",
     "dès que le problème apparaît.",
     "L'îlot fait apparaître les erreurs plus tôt que le professeur ne les verrait.", False),
    (126, "vigilance", "Parfois, des explications pertinentes ne sont pas toujours suivies",
     "Webb & Farivar, 1994)",
     "Une bonne explication peut rester sans effet : l'élève aidé ne la comprend pas (écart de "
     "niveau trop grand) ou ne la reçoit pas (élèves peu habitués à travailler ensemble). "
     "Argument pour une hétérogénéité restreinte (Buchs, p. 5).", False),
    # p. 127
    (127, "cle", "Pour optimiser les chances de recevoir une aide élaborée",
     "son manque de compréhension",
     "Pour recevoir une bonne aide, il faut une <b>demande claire</b>. Étude en mathématiques, "
     "au collège (12-13 ans) : Webb, Farivar et Mastergeorge (2002), cités p. 127. À enseigner : "
     "« je ne comprends pas pourquoi… » plutôt que « c'est quoi la réponse ? ».", True),
    (127, "methode", "Certains admettent qu’ils n’arrivent pas à résoudre",
     "ils copient sur leurs partenaires.",
     "Conduites de demande observées : ne pas demander, demander la réponse, renoncer, copier. "
     "<b>Catégories toutes prêtes pour la grille d'observation</b> (Q2).", True),
    (127, "vigilance", "seul un petit nombre d’élèves", "calculer pour trouver la solution",
     "Peu d'élèves insistent jusqu'à obtenir une explication.", False),
    (127, "vigilance", "Souvent, les élèves aidants se contentent d’indiquer",
     "ne sont pas exposées.",
     "En mathématiques, l'aidant donne souvent la procédure sans l'expliquer. Catégorie "
     "intermédiaire pour la grille : « montre comment faire », entre « donne la réponse » et "
     "« explique ».", False),
    # p. 128
    (128, "vigilance", "Force est de constater que l’apprentissage coopératif", "plus ou moins évoluées.",
     "Constat : au collège, l'entraide ne va pas de soi.", False),
    (128, "methode", "Il y aurait donc un réel intérêt à initier les élèves",
     "comprendre les notions en jeu.",
     "Structurer les groupes dès le départ (consignes, partage des tâches, écoute) : plusieurs "
     "études montrent plus de progrès. Même conclusion que Buchs (p. 3).", False),
    # p. 129
    (129, "methode", "Deux méthodes de recueil de données sont utilisées.",
     "interactions non spécifiques.",
     "Méthode de recherche : une grille de comportements (coopératif, non coopératif, travail "
     "individuel, inactif) et un classement des échanges verbaux. Modèle à simplifier pour notre "
     "grille.", False),
    # p. 130
    (130, "contexte", "Gillies (2003) a repris le protocole de recherche précédent",
     "groupes hétérogènes de quatre élèves sont constitués.",
     "L'étude la plus proche de nos classes : collège (13 ans et demi), groupes hétérogènes de "
     "quatre, mathématiques, sciences et anglais.", False),
    (130, "vigilance", "Cela dit, si en sciences et en anglais", "sensiblement équivalents.",
     "<b>Résultat important</b> : en mathématiques, préparer les élèves à coopérer n'a pas "
     "amélioré les acquis, contrairement aux sciences et à l'anglais.", True),
    # p. 131
    (131, "vigilance", "Il faut dire que les activités ne sont pas de même type.",
     "imposait aux membres des groupes",
     "Explication : les tâches de mathématiques sont fermées, un résultat est attendu ; elles "
     "laissent peu de place aux échanges (« surinfluence » de la tâche). Pour notre plan de "
     "travail : prévoir au moins une tâche qui demande d'expliquer ou de comparer des méthodes.",
     False),
    (131, "contexte", "Webb & Farivar (1994) sont à l’origine d’une étude",
     "apprentissages mathématiques.",
     "Étude en mathématiques (décimaux, fractions), élèves d'environ 12 ans, peu habitués au "
     "travail de groupe.", False),
    # p. 132
    (132, "methode", "ces apprentissages sont complétés par des activités relatives à la demande",
     "sollicitations des pairs, etc.)",
     "<b>Le contenu d'une préparation à l'entraide</b>, directement utilisable. Demander : "
     "choisir à qui, poser une question claire, insister. Aider : expliquer et non donner la "
     "solution, répondre précisément. À transformer en « règles de l'entraide » affichées "
     "dans l'îlot.", True),
    (132, "methode", "Les élèves de la condition expérimentale sont ensuite invités",
     "Farivar & Webb (1991)",
     "Les élèves remplissent une fiche sur l'aide donnée et reçue : c'est notre fiche de suivi.",
     False),
    (132, "methode", "Tous les groupes présentent un caractère hétérogène avec un",
     "deux élèves de niveau moyen.",
     "Composition des groupes de quatre : un élève de bon niveau, un faible, deux moyens.", False),
    (132, "cle", "Mais leurs progrès paraissent dépendre", "réelles acquisitions.",
     "<b>Pour les élèves faibles</b> : une aide qui donne la réponse « n'a pratiquement pas "
     "d'effets » ; une aide élaborée les fait progresser. C'est le cœur de l'hypothèse H2.",
     True),
    # p. 135
    (135, "cle", "Ce sont principalement les élèves de niveau faible", "l’aide des pairs.",
     "Ce sont surtout les élèves faibles qui profitent de l'aide des pairs, en lecture comme en "
     "mathématiques.", False),
    # p. 136
    (136, "methode", "La condition collaboration struc", "fournit des explications à leur sujet.",
     "Rôles tournants dans un groupe de quatre en mathématiques : lecteur, moniteur, contrôleur, "
     "scripteur (Fuchs et al., 2000). Idée pour l'îlot.", False),
    (136, "vigilance", "Mais il y a mathématiques et", "chargées en exigences d’ordre académique.",
     "« Il y a mathématiques et mathématiques » : tâches ouvertes (tâtonner, manipuler) ou "
     "exercices de calcul fermés. Les effets de l'entraide en dépendent.", False),
    (136, "vigilance", "Les élèves de niveau faible se comportent différemment",
     "comme si les groupes leur étaient moins",
     "Les élèves faibles participent davantage en binôme qu'en groupe de quatre. Piste : des "
     "binômes à l'intérieur de l'îlot.", False),
    # p. 137
    (137, "vigilance", "Dans ces conditions, les élèves de niveau faible sont contraints",
     "pour les élèves en difficulté.",
     "<b>Point faible de l'îlot hétérogène</b> : l'élève faible devient « suiveur ». Il reçoit "
     "de l'aide mais n'en donne jamais. Prévoir une tâche ou un rôle où il apporte quelque chose "
     "(vérifier, lire la consigne).", True),
    (137, "vigilance", "Les élèves de bon niveau pourraient voir les élèves faibles",
     "partenaires potentiels",
     "Les bons élèves préfèrent les élèves moyens comme partenaires : argument pour une "
     "hétérogénéité restreinte (Buchs, p. 5).", False),
    # p. 138
    (138, "cle", "paraît reposer sur une moins forte hétérogénéité", "se sentir utiles vis-à-vis de",
     "Des groupes moins hétérogènes rendent les échanges plus équilibrés : chacun peut se sentir "
     "utile. Rejoint Buchs (p. 5) et Feyfant (p. 13).", False),
    # p. 141
    (141, "vigilance", "Pour éviter de contrarier leurs partenaires",
     "toute implication dans l’activité collective.",
     "Entre amis, on évite le désaccord, ou l'on fait à la place de l'autre (« substitution de "
     "pensée »). Mais avec des non-amis, l'entraide est moindre : pas de partenaire idéal "
     "(p. 141).", False),
    # p. 142
    (142, "vigilance", "Ils pourraient également se contenter d’une aide exécutive",
     "solutions aux problèmes posés.",
     "« Aide exécutive » : l'élève ne veut que la solution.", False),
    (142, "vigilance", "Excepté lorsque les activi", "ils cherchent moins à leur venir en aide.",
     "<b>Bilan de l'auteur</b> : avec des exercices de mathématiques classiques, les élèves "
     "cherchent le résultat et s'occupent moins des difficultés des autres. Risque direct pour "
     "un plan de travail fait d'exercices.", True),
    (142, "cle", "Alors, plus l’initiation à l’ap", "en bénéficient pour leurs apprentissages.",
     "Avec des tâches plus ouvertes, plus les élèves sont préparés, meilleure est l'aide, et "
     "plus les élèves faibles en profitent.", False),
    # p. 143
    (143, "cle", "Ici, les vertus de l’observation", "pour résoudre son problème",
     "Paradoxe : l'élève faible, peu actif dans le groupe, progresse quand même, par "
     "« observation active » (Winnykamen, 1990, citée p. 143). L'exercice final fait seul "
     "montre s'il a repris la méthode.", False),
    (143, "cle", "Une distinction a déjà été faite entre interdépendance mécanique",
     "cumul des productions individuelles.",
     "Interdépendance « mécanique » : on se partage le travail et on additionne. Interdépendance "
     "« fonctionnelle » (p. 144) : rôles qui tournent, coordination étroite ; c'est elle qui "
     "favorise l'entraide.", False),
    # p. 144
    (144, "vigilance", "N’oublions pas qu’une aide trop élaborée", "interdire toute autonomie.",
     "Les limites rappelées en conclusion : aide parfois trop élaborée, élèves faibles en "
     "retrait, dépendance aux autres. D'où l'<b>exercice final fait seul</b>.", True),
    (144, "cle", "Un trop-plein d’interactions peut toujours masquer",
     "en matière d’assistance réciproque.",
     "Phrase à citer : beaucoup d'échanges ne veut pas dire beaucoup d'entraide. Il faut "
     "observer la nature des aides, pas seulement leur nombre.", True),
    # Bibliographie
    (146, "source", "GILLIES R. (2003)", "n° 1, p. 137-147.",
     "Étude au collège (groupes structurés ou non, trois disciplines).", False),
    (147, "source", "MARCHIVE A. (1997)", "n° 30, p. 29-42.",
     "Seule source en français sur la tutelle entre pairs et son « usage didactique ».", False),
    (149, "source", "WEBB N. M. & FARIVAR S. (1994)", "mathematics",
     "L'étude source sur l'aide élaborée en mathématiques (collège).", False),
    (149, "source", "WEBB N. M. ; FARIVAR S. & MASTERGEORGE A. M. (2002)", "p. 13-20.",
     "Article court et pratique : comment obtenir une aide productive.", False),
]
