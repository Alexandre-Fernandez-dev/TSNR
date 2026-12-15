# Consignes pour Claude Code — dépôt TSNR

TSNR d'Alexandre (INSPÉ de Créteil, DIU 50 mathématiques, 2026-2027) : travail de groupe sur la différenciation pédagogique en îlots. PIX EDU est un sujet séparé, dans un autre dépôt. Lire d'abord `README.md` : c'est la synthèse et l'état du travail. Répondre et rédiger en français.

## Le dépôt est public

- Ne jamais committer un fichier ignoré par `.gitignore`, ni en recopier le contenu dans un fichier suivi. Avant chaque commit : `git status --ignored` et relecture du diff.
- Restent en local seulement (sur l'ordinateur d'Alexandre) :
  - `../Documents INSPE/` (hors du dépôt) : documents internes de l'INSPÉ (cadrages, fiche PIX) ;
  - `1_Cadrage/Retours_formateurs_*.md` : retours des formateurs ;
  - `3_Redaction/` : brouillon du groupe et remarques sur ce brouillon ;
  - `2_Recherches/Textes/` et `Lectures_annotees/` : articles en PDF (droits des auteurs). Les PDF annotés sont partagés au groupe sur un Drive, par lien.
- Dans les fichiers suivis : aucun nom de collègue, de formateur ou d'élève, aucune donnée d'élève, aucun avis sur le travail des collègues, aucun lien vers le dossier Drive partagé (il contient les PDF).
- Committer seulement à la demande d'Alexandre.

## Session dans le cloud

Une session cloud ne voit que la partie publique : ni les PDF, ni les fichiers privés, ni la mémoire locale de Claude. Elle peut travailler sur les notes, la synthèse et la problématique. Lire ou annoter un article se fait depuis l'ordinateur d'Alexandre. Persée et HAL bloquent les téléchargements automatiques : lui demander de télécharger l'article.

## Rédaction

- Phrases courtes, vocabulaire de l'enseignement des mathématiques, typographie française.
- Toute citation est relevée dans le texte d'origine, entre guillemets, avec sa page. Ne jamais citer un auteur d'après une source secondaire sans le dire (« cité par »).
- L'usage de l'IA générative doit être déclaré dans le TSNR et le portfolio (exigence du cadrage). Garder l'avertissement en tête du `README.md`.
- Le dépôt est aussi un site web (GitHub Pages, `_config.yml`) : le `README.md` en est l'accueil. Les liens entre pages sont des liens Markdown relatifs vers les `.md` (avec ancre si besoin, au format des titres GitHub) ; chaque page commence et finit par la barre de navigation commune. Sur le site, une barre de navigation fixe (`_layouts/default.html`, liste `navigation` de `_config.yml`, avec un libellé `court` pour le téléphone) remplace ces lignes ; la mise en forme propre au site est dans `assets/css/perso.css` (par-dessus le thème Cayman). Le bouton ◐ de la barre passe du thème clair (ardoise) au thème sombre (liste `couleurs` de `_config.yml` ; d'autres couleurs claires sont prêtes, en commentaire dans `perso.css`). Tant que le visiteur n'a pas cliqué sur ◐, le thème suit le réglage clair/sombre de son appareil. Le script du layout ajoute le sommaire sur le côté (grands écrans, pages d'au moins trois parties) et le bouton « haut de page ». Une nouvelle page s'ajoute à la barre Markdown de toutes les pages, à la liste `navigation` et à la partie 11 du README. Pas de `{{` ni de `{%` dans les `.md` (Jekyll les interprète).
- Tenir à jour le `README.md` (date de l'état, sommaire, calendrier, prochaines étapes) après chaque avancée, sans dupliquer le détail des autres fichiers : y renvoyer.

## Annoter un article (en local)

1. `pip install pymupdf` (dans un venv si besoin).
2. Créer `2_Recherches/Annotation/passages_<nom>.py` sur le modèle de `passages_buchs.py` (texte sur une colonne, `MODE = "fils"`) ou de `passages_feyfant.py` (plusieurs colonnes, `MODE = "numeros"`). Chaque passage est repéré par ses premiers et ses derniers mots.
3. Lancer `python3 2_Recherches/Annotation/annoter.py <nom>` : le PDF de `Textes/` devient `Lectures_annotees/<nom>_Annote.pdf`. Vérifier le rendu de quelques pages (par exemple `pdftoppm -r 70 -png`).
4. Ajouter la note de lecture dans `2_Recherches/Notes_de_lecture.md`, puis mettre à jour le `README.md`.
