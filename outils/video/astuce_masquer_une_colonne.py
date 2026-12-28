"""Vidéo verticale « Masquer une colonne : clic droit, Masquer » — Tableur Malin.

Usage : python3 astuce_masquer_une_colonne.py <dossier_polices> <sortie.mp4> [--apercu dossier]
Même langage visuel que astuce_ctrl_e.py (papier quadrillé, cellule active verte, barre de formule,
ombres franches jaunes). Chaque image est dessinée avec Pillow et envoyée à ffmpeg.
"""
import os
import subprocess
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

from son import bande_son

W, H, FPS = 1080, 1920, 30
VERT_NUIT = (15, 61, 46)
VERT = (30, 142, 90)
JAUNE = (255, 216, 77)
PAPIER = (255, 255, 255)
GRILLE = (225, 233, 227)
TRAIT = (195, 207, 199)
ENTETE = (238, 243, 239)
ENCRE = (27, 36, 32)
GRIS = (88, 106, 97)

POLICES = sys.argv[1]
SORTIE = sys.argv[2]


def titre(taille, graisse=800):
    f = ImageFont.truetype(os.path.join(POLICES, "bricolage.ttf"), taille)
    f.set_variation_by_axes([graisse])
    return f


def mono(taille, gras=False):
    return ImageFont.truetype(os.path.join(POLICES, "mono700.ttf" if gras else "mono400.ttf"), taille)


F_CAPTION = titre(78)
F_HOOK = titre(104)
F_SUB = titre(56, 700)
F_MARQUE = titre(42, 800)
F_CELL = titre(40, 500)
F_CELL_B = titre(40, 750)
F_HEAD = titre(30, 600)
F_KEY = titre(60, 750)
F_KEY_XL = titre(150, 800)
F_MONO = mono(40, True)
F_MONO_L = mono(40)
F_NOTE = titre(42, 500)
F_SHEETS = titre(44, 700)

F_KEY_L = titre(88, 800)
F_FIN = titre(92)
F_MENU = titre(38, 600)
F_MENU_B = titre(38, 800)


X0, X1 = 60, 960          # largeur utile (les boutons des applis recouvrent le bord droit)
W_NUM, W_A, W_B, W_C = 70, 260, 240, 280
XS = [X0, X0 + W_NUM, X0 + W_NUM + W_A, X0 + W_NUM + W_A + W_B, X0 + W_NUM + W_A + W_B + W_C]
X_DROITE = XS[-1]
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 88          # tableau : ligne des lettres, ligne de titres, six factures
DUREE_TOTALE = 0.0        # renseignée plus bas (barre de progression)


def ease(x):
    x = max(0.0, min(1.0, x))
    return 1 - (1 - x) ** 3


def mix(a, b, k):
    k = max(0.0, min(1.0, k))
    return tuple(int(a[i] + (b[i] - a[i]) * k) for i in range(3))


def fond(sombre=False):
    base = VERT_NUIT if sombre else PAPIER
    ligne = mix(VERT_NUIT, PAPIER, 0.09) if sombre else GRILLE
    im = Image.new("RGB", (W, H), base)
    d = ImageDraw.Draw(im)
    for x in range(0, W, 60):
        d.line((x, 0, x, H), fill=ligne, width=2)
    for y in range(0, H, 60):
        d.line((0, y, W, y), fill=ligne, width=2)
    return im


FOND_CLAIR, FOND_SOMBRE = fond(False), fond(True)


def entete(d, t_global, sombre=False):
    """Bandeau de marque + barre de progression, comme l'en-tête du site."""
    c = PAPIER if sombre else VERT_NUIT
    if not sombre:
        d.rectangle((0, 0, W, 186), fill=PAPIER)
    d.rectangle((60, 96, 100, 136), outline=JAUNE if sombre else VERT, width=6)
    d.rectangle((92, 128, 108, 144), fill=JAUNE if sombre else VERT, outline=VERT_NUIT if sombre else PAPIER, width=3)
    d.text((126, 88), "Tableur Malin", font=F_MARQUE, fill=c)
    d.rectangle((0, 186, W, 192), fill=mix(VERT_NUIT, PAPIER, 0.25) if sombre else VERT_NUIT)
    if DUREE_TOTALE:
        d.rectangle((0, 186, int(W * t_global / DUREE_TOTALE), 192), fill=JAUNE)


def boite(d, box, fond_=PAPIER, bord=VERT, epaisseur=8, ombre=None, decal=12, poignee=False):
    x1, y1, x2, y2 = box
    if ombre:
        d.rectangle((x1 + decal, y1 + decal, x2 + decal, y2 + decal), fill=ombre)
    d.rectangle(box, fill=fond_, outline=bord, width=epaisseur)
    if poignee:
        d.rectangle((x2 - 14, y2 - 14, x2 + 12, y2 + 12), fill=bord, outline=PAPIER, width=4)


def barre_formule(d, ref, contenu, y=Y_FX, x1=X0, x2=X1, curseur=False, zone=0.0, curseur_ref=False):
    """zone : 0 → 1, surlignage de la zone Nom (à gauche). curseur_ref : curseur de saisie dans la zone Nom."""
    d.rectangle((x1, y, x2, y + 84), fill=PAPIER, outline=TRAIT, width=3)
    xs = x1 + 150                       # séparateur placé pour une référence de quatre caractères (A250)
    if zone > 0:
        d.rectangle((x1 + 10, y + 10, xs + 2, y + 86), fill=mix(PAPIER, JAUNE, zone))
        d.rectangle((x1, y, xs - 8, y + 76), fill=mix(PAPIER, (255, 247, 214), zone), outline=mix(TRAIT, VERT, zone),
                    width=6)
    d.text((x1 + 24, y + 18), ref, font=F_MONO if zone > 0 else F_MONO_L, fill=ENCRE if zone > 0 else GRIS)
    if curseur_ref:
        w = d.textlength(ref, font=F_MONO)
        d.rectangle((x1 + 27 + w, y + 16, x1 + 31 + w, y + 62), fill=ENCRE)
    if zone <= 0:
        d.line((xs, y + 14, xs, y + 70), fill=TRAIT, width=3)
    d.text((xs + 24, y + 18), "fx", font=F_MONO, fill=VERT)
    d.text((xs + 100, y + 18), contenu, font=F_MONO, fill=ENCRE)
    if curseur:
        w = d.textlength(contenu, font=F_MONO)
        d.rectangle((xs + 104 + w, y + 18, xs + 108 + w, y + 66), fill=ENCRE)


def touche(d, x, cy, texte, police, enfonce=0.0, ombre=JAUNE):
    """Dessine une touche dont le bord gauche est en x ; enfonce : 0 → 1."""
    pad = int(police.size * 0.55)
    w = d.textlength(texte, font=police)
    bw, bh = w + pad * 2, police.size * 1.75
    dec = int(police.size * 0.2)
    k = int(dec * enfonce)
    y1 = cy - bh / 2
    d.rounded_rectangle((x + dec, y1 + dec, x + bw + dec, y1 + bh + dec), 16, fill=ombre)
    d.rounded_rectangle((x + k, y1 + k, x + bw + k, y1 + bh + k), 16,
                        fill=mix(PAPIER, JAUNE, enfonce), outline=ENCRE, width=5)
    d.text((x + k + pad, y1 + k + (bh - police.size) / 2 - police.size * 0.13), texte, font=police, fill=ENCRE)


def fleche(d, x, y):
    """Pointeur de souris classique, pointe en (x, y)."""
    pts = [(0, 0), (0, 58), (15, 44), (26, 68), (38, 62), (27, 39), (46, 39)]
    d.polygon([(x + a + 5, y + b + 5) for a, b in pts], fill=(120, 130, 124))
    d.polygon([(x + a, y + b) for a, b in pts], fill=PAPIER, outline=ENCRE)
    d.line([(x + a, y + b) for a, b in pts] + [(x, y)], fill=ENCRE, width=4)


def onde(d, x, y, k):
    """Cercle qui s'élargit à l'endroit du clic. k : 0 → 1."""
    if 0 < k < 1:
        r = 18 + 60 * ease(k)
        d.ellipse((x - r, y - r, x + r, y + r), outline=mix(VERT_NUIT, PAPIER, k * 0.7), width=7)



# ---------- données : une liste de prix, dont on veut cacher la colonne « Prix d'achat » ----------
LIGNES = [("Produit", "Prix d'achat", "Prix de vente"), ("Stylo", "0,40 €", "1,20 €"), ("Cahier", "1,10 €", "2,90 €"),
          ("Classeur", "1,80 €", "4,50 €"), ("Agenda", "3,20 €", "7,90 €"), ("Trousse", "2,50 €", "6,00 €")]
NV = len(LIGNES)
W_A2, W_B2, W_C2 = 220, 290, 290
X_A = X0 + W_NUM
X_B = X_A + W_A2
X_DROITE = X_B + W_B2 + W_C2
BAS = Y0 + RH * (NV + 1)
SEL = mix(PAPIER, VERT, 0.16)
SEL_TETE = mix(PAPIER, VERT, 0.45)


def y_ligne(r):
    return Y0 + RH * r


def colonne_b(sel, flash):
    """Image de la colonne B entière (lettre comprise), recadrée ensuite à sa largeur du moment."""
    im = Image.new("RGB", (W_B2, BAS - Y0), PAPIER)
    d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W_B2, RH), fill=SEL_TETE if sel else ENTETE)
    if sel or flash > 0:
        d.rectangle((0, RH, W_B2, BAS - Y0), fill=SEL if sel else mix(PAPIER, (255, 247, 214), flash))
    else:
        d.rectangle((0, RH, W_B2, 2 * RH), fill=mix(PAPIER, VERT, 0.14))
    w = d.textlength("B", font=F_HEAD)
    d.text(((W_B2 - w) / 2, 26), "B", font=F_HEAD, fill=VERT_NUIT if sel else GRIS)
    for r, v in enumerate(LIGNES, 1):
        f = F_CELL_B if r == 1 else F_CELL
        w = d.textlength(v[1], font=f)
        d.text((18 if r == 1 else W_B2 - 18 - w, RH * r + 18), v[1], font=f, fill=VERT_NUIT if r == 1 else ENCRE)
        d.line((0, RH * r, W_B2, RH * r), fill=TRAIT, width=2)
    return im


def tableau(im, d, ouv=1.0, sel=False, flash=0.0, double=0.0):
    """ouv : 1 → 0, largeur de la colonne B. sel : colonne B sélectionnée. flash : éclat de B quand elle revient.
    double : 0 → 1, éclat jaune du double trait qui signale la colonne masquée."""
    wb = int(round(W_B2 * ouv))
    x_c = X_B + wb
    d.rectangle((X0 + 14, Y0 + 14, X_DROITE + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, X_DROITE, BAS), fill=PAPIER)
    d.rectangle((X0, Y0, X_DROITE, Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, X_A, BAS), fill=ENTETE)
    d.rectangle((X_A, y_ligne(1), X_B, y_ligne(1) + RH), fill=mix(PAPIER, VERT, 0.14))
    # colonne A
    w = d.textlength("A", font=F_HEAD)
    d.text(((X_A + X_B - w) / 2, Y0 + 26), "A", font=F_HEAD, fill=GRIS)
    for r, v in enumerate(LIGNES, 1):
        y = y_ligne(r)
        w = d.textlength(str(r), font=F_HEAD)
        d.text((X0 + (W_NUM - w) / 2, y + 26), str(r), font=F_HEAD, fill=GRIS)
        d.text((X_A + 18, y + 18), v[0], font=F_CELL_B if r == 1 else F_CELL, fill=VERT_NUIT if r == 1 else ENCRE)
    # colonne B, recadrée à sa largeur du moment
    if wb > 0:
        im.paste(colonne_b(sel, flash).crop((0, 0, wb, BAS - Y0)), (X_B, Y0))
    # colonne C, puis colonnes vides D, E… jusqu'au bord du cadre
    d.rectangle((x_c, y_ligne(1), min(X_DROITE, x_c + W_C2), y_ligne(1) + RH), fill=mix(PAPIER, VERT, 0.14))
    w = d.textlength("C", font=F_HEAD)
    d.text((x_c + (W_C2 - w) / 2, Y0 + 26), "C", font=F_HEAD, fill=GRIS)
    for r, v in enumerate(LIGNES, 1):
        f = F_CELL_B if r == 1 else F_CELL
        w = d.textlength(v[2], font=f)
        d.text((x_c + 18 if r == 1 else x_c + W_C2 - 18 - w, y_ligne(r) + 18), v[2], font=f,
               fill=VERT_NUIT if r == 1 else ENCRE)
    bords = [X0, X_A, X_B, x_c]
    x, lettres = x_c + W_C2, "DEF"
    for lettre in lettres:
        if x >= X_DROITE:
            break
        bords.append(x)
        if X_DROITE - x > 90:
            w = d.textlength(lettre, font=F_HEAD)
            d.text((x + (min(X_DROITE - x, W_C2) - w) / 2, Y0 + 26), lettre, font=F_HEAD, fill=GRIS)
        x += W_C2
    for r in range(1, NV + 1):
        d.line((X0, y_ligne(r), X_B, y_ligne(r)), fill=TRAIT, width=2)
        d.line((x_c, y_ligne(r), X_DROITE, y_ligne(r)), fill=TRAIT, width=2)
    for x in bords:
        d.line((x, Y0, x, BAS), fill=TRAIT, width=2)
    if sel and wb > 0:
        d.rectangle((X_B, Y0, x_c, BAS), outline=VERT, width=6)
    if wb == 0:        # double trait entre A et C : une colonne est masquée ici
        if double > 0:
            d.rectangle((X_B - 16, Y0 + 4, X_B + 16, BAS - 4), fill=mix(PAPIER, JAUNE, double))
        d.line((X_B - 5, Y0, X_B - 5, Y0 + RH), fill=VERT_NUIT, width=4)
        d.line((X_B + 5, Y0, X_B + 5, Y0 + RH), fill=VERT_NUIT, width=4)
        d.line((X_B, Y0 + RH, X_B, BAS), fill=mix(TRAIT, VERT_NUIT, 0.5), width=4)
    if not sel and wb == W_B2 and flash == 0:      # cellule active : A1
        d.rectangle((X_A, y_ligne(1), X_B, y_ligne(1) + RH), outline=VERT, width=8)
        d.rectangle((X_B - 13, y_ligne(1) + RH - 13, X_B + 11, y_ligne(1) + RH + 11), fill=VERT, outline=PAPIER,
                    width=3)
    d.rectangle((X0, Y0, X_DROITE, BAS), outline=VERT_NUIT, width=3)


def legende(d, lignes, k):
    """Cellule active contenant la consigne. k : apparition 0 → 1."""
    boite(d, (X0, Y_CAP, X1, Y_CAP + H_CAP), ombre=JAUNE, decal=14, poignee=True)
    dy = int((1 - k) * 26)
    c = mix(PAPIER, VERT_NUIT, k)
    y = Y_CAP + 46 + dy
    for l in lignes:
        d.text((X0 + 44, y), l, font=F_CAPTION, fill=c)
        y += 96


MENU = ["Couper", "Copier", "Insertion", "Supprimer", "Masquer", "Afficher"]
MENU_X, MENU_Y, MENU_W, MENU_H = 500, 800, 400, 74
I_MASQUER = MENU.index("Masquer")


def menu_contextuel(d, k, survol):
    """Menu du clic droit sur un en-tête de colonne (simplifié). k : apparition 0 → 1. survol : élément survolé."""
    if k <= 0:
        return
    h = int((MENU_H * len(MENU) + 20) * k)
    d.rectangle((MENU_X + 12, MENU_Y + 12, MENU_X + MENU_W + 12, MENU_Y + h + 12), fill=VERT_NUIT)
    d.rectangle((MENU_X, MENU_Y, MENU_X + MENU_W, MENU_Y + h), fill=PAPIER, outline=VERT_NUIT, width=4)
    for i, nom in enumerate(MENU):
        y = MENU_Y + 10 + i * MENU_H
        if y + MENU_H > MENU_Y + h:
            break
        if i == survol:
            d.rectangle((MENU_X + 8, y, MENU_X + MENU_W - 8, y + MENU_H), fill=JAUNE)
        if i in (2, 4):
            d.line((MENU_X + 16, y, MENU_X + MENU_W - 16, y), fill=TRAIT, width=2)
        d.text((MENU_X + 36, y + 14), nom, font=F_MENU_B if i == survol else F_MENU, fill=ENCRE)


def glisse(a, b, k):
    k = ease(k)
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)


# ---------- scènes : chacune renvoie une image pour l'instant t (secondes) ----------

ACCROCHE = ["Cacher une", "colonne sans", "la supprimer ?"]
SOUS_ACCROCHE = "Deux clics suffisent"


def s_accroche(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)
    barre_formule(d, "A1", "=ASTUCE(AUJOURDHUI())", y=470, x1=60, x2=960)
    boite(d, (60, 590, 950, 1060), ombre=JAUNE, decal=16, poignee=True)
    reste = int(max(0, t - 0.15) / 0.036)
    y = 640
    for i, l in enumerate(ACCROCHE):
        vis = l[: max(0, min(len(l), reste))]
        d.text((100, y), vis, font=F_HOOK, fill=VERT_NUIT)
        en_cours = 0 <= reste <= len(l) and not (reste == len(l) and i < 2)
        fini = i == 2 and reste > len(l)
        if en_cours or (fini and int(t * 3) % 2 == 0):
            w = d.textlength(vis, font=F_HOOK)
            d.rectangle((108 + w, y + 14, 116 + w, y + 112), fill=VERT)
        reste -= len(l)
        y += 124
    if t > 1.7:
        k = ease((t - 1.7) / 0.3)
        dy = int((1 - k) * 40)
        x1, y1 = 60, 1160 + dy
        x2, y2 = x1 + 80 + int(d.textlength(SOUS_ACCROCHE, font=F_SUB)), y1 + 130
        d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=mix(PAPIER, JAUNE, k))
        d.rectangle((x1, y1, x2, y2), fill=mix(PAPIER, VERT_NUIT, k))
        d.text((x1 + 40, y1 + 30), SOUS_ACCROCHE, font=F_SUB, fill=mix(VERT_NUIT, PAPIER, k))
    return im


# Repères de la démonstration (secondes depuis le début de la scène)
T_CD = 1.3                  # clic droit sur la lettre B
T_CAP2 = 2.1                # « Puis cliquez sur Masquer »
T_M = 3.5                   # clic sur Masquer
T_CAP3 = 4.5                # « Colonne cachée, rien n'est effacé »
T_CAP4 = 7.3                # « Pour la revoir : double-clic ici »
T_DC = 9.0                  # double-clic sur le double trait
D_DEMO = 11.6
P_DEPART = (760, 1420)
P_LETTRE = (X_B + W_B2 // 2, Y0 + 46)
P_MASQUER = (MENU_X + 270, MENU_Y + 10 + I_MASQUER * MENU_H + 36)
P_REPOS = (780, 1420)
P_TRAIT = (X_B, Y0 + 40)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)
    if t < T_CAP2:
        legende(d, ["Clic droit", "sur la lettre B"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Puis cliquez", "sur Masquer"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Colonne cachée,", "rien n'est effacé"], ease((t - T_CAP3) / 0.3))
    else:
        legende(d, ["Pour la revoir :", "double-clic ici"], ease((t - T_CAP4) / 0.3))
    # état du tableau
    if t < T_M + 0.05:
        ouv = 1.0
    elif t < T_DC + 0.25:
        ouv = 1 - ease((t - T_M - 0.05) / 0.45)
    else:
        ouv = ease((t - T_DC - 0.25) / 0.45)
    sel = T_CD <= t < T_M + 0.5
    flash = 1 - ease((t - T_DC - 0.7) / 0.9) if t >= T_DC + 0.25 else 0.0
    double = 0.0
    if T_M + 0.5 <= t < T_DC + 0.25:      # le double trait clignote doucement pour qu'on le remarque
        double = 0.55 + 0.45 * (1 if int((t - T_M) * 2.5) % 2 == 0 else 0.3)
    barre_formule(d, "B1" if t >= T_CD else "A1", "Prix d'achat" if t >= T_CD else "Produit")
    tableau(im, d, ouv, sel, flash, double)
    if T_CD + 0.05 <= t < T_M + 0.08:
        survol = I_MASQUER if t > T_CAP2 + 0.85 else None
        menu_contextuel(d, ease((t - T_CD - 0.05) / 0.2), survol)
    # pointeur
    if t < T_CAP2 + 0.1:
        p = glisse(P_DEPART, P_LETTRE, (t - 0.3) / 0.8)
    elif t < T_M + 0.6:
        p = glisse(P_LETTRE, P_MASQUER, (t - T_CAP2 - 0.1) / 0.8)
    elif t < T_CAP4 + 0.3:
        p = glisse(P_MASQUER, P_REPOS, (t - T_M - 0.6) / 0.8)
    elif t < T_DC + 1.0:
        p = glisse(P_REPOS, P_TRAIT, (t - T_CAP4 - 0.3) / 0.9)
    else:
        p = glisse(P_TRAIT, P_REPOS, (t - T_DC - 1.0) / 0.8)
    for a, pt in ((T_CD, P_LETTRE), (T_M, P_MASQUER), (T_DC, P_TRAIT), (T_DC + 0.18, P_TRAIT)):
        onde(d, pt[0], pt[1], (t - a) / 0.45)
    fleche(d, int(p[0]), int(p[1]))
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    chemin = "Clic droit  >  Masquer"
    w = d.textlength(chemin, font=F_KEY)
    x = (X0 + X1 - w) / 2 - 40
    d.rounded_rectangle((x + 12, 430 + dy + 12, x + w + 80 + 12, 560 + dy + 12), 16, fill=JAUNE)
    d.rounded_rectangle((x, 430 + dy, x + w + 80, 560 + dy), 16, fill=PAPIER, outline=ENCRE, width=5)
    d.text((x + 40, 456 + dy), chemin, font=F_KEY, fill=ENCRE)
    y = 680
    for l in ["Cachez une colonne", "sans rien effacer"]:
        w = d.textlength(l, font=F_FIN)
        d.text(((X0 + X1 - w) / 2, y), l, font=F_FIN, fill=mix(VERT_NUIT, PAPIER, k))
        y += 112
    note = "Pour la revoir : double-clic sur le double trait"
    w = d.textlength(note, font=F_NOTE)
    d.text(((X0 + X1 - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1150 + int((1 - k2) * 40)
        d.text((70, yb), "Et dans Google Sheets ?", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((82, yb + 82, 962, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((70, yb + 70, 950, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Clic droit sur la lettre de la colonne,", "puis Masquer la colonne."]):
            d.text((100, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.9
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). Un clic par clic visible, un carillon par résultat.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.036 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("pop", _D), ("pop", _D + T_CAP2), ("pop", _D + T_CAP3), ("pop", _D + T_CAP4)]
        + [("clic", _D + T_CD), ("clic", _D + T_M), ("carillon", _D + T_M + 0.4)]
        + [("clic", _D + T_DC), ("clic", _D + T_DC + 0.18), ("carillon", _D + T_DC + 0.6), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.6), (s_demo, 0.9), (s_demo, 1.45), (s_demo, 2.0), (s_demo, 3.3),
             (s_demo, 3.75), (s_demo, 4.3), (s_demo, 5.2), (s_demo, 6.3), (s_demo, 8.6), (s_demo, 9.1),
             (s_demo, 9.45), (s_demo, 10.2), (s_demo, 11.4), (s_fin, 0.5), (s_fin, 3.0)]
    debuts = {s_accroche: 0.0, s_demo: D_ACC, s_fin: D_ACC + D_DEMO}
    for i, (fn, t) in enumerate(plans, 1):
        fn(t, debuts[fn] + t).save(os.path.join(dossier, f"apercu_{i:02d}.png"))


def rendre():
    tmp = tempfile.mkdtemp()
    fichiers, ecoule = [], 0.0
    for i, (fn, duree) in enumerate(SCENES):
        part, final = os.path.join(tmp, f"s{i}.part.mp4"), os.path.join(tmp, f"s{i}.mp4")
        p = subprocess.Popen(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
             "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast",
             "-pix_fmt", "yuv420p", "-r", str(FPS), part], stdin=subprocess.PIPE)
        for n in range(int(round(duree * FPS))):
            p.stdin.write(fn(n / FPS, ecoule + n / FPS).tobytes())
        p.stdin.close()
        if p.wait() != 0:
            raise SystemExit(f"ffmpeg a échoué sur la scène {i}")
        os.rename(part, final)
        fichiers.append(final)
        ecoule += duree
    liste = os.path.join(tmp, "liste.txt")
    with open(liste, "w") as f:
        f.writelines(f"file '{x}'\n" for x in fichiers)
    muet = os.path.join(tmp, "muet.mp4")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", liste,
                    "-c", "copy", muet], check=True)
    # Bande-son : fond musical et bruitages synthétiques (son.py), calés sur la liste SONS.
    wav = os.path.join(tmp, "son.wav")
    bande_son(wav, DUREE_TOTALE, SONS)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", muet, "-i", wav, "-map", "0:v", "-map", "1:a",
                    "-c:v", "copy", "-af", "loudnorm=I=-17:TP=-1.5:LRA=11", "-ar", "44100", "-c:a", "aac",
                    "-b:a", "128k", "-shortest", "-movflags", "+faststart", SORTIE], check=True)


if __name__ == "__main__":
    if "--apercu" in sys.argv:
        apercu(sys.argv[sys.argv.index("--apercu") + 1])
    else:
        rendre()
