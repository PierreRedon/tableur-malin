"""Vidéo verticale « Segments : des boutons pour filtrer un tableau » — Tableur Malin.

Usage : python3 astuce_segments_filtrer_tableau.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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
W_NUM, W_A, W_B, W_C = 56, 226, 190, 208
XS = [X0, X0 + W_NUM, X0 + W_NUM + W_A, X0 + W_NUM + W_A + W_B, X0 + W_NUM + W_A + W_B + W_C]
X_DROITE = XS[-1]
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 88          # tableau : ligne des lettres, ligne de titres, six ventes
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


def barre_formule(d, ref, contenu, y=Y_FX, x1=X0, x2=X1, curseur=False):
    d.rectangle((x1, y, x2, y + 84), fill=PAPIER, outline=TRAIT, width=3)
    d.text((x1 + 24, y + 18), ref, font=F_MONO_L, fill=GRIS)
    xs = x1 + 150                       # séparateur placé pour une référence de quatre caractères (A250)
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




# ---------- données : un tableau de ventes (déjà créé avec Ctrl + T) ----------
LIGNES = [("Produit", "Ville", "Ventes"),
          ("Stylos", "Lyon", "480 €"), ("Cahiers", "Paris", "1 250 €"), ("Classeurs", "Nantes", "320 €"),
          ("Agendas", "Lille", "760 €"), ("Trousses", "Lyon", "540 €"), ("Carnets", "Paris", "910 €")]
NV = len(LIGNES)          # lignes sous la ligne des lettres (1 = titres)
BANDE = mix(PAPIER, VERT, 0.14)
CLIC_COL, CLIC_LIG = 2, 2  # cellule B2, où l'on clique avant d'insérer le segment
CHOIX = "Lyon"             # bouton du segment sur lequel on clique
VILLES = sorted({v[1] for v in LIGNES[1:]})
assert VILLES == ["Lille", "Lyon", "Nantes", "Paris"] and LIGNES[CLIC_LIG - 1][1] == CHOIX
F_DLG_T = titre(40, 800)
F_DLG = titre(35, 600)
F_SEG = titre(34, 700)
F_OK = titre(38, 800)


def touches(d, x, cy, police, noms, enfonce=0.0, ombre=JAUNE, couleur_plus=ENCRE):
    """Suite de touches séparées par des +, bord gauche en x."""
    pad = int(police.size * 0.55)
    ecart = police.size * 1.15
    for i, nom in enumerate(noms):
        w = d.textlength(nom, font=police) + pad * 2
        touche(d, x, cy, nom, police, enfonce, ombre)
        x += w
        if i < len(noms) - 1:
            wp = d.textlength("+", font=police)
            d.text((x + (ecart - wp) / 2 + police.size * 0.1, cy - police.size * 0.55), "+", font=police,
                   fill=couleur_plus)
            x += ecart


def legende(d, lignes, k):
    """Cellule active contenant la consigne. k : apparition 0 → 1."""
    boite(d, (X0, Y_CAP, X1, Y_CAP + H_CAP), ombre=JAUNE, decal=14, poignee=True)
    dy = int((1 - k) * 26)
    c = mix(PAPIER, VERT_NUIT, k)
    y = Y_CAP + 46 + dy
    for l in lignes:
        d.text((X0 + 44, y), l, font=F_CAPTION, fill=c)
        y += 96


def hauteurs(filtre):
    """Haut de chaque ligne 1..NV (+ bas du tableau). filtre : 0 → 1, les lignes hors CHOIX se replient."""
    ys, y = [], Y0 + RH
    for r, v in enumerate(LIGNES, 1):
        ys.append(y)
        y += RH if (r == 1 or v[1] == CHOIX) else int(round(RH * (1 - ease(filtre))))
    ys.append(y)
    return ys


def tableau(d, actif, filtre=0.0):
    """actif : (colonne 1-3, ligne) de la cellule active. filtre : 0 → 1, seules les lignes CHOIX restent."""
    X = XS
    ys = hauteurs(filtre)
    bas = ys[-1]
    d.rectangle((X0 + 14, Y0 + 14, X_DROITE + 14, bas + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, X_DROITE, bas), fill=PAPIER)
    d.rectangle((X0, Y0, X_DROITE, Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, X[1], bas), fill=ENTETE)
    d.rectangle((X[1], ys[0], X[4], ys[1]), fill=VERT_NUIT)
    visibles = 0
    for r in range(2, NV + 1):
        h = ys[r] - ys[r - 1]
        garde = LIGNES[r - 1][1] == CHOIX
        if garde:
            visibles += 1
        avant = BANDE if r % 2 == 0 else PAPIER
        apres = BANDE if (garde and visibles % 2 == 1) else PAPIER
        if h > 0:
            d.rectangle((X[1], ys[r - 1], X[4], ys[r]), fill=mix(avant, apres, filtre))
    for i, lettre in enumerate("ABC"):
        w = d.textlength(lettre, font=F_HEAD)
        d.text(((X[i + 1] + X[i + 2] - w) / 2, Y0 + 26), lettre, font=F_HEAD, fill=GRIS)
    for r, v in enumerate(LIGNES, 1):
        y, h = ys[r - 1], ys[r] - ys[r - 1]
        if h < RH * 0.8:
            continue
        num = str(r)
        w = d.textlength(num, font=F_HEAD)
        d.text((X0 + (W_NUM - w) / 2, y + 26), num, font=F_HEAD,
               fill=mix(GRIS, VERT, filtre) if r > 1 else GRIS)
        if r == 1:
            for c in range(3):
                d.text((X[c + 1] + 16, y + 18), v[c], font=F_CELL_B, fill=PAPIER)
                bx, by = X[c + 2] - 44, y + 26     # bouton de filtre à droite du titre
                actif_f = filtre if c == 1 else 0.0
                d.rectangle((bx, by, bx + 36, by + 36), fill=mix(PAPIER, JAUNE, actif_f), outline=TRAIT, width=2)
                d.polygon([(bx + 9, by + 13), (bx + 27, by + 13), (bx + 18, by + 25)], fill=VERT_NUIT)
        else:
            d.text((X[1] + 16, y + 18), v[0], font=F_CELL, fill=ENCRE)
            d.text((X[2] + 16, y + 18), v[1], font=F_CELL, fill=ENCRE)
            w = d.textlength(v[2], font=F_CELL)
            d.text((X[4] - 16 - w, y + 18), v[2], font=F_CELL, fill=ENCRE)
    for r in range(NV + 1):
        d.line((X0, ys[r], X_DROITE, ys[r]), fill=TRAIT, width=2)
    for x in X:
        d.line((x, Y0, x, bas), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, X_DROITE, bas), outline=VERT_NUIT, width=3)
    c, r = actif
    d.rectangle((X[c], ys[r - 1], X[c + 1], ys[r]), outline=VERT, width=8)
    d.rectangle((X[c + 1] - 13, ys[r] - 13, X[c + 1] + 11, ys[r] + 11), fill=VERT, outline=PAPIER, width=3)


# Boîte de dialogue « Insérer des segments » : une case par colonne du tableau, puis OK.
DLG = (110, 880, 910, 1330)
P_CASE = (DLG[0] + 54, DLG[1] + 84 + 30 + 80 + 24)       # centre de la case « Ville »
BTN_OK = (DLG[2] - 240, DLG[3] - 104, DLG[2] - 40, DLG[3] - 30)
P_OK = ((BTN_OK[0] + BTN_OK[2]) // 2, (BTN_OK[1] + BTN_OK[3]) // 2 + 6)


def dialogue(d, k, coche=0.0, ok=0.0):
    """k : apparition 0 → 1. coche : case « Ville » cochée 0 → 1. ok : bouton OK enfoncé 0 → 1."""
    x1, y1, x2, y2 = DLG
    dy = int((1 - k) * 30)
    y1, y2 = y1 + dy, y2 + dy
    d.rectangle((x1 + 16, y1 + 16, x2 + 16, y2 + 16), fill=JAUNE)
    d.rectangle((x1, y1, x2, y2), fill=PAPIER, outline=VERT_NUIT, width=5)
    d.rectangle((x1, y1, x2, y1 + 84), fill=VERT_NUIT)
    d.text((x1 + 30, y1 + 16), "Insérer des segments", font=F_DLG_T, fill=PAPIER)
    for i, nom in enumerate(LIGNES[0]):
        cy = y1 + 84 + 30 + i * 80
        plein = coche if i == 1 else 0.0
        if i == 1:
            d.rectangle((x1 + 14, cy - 12, x2 - 14, cy + 60), fill=mix(PAPIER, JAUNE, 0.55 * max(coche, 0.45)))
        d.rectangle((x1 + 30, cy, x1 + 78, cy + 48), fill=mix(PAPIER, VERT, plein), outline=VERT_NUIT, width=3)
        if plein > 0.5:
            d.line((x1 + 40, cy + 25, x1 + 50, cy + 36, x1 + 68, cy + 12), fill=PAPIER, width=6)
        d.text((x1 + 98, cy - 2), nom, font=F_MENU_B if i == 1 else F_DLG, fill=ENCRE)
    bx1, by1, bx2, by2 = BTN_OK
    by1, by2 = by1 + dy, by2 + dy
    d.rectangle((bx1 + 8, by1 + 8, bx2 + 8, by2 + 8), fill=VERT_NUIT)
    kk = int(8 * ok)
    d.rectangle((bx1 + kk, by1 + kk, bx2 + kk, by2 + kk), fill=mix(VERT, JAUNE, ok), outline=VERT_NUIT, width=4)
    w = d.textlength("OK", font=F_OK)
    d.text(((bx1 + bx2 - w) / 2 + kk, by1 + 12 + kk), "OK", font=F_OK, fill=mix(PAPIER, ENCRE, ok))


# Segment : un panneau flottant à droite du tableau, un bouton par ville.
SEG_X1, SEG_X2, SEG_Y1 = X_DROITE + 26, X1, 790
SEG_H_TITRE, SEG_PAS, SEG_H_BTN = 74, 76, 62
SEG_Y2 = SEG_Y1 + SEG_H_TITRE + SEG_PAS * len(VILLES) + 12


def y_bouton(i):
    return SEG_Y1 + SEG_H_TITRE + 10 + i * SEG_PAS


P_CHOIX = ((SEG_X1 + SEG_X2) // 2 + 30, y_bouton(VILLES.index(CHOIX)) + SEG_H_BTN // 2 + 4)


def segment(d, k, choisi=0.0):
    """k : apparition 0 → 1. choisi : 0 (tous les boutons actifs) → 1 (seul CHOIX reste actif)."""
    dy = int((1 - k) * 30)
    x1, x2, y1, y2 = SEG_X1, SEG_X2, SEG_Y1 + dy, SEG_Y2 + dy
    d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=JAUNE)
    d.rectangle((x1, y1, x2, y2), fill=PAPIER, outline=VERT_NUIT, width=4)
    d.text((x1 + 16, y1 + 14), "Ville", font=F_SEG, fill=VERT_NUIT)
    d.line((x1 + 12, y1 + SEG_H_TITRE - 6, x2 - 12, y1 + SEG_H_TITRE - 6), fill=TRAIT, width=3)
    for i, v in enumerate(VILLES):
        by = y_bouton(i) + dy
        eteint = 0.0 if v == CHOIX else choisi
        d.rectangle((x1 + 12, by, x2 - 12, by + SEG_H_BTN), fill=mix(VERT_NUIT, PAPIER, eteint),
                    outline=mix(VERT_NUIT, TRAIT, eteint), width=3)
        d.text((x1 + 28, by + 9), v, font=F_SEG, fill=mix(PAPIER, GRIS, eteint))


# ---------- scènes : chacune renvoie une image pour l'instant t (secondes) ----------

ACCROCHE = ["Filtrer en", "un seul", "clic ?"]
SOUS_ACCROCHE = "Ajoutez des boutons"


def s_accroche(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)
    barre_formule(d, "A1", "=ASTUCE(AUJOURDHUI())", y=470, x1=70, x2=1010)
    boite(d, (70, 590, 1010, 1060), ombre=JAUNE, decal=16, poignee=True)
    reste = int(max(0, t - 0.15) / 0.036)
    y = 640
    for i, l in enumerate(ACCROCHE):
        vis = l[: max(0, min(len(l), reste))]
        d.text((116, y), vis, font=F_HOOK, fill=VERT_NUIT)
        en_cours = 0 <= reste <= len(l) and not (reste == len(l) and i < 2)
        fini = i == 2 and reste > len(l)
        if en_cours or (fini and int(t * 3) % 2 == 0):
            w = d.textlength(vis, font=F_HOOK)
            d.rectangle((124 + w, y + 14, 132 + w, y + 112), fill=VERT)
        reste -= len(l)
        y += 124
    if t > 1.6:
        k = ease((t - 1.6) / 0.3)
        dy = int((1 - k) * 40)
        x1, y1 = 70, 1160 + dy
        x2, y2 = x1 + 80 + int(d.textlength(SOUS_ACCROCHE, font=F_SUB)), y1 + 130
        d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=mix(PAPIER, JAUNE, k))
        d.rectangle((x1, y1, x2, y2), fill=mix(PAPIER, VERT_NUIT, k))
        d.text((x1 + 40, y1 + 30), SOUS_ACCROCHE, font=F_SUB, fill=mix(VERT_NUIT, PAPIER, k))
    return im


# Repères de la démonstration
T_CAP2, T_CLIC = 1.3, 2.2          # « Cliquez dans le tableau » : clic en B2
T_CAP3, T_DLG = 3.1, 3.7           # « Insertion, puis Segment » : la boîte « Insérer des segments » s'ouvre
T_CAP4, T_COCHE, T_OK = 5.0, 5.9, 7.0   # « Cochez Ville, puis OK »
T_SEG = T_OK + 0.35                # la boîte se ferme, le segment apparaît
T_CAP5, T_CLIC2 = 8.0, 9.1         # « Cliquez sur une ville » : clic sur le bouton Lyon
T_CAP6 = 10.4                      # « Seul Lyon reste affiché »
D_DEMO = 12.6
P_DEPART = (700, 1450)
P_REPOS = (620, 1420)
P_REPOS2 = (640, 1440)


def p_cell(c, r):
    return (XS[c] + 120, Y0 + RH * r + 46)


def entre(a, b, k):
    k = ease(k)
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Filtrer sans", "ouvrir de menu ?"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Cliquez dans", "le tableau"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Insertion,", "puis Segment"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Cochez Ville,", "puis OK"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Cliquez sur", "une ville"], ease((t - T_CAP5) / 0.3))
    else:
        legende(d, ["Seul Lyon", "reste affiché !"], ease((t - T_CAP6) / 0.3))

    filtre = min(1.0, max(0.0, (t - T_CLIC2 - 0.1) / 0.5))
    if t >= T_CLIC:
        actif = (CLIC_COL, CLIC_LIG)
        barre_formule(d, "B2", LIGNES[CLIC_LIG - 1][1])
    else:
        actif = (1, 1)
        barre_formule(d, "A1", "Produit")
    tableau(d, actif, filtre)

    if t >= T_SEG:
        segment(d, ease((t - T_SEG) / 0.25), ease((t - T_CLIC2) / 0.15))
    if T_DLG <= t < T_OK + 0.25:
        dialogue(d, ease((t - T_DLG) / 0.2), ease((t - T_COCHE) / 0.15), ease((t - T_OK) / 0.12))

    # pointeur de souris
    c1 = p_cell(CLIC_COL, CLIC_LIG)
    if t < T_CAP2:
        p = P_DEPART
    elif t < T_CLIC:
        p = entre(P_DEPART, c1, (t - T_CAP2) / (T_CLIC - T_CAP2 - 0.1))
    elif t < T_CAP4:
        p = entre(c1, P_REPOS, (t - T_CLIC - 0.3) / 0.5)
    elif t < T_COCHE:
        p = entre(P_REPOS, P_CASE, (t - T_CAP4 - 0.2) / (T_COCHE - T_CAP4 - 0.3))
    elif t < T_OK:
        p = entre(P_CASE, P_OK, (t - T_COCHE - 0.3) / (T_OK - T_COCHE - 0.4))
    elif t < T_CAP5:
        p = entre(P_OK, P_REPOS2, (t - T_OK - 0.3) / 0.5)
    elif t < T_CLIC2:
        p = entre(P_REPOS2, P_CHOIX, (t - T_CAP5 - 0.2) / (T_CLIC2 - T_CAP5 - 0.3))
    else:
        p = entre(P_CHOIX, (P_CHOIX[0] - 120, P_CHOIX[1] + 380), (t - T_CLIC2 - 0.4) / 0.6)
    onde(d, c1[0], c1[1], (t - T_CLIC) / 0.45)
    onde(d, P_CASE[0], P_CASE[1], (t - T_COCHE) / 0.45)
    onde(d, P_OK[0], P_OK[1], (t - T_OK) / 0.45)
    onde(d, P_CHOIX[0], P_CHOIX[1], (t - T_CLIC2) / 0.45)
    fleche(d, int(p[0]), int(p[1]))
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    lib = "Insertion, puis Segment"
    w = d.textlength(lib, font=F_SUB)
    bx = (X0 + X1 - w) / 2 - 44
    d.rectangle((bx + 12, 452 + dy, bx + w + 100, 592 + dy), fill=JAUNE)
    d.rectangle((bx, 440 + dy, bx + w + 88, 580 + dy), fill=PAPIER, outline=ENCRE, width=5)
    d.text((bx + 44, 474 + dy), lib, font=F_SUB, fill=ENCRE)
    y = 700
    for l in ["Des boutons", "pour filtrer"]:
        w = d.textlength(l, font=F_FIN)
        d.text(((X0 + X1 - w) / 2, y), l, font=F_FIN, fill=mix(VERT_NUIT, PAPIER, k))
        y += 112
    note = "Excel, dans un tableau (Ctrl + T)"
    w = d.textlength(note, font=F_NOTE)
    d.text(((X0 + X1 - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1170 + int((1 - k2) * 40)
        d.text((70, yb), "À savoir", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((82, yb + 82, 962, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((70, yb + 70, 950, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Maintenez Ctrl pour choisir", "plusieurs boutons à la fois."]):
            d.text((100, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.9
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo).
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.036 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.6)]
        + [("pop", _D + T_CAP2), ("clic", _D + T_CLIC),
           ("pop", _D + T_CAP3), ("pop", _D + T_DLG),
           ("pop", _D + T_CAP4), ("clic", _D + T_COCHE), ("clic", _D + T_OK), ("pop", _D + T_SEG),
           ("pop", _D + T_CAP5), ("clic", _D + T_CLIC2), ("carillon", _D + T_CLIC2 + 0.35),
           ("pop", _D + T_CAP6), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 0.8), (s_demo, 1.9), (s_demo, 2.6), (s_demo, 4.4),
             (s_demo, 5.95), (s_demo, 6.6), (s_demo, 7.05), (s_demo, 7.7), (s_demo, 8.9),
             (s_demo, 9.35), (s_demo, 9.9), (s_demo, 11.5), (s_fin, 0.5), (s_fin, 3.0)]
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
