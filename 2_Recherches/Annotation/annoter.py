#!/usr/bin/env python3
"""Lectures annotées pour le TSNR : surlignages et notes dans la marge des PDF de ../Textes/.

Produit, pour chaque texte, ../Lectures_annotees/<nom>_Annote.pdf (l'original n'est pas modifié) :
- surlignages (annotations PDF, modifiables dans la visionneuse) avec cinq couleurs :
  jaune = idée clé, vert = méthode et observables, orange = vigilance (analyse a priori),
  bleu = contexte et limites, violet = sources à lire ;
- la page est élargie à droite ; les commentaires sont écrits dans cette marge. Chaque
  commentaire est aussi le texte de la note du surlignage (liste des annotations).
  Mode « fils » (texte sur une colonne) : un trait relie le passage à sa note.
  Mode « numeros » (texte sur plusieurs colonnes) : un numéro devant le passage, le même sur la note.

Les passages de chaque document sont dans passages_<nom>.py (SOURCE, PREMIERE_PAGE, NOTE_X0,
MODE, PASSAGES). Ils sont repérés par leurs premiers et derniers mots ; la comparaison ignore
la ponctuation, les espaces et les coupures de mots en fin de ligne. Le script signale les
passages qu'il ne trouve pas.

Relancer (PyMuPDF requis : pip install pymupdf, par exemple dans un venv) :
    python3 annoter.py               # tous les documents
    python3 annoter.py buchs         # un ou plusieurs : bolon, buchs, feyfant...
"""
import re
import runpy
import sys
import unicodedata
from pathlib import Path

import pymupdf

ICI = Path(__file__).resolve().parent
TEXTES = ICI.parent / "Textes"
ANNOTES = ICI.parent / "Lectures_annotees"
LARGEUR_NOTE = 240          # largeur des notes (pt)
MARGE_DROITE = 10           # entre les notes et le bord de la page élargie
RETRAIT_NUMERO = 8          # place laissée au numéro dans une note (mode « numeros »)
SUJET = ("Sujet : la différenciation (mêmes apprentissages, chemins différents) ; "
         "l'entraide en îlots est l'un des chemins.")
SIGNATURE = "Annotations : Claude, 15/12/2026."

COULEURS = {  # surlignage, fond de la note, bord
    "cle":       ((1.00, 0.92, 0.25), (1.00, 0.97, 0.82), (0.80, 0.65, 0.00)),
    "methode":   ((0.55, 0.90, 0.45), (0.90, 0.98, 0.88), (0.20, 0.55, 0.20)),
    "vigilance": ((1.00, 0.68, 0.35), (1.00, 0.93, 0.85), (0.85, 0.42, 0.05)),
    "contexte":  ((0.60, 0.82, 1.00), (0.90, 0.95, 1.00), (0.20, 0.45, 0.75)),
    "source":    ((0.82, 0.68, 1.00), (0.95, 0.92, 1.00), (0.50, 0.30, 0.70)),
}
LIBELLES = {
    "cle": "Idée clé, cadre théorique",
    "methode": "Méthode, observables, évaluation",
    "vigilance": "Vigilance (analyse a priori)",
    "contexte": "Contexte et limites du texte",
    "source": "Source à lire",
}
CSS = ("body, p {margin: 0; padding: 0;} "
       "* {font-family: sans-serif; font-size: 8pt; line-height: 1.22; color: #222;}")


def norm(texte):
    """Texte comparable : minuscules, sans ponctuation, espaces ni tirets."""
    t = unicodedata.normalize("NFKC", texte).replace("’", "'").lower()
    return re.sub(r"[^\w]", "", t)


def chercher(mots, debut, fin):
    """Indices (dans mots) du premier et du dernier mot du passage, ou None.

    Les mots de la page sont mis bout à bout sans séparateur : un mot coupé en fin de ligne
    (« appren- » + « tissage ») se retrouve entier.
    """
    morceaux, proprio = [], []
    for i, m in enumerate(mots):
        n = norm(m[4])
        morceaux.append(n)
        proprio.extend([i] * len(n))
    chaine = "".join(morceaux)
    d, f = norm(debut), norm(fin)
    a = chaine.find(d)
    if a < 0:
        return None
    b = chaine.find(f, a)
    if b < 0:
        return None
    return proprio[a], proprio[b + len(f) - 1]


def debut_ligne(mots, i):
    """Abscisse du début de la ligne du mot i (même paragraphe, même hauteur)."""
    m = mots[i]
    cy = (m[1] + m[3]) / 2
    return min(w[0] for w in mots if w[5] == m[5] and abs((w[1] + w[3]) / 2 - cy) < 2)


def rects_lignes(mots, i, j):
    """Un rectangle par ligne de texte couverte par les mots i..j.

    Les morceaux d'une même ligne (même paragraphe, même hauteur) sont réunis : une ligne
    très justifiée est parfois découpée par l'extraction.
    """
    lignes = []  # [paragraphe, centre vertical, rectangle]
    for m in mots[i:j + 1]:
        r = pymupdf.Rect(m[:4])
        cy = (r.y0 + r.y1) / 2
        for ligne in lignes:
            if ligne[0] == m[5] and abs(ligne[1] - cy) < 2:
                ligne[2] |= r
                break
        else:
            lignes.append([m[5], cy, r])
    return sorted((ligne[2] for ligne in lignes), key=lambda r: (r.y0, r.x0))


_mesure = pymupdf.open()


def hauteur(html, largeur):
    page = _mesure.new_page(width=largeur + 20, height=2000)
    reste, _ = page.insert_htmlbox(pymupdf.Rect(0, 0, largeur, 2000), html, css=CSS)
    _mesure.delete_page(-1)
    return 2000 - reste


def html_note(texte, essentiel):
    tete = "<b>Essentiel. </b>" if essentiel else ""
    return f"<p>{tete}{texte}</p>"


def placer(notes, haut, bas):
    """Positions verticales des notes (sans chevauchement, dans la page)."""
    y = haut
    for n in notes:
        n["y"] = max(n["cible"], y)
        y = n["y"] + n["h"] + 4
    if notes and notes[-1]["y"] + notes[-1]["h"] > bas:
        limite = bas
        for n in reversed(notes):
            n["y"] = min(n["y"], limite - n["h"])
            limite = n["y"] - 4


def pastille(page, cx, cy, numero, couleur):
    """Disque de couleur avec un numéro blanc, centré en (cx, cy)."""
    page.draw_circle((cx, cy), 5.4, color=(1, 1, 1), fill=couleur, width=0.6)
    texte = str(numero)
    taille = 6.5 if numero < 10 else 5.6
    largeur = pymupdf.get_text_length(texte, fontname="hebo", fontsize=taille)
    page.insert_text((cx - largeur / 2, cy + taille * 0.36), texte,
                     fontname="hebo", fontsize=taille, color=(1, 1, 1))


def legende(page, x0, x1, numeros):
    lignes = "".join(
        f'<p><span style="background-color: rgb({int(c[0][0]*255)},{int(c[0][1]*255)},'
        f'{int(c[0][2]*255)})">&nbsp;&nbsp;&nbsp;&nbsp;</span>&nbsp; {LIBELLES[k]}</p>'
        for k, c in COULEURS.items())
    renvoi = ("Les numéros relient chaque passage à sa note. " if numeros else "")
    html = ("<p><b>Lecture annotée pour le TSNR</b></p>"
            f"<p>{SUJET}</p>"
            f"{lignes}"
            f"<p><b>Essentiel</b> = à reprendre dans le TSNR. {renvoi}Les notes sont aussi "
            f"dans la liste des annotations de la visionneuse. {SIGNATURE}</p>")
    h = hauteur(html, x1 - x0 - 6)
    r = pymupdf.Rect(x0, 30, x1, 30 + h + 8)
    page.draw_rect(r, color=(0.4, 0.4, 0.4), fill=(0.97, 0.97, 0.97), width=0.6)
    page.insert_htmlbox(r + (3, 4, -3, 0), html, css=CSS)
    return r.y1 + 8


def annoter(nom):
    conf = runpy.run_path(str(ICI / f"passages_{nom}.py"))
    source = TEXTES / conf["SOURCE"]
    sortie = ANNOTES / (source.stem + "_Annote.pdf")
    premiere, x0, mode = conf["PREMIERE_PAGE"], conf["NOTE_X0"], conf["MODE"]
    numeros = mode == "numeros"
    x1 = x0 + LARGEUR_NOTE
    barre_x = x0 - 7.5
    retrait = RETRAIT_NUMERO if numeros else 0
    largeur_texte = LARGEUR_NOTE - 6 - retrait

    doc = pymupdf.open(source)
    for page in doc:
        page.set_mediabox(pymupdf.Rect(0, 0, x1 + MARGE_DROITE, page.rect.height))

    par_page = {}
    manquants = []
    for num, cat, debut, fin, texte, essentiel in conf["PASSAGES"]:
        idx = num - premiere
        page = doc[idx]
        mots = page.get_text("words")
        res = chercher(mots, debut, fin)
        if res is None:
            manquants.append((num, debut))
            continue
        rects = rects_lignes(mots, *res)
        surl, fond, bord = COULEURS[cat]
        annot = page.add_highlight_annot(quads=[r.quad for r in rects])
        annot.set_colors(stroke=surl)
        annot.set_info(title="Claude (TSNR)",
                       content=(("Essentiel. " if essentiel else "") + re.sub("<[^>]+>", "", texte))
                       if texte else LIBELLES[cat])
        annot.update()
        haut, bas = rects[0].y0, rects[-1].y1
        if not numeros:
            page.draw_line((barre_x, haut), (barre_x, bas), color=bord, width=2.2)
        if texte:
            html = html_note(texte, essentiel)
            par_page.setdefault(idx, []).append(
                {"cible": haut - 2, "haut": haut, "debut": rects[0],
                 "x_ligne": debut_ligne(mots, res[0]),
                 "h": hauteur(html, largeur_texte) + 6,
                 "html": html, "fond": fond, "bord": bord, "ess": essentiel})

    for idx, notes in par_page.items():
        page = doc[idx]
        notes.sort(key=lambda n: (n["cible"], n["debut"].x0))
        haut_page = legende(page, x0, x1, numeros) if idx == 0 else 25
        placer(notes, haut_page, page.rect.height - 20)
        for k, n in enumerate(notes, start=1):
            r = pymupdf.Rect(x0, n["y"], x1, n["y"] + n["h"])
            if not numeros:
                page.draw_line((barre_x, n["haut"] + 3), (x0, r.y0 + 6), color=n["bord"], width=0.6)
            page.draw_rect(r, color=n["bord"], fill=n["fond"], width=1.2 if n["ess"] else 0.5)
            page.insert_htmlbox(r + (3 + retrait, 3.5, -3, 0), n["html"], css=CSS)
            if numeros:
                d = n["debut"]
                pastille(page, n["x_ligne"] - 6.5, (d.y0 + d.y1) / 2, k, n["bord"])
                pastille(page, x0, r.y0 + 7, k, n["bord"])
    if 0 not in par_page:
        legende(doc[0], x0, x1, numeros)

    doc.subset_fonts()
    doc.save(sortie, garbage=3, deflate=True)
    total = len(conf["PASSAGES"])
    print(f"{nom} : {total - len(manquants)}/{total} passages annotés -> {sortie.name}")
    for num, debut in manquants:
        print(f"  introuvable p. {num} : « {debut} »", file=sys.stderr)
    return len(manquants)


def main():
    noms = sys.argv[1:] or sorted(p.stem.removeprefix("passages_")
                                  for p in ICI.glob("passages_*.py"))
    return 1 if sum(annoter(n) for n in noms) else 0


if __name__ == "__main__":
    sys.exit(main())
