"""Vidéo verticale « Des cases à cocher dans les cellules » (Insertion, Case à cocher) — Tableur Malin.

Usage : python3 astuce_cases_a_cocher.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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


# Tableau : une liste de tâches. La colonne B reçoit des cases à cocher ; B7 compte les cases cochées.
TACHES = ["Appeler le client", "Envoyer le devis", "Payer la facture", "Ranger le bureau", "Préparer la réunion"]
NL = 7                    # lignes 1 à 7

X0, X1 = 60, 960          # largeur utile (les boutons des applis recouvrent le bord droit)
COLS = [72, 560, 268]
XS = [X0]
for c in COLS:
    XS.append(XS[-1] + c)
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 72          # tableau : lettres puis sept lignes
BAS = Y0 + RH * (NL + 1)
DUREE_TOTALE = 0.0        # renseignée plus bas (barre de progression)
SURVOL = (226, 240, 232)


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


def est_nombre(v):
    return v.lstrip("-").isdigit()



def case(d, col, ligne, cochee, k_flash=0.0):
    """Case à cocher centrée dans la cellule."""
    x1, y1, x2, y2 = cellule(col, ligne)
    cx, cy, r = (x1 + x2) // 2, (y1 + y2) // 2, 22
    if k_flash > 0:
        d.rectangle((x1 + 2, y1 + 2, x2 - 2, y2 - 2), fill=mix(PAPIER, JAUNE, k_flash * 0.8))
    d.rectangle((cx - r, cy - r, cx + r, cy + r), fill=VERT if cochee else PAPIER, outline=VERT if cochee else GRIS,
                width=4)
    if cochee:
        d.line([(cx - 13, cy + 1), (cx - 4, cy + 11), (cx + 14, cy - 11)], fill=PAPIER, width=7)


def tableau(d, cases, sel=None, flash=(), k_flash=0.0):
    """cases : None (pas encore de cases) ou liste de cinq booléens pour B2:B6. sel : plage sélectionnée
    (c1, l1, c2, l2). flash : cellules qui viennent de changer."""
    d.rectangle((X0 + 14, Y0 + 14, XS[-1] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[-1], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[-1], Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, XS[1], BAS), fill=ENTETE)
    if (2, 7) in flash:
        x1, y1, x2, y2 = cellule(2, 7)
        d.rectangle((x1 + 2, y1 + 2, x2 - 2, y2 - 2), fill=mix(PAPIER, JAUNE, k_flash * 0.8))
    for i, lettre in enumerate("AB"):
        w = d.textlength(lettre, font=F_HEAD)
        actif = sel and sel[0] <= i + 1 <= sel[2]
        d.text(((XS[i + 1] + XS[i + 2] - w) / 2, Y0 + 20), lettre, font=F_HEAD, fill=VERT if actif else GRIS)
    for r in range(1, NL + 1):
        w = d.textlength(str(r), font=F_HEAD)
        actif = sel and sel[1] <= r <= sel[3]
        d.text((X0 + (COLS[0] - w) / 2, Y0 + RH * r + 20), str(r), font=F_HEAD, fill=VERT if actif else GRIS)
    for x in XS:
        d.line((x, Y0, x, BAS), fill=TRAIT, width=2)
    for r in range(NL + 2):
        d.line((X0, Y0 + RH * r, XS[-1], Y0 + RH * r), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, XS[-1], BAS), outline=VERT_NUIT, width=3)
    d.text((XS[1] + 18, Y0 + RH + 14), "Tâche", font=F_CELL_B, fill=ENCRE)
    w = d.textlength("Fait", font=F_CELL_B)
    d.text(((XS[2] + XS[3] - w) / 2, Y0 + RH + 14), "Fait", font=F_CELL_B, fill=ENCRE)
    for i, t in enumerate(TACHES):
        d.text((XS[1] + 18, Y0 + RH * (i + 2) + 14), t, font=F_CELL, fill=ENCRE)
        if cases is not None:
            case(d, 2, i + 2, cases[i], k_flash if (2, i + 2) in flash else 0.0)
    d.text((XS[1] + 18, Y0 + RH * 7 + 14), "Tâches faites", font=F_CELL_B, fill=ENCRE)
    total = str(sum(cases) if cases else 0)
    w = d.textlength(total, font=F_CELL_B)
    d.text(((XS[2] + XS[3] - w) / 2, Y0 + RH * 7 + 14), total, font=F_CELL_B, fill=VERT)
    if sel:
        d.rectangle(plage(*sel), outline=VERT, width=8)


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


# Zone sous le tableau : le bouton du ruban (onglet Insertion), puis la touche Espace.
ZX, ZY = X0, BAS + 86
BT_L, BT_H = 470, 104
P_BOUTON = (ZX + 300, ZY + 58)


def bouton_ruban(d, actif):
    d.text((ZX, ZY - 50), "Onglet Insertion :", font=F_MENU, fill=GRIS)
    d.rectangle((ZX + 12, ZY + 12, ZX + BT_L + 12, ZY + BT_H + 12), fill=VERT_NUIT)
    d.rectangle((ZX, ZY, ZX + BT_L, ZY + BT_H), fill=JAUNE if actif else PAPIER, outline=VERT_NUIT, width=6)
    cx, cy, r = ZX + 58, ZY + 52, 26
    d.rectangle((cx - r, cy - r, cx + r, cy + r), fill=VERT, outline=VERT_NUIT, width=4)
    d.line([(cx - 15, cy + 1), (cx - 5, cy + 13), (cx + 16, cy - 13)], fill=PAPIER, width=7)
    d.text((ZX + 112, ZY + 26), "Case à cocher", font=F_SHEETS, fill=VERT_NUIT)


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

ACCROCHE = ["Une liste", "de tâches", "à cocher ?"]
SOUS = "Des cases dans les cellules"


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
T_SEL, T_SELF = 0.7, 1.3                       # on fait glisser de B2 à B6
T_CAP2, T_BT = 1.8, 2.7                        # clic sur « Case à cocher » : les cases apparaissent
T_CASES = T_BT + 0.12
T_CAP3, T_C1, T_C2 = 3.7, 4.4, 5.2             # un clic sur une case la coche
T_CAP4, T_B4, T_ESP = 6.0, 6.7, 7.5            # on sélectionne B4, puis barre d'espace
T_CAP5 = 8.5                                   # cochée = VRAI
T_CAP6, T_B7 = 10.3, 11.0                      # le compteur
D_DEMO = 13.2
FORMULE = "=NB.SI(B2:B6;VRAI)"


def centre(c, l, dx=0, dy=0):
    x1, y1, x2, y2 = cellule(c, l)
    return ((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy)


C_B2, C_B6 = centre(2, 2, 60, 8), centre(2, 6, 60, 8)
K_B2, K_B3 = centre(2, 2, 4, 6), centre(2, 3, 4, 6)       # sur la case elle-même
C_B4 = centre(2, 4, -86, 8)                               # dans la cellule, à côté de la case
C_B7 = centre(2, 7, 50, 10)
P_DEPART = (780, 1440)
P_REPOS = (XS[2] + 40, BAS + 70)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Sélectionnez", "les cellules"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Insertion,", "Case à cocher"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Un clic", "pour cocher"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Ou la barre", "d'espace"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Cochée = VRAI", "vide = FAUX"], ease((t - T_CAP5) / 0.3))
    else:
        legende(d, ["Et NB.SI", "les compte"], ease((t - T_CAP6) / 0.3))

    # État des cases
    cases = None
    if t >= T_CASES:
        cases = [t >= T_C1, t >= T_C2, t >= T_ESP, False, False]

    # Sélection
    if t < T_SEL:
        sel = None
    elif t < T_C1:
        fin = 2 + min(4, int(ease((t - T_SEL) / (T_SELF - T_SEL)) * 4.99))
        sel = (2, 2, 2, fin)
    elif t < T_C2:
        sel = (2, 2, 2, 2)
    elif t < T_B4:
        sel = (2, 3, 2, 3)
    elif t < T_B7:
        sel = (2, 4, 2, 4)
    else:
        sel = (2, 7, 2, 7)

    flash, k_flash = (), 0.0
    for t0, cells in ((T_CASES, tuple((2, l) for l in range(2, 7))), (T_C1, ((2, 2), (2, 7))),
                      (T_C2, ((2, 3), (2, 7))), (T_ESP, ((2, 4), (2, 7))), (T_B7, ((2, 7),))):
        if t0 <= t < t0 + 0.9:
            flash, k_flash = cells, 1 - ease((t - t0 - 0.15) / 0.75)

    if sel is None or cases is None:
        ref, contenu = "B2", ""
    elif sel[1] == 7:
        ref, contenu = "B7", FORMULE
    else:
        ref = "B%d" % sel[1]
        contenu = "VRAI" if cases[sel[1] - 2] else "FAUX"
    eclat = 0.0
    if T_CAP5 <= t < T_CAP6:
        eclat = min(1.0, (t - T_CAP5) / 0.3)
    elif t >= T_B7:
        eclat = min(1.0, (t - T_B7) / 0.3)
    barre_formule(d, ref, contenu, k_eclat=eclat)
    tableau(d, cases, sel, flash=flash, k_flash=k_flash)

    # Zone sous le tableau
    if t < T_CAP3:
        bouton_ruban(d, T_BT <= t < T_BT + 0.5)
    elif T_CAP4 <= t < T_CAP6:
        touches(d, ["Espace"], ease((t - T_CAP4 - 0.1) / 0.3), T_ESP <= t < T_ESP + 0.6, x=ZX, y=ZY - 30)

    # Pointeur
    if t < T_SEL:
        p = glisse(P_DEPART, C_B2, t / 0.6)
    elif t < T_CAP2:
        onde(d, C_B2[0], C_B2[1], (t - T_SEL) / 0.4)
        p = glisse(C_B2, C_B6, (t - T_SEL) / (T_SELF - T_SEL))
    elif t < T_CAP3:
        onde(d, P_BOUTON[0], P_BOUTON[1], (t - T_BT) / 0.4)
        p = glisse(C_B6, P_BOUTON, (t - T_CAP2) / 0.75)
    elif t < T_C1 + 0.25:
        onde(d, K_B2[0], K_B2[1], (t - T_C1) / 0.4)
        p = glisse(P_BOUTON, K_B2, (t - T_CAP3) / 0.6)
    elif t < T_CAP4:
        onde(d, K_B3[0], K_B3[1], (t - T_C2) / 0.4)
        p = glisse(K_B2, K_B3, (t - T_C1 - 0.25) / 0.45)
    elif t < T_CAP5:
        onde(d, C_B4[0], C_B4[1], (t - T_B4) / 0.4)
        p = glisse(K_B3, C_B4, (t - T_CAP4) / 0.6)
    elif t < T_CAP6:
        p = glisse(C_B4, P_REPOS, (t - T_CAP5) / 0.7)
    else:
        onde(d, C_B7[0], C_B7[1], (t - T_B7) / 0.4)
        p = glisse(P_REPOS, C_B7, (t - T_CAP6) / 0.6)
    fleche(d, p[0], p[1])
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    # Trois cases : deux cochées, une vide
    for i, x in enumerate((215, 455, 695)):
        d.rectangle((x + 14, 444 + dy, x + 184, 614 + dy), fill=JAUNE)
        box = (x, 430 + dy, x + 170, 600 + dy)
        d.rectangle(box, fill=VERT if i < 2 else PAPIER, outline=PAPIER, width=8)
        if i < 2:
            cx, cy = x + 85, 515 + dy
            d.line([(cx - 44, cy + 2), (cx - 14, cy + 36), (cx + 46, cy - 36)], fill=PAPIER, width=18)
    y = 720
    for l in ["Case", "à cocher"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    note = "Onglet Insertion (Excel pour Microsoft 365)"
    w = d.textlength(note, font=F_NOTE)
    d.text(((W - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1200 + int((1 - k2) * 40)
        d.text((90, yb), "Dans Google Sheets", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Menu Insertion, Case à cocher :", "même commande, même résultat"]):
            d.text((120, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.8
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.034 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("clic", _D + T_SEL), ("pop", _D + T_CAP2), ("clic", _D + T_BT), ("carillon", _D + T_CASES + 0.05),
           ("pop", _D + T_CAP3), ("clic", _D + T_C1), ("clic", _D + T_C2), ("pop", _D + T_CAP4),
           ("clic", _D + T_B4), ("touche", _D + T_ESP), ("pop", _D + T_CAP5), ("pop", _D + T_CAP6),
           ("clic", _D + T_B7), ("carillon", _D + T_B7 + 0.1), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 0.4), (s_demo, 1.0), (s_demo, 1.5), (s_demo, 2.4),
             (s_demo, 2.9), (s_demo, 3.4), (s_demo, 4.2), (s_demo, 4.6), (s_demo, 5.5), (s_demo, 6.4), (s_demo, 7.0),
             (s_demo, 7.7), (s_demo, 9.5), (s_demo, 10.8), (s_demo, 11.3), (s_demo, 12.8),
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
