"""Vidéo verticale « Séparer une colonne en deux (Données, Convertir) » — Tableur Malin.

Usage : python3 astuce_separer_colonne_en_deux_convertir.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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
F_PUCE = titre(29, 800)

# Tableau : prénom et nom saisis ensemble en colonne A ; l'outil Convertir envoie le nom en colonne B.
TITRES = ("Prénom", "Nom")
LIGNES = [("Léa", "Martin"), ("Hugo", "Bernard"), ("Emma", "Petit"), ("Paul", "Durand"), ("Inès", "Moreau")]
NL = 6                    # lignes 1 à 6

X0, X1 = 60, 960          # largeur utile (les boutons des applis recouvrent le bord droit)
COLS = [72, 414, 414]
XS = [X0]
for c in COLS:
    XS.append(XS[-1] + c)
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 72          # tableau : lettres puis six lignes
BAS = Y0 + RH * (NL + 1)
DUREE_TOTALE = 0.0        # renseignée plus bas (barre de progression)
SURVOL = (226, 240, 232)
ECLAT = (255, 240, 170)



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



def tableau(d, k_sel=0.0, k_coupe=0.0, k_flash=0.0, sel=None):
    """k_sel : sélection de A2:A6 ; k_coupe : les noms glissent de la colonne A vers la colonne B ;
    k_flash : éclat sur la colonne B une fois remplie."""
    d.rectangle((X0 + 14, Y0 + 14, XS[-1] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[-1], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[-1], Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, XS[1], BAS), fill=ENTETE)
    if k_sel > 0:
        d.rectangle(plage(1, 2, 1, NL), fill=mix(PAPIER, SURVOL, k_sel))
    if k_flash > 0:
        d.rectangle(plage(2, 2, 2, NL), fill=mix(PAPIER, ECLAT, k_flash))
    for i, lettre in enumerate("AB"):
        w = d.textlength(lettre, font=F_HEAD)
        actif = (k_sel > 0 and i == 0) or (sel and sel[0] == i + 1)
        d.text(((XS[i + 1] + XS[i + 2] - w) / 2, Y0 + 20), lettre, font=F_HEAD, fill=VERT if actif else GRIS)
    for r in range(1, NL + 1):
        w = d.textlength(str(r), font=F_HEAD)
        actif = (k_sel > 0 and r >= 2) or (sel and sel[1] == r)
        d.text((X0 + (COLS[0] - w) / 2, Y0 + RH * r + 20), str(r), font=F_HEAD, fill=VERT if actif else GRIS)
    for x in XS:
        d.line((x, Y0, x, BAS), fill=TRAIT, width=2)
    for r in range(NL + 2):
        d.line((X0, Y0 + RH * r, XS[-1], Y0 + RH * r), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, XS[-1], BAS), outline=VERT_NUIT, width=3)
    for c, v in enumerate(TITRES, 1):
        x1, y1, _, _ = cellule(c, 1)
        d.text((x1 + 18, y1 + 14), v, font=F_CELL_B, fill=ENCRE)
    for i, (prenom, nom) in enumerate(LIGNES):
        y1 = Y0 + RH * (2 + i)
        d.text((XS[1] + 18, y1 + 14), prenom, font=F_CELL, fill=ENCRE)
        x_dep = XS[1] + 18 + d.textlength(prenom + " ", font=F_CELL)
        x = x_dep + (XS[2] + 18 - x_dep) * ease(k_coupe)
        d.text((x, y1 + 14), nom, font=F_CELL, fill=ENCRE)
    if k_sel > 0:
        d.rectangle(plage(1, 2, 1, NL), outline=mix(PAPIER, VERT, k_sel), width=8)
    elif sel:
        d.rectangle(cellule(*sel), outline=VERT, width=8)


# Zone sous le tableau : le bouton « Convertir » de l'onglet Données, puis l'assistant (simplifié).
ZX, ZY = X0, BAS + 150
BT = (ZX, ZY, ZX + 170, ZY + 130)
P_BT = (BT[2] - 40, ZY + 96)
DLG = (X0, ZY - 62, X1 - 14, ZY + 132)
CASE = (DLG[0] + 330, DLG[1] + 106)
P_CASE = (CASE[0] + 14, CASE[1] + 30)
OK = (DLG[2] - 300, DLG[1] + 88, DLG[2] - 34, DLG[1] + 168)
P_OK = (OK[2] - 26, OK[3] - 18)
F_BTN = titre(46, 750)


def bouton_convertir(d, survol, enfonce):
    """Bouton du ruban : une colonne pleine, une flèche, deux colonnes."""
    d.text((ZX, ZY - 52), "Onglet Données :", font=F_MENU, fill=GRIS)
    x1, y1, x2, y2 = BT
    dec = 4 if enfonce else 12
    d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=VERT_NUIT)
    b = (x1 + 12 - dec, y1 + 12 - dec, x2 + 12 - dec, y2 + 12 - dec)
    d.rectangle(b, fill=JAUNE if enfonce else (SURVOL if survol else PAPIER), outline=VERT_NUIT, width=6)
    for i in range(3):
        yy = b[1] + 26 + i * 30
        d.rectangle((b[0] + 22, yy, b[0] + 62, yy + 16), fill=VERT)
        d.rectangle((b[0] + 104, yy, b[0] + 122, yy + 16), fill=VERT)
        d.rectangle((b[0] + 130, yy, b[0] + 148, yy + 16), fill=mix(PAPIER, VERT, 0.45))
    cy = b[1] + 64
    d.line((b[0] + 70, cy, b[0] + 94, cy), fill=VERT_NUIT, width=6)
    d.polygon([(b[0] + 98, cy), (b[0] + 86, cy - 10), (b[0] + 86, cy + 10)], fill=VERT_NUIT)
    d.text((BT[2] + 44, ZY + 40), "Convertir", font=F_SUB, fill=VERT_NUIT)


def case(d, x, y, texte, k_coche=1.0):
    d.rectangle((x, y, x + 44, y + 44), fill=mix(PAPIER, VERT, k_coche), outline=VERT_NUIT, width=3)
    if k_coche > 0.5:
        d.line((x + 9, y + 23, x + 19, y + 33), fill=PAPIER, width=6)
        d.line((x + 19, y + 33, x + 36, y + 11), fill=PAPIER, width=6)
    d.text((x + 60, y - 4), texte, font=F_CELL_B, fill=ENCRE)


def radio(d, x, y, texte):
    d.ellipse((x, y, x + 44, y + 44), fill=PAPIER, outline=VERT_NUIT, width=3)
    d.ellipse((x + 11, y + 11, x + 33, y + 33), fill=VERT)
    d.text((x + 60, y - 4), texte, font=F_CELL_B, fill=ENCRE)


def dialogue(d, k, k_coche=0.0, survol_ok=False, enfonce=False):
    """Assistant de conversion simplifié : option Délimité, séparateur Espace, bouton Terminer."""
    dy = int((1 - k) * 30)
    x1, y1, x2, y2 = DLG[0], DLG[1] + dy, DLG[2], DLG[3] + dy
    d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=mix(PAPIER, VERT_NUIT, k))
    d.rectangle((x1, y1, x2, y2), fill=PAPIER, outline=mix(PAPIER, VERT_NUIT, k), width=5)
    d.rectangle((x1, y1, x2, y1 + 64), fill=mix(PAPIER, VERT_NUIT, k))
    d.text((x1 + 26, y1 + 12), "Assistant Conversion", font=F_MENU_B, fill=PAPIER)
    if k < 0.6:
        return
    radio(d, x1 + 34, y1 + 106, "Délimité")
    case(d, CASE[0], CASE[1] + dy, "Espace", k_coche)
    ox1, oy1, ox2, oy2 = OK[0], OK[1] + dy, OK[2], OK[3] + dy
    dec = 3 if enfonce else 8
    d.rectangle((ox1 + 8, oy1 + 8, ox2 + 8, oy2 + 8), fill=VERT_NUIT)
    b = (ox1 + 8 - dec, oy1 + 8 - dec, ox2 + 8 - dec, oy2 + 8 - dec)
    d.rectangle(b, fill=JAUNE if enfonce else (SURVOL if survol_ok else PAPIER), outline=VERT_NUIT, width=5)
    w = d.textlength("Terminer", font=F_BTN)
    d.text(((b[0] + b[2] - w) / 2, b[1] + 10), "Terminer", font=F_BTN, fill=VERT_NUIT)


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


# ---------- scènes : chacune renvoie une image pour l'instant t (secondes) ----------

ACCROCHE = ["Prénom et nom", "dans la même", "cellule ?"]
SOUS = "Excel les sépare pour vous"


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
    if t > 1.9:
        k = ease((t - 1.9) / 0.3)
        dy = int((1 - k) * 40)
        x1, y1 = 70, 1160 + dy
        x2, y2 = x1 + 80 + int(d.textlength(SOUS, font=F_SUB)), y1 + 130
        d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=mix(PAPIER, JAUNE, k))
        d.rectangle((x1, y1, x2, y2), fill=mix(PAPIER, VERT_NUIT, k))
        d.text((x1 + 40, y1 + 30), SOUS, font=F_SUB, fill=mix(VERT_NUIT, PAPIER, k))
    return im


# Repères de la démonstration
T_CAP2, T_SEL, D_SEL = 1.8, 2.5, 0.7           # glisser de A2 à A6
T_CAP3, T_SURV, T_BT = 3.7, 4.6, 5.1           # onglet Données, bouton Convertir
T_DLG = T_BT + 0.3                             # l'assistant s'ouvre
T_CAP4, T_COCHE = 5.7, 7.0                     # Délimité, puis case Espace
T_CAP5, T_OK = 7.7, 8.8                        # Terminer
D_COUPE = 0.7                                  # les noms glissent en colonne B
T_CAP6 = T_OK + 0.1 + D_COUPE + 0.1            # résultat
T_CAP7 = 11.6                                  # colonne vide à droite
D_DEMO = 14.2


def centre(c, l, dx=0, dy=0):
    x1, y1, x2, y2 = cellule(c, l)
    return ((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy)


C_A2 = centre(1, 2, 90, 8)
C_A6 = centre(1, NL, 90, 8)
P_DEPART = (800, 1420)
P_REPOS = (820, ZY + 60)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Prénom et nom", "collés ensemble"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Sélectionnez", "les cellules"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Onglet Données,", "Convertir"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Délimité, Suivant,", "cochez Espace"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Cliquez sur", "Terminer"], ease((t - T_CAP5) / 0.3))
    elif t < T_CAP7:
        legende(d, ["Le nom passe", "en colonne B"], ease((t - T_CAP6) / 0.3))
    else:
        legende(d, ["Gardez la colonne", "de droite vide"], ease((t - T_CAP7) / 0.3))

    k_sel = max(0.0, min(1.0, (t - T_SEL) / D_SEL)) if t >= T_SEL else 0.0
    k_coupe = max(0.0, min(1.0, (t - T_OK - 0.1) / D_COUPE)) if t >= T_OK else 0.0
    t_fin = T_OK + 0.1 + D_COUPE
    k_flash = 1 - ease((t - t_fin) / 1.0) if t_fin <= t < t_fin + 1.0 else 0.0
    contenu = (LIGNES[0][0] if k_coupe >= 1 else " ".join(LIGNES[0])) if t >= T_SEL else TITRES[0]
    barre_formule(d, "A2" if t >= T_SEL else "A1", contenu)
    tableau(d, k_sel=k_sel, k_coupe=k_coupe, k_flash=k_flash, sel=None if t >= T_SEL else (1, 1))

    # Ruban, puis assistant, puis ruban de nouveau
    dlg = T_DLG <= t < T_OK + 0.35
    if dlg:
        dialogue(d, ease((t - T_DLG) / 0.25), k_coche=ease((t - T_COCHE) / 0.15) if t >= T_COCHE else 0.0,
                 survol_ok=t >= T_OK - 0.4, enfonce=t >= T_OK)
    else:
        bouton_convertir(d, survol=T_SURV <= t < T_DLG, enfonce=T_BT <= t < T_DLG)

    # Pointeur
    if t < T_CAP2:
        p = P_DEPART
    elif t < T_SEL:
        p = glisse(P_DEPART, C_A2, (t - T_CAP2) / 0.6)
    elif t < T_CAP3:
        onde(d, C_A2[0], C_A2[1], (t - T_SEL) / 0.4)
        p = glisse(C_A2, C_A6, (t - T_SEL) / D_SEL)
    elif t < T_CAP4:
        onde(d, P_BT[0], P_BT[1], (t - T_BT) / 0.4)
        p = glisse(C_A6, P_BT, (t - T_CAP3) / 0.8)
    elif t < T_CAP5:
        onde(d, P_CASE[0], P_CASE[1], (t - T_COCHE) / 0.4)
        p = glisse(P_BT, P_CASE, (t - T_CAP4 - 0.4) / 0.7)
    elif t < T_CAP6:
        onde(d, P_OK[0], P_OK[1], (t - T_OK) / 0.4)
        p = glisse(P_CASE, P_OK, (t - T_CAP5 - 0.2) / 0.7)
    else:
        p = glisse(P_OK, P_REPOS, (t - T_CAP6) / 0.7)
    fleche(d, p[0], p[1])
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    # Une colonne pleine qui devient deux colonnes
    for i in range(3):
        y = 400 + dy + i * 78
        d.rectangle((232, y + 12, 472, y + 68), fill=mix(VERT_NUIT, PAPIER, 0.25))
        d.rectangle((220, y, 460, y + 56), fill=PAPIER)
        d.rectangle((632, y + 12, 742, y + 68), fill=mix(VERT_NUIT, PAPIER, 0.25))
        d.rectangle((620, y, 730, y + 56), fill=PAPIER)
        d.rectangle((762, y + 12, 872, y + 68), fill=mix(VERT_NUIT, PAPIER, 0.25))
        d.rectangle((750, y, 860, y + 56), fill=JAUNE)
    cy = 400 + dy + 106
    d.rectangle((496, cy - 5, 566, cy + 5), fill=JAUNE)
    d.polygon([(590, cy), (562, cy - 22), (562, cy + 22)], fill=JAUNE)
    y = 700
    for l in ["Séparer", "une colonne"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    for i, note in enumerate(["Onglet Données,", "bouton Convertir"]):
        w = d.textlength(note, font=F_NOTE)
        d.text(((W - w) / 2, y + 16 + i * 58), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1200 + int((1 - k2) * 40)
        d.text((90, yb), "Dans Google Sheets", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Menu Données,", "Scinder le texte en colonnes"]):
            d.text((120, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 3.0
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.034 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.9)]
        + [("pop", _D + 0.05), ("pop", _D + T_CAP2), ("clic", _D + T_SEL), ("pop", _D + T_CAP3),
           ("clic", _D + T_BT), ("pop", _D + T_CAP4), ("clic", _D + T_COCHE), ("pop", _D + T_CAP5),
           ("clic", _D + T_OK), ("carillon", _D + T_OK + 0.1 + D_COUPE), ("pop", _D + T_CAP6),
           ("pop", _D + T_CAP7), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.8), (s_demo, 1.0), (s_demo, 2.2), (s_demo, 2.9), (s_demo, 3.4),
             (s_demo, 4.8), (s_demo, 5.2), (s_demo, 6.6), (s_demo, 7.3), (s_demo, 8.5), (s_demo, 8.85),
             (s_demo, 9.25), (s_demo, 10.0), (s_demo, 11.0), (s_demo, 13.5), (s_fin, 0.5), (s_fin, 3.0)]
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
