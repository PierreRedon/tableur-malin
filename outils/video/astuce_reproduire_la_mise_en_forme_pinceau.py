"""Vidéo verticale « Copier une mise en forme avec le pinceau » — Tableur Malin.

Usage : python3 astuce_reproduire_la_mise_en_forme_pinceau.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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
F_MENU = titre(32, 600)
F_MENU_B = titre(32, 800)
F_ICONE = titre(24, 800)

# Tableau : seule A1 est mise en forme au départ (fond vert, texte blanc en gras). Le pinceau recopie ce style.
DONNEES = {(1, 1): "Produit", (2, 1): "Prix", (3, 1): "Stock",
           (1, 2): "Stylo", (2, 2): "10", (3, 2): "40",
           (1, 3): "Cahier", (2, 3): "20", (3, 3): "25",
           (1, 4): "Classeur", (2, 4): "30", (3, 4): "12",
           (1, 5): "Total", (2, 5): "60", (3, 5): "77"}
NL = 5                    # lignes 1 à 5

X0, X1 = 60, 960          # largeur utile (les boutons des applis recouvrent le bord droit)
COLS = [72, 207, 207, 207, 207]
XS = [X0]
for c in COLS:
    XS.append(XS[-1] + c)
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 84          # tableau : lettres puis cinq lignes
BAS = Y0 + RH * (NL + 1)
DUREE_TOTALE = 0.0        # renseignée plus bas (barre de progression)
VERT_PALE = (214, 238, 224)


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


def barre_formule(d, ref, contenu, y=Y_FX, x1=X0, x2=X1, curseur=False, k_eclat=0.0):
    if k_eclat > 0:
        d.rectangle((x1 + 12, y + 12, x2 + 12, y + 96), fill=mix(PAPIER, JAUNE, k_eclat))
    d.rectangle((x1, y, x2, y + 84), fill=PAPIER, outline=TRAIT, width=3)
    d.text((x1 + 24, y + 18), ref, font=F_MONO_L, fill=GRIS)
    d.line((x1 + 110, y + 14, x1 + 110, y + 70), fill=TRAIT, width=3)
    d.text((x1 + 134, y + 18), "fx", font=F_MONO, fill=VERT)
    d.text((x1 + 210, y + 18), contenu, font=F_MONO, fill=ENCRE)
    if curseur:
        w = d.textlength(contenu, font=F_MONO)
        d.rectangle((x1 + 214 + w, y + 18, x1 + 218 + w, y + 66), fill=ENCRE)


def legende(d, lignes, k):
    """Cellule active contenant la consigne. k : apparition 0 → 1."""
    boite(d, (X0, Y_CAP, X1, Y_CAP + H_CAP), ombre=JAUNE, decal=14, poignee=True)
    dy = int((1 - k) * 26)
    c = mix(PAPIER, VERT_NUIT, k)
    y = Y_CAP + 46 + dy
    for l in lignes:
        d.text((X0 + 44, y), l, font=F_CAPTION, fill=c)
        y += 96


def cellule(col, ligne):
    return XS[col], Y0 + RH * ligne, XS[col + 1], Y0 + RH * (ligne + 1)


def plage(c1, l1, c2, l2):
    return XS[c1], Y0 + RH * l1, XS[c2 + 1], Y0 + RH * (l2 + 1)


def pointilles(d, box, phase, coul=VERT, ep=6, pas=22):
    """Bordure en pointillés qui défile : la plage copiée."""
    x1, y1, x2, y2 = box
    dec = int(phase * pas * 2) % (pas * 2)
    for x in range(int(x1) - dec, int(x2), pas * 2):
        a, b = max(x, x1), min(x + pas, x2)
        if b > a:
            d.rectangle((a, y1 - ep // 2, b, y1 + ep // 2), fill=coul)
            d.rectangle((a, y2 - ep // 2, b, y2 + ep // 2), fill=coul)
    for y in range(int(y1) - dec, int(y2), pas * 2):
        a, b = max(y, y1), min(y + pas, y2)
        if b > a:
            d.rectangle((x1 - ep // 2, a, x1 + ep // 2, b), fill=coul)
            d.rectangle((x2 - ep // 2, a, x2 + ep // 2, b), fill=coul)


def tableau(d, stylees, sel=None, copie=None, phase=0.0, flash=(), k_flash=0.0):
    """stylees : cellules qui portent la mise en forme (fond vert, texte blanc gras). sel : plage sélectionnée
    (c1, l1, c2, l2). copie : cellule modèle (pointillés). flash : cellules qui viennent d'être peintes."""
    d.rectangle((X0 + 14, Y0 + 14, XS[-1] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[-1], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[-1], Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, XS[1], BAS), fill=ENTETE)
    for (c, l) in stylees:
        d.rectangle(cellule(c, l), fill=mix(VERT, JAUNE, k_flash * 0.8) if (c, l) in flash else VERT)
    for i, lettre in enumerate("ABCD"):
        w = d.textlength(lettre, font=F_HEAD)
        actif = sel and sel[0] <= i + 1 <= sel[2]
        d.text(((XS[i + 1] + XS[i + 2] - w) / 2, Y0 + 26), lettre, font=F_HEAD, fill=VERT if actif else GRIS)
    for r in range(1, NL + 1):
        w = d.textlength(str(r), font=F_HEAD)
        actif = sel and sel[1] <= r <= sel[3]
        d.text((X0 + (COLS[0] - w) / 2, Y0 + RH * r + 26), str(r), font=F_HEAD, fill=VERT if actif else GRIS)
    for x in XS:
        d.line((x, Y0, x, BAS), fill=TRAIT, width=2)
    for r in range(NL + 2):
        d.line((X0, Y0 + RH * r, XS[-1], Y0 + RH * r), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, XS[-1], BAS), outline=VERT_NUIT, width=3)
    for (c, l), v in DONNEES.items():
        x1, y1, x2, _ = cellule(c, l)
        st = (c, l) in stylees
        f = F_CELL_B if st else F_CELL
        coul = (mix(PAPIER, VERT_NUIT, k_flash) if (c, l) in flash else PAPIER) if st else ENCRE
        if v.isdigit():
            d.text((x2 - 18 - d.textlength(v, font=f), y1 + 20), v, font=f, fill=coul)
        else:
            d.text((x1 + 18, y1 + 20), v, font=f, fill=coul)
    if copie:
        pointilles(d, plage(*copie), phase, coul=JAUNE)
    if sel:
        d.rectangle(plage(*sel), outline=VERT_NUIT if copie == sel else VERT, width=8)


def touches(d, noms, k, tenue, x=X0, y=None):
    """Touches dessinées sous le tableau. k : apparition 0 → 1 ; tenue : touches enfoncées."""
    if k <= 0:
        return
    y1 = (BAS + 34 if y is None else y) + int((1 - k) * 30)
    for i, nom in enumerate(noms):
        larg = max(120, int(d.textlength(nom, font=F_KEY)) + 70)
        dec = 4 if tenue else 12
        d.rectangle((x + 12, y1 + 12, x + larg + 12, y1 + 96 + 12), fill=mix(PAPIER, VERT_NUIT, k))
        d.rectangle((x + 12 - dec, y1 + 12 - dec, x + larg + 12 - dec, y1 + 96 + 12 - dec),
                    fill=mix(PAPIER, JAUNE if tenue else PAPIER, k), outline=mix(PAPIER, VERT_NUIT, k), width=6)
        w = d.textlength(nom, font=F_KEY)
        d.text((x + 12 - dec + (larg - w) / 2, y1 + 12 - dec + 10), nom, font=F_KEY, fill=mix(PAPIER, VERT_NUIT, k))
        x += larg + 24


def pinceau(d, x, y, s, manche=VERT_NUIT, poils=JAUNE):
    """Petit pinceau vertical de hauteur s, coin haut gauche en (x, y)."""
    d.rectangle((x + s * 0.40, y, x + s * 0.60, y + s * 0.46), fill=manche)
    d.rectangle((x + s * 0.22, y + s * 0.46, x + s * 0.78, y + s * 0.62), fill=GRIS)
    d.rectangle((x + s * 0.22, y + s * 0.62, x + s * 0.78, y + s), fill=poils, outline=manche, width=3)


# Bouton « Reproduire la mise en forme » (onglet Accueil), dessiné sous le tableau.
BT_X, BT_Y, BT_L, BT_H = X0, BAS + 86, 600, 104
P_BOUTON = (BT_X + 330, BT_Y + 58)


def bouton_pinceau(d, actif, verrou=False):
    d.text((BT_X, BT_Y - 50), "Onglet Accueil :", font=F_MENU, fill=GRIS)
    d.rectangle((BT_X + 12, BT_Y + 12, BT_X + BT_L + 12, BT_Y + BT_H + 12), fill=VERT_NUIT)
    d.rectangle((BT_X, BT_Y, BT_X + BT_L, BT_Y + BT_H), fill=JAUNE if actif else PAPIER, outline=VERT_NUIT, width=6)
    pinceau(d, BT_X + 24, BT_Y + 20, 64, poils=VERT if actif else JAUNE)
    d.text((BT_X + 104, BT_Y + 30), "Reproduire la mise en forme", font=F_MENU_B, fill=VERT_NUIT)
    if verrou:
        d.text((BT_X, BT_Y + BT_H + 26), "Double-clic : le pinceau reste actif", font=F_MENU, fill=VERT_NUIT)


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


def glisse(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * ease(k) for i in range(len(a)))


def pointeur(d, x, y, avec_pinceau):
    fleche(d, x, y)
    if avec_pinceau:
        pinceau(d, x + 44, y + 40, 62, poils=JAUNE)


# ---------- scènes : chacune renvoie une image pour l'instant t (secondes) ----------

ACCROCHE = ["Refaire la", "même mise en", "forme ?"]
SOUS = "Le pinceau d'Excel"


def s_accroche(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)
    barre_formule(d, "A1", "=ASTUCE(AUJOURDHUI())", y=470, x1=70, x2=1010)
    boite(d, (70, 590, 1010, 1060), ombre=JAUNE, decal=16, poignee=True)
    reste = int(max(0, t - 0.15) / 0.034)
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
    if t > 1.7:
        k = ease((t - 1.7) / 0.3)
        dy = int((1 - k) * 40)
        x1, y1 = 70, 1160 + dy
        x2, y2 = x1 + 80 + int(d.textlength(SOUS, font=F_SUB)), y1 + 130
        d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=mix(PAPIER, JAUNE, k))
        d.rectangle((x1, y1, x2, y2), fill=mix(PAPIER, VERT_NUIT, k))
        d.text((x1 + 40, y1 + 30), SOUS, font=F_SUB, fill=mix(VERT_NUIT, PAPIER, k))
    return im


# Repères de la démonstration
T_A1 = 0.7                                     # clic sur la cellule modèle A1
T_CAP2, T_BT = 1.7, 2.5                        # clic sur le pinceau
T_CAP3, T_B1 = 3.3, 4.1                        # on peint B1 : le pinceau se désactive
T_CAP4, T_DBL = 5.2, 6.0                       # double-clic sur le pinceau
T_CAP5, T_C1 = 6.9, 7.5                        # on peint C1...
T_L5, T_L5F = 8.3, 9.0                         # ... puis la ligne 5, en glissant de A5 à C5
T_CAP6, T_ECH = 9.7, 10.4                      # Échap
D_DEMO = 11.6


def centre(c, l, dx=0, dy=0):
    x1, y1, x2, y2 = cellule(c, l)
    return ((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy)


C_A1, C_B1, C_C1 = centre(1, 1, 30, 8), centre(2, 1, 10, 8), centre(3, 1, 10, 8)
C_A5, C_C5 = centre(1, 5, -20, 8), centre(3, 5, 30, 8)
P_DEPART = (760, 1330)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Cliquez sur la", "cellule modèle"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Cliquez sur", "le pinceau"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Cliquez sur une", "autre cellule"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Double-clic :", "il reste actif"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Peignez autant", "que vous voulez"], ease((t - T_CAP5) / 0.3))
    else:
        legende(d, ["Échap pour", "terminer"], ease((t - T_CAP6) / 0.3))

    # État du pinceau
    simple = T_BT <= t < T_B1
    verrou = T_DBL + 0.2 <= t < T_ECH
    actif = simple or verrou

    # Cellules mises en forme, sélection et éclat jaune de la dernière zone peinte
    stylees, sel, flash, k_flash = {(1, 1)}, None, (), 0.0
    if t >= T_A1:
        sel = (1, 1, 1, 1)
    if t >= T_B1:
        stylees.add((2, 1))
        sel, flash, t_f = (2, 1, 2, 1), ((2, 1),), T_B1
    if t >= T_C1:
        stylees.add((3, 1))
        sel, flash, t_f = (3, 1, 3, 1), ((3, 1),), T_C1
    if t >= T_L5:
        fin_col = 1 + min(2, int(ease((t - T_L5) / (T_L5F - T_L5)) * 2.99))
        sel = (1, 5, fin_col, 5)
    if t >= T_L5F:
        stylees |= {(1, 5), (2, 5), (3, 5)}
        flash, t_f = ((1, 5), (2, 5), (3, 5)), T_L5F
    if flash:
        k_flash = 1 - ease((t - t_f - 0.2) / 0.9) if t < t_f + 1.1 else 0.0

    noms = {(1, 1, 1, 1): ("A1", "Produit"), (2, 1, 2, 1): ("B1", "Prix"), (3, 1, 3, 1): ("C1", "Stock")}
    ref, contenu = noms.get(sel, ("A5", "Total")) if sel else ("A1", "Produit")
    barre_formule(d, ref, contenu)
    tableau(d, stylees, sel, copie=(1, 1, 1, 1) if actif else None, phase=t * 1.5, flash=flash, k_flash=k_flash)
    bouton_pinceau(d, actif, verrou=T_DBL + 0.2 <= t < T_CAP6 + 0.2)
    if t >= T_CAP6:
        larg = max(120, int(d.textlength("Échap", font=F_KEY)) + 70)
        touches(d, ["Échap"], ease((t - T_CAP6 - 0.1) / 0.3), T_ECH <= t < T_ECH + 0.6, x=X1 - 12 - larg, y=BT_Y)

    # Pointeur (accompagné d'un petit pinceau tant que l'outil est actif)
    if t < T_CAP2:
        onde(d, C_A1[0], C_A1[1], (t - T_A1) / 0.4)
        p = glisse(P_DEPART, C_A1, t / 0.6)
    elif t < T_CAP3:
        onde(d, P_BOUTON[0], P_BOUTON[1], (t - T_BT) / 0.4)
        p = glisse(C_A1, P_BOUTON, (t - T_CAP2) / 0.7)
    elif t < T_CAP4:
        onde(d, C_B1[0], C_B1[1], (t - T_B1) / 0.4)
        p = glisse(P_BOUTON, C_B1, (t - T_CAP3) / 0.7)
    elif t < T_CAP5:
        onde(d, P_BOUTON[0], P_BOUTON[1], (t - T_DBL) / 0.3)
        onde(d, P_BOUTON[0], P_BOUTON[1], (t - T_DBL - 0.2) / 0.4)
        p = glisse(C_B1, P_BOUTON, (t - T_CAP4) / 0.7)
    elif t < T_C1 + 0.3:
        onde(d, C_C1[0], C_C1[1], (t - T_C1) / 0.4)
        p = glisse(P_BOUTON, C_C1, (t - T_CAP5) / 0.55)
    elif t < T_L5:
        p = glisse(C_C1, C_A5, (t - T_C1 - 0.3) / (T_L5 - T_C1 - 0.35))
    elif t < T_CAP6:
        onde(d, C_A5[0], C_A5[1], (t - T_L5) / 0.4)
        p = glisse(C_A5, C_C5, (t - T_L5) / (T_L5F - T_L5))
    else:
        p = glisse(C_C5, (XS[4] + 70, Y0 + RH * 4.3), (t - T_CAP6) / 0.6)
    pointeur(d, p[0], p[1], actif)
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    # Une cellule mise en forme, une flèche, une autre cellule qui reçoit le même style
    for x, txt in ((130, "Produit"), (680, "Prix")):
        d.rectangle((x + 14, 444 + dy, x + 284, 594 + dy), fill=JAUNE)
        box = (x, 430 + dy, x + 270, 580 + dy)
        d.rectangle(box, fill=VERT, outline=PAPIER, width=8)
        w = d.textlength(txt, font=F_KEY)
        d.text(((box[0] + box[2] - w) / 2, 466 + dy), txt, font=F_KEY, fill=PAPIER)
    d.line((450, 505 + dy, 570, 505 + dy), fill=JAUNE, width=16)
    d.polygon([(630, 505 + dy), (565, 465 + dy), (565, 545 + dy)], fill=JAUNE)
    y = 720
    for l in ["Le pinceau copie", "la mise en forme"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    note = "Double-clic : il reste actif"
    w = d.textlength(note, font=F_NOTE)
    d.text(((W - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1200 + int((1 - k2) * 40)
        d.text((90, yb), "Dans Google Sheets", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Même outil : le rouleau à peinture", "de la barre d'outils"]):
            d.text((120, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.8
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.034 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("clic", _D + T_A1), ("pop", _D + T_CAP2), ("clic", _D + T_BT), ("pop", _D + T_CAP3),
           ("clic", _D + T_B1), ("carillon", _D + T_B1 + 0.1), ("pop", _D + T_CAP4), ("clic", _D + T_DBL),
           ("clic", _D + T_DBL + 0.2), ("pop", _D + T_CAP5), ("clic", _D + T_C1), ("carillon", _D + T_C1 + 0.1),
           ("clic", _D + T_L5), ("carillon", _D + T_L5F), ("pop", _D + T_CAP6), ("touche", _D + T_ECH),
           ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 0.4), (s_demo, 1.2), (s_demo, 2.8), (s_demo, 3.9),
             (s_demo, 4.3), (s_demo, 6.4), (s_demo, 7.7), (s_demo, 8.7), (s_demo, 9.2), (s_demo, 10.6),
             (s_demo, 11.4), (s_fin, 0.5), (s_fin, 3.0)]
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
