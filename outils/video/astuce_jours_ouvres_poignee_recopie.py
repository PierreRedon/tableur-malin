"""Vidéo verticale « Des dates sans week-end avec la poignée de recopie » — Tableur Malin.

Usage : python3 astuce_jours_ouvres_poignee_recopie.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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

import datetime

ABR = ["lun.", "mar.", "mer.", "jeu.", "ven.", "sam.", "dim."]
DEPART = datetime.date(2026, 12, 4)          # un vendredi
NB = 6                                       # six dates : A2 à A7


def aff(dt):
    return f"{ABR[dt.weekday()]} {dt:%d/%m}"


def _ouvres():
    out, dt = [], DEPART
    while len(out) < NB:
        if dt.weekday() < 5:
            out.append(dt)
        dt += datetime.timedelta(1)
    return out


def _mois():
    out = []
    for i in range(NB):
        m = DEPART.month - 1 + i
        out.append(datetime.date(DEPART.year + m // 12, m % 12 + 1, DEPART.day))
    return out


SERIES = {"jours": [DEPART + datetime.timedelta(i) for i in range(NB)], "ouvres": _ouvres(), "mois": _mois()}
QUI = ["Camille", "Lucas", "Inès", "Hugo", "Léa", "Nathan"]
MENU = ["Copier les cellules", "Incrémenter une série", "Incrémenter les jours ouvrés", "Incrémenter les mois",
        "Incrémenter les années"]
ROUGE = (196, 72, 48)

X0, X1 = 60, 960          # largeur utile (les boutons des applis recouvrent le bord droit)
COLS = [70, 300, 530]
XS = [X0]
for c in COLS:
    XS.append(XS[-1] + c)
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 84          # tableau : lettres, titres, six dates
BAS = Y0 + RH * 8
DUREE_TOTALE = 0.0        # renseignée plus bas (barre de progression)
BOUTON = (XS[2] + 10, BAS + 10, XS[2] + 62, BAS + 62)      # bouton d'options de recopie
MENU_BOX = (XS[2] - 30, BAS - 10 - 74 * len(MENU) - 20, X1, BAS - 10)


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


def plage(col1, col2, l1, l2):
    return XS[col1], Y0 + RH * l1, XS[col2 + 1], Y0 + RH * (l2 + 1)


def fleche(d, x, y):
    """Pointeur de souris classique, pointe en (x, y)."""
    pts = [(0, 0), (0, 58), (15, 44), (26, 68), (38, 62), (27, 39), (46, 39)]
    d.polygon([(x + a + 5, y + b + 5) for a, b in pts], fill=(120, 130, 124))
    d.polygon([(x + a, y + b) for a, b in pts], fill=PAPIER, outline=ENCRE)
    d.line([(x + a, y + b) for a, b in pts] + [(x, y)], fill=ENCRE, width=4)


def croix(d, x, y):
    """Croix noire fine : le pointeur que le tableur affiche sur la poignée de recopie."""
    d.rectangle((x - 30, y - 5, x + 30, y + 5), fill=PAPIER)
    d.rectangle((x - 5, y - 30, x + 5, y + 30), fill=PAPIER)
    d.rectangle((x - 27, y - 3, x + 27, y + 3), fill=ENCRE)
    d.rectangle((x - 3, y - 27, x + 3, y + 27), fill=ENCRE)


def onde(d, x, y, k):
    """Cercle qui s'élargit à l'endroit du clic. k : 0 → 1."""
    if 0 < k < 1:
        r = 18 + 60 * ease(k)
        d.ellipse((x - r, y - r, x + r, y + r), outline=mix(VERT_NUIT, PAPIER, k * 0.7), width=7)


def tableau(d, serie, visibles, sel, flash=None, rouge_weekend=False):
    """serie : liste des six dates affichées. visibles : apparition (0→1) de chaque date (A2..A7).
    sel : rectangle de sélection. flash : {ligne: k}."""
    flash = flash or {}
    d.rectangle((X0 + 14, Y0 + 14, XS[3] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[3], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[3], Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, XS[1], BAS), fill=ENTETE)
    for ligne, k in flash.items():
        d.rectangle(cellule(1, ligne), fill=mix(PAPIER, JAUNE, k))
    for i, lettre in enumerate("AB"):
        w = d.textlength(lettre, font=F_HEAD)
        d.text(((XS[i + 1] + XS[i + 2] - w) / 2, Y0 + 26), lettre, font=F_HEAD, fill=GRIS)
    for r in range(1, 8):
        w = d.textlength(str(r), font=F_HEAD)
        d.text((X0 + (COLS[0] - w) / 2, Y0 + RH * r + 26), str(r), font=F_HEAD, fill=GRIS)
    for x in XS:
        d.line((x, Y0, x, BAS), fill=TRAIT, width=2)
    for r in range(9):
        d.line((X0, Y0 + RH * r, XS[3], Y0 + RH * r), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, XS[3], BAS), outline=VERT_NUIT, width=3)
    d.text((XS[1] + 18, Y0 + RH + 20), "Date", font=F_CELL_B, fill=VERT_NUIT)
    d.text((XS[2] + 18, Y0 + RH + 20), "Qui s'en occupe ?", font=F_CELL_B, fill=VERT_NUIT)
    for r, nom in enumerate(QUI):
        d.text((XS[2] + 18, Y0 + RH * (r + 2) + 20), nom, font=F_CELL, fill=ENCRE)
    for i, dt in enumerate(serie):
        if visibles[i] > 0:
            fond_c = mix(PAPIER, JAUNE, flash.get(i + 2, 0))
            coul = ROUGE if (rouge_weekend and dt.weekday() >= 5) else VERT_NUIT
            d.text((XS[1] + 18, Y0 + RH * (i + 2) + 20), aff(dt), font=F_CELL_B, fill=mix(fond_c, coul, visibles[i]))
    x1, y1, x2, y2 = sel
    d.rectangle((x1, y1, x2, y2), outline=VERT, width=8)
    d.rectangle((x2 - 13, y2 - 13, x2 + 11, y2 + 11), fill=VERT, outline=PAPIER, width=3)


def bouton_options(d, k, halo=0.0):
    """Petit bouton qui apparaît sous la recopie. k : apparition 0 → 1."""
    if k <= 0:
        return
    x1, y1, x2, y2 = BOUTON
    if halo > 0:
        r = 46 + 10 * halo
        cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=mix(PAPIER, JAUNE, 0.6 + 0.4 * halo), outline=VERT_NUIT, width=4)
    d.rectangle((x1 + 5, y1 + 5, x2 + 5, y2 + 5), fill=VERT_NUIT)
    d.rectangle(BOUTON, fill=PAPIER, outline=VERT_NUIT, width=4)
    # pictogramme : une petite grille et un « + »
    d.rectangle((x1 + 10, y1 + 10, x1 + 30, y1 + 30), outline=VERT, width=4)
    d.rectangle((x1 + 24, y1 + 24, x1 + 34, y1 + 34), fill=VERT)
    d.line((x1 + 36, y1 + 16, x1 + 44, y1 + 16), fill=ENCRE, width=4)
    d.line((x1 + 40, y1 + 12, x1 + 40, y1 + 20), fill=ENCRE, width=4)


def ligne_menu(i):
    x1, y1, x2, y2 = MENU_BOX
    return x1 + 6, y1 + 10 + 74 * i, x2 - 6, y1 + 10 + 74 * (i + 1)


def menu(d, k, survol=None):
    """Menu du bouton d'options. survol : indice de la ligne mise en avant."""
    if k <= 0:
        return
    x1, y1, x2, y2 = MENU_BOX
    d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=JAUNE)
    d.rectangle(MENU_BOX, fill=PAPIER, outline=VERT_NUIT, width=4)
    for i, texte in enumerate(MENU):
        a, b, c, e = ligne_menu(i)
        if i == survol:
            d.rectangle((a, b + 4, c, e - 4), fill=VERT)
        d.ellipse((a + 16, b + 26, a + 38, b + 48), outline=PAPIER if i == survol else GRIS, width=3)
        if i == survol:
            d.ellipse((a + 22, b + 32, a + 32, b + 42), fill=PAPIER)
        d.text((a + 54, b + 15), texte, font=F_MENU_B if i == survol else F_MENU, fill=PAPIER if i == survol else ENCRE)


def glisse(a, b, k):
    return tuple(a[i] + (b[i] - a[i]) * ease(k) for i in range(len(a)))


# ---------- scènes : chacune renvoie une image pour l'instant t (secondes) ----------

ACCROCHE = ["Des dates", "sans samedi", "ni dimanche ?"]
SOUS = "Tirez, puis un clic"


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
T_VISE, T_DRAG0, T_DRAG1, T_LACHE = 0.5, 1.2, 2.4, 2.5   # on tire la poignée de A2 à A7
T_CAP2 = 3.3                                             # « Samedi, dimanche en trop ? »
T_CAP3, T_CLIC1, T_CHOIX1 = 4.6, 5.5, 6.9                # le bouton, son menu, « jours ouvrés »
T_CAP4 = 7.1                                             # « Plus aucun week-end »
T_CAP5, T_CLIC2, T_CHOIX2 = 8.9, 9.7, 10.9               # même menu : « Incrémenter les mois »
T_CAP6 = 11.1
D_DEMO = 13.0
POIGNEE0 = (XS[2] - 1, Y0 + RH * 3 - 1)        # coin bas droit de A2
POIGNEE1 = (XS[2] - 1, BAS - 1)                # coin bas droit de A7
C_BOUTON = ((BOUTON[0] + BOUTON[2]) / 2, (BOUTON[1] + BOUTON[3]) / 2)


def centre_menu(i):
    a, b, c, e = ligne_menu(i)
    return a + 500, (b + e) / 2 + 6


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CHOIX1:
        mode, t_mode = "jours", T_LACHE
    elif t < T_CHOIX2:
        mode, t_mode = "ouvres", T_CHOIX1
    else:
        mode, t_mode = "mois", T_CHOIX2
    serie = SERIES[mode]
    visibles = [1.0] + [ease((t - t_mode - 0.07 * i) / 0.2) for i in range(1, NB)]

    k_drag = (t - T_DRAG0) / (T_DRAG1 - T_DRAG0)
    if t < T_DRAG0:
        sel = cellule(1, 2)
    elif t < T_LACHE:
        sel = glisse(cellule(1, 2), plage(1, 1, 2, 7), k_drag)
    else:
        sel = plage(1, 1, 2, 7)

    flash = {}
    for i in range(1, NB):
        a = t_mode + 0.07 * i
        if a < t < a + 1.5 and t >= T_LACHE:
            flash[i + 2] = 1 - ease((t - a - 0.5) / 1.0)

    if t < T_CAP2:
        legende(d, ["Une date, puis", "tirez la poignée"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Samedi, dimanche", "en trop ?"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Cliquez ce", "petit bouton"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Plus aucun", "week-end"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Même bouton", "pour les mois"], ease((t - T_CAP5) / 0.3))
    else:
        legende(d, ["Une date", "par mois"], ease((t - T_CAP6) / 0.3))

    barre_formule(d, "A2", f"{DEPART:%d/%m/%Y}")
    tableau(d, serie, visibles, sel, flash, rouge_weekend=(mode == "jours" and t >= T_CAP2))

    halo = 0.0
    if T_CAP3 <= t < T_CLIC1:
        halo = 0.5 + 0.5 * abs(((t - T_CAP3) * 2.2) % 2 - 1)
    bouton_options(d, ease((t - T_LACHE - 0.5) / 0.25), halo)

    ouvert1, ouvert2 = T_CLIC1 <= t < T_CHOIX1, T_CLIC2 <= t < T_CHOIX2
    survol = None
    if ouvert1 and t >= T_CLIC1 + 0.75:
        survol = 2
    if ouvert2 and t >= T_CLIC2 + 0.65:
        survol = 3
    if ouvert1 or ouvert2:
        menu(d, 1, survol)

    # Pointeur de souris
    if t < T_VISE:
        fleche(d, *glisse((800, 1300), (700, 1100), t / T_VISE))
    elif t < T_DRAG0:
        k = (t - T_VISE) / 0.5
        x, y = glisse((700, 1100), POIGNEE0, k)
        (croix if k >= 0.85 else fleche)(d, x, y)
    elif t < T_LACHE + 0.6:
        x, y = glisse(POIGNEE0, POIGNEE1, min(1.0, k_drag))
        onde(d, POIGNEE0[0], POIGNEE0[1], (t - T_DRAG0) / 0.35)
        croix(d, x, y)
    elif t < T_CLIC1:
        k = (t - T_CAP3) / 0.6 if t >= T_CAP3 else 0
        fleche(d, *glisse((POIGNEE1[0] + 150, POIGNEE1[1] - 150), C_BOUTON, k) if t >= T_CAP3
               else glisse(POIGNEE1, (POIGNEE1[0] + 150, POIGNEE1[1] - 150), (t - T_LACHE - 0.6) / 0.5))
    elif t < T_CHOIX1:
        onde(d, C_BOUTON[0], C_BOUTON[1], (t - T_CLIC1) / 0.4)
        fleche(d, *glisse(C_BOUTON, centre_menu(2), (t - T_CLIC1 - 0.25) / 0.6))
    elif t < T_CAP5:
        c = centre_menu(2)
        onde(d, c[0], c[1], (t - T_CHOIX1) / 0.4)
        fleche(d, *c)
    elif t < T_CLIC2:
        fleche(d, *glisse(centre_menu(2), C_BOUTON, (t - T_CAP5) / 0.6))
    elif t < T_CHOIX2:
        onde(d, C_BOUTON[0], C_BOUTON[1], (t - T_CLIC2) / 0.4)
        fleche(d, *glisse(C_BOUTON, centre_menu(3), (t - T_CLIC2 - 0.2) / 0.55))
    else:
        c = centre_menu(3)
        onde(d, c[0], c[1], (t - T_CHOIX2) / 0.4)
        fleche(d, *glisse(c, (c[0] + 120, c[1] + 40), (t - T_CHOIX2 - 0.5) / 0.6))
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    # Une cellule sélectionnée et sa poignée, en grand
    cx1, cy1, cx2, cy2 = 300, 420 + dy, 740, 620 + dy
    d.rectangle((cx1 + 16, cy1 + 16, cx2 + 16, cy2 + 16), fill=JAUNE)
    d.rectangle((cx1, cy1, cx2, cy2), fill=PAPIER, outline=VERT, width=12)
    txt = aff(DEPART)
    w = d.textlength(txt, font=F_KEY)
    d.text(((cx1 + cx2 - w) / 2, cy1 + 62), txt, font=F_KEY, fill=VERT_NUIT)
    d.ellipse((cx2 - 62, cy2 - 62, cx2 + 62, cy2 + 62), fill=JAUNE, outline=PAPIER, width=5)
    d.rectangle((cx2 - 26, cy2 - 26, cx2 + 26, cy2 + 26), fill=VERT, outline=PAPIER, width=5)
    y = 760
    for l in ["Tirez, puis", "choisissez"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    note = "Jours ouvrés, mois, années"
    w = d.textlength(note, font=F_NOTE)
    d.text(((W - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1200 + int((1 - k2) * 40)
        d.text((90, yb), "À savoir", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Selon la version d'Excel, le menu dit", "« Remplir les jours de la semaine »."]):
            d.text((120, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.8
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.034 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("clic", _D + T_DRAG0)]
        + [("frappe", _D + T_DRAG0 + 0.2 + 0.2 * i) for i in range(5)]
        + [("clic", _D + T_LACHE), ("carillon", _D + T_LACHE + 0.15), ("pop", _D + T_CAP2), ("pop", _D + T_CAP3),
           ("clic", _D + T_CLIC1), ("touche", _D + T_CHOIX1), ("carillon", _D + T_CHOIX1 + 0.1),
           ("pop", _D + T_CAP4), ("pop", _D + T_CAP5), ("clic", _D + T_CLIC2), ("touche", _D + T_CHOIX2),
           ("carillon", _D + T_CHOIX2 + 0.1), ("pop", _D + T_CAP6), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 0.3), (s_demo, 1.9), (s_demo, 3.0), (s_demo, 4.0),
             (s_demo, 5.2), (s_demo, 5.7), (s_demo, 6.6), (s_demo, 8.0), (s_demo, 10.5), (s_demo, 12.2),
             (s_fin, 0.5), (s_fin, 3.0)]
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
