"""Vidéo verticale « Inverser lignes et colonnes avec Transposer » — Tableur Malin.

Usage : python3 astuce_transposer_lignes_colonnes.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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

# Tableau d'origine (en lignes) : A1:D2. Tableau transposé (en colonnes) : A4:B7.
ORIGINE = {(1, 1): "Mois", (2, 1): "Janv.", (3, 1): "Févr.", (4, 1): "Mars",
           (1, 2): "Ventes", (2, 2): "120", (3, 2): "135", (4, 2): "150"}
GRAS_ORIGINE = {(1, 1), (1, 2)}
# Transposer : la cellule (colonne c, ligne l) arrive en (colonne l, ligne c + 3).
COPIE = {(l, c + 3): v for (c, l), v in ORIGINE.items()}
GRAS_COPIE = {(l, c + 3) for (c, l) in GRAS_ORIGINE}
NL = 7                    # lignes 1 à 7

X0, X1 = 60, 960          # largeur utile (les boutons des applis recouvrent le bord droit)
COLS = [72, 207, 207, 207, 207]
XS = [X0]
for c in COLS:
    XS.append(XS[-1] + c)
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 84          # tableau : lettres puis sept lignes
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


def tableau(d, cellules, gras, sel=None, copie=None, phase=0.0, flash=None, k_flash=0.0):
    """cellules : {(col, ligne): texte}. sel : plage sélectionnée (c1, l1, c2, l2). copie : plage copiée
    (pointillés). flash : plage qui vient d'être collée, surlignée en jaune (k_flash 1 → 0)."""
    d.rectangle((X0 + 14, Y0 + 14, XS[-1] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[-1], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[-1], Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, XS[1], BAS), fill=ENTETE)
    if flash and k_flash > 0:
        d.rectangle(plage(*flash), fill=mix(PAPIER, JAUNE, k_flash))
    if sel and (sel[0], sel[1]) != (sel[2], sel[3]):
        d.rectangle(plage(*sel), fill=mix(VERT_PALE, JAUNE, k_flash) if flash == sel else VERT_PALE)
        d.rectangle(cellule(sel[0], sel[1]), fill=mix(PAPIER, JAUNE, k_flash) if flash == sel else PAPIER)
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
    for (c, l), v in cellules.items():
        x1, y1, x2, _ = cellule(c, l)
        f = F_CELL_B if (c, l) in gras else F_CELL
        if v.isdigit():
            d.text((x2 - 18 - d.textlength(v, font=f), y1 + 20), v, font=f, fill=ENCRE)
        else:
            d.text((x1 + 18, y1 + 20), v, font=f, fill=VERT_NUIT if (c, l) in gras else ENCRE)
    if copie:
        pointilles(d, plage(*copie), phase)
    if sel:
        d.rectangle(plage(*sel), outline=VERT, width=8)


def touches(d, noms, k, tenue, y=None):
    """Touches dessinées sous le tableau. k : apparition 0 → 1 ; tenue : touches enfoncées."""
    if k <= 0:
        return
    x, y1 = X0, (BAS + 34 if y is None else y) + int((1 - k) * 30)
    for i, nom in enumerate(noms):
        larg = max(120, int(d.textlength(nom, font=F_KEY)) + 70)
        dec = 4 if tenue else 12
        d.rectangle((x + 12, y1 + 12, x + larg + 12, y1 + 96 + 12), fill=mix(PAPIER, VERT_NUIT, k))
        d.rectangle((x + 12 - dec, y1 + 12 - dec, x + larg + 12 - dec, y1 + 96 + 12 - dec),
                    fill=mix(PAPIER, JAUNE if tenue else PAPIER, k), outline=mix(PAPIER, VERT_NUIT, k), width=6)
        w = d.textlength(nom, font=F_KEY)
        d.text((x + 12 - dec + (larg - w) / 2, y1 + 12 - dec + 10), nom, font=F_KEY, fill=mix(PAPIER, VERT_NUIT, k))
        x += larg + 24
        if i < len(noms) - 1:
            d.text((x + 2, y1 + 10), "+", font=F_KEY, fill=mix(PAPIER, VERT, k))
            x += int(d.textlength("+", font=F_KEY)) + 30


def icone_coller(d, x, y, genre, actif=False):
    """Bouton carré de 88 px des « Options de collage ». genre : coller, valeurs, formules, transposer."""
    d.rectangle((x, y, x + 88, y + 88), fill=JAUNE if actif else PAPIER, outline=VERT if actif else TRAIT,
                width=6 if actif else 3)
    if genre == "transposer":
        # une ligne de cases qui devient une colonne de cases
        for i in range(3):
            d.rectangle((x + 34 + i * 16, y + 16, x + 46 + i * 16, y + 28), fill=GRIS)
            d.rectangle((x + 14, y + 36 + i * 16, x + 26, y + 48 + i * 16), fill=VERT)
        d.line((x + 72, y + 38, x + 72, y + 68, x + 44, y + 68), fill=VERT_NUIT, width=5)
        d.polygon([(x + 34, y + 68), (x + 48, y + 58), (x + 48, y + 78)], fill=VERT_NUIT)
        return
    d.rectangle((x + 20, y + 18, x + 68, y + 72), outline=GRIS, width=4)
    d.rectangle((x + 34, y + 12, x + 54, y + 24), fill=GRIS)
    txt = {"coller": "", "valeurs": "123", "formules": "fx"}[genre]
    if txt:
        w = d.textlength(txt, font=F_ICONE)
        d.text((x + 44 - w / 2, y + 32), txt, font=F_ICONE, fill=VERT_NUIT)


MENU_X, MENU_Y, MENU_L, MENU_H = 200, 1040, 720, 320
ICONES = ["coller", "valeurs", "formules", "transposer"]
P_ICONE = (MENU_X + 28 + 3 * 108 + 44, MENU_Y + 200 + 44)      # centre du bouton Transposer


def menu_contextuel(d, k, survol):
    """Menu du clic droit, réduit à l'essentiel : Couper, Copier, Options de collage."""
    if k <= 0:
        return
    x, y = MENU_X, MENU_Y + int((1 - k) * 20)
    d.rectangle((x + 12, y + 12, x + MENU_L + 12, y + MENU_H + 12), fill=VERT_NUIT)
    d.rectangle((x, y, x + MENU_L, y + MENU_H), fill=PAPIER, outline=VERT_NUIT, width=4)
    d.text((x + 28, y + 18), "Couper", font=F_MENU, fill=GRIS)
    d.text((x + 28, y + 66), "Copier", font=F_MENU, fill=GRIS)
    d.line((x + 16, y + 122, x + MENU_L - 16, y + 122), fill=TRAIT, width=3)
    d.text((x + 28, y + 140), "Options de collage :", font=F_MENU_B, fill=VERT_NUIT)
    for i, g in enumerate(ICONES):
        icone_coller(d, x + 28 + i * 108, y + 200, g, actif=survol and g == "transposer")
    if survol:
        d.text((x + 28 + 4 * 108 + 4, y + 222), "Transposer", font=F_MENU_B, fill=VERT_NUIT)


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

ACCROCHE = ["Un tableau", "dans le", "mauvais sens ?"]
SOUS = "Copier, puis Transposer"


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
T_SEL0, T_SEL1 = 0.6, 1.5                      # sélection A1:D2 à la souris
T_CAP2, T_COPIE = 2.1, 2.9                     # Ctrl + C
T_CAP3, T_VERS, T_CLICD = 4.0, 4.9, 5.1        # clic droit sur A4
T_CAP4, T_SURVOL, T_COLLE = 6.1, 6.8, 7.3      # bouton Transposer
T_CAP5 = 7.6                                   # résultat
T_CAP6 = 10.0                                  # variante clavier
D_DEMO = 12.6
C_A1 = (XS[1] + 70, Y0 + RH * 1.5)
C_D2 = (XS[4] + 40, Y0 + RH * 2.5 + 10)
C_A4 = (XS[1] + 90, Y0 + RH * 4.5)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Sélectionnez", "le tableau"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Copiez :", "Ctrl + C"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Clic droit sur", "une cellule vide"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Choisissez", "Transposer"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Lignes devenues", "colonnes !"], ease((t - T_CAP5) / 0.3))
    else:
        legende(d, ["Ctrl + Alt + V :", "case Transposer"], ease((t - T_CAP6) / 0.3))

    # Sélection, copie, collage
    cellules, gras = dict(ORIGINE), set(GRAS_ORIGINE)
    if t < T_SEL0:
        sel = (1, 1, 1, 1)
    elif t < T_CLICD:
        k = ease((t - T_SEL0) / (T_SEL1 - T_SEL0))
        sel = (1, 1, 1 + min(3, int(k * 3.99)), 1 + (1 if k > 0.45 else 0))
    elif t < T_COLLE:
        sel = (1, 4, 1, 4)
    else:
        sel = (1, 4, 2, 7)
        cellules.update(COPIE)
        gras |= GRAS_COPIE
    copie = (1, 1, 4, 2) if T_COPIE <= t else None
    k_flash = 1 - ease((t - T_COLLE - 0.5) / 1.1) if T_COLLE <= t < T_COLLE + 1.6 else 0.0

    if t < T_CLICD:
        barre_formule(d, "A1", "Mois")
    else:
        barre_formule(d, "A4", "Mois" if t >= T_COLLE else "")
    tableau(d, cellules, gras, sel, copie, phase=t * 1.5, flash=(1, 4, 2, 7) if t >= T_COLLE else None,
            k_flash=k_flash)

    if T_CAP2 <= t < T_CAP3:
        touches(d, ["Ctrl", "C"], ease((t - T_CAP2 - 0.2) / 0.3), T_COPIE <= t < T_COPIE + 0.5)
    if t >= T_CAP6:
        touches(d, ["Ctrl", "Alt", "V"], ease((t - T_CAP6 - 0.2) / 0.3), T_CAP6 + 0.9 <= t < T_CAP6 + 1.5)

    if T_CLICD + 0.1 <= t < T_COLLE:
        menu_contextuel(d, ease((t - T_CLICD - 0.1) / 0.2), t >= T_SURVOL)

    # Pointeur
    if t < T_SEL0:
        fleche(d, *glisse((760, 1250), C_A1, t / 0.5))
    elif t < T_CAP3:
        onde(d, C_A1[0], C_A1[1], (t - T_SEL0) / 0.4)
        fleche(d, *glisse(C_A1, C_D2, (t - T_SEL0) / (T_SEL1 - T_SEL0)))
    elif t < T_CAP4:
        fleche(d, *glisse(C_D2, C_A4, (t - T_CAP3) / (T_VERS - T_CAP3)))
        onde(d, C_A4[0], C_A4[1], (t - T_CLICD) / 0.4)
    elif t < T_COLLE + 0.4:
        onde(d, P_ICONE[0], P_ICONE[1], (t - T_COLLE) / 0.4)
        fleche(d, *glisse(C_A4, P_ICONE, (t - T_CAP4) / (T_SURVOL - T_CAP4)))
    else:
        fleche(d, *glisse(P_ICONE, (P_ICONE[0] + 240, P_ICONE[1] + 130), (t - T_COLLE - 0.4) / 0.7))
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    # Une ligne de trois cases, une flèche, une colonne de trois cases
    for i in range(3):
        x = 150 + i * 110
        d.rectangle((x + 12, 472 + dy, x + 112, 572 + dy), fill=JAUNE)
        d.rectangle((x, 460 + dy, x + 100, 560 + dy), fill=PAPIER, outline=VERT, width=10)
    d.line((530, 510 + dy, 680, 510 + dy), fill=JAUNE, width=16)
    d.polygon([(730, 510 + dy), (670, 470 + dy), (670, 550 + dy)], fill=JAUNE)
    for i in range(3):
        y = 350 + i * 110 + dy
        d.rectangle((802, y + 12, 902, y + 112), fill=JAUNE)
        d.rectangle((790, y, 890, y + 100), fill=PAPIER, outline=VERT, width=10)
    y = 760
    for l in ["Copier, puis", "Transposer"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    note = "Clic droit, Options de collage"
    w = d.textlength(note, font=F_NOTE)
    d.text(((W - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1200 + int((1 - k2) * 40)
        d.text((90, yb), "Dans Google Sheets", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Menu Édition, Collage spécial,", "ou la formule =TRANSPOSE(A1:D2)"]):
            d.text((120, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.8
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.034 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("clic", _D + T_SEL0), ("pop", _D + T_CAP2), ("touche", _D + T_COPIE), ("pop", _D + T_CAP3),
           ("clic", _D + T_CLICD), ("pop", _D + T_CLICD + 0.1), ("pop", _D + T_CAP4), ("clic", _D + T_COLLE),
           ("carillon", _D + T_COLLE + 0.15), ("pop", _D + T_CAP5), ("pop", _D + T_CAP6),
           ("touche", _D + T_CAP6 + 0.9), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 0.4), (s_demo, 1.1), (s_demo, 1.8), (s_demo, 3.1),
             (s_demo, 3.7), (s_demo, 5.0), (s_demo, 5.6), (s_demo, 7.0), (s_demo, 7.4), (s_demo, 9.5),
             (s_demo, 11.0), (s_demo, 12.5), (s_fin, 0.5), (s_fin, 3.0)]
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
