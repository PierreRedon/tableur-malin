"""Vidéo verticale « Analyse rapide : un total en deux clics avec Ctrl + Q » — Tableur Malin.

Usage : python3 astuce_analyse_rapide_ctrl_q.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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
F_KEY_L = titre(88, 800)
F_TAB = titre(25, 700)
F_TAB_B = titre(25, 800)
F_ICO = titre(27, 700)

# Tableau : quatre mois de ventes. Ctrl + Q ouvre l'Analyse rapide, deux clics ajoutent la ligne de total.
TITRES = ("Mois", "Ventes")
LIGNES = [("Janvier", 120), ("Février", 340), ("Mars", 85), ("Avril", 250)]
TOTAL = sum(v for _, v in LIGNES)
NL = 6                    # lignes 1 à 6 (la 6e reçoit le total)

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


def largeur_touches(d, police, noms):
    pad = int(police.size * 0.55)
    return sum(d.textlength(x, font=police) + pad * 2 for x in noms) + police.size * 1.15 * (len(noms) - 1)


def legende(d, lignes, k, noms=None, enfonce=0.0):
    """Cellule active contenant la consigne. k : apparition 0 → 1. noms : touches à dessiner sous la 1re ligne."""
    boite(d, (X0, Y_CAP, X1, Y_CAP + H_CAP), ombre=JAUNE, decal=14, poignee=True)
    dy = int((1 - k) * 26)
    c = mix(PAPIER, VERT_NUIT, k)
    y = Y_CAP + 46 + dy
    if noms is None:
        for l in lignes:
            d.text((X0 + 44, y), l, font=F_CAPTION, fill=c)
            y += 96
    else:
        d.text((X0 + 44, y), lignes[0], font=F_CAPTION, fill=c)
        if k > 0.5:
            touches(d, X0 + 48, Y_CAP + 196 + dy, F_KEY, noms, enfonce)


def cellule(col, ligne):
    return XS[col], Y0 + RH * ligne, XS[col + 1], Y0 + RH * (ligne + 1)


def plage(c1, l1, c2, l2):
    return XS[c1], Y0 + RH * l1, XS[c2 + 1], Y0 + RH * (l2 + 1)



def tableau(d, sel_bas=0.0, total=0.0, k_flash=0.0, bouton=False):
    """sel_bas : dernière ligne atteinte par la sélection partie de A1 (0 = rien, 1 → 5, fractionnaire pendant
    le glissement). total : apparition de la ligne de total, 0 → 1. bouton : petit bouton Analyse rapide."""
    d.rectangle((X0 + 14, Y0 + 14, XS[-1] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[-1], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[-1], Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, XS[1], BAS), fill=ENTETE)
    y_sel = Y0 + RH * (1 + sel_bas)
    x_sel = XS[2] if sel_bas < 1.5 and sel_bas <= 1 else XS[3]
    if sel_bas >= 1:
        k_larg = min(1.0, (sel_bas - 1) / 0.8)
        x_sel = XS[2] + (XS[3] - XS[2]) * k_larg
        d.rectangle((XS[1], Y0 + RH, x_sel, y_sel), fill=SURVOL)
        d.rectangle(cellule(1, 1), fill=PAPIER)
    if k_flash > 0:
        d.rectangle(plage(1, 6, 2, 6), fill=mix(PAPIER, ECLAT, k_flash))
    for i, lettre in enumerate("AB"):
        w = d.textlength(lettre, font=F_HEAD)
        d.text(((XS[i + 1] + XS[i + 2] - w) / 2, Y0 + 20), lettre, font=F_HEAD, fill=VERT if sel_bas >= 1 else GRIS)
    for r in range(1, NL + 1):
        w = d.textlength(str(r), font=F_HEAD)
        actif = 1 <= r <= int(sel_bas + 0.5)
        d.text((X0 + (COLS[0] - w) / 2, Y0 + RH * r + 20), str(r), font=F_HEAD, fill=VERT if actif else GRIS)
    for x in XS:
        d.line((x, Y0, x, BAS), fill=TRAIT, width=2)
    for r in range(NL + 2):
        d.line((X0, Y0 + RH * r, XS[-1], Y0 + RH * r), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, XS[-1], BAS), outline=VERT_NUIT, width=3)
    for c, v in enumerate(TITRES, 1):
        x1, y1, _, _ = cellule(c, 1)
        d.text((x1 + 18, y1 + 14), v, font=F_CELL_B, fill=ENCRE)
    for i, (nom, val) in enumerate(LIGNES):
        y1 = Y0 + RH * (2 + i)
        d.text((XS[1] + 18, y1 + 14), nom, font=F_CELL, fill=ENCRE)
        v = str(val)
        d.text((XS[3] - 24 - d.textlength(v, font=F_CELL), y1 + 14), v, font=F_CELL, fill=ENCRE)
    if total > 0:
        y1 = Y0 + RH * 6
        c = mix(PAPIER, ENCRE, total) if k_flash <= 0 else mix(ECLAT, ENCRE, total)
        d.text((XS[1] + 18, y1 + 14), "Somme", font=F_CELL_B, fill=c)
        v = str(TOTAL)
        d.text((XS[3] - 24 - d.textlength(v, font=F_CELL_B), y1 + 14), v, font=F_CELL_B, fill=c)
    if sel_bas >= 1:
        d.rectangle((XS[1], Y0 + RH, x_sel, y_sel), outline=VERT, width=8)
    if bouton:
        bx, by = XS[3] + 8, Y0 + RH * 6 + 8
        d.rectangle((bx + 5, by + 5, bx + 53, by + 53), fill=JAUNE)
        d.rectangle((bx, by, bx + 48, by + 48), fill=PAPIER, outline=VERT_NUIT, width=4)
        d.rectangle((bx + 10, by + 10, bx + 38, by + 20), fill=VERT)
        d.rectangle((bx + 10, by + 26, bx + 38, by + 30), fill=TRAIT)
        d.rectangle((bx + 10, by + 34, bx + 38, by + 38), fill=TRAIT)


# Galerie Analyse rapide, sous le tableau : cinq onglets, puis une rangée de boutons.
PY = BAS + 50
PANNEAU = (X0, PY, X1, PY + 240)
ONGLETS = ["Mise en forme", "Graphiques", "Totaux", "Tableaux", "Graphiques sparkline"]
_im = Image.new("RGB", (10, 10))
_d = ImageDraw.Draw(_im)
_larg = [_d.textlength(o, font=F_TAB_B) for o in ONGLETS]
_ecart = (X1 - X0 - 40 - sum(_larg)) / (len(ONGLETS) - 1)
assert _ecart >= 12, _ecart
X_ONG = []
_x = X0 + 20
for _w in _larg:
    X_ONG.append(_x)
    _x += _w + _ecart
IC_Y, IC = PY + 84, 84
IC_X = [X0 + 48 + i * 172 for i in range(5)]
P_TOTAUX = (X_ONG[2] + _larg[2] / 2, PY + 34)
P_SOMME = (IC_X[0] + 50, IC_Y + 20)


def icone(d, x, y, genre, survol=False, enfonce=False):
    """Bouton de la galerie : petit tableau dont une partie est colorée."""
    d.rectangle((x + 6, y + 6, x + IC + 6, y + IC + 6), fill=VERT_NUIT)
    d.rectangle((x, y, x + IC, y + IC), fill=JAUNE if enfonce else (SURVOL if survol else PAPIER),
                outline=VERT_NUIT, width=4)
    for i in range(1, 4):
        d.line((x + 12, y + i * 21, x + IC - 12, y + i * 21), fill=TRAIT, width=3)
    d.line((x + IC / 2, y + 12, x + IC / 2, y + IC - 12), fill=TRAIT, width=3)
    if genre == "bas":          # total sous les données
        d.rectangle((x + 12, y + 58, x + IC - 12, y + 72), fill=VERT)
    elif genre == "bas2":
        d.rectangle((x + 12, y + 58, x + IC - 12, y + 72), fill=mix(PAPIER, VERT, 0.55))
    elif genre == "droite":     # total à droite des données
        d.rectangle((x + 56, y + 12, x + 72, y + IC - 12), fill=mix(PAPIER, JAUNE, 0.9), outline=TRAIT)
    elif genre == "couleur":
        d.rectangle((x + 12, y + 16, x + 40, y + 26), fill=mix(PAPIER, VERT, 0.6))
        d.rectangle((x + 12, y + 37, x + 62, y + 47), fill=mix(PAPIER, VERT, 0.6))
        d.rectangle((x + 12, y + 58, x + 30, y + 68), fill=mix(PAPIER, VERT, 0.6))


def galerie(d, k, onglet=0, survol_onglet=None, survol_ic=None, enfonce_ic=None):
    """k : apparition 0 → 1. onglet : indice de l'onglet ouvert."""
    if k <= 0:
        return
    x1, y1, x2, y2 = PANNEAU
    dy = int((1 - k) * 30)
    y1, y2 = y1 + dy, y2 + dy
    d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=mix(PAPIER, JAUNE, k))
    d.rectangle((x1, y1, x2, y2), fill=PAPIER, outline=mix(PAPIER, VERT_NUIT, k), width=5)
    for i, o in enumerate(ONGLETS):
        actif = i == onglet
        c = VERT if actif else (VERT_NUIT if survol_onglet == i else GRIS)
        d.text((X_ONG[i], y1 + 18), o, font=F_TAB_B if actif else F_TAB, fill=mix(PAPIER, c, k))
        if actif:
            d.rectangle((X_ONG[i], y1 + 56, X_ONG[i] + _larg[i], y1 + 62), fill=mix(PAPIER, VERT, k))
    d.line((x1 + 20, y1 + 66, x2 - 20, y1 + 66), fill=TRAIT, width=2)
    if k < 1:
        return
    if onglet == 0:
        for i in range(5):
            icone(d, IC_X[i], IC_Y, "couleur")
    else:
        genres = ["bas", "bas2", "bas2", "droite", "droite"]
        for i in range(5):
            icone(d, IC_X[i], IC_Y, genres[i], survol_ic == i, enfonce_ic == i)
        for i, lib in enumerate(["Somme", "Moyenne"]):
            w = d.textlength(lib, font=F_ICO)
            d.text((IC_X[i] + (IC - w) / 2 + 3, IC_Y + IC + 14), lib, font=F_ICO, fill=VERT_NUIT if i == 0 else GRIS)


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

ACCROCHE = ["Un total", "sans taper", "de formule ?"]
SOUS = "Ctrl + Q, Analyse rapide"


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
T_CLIC, T_GLISSE, D_GLISSE = 0.6, 0.75, 0.75   # clic en A1 puis glissement jusqu'en B5
T_CAP2, T_Q = 1.9, 2.7                         # Ctrl + Q
T_CAP3 = 3.7                                   # la galerie et ses cinq onglets
T_CAP4, T_TOT = 5.5, 6.4                       # clic sur l'onglet Totaux
T_CAP5, T_SOM = 7.2, 8.1                       # clic sur Somme
T_CAP6 = 8.75                                  # résultat
D_DEMO = 11.6


def centre(c, l, dx=0, dy=0):
    x1, y1, x2, y2 = cellule(c, l)
    return ((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy)


C_A1 = centre(1, 1, -40, 6)
C_B5 = centre(2, 5, 60, 8)
P_DEPART = (760, 1440)
P_ATTENTE = (X1 - 66, PY + 150)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Sélectionnez", "vos données"], ease(t / 0.3))
    elif t < T_CAP3:
        enf = 1.0 if T_Q <= t < T_Q + 0.35 else 0.0
        legende(d, ["Appuyez sur"], ease((t - T_CAP2) / 0.3), noms=["Ctrl", "Q"], enfonce=enf)
    elif t < T_CAP4:
        legende(d, ["Analyse rapide :", "cinq onglets"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Cliquez sur", "Totaux"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Puis sur", "Somme"], ease((t - T_CAP5) / 0.3))
    else:
        legende(d, ["Total ajouté,", "rien à taper"], ease((t - T_CAP6) / 0.3))

    if t < T_CLIC:
        sel = 0.0
    elif t < T_GLISSE:
        sel = 1.0
    else:
        sel = 1 + 4 * ease((t - T_GLISSE) / D_GLISSE)
    total = ease((t - T_SOM) / 0.3) if t >= T_SOM else 0.0
    k_flash = 1 - ease((t - T_SOM - 0.3) / 1.2) if T_SOM + 0.3 <= t < T_SOM + 1.5 else (1.0 if T_SOM <= t < T_SOM + 0.3 else 0.0)
    barre_formule(d, "A1", TITRES[0])
    tableau(d, sel_bas=sel, total=total, k_flash=k_flash if total > 0 else 0.0,
            bouton=T_GLISSE + D_GLISSE <= t < T_Q)

    onglet = 2 if t >= T_TOT else 0
    survol_o = 2 if T_CAP4 + 0.6 <= t < T_TOT else None
    survol_i = 0 if T_CAP5 + 0.6 <= t < T_CAP6 + 0.6 else None
    enf_i = 0 if T_SOM <= t < T_SOM + 0.35 else None
    galerie(d, ease((t - T_Q) / 0.3) if t >= T_Q else 0.0, onglet, survol_o, survol_i, enf_i)

    if t < T_CLIC:
        p = glisse(P_DEPART, C_A1, t / 0.55)
    elif t < T_CAP2:
        onde(d, C_A1[0], C_A1[1], (t - T_CLIC) / 0.4)
        p = glisse(C_A1, C_B5, (t - T_GLISSE) / D_GLISSE)
    elif t < T_CAP4:
        p = glisse(C_B5, P_ATTENTE, (t - T_CAP2) / 0.6)
    elif t < T_CAP5:
        onde(d, P_TOTAUX[0], P_TOTAUX[1], (t - T_TOT) / 0.4)
        p = glisse(P_ATTENTE, P_TOTAUX, (t - T_CAP4) / 0.75)
    else:
        onde(d, P_SOMME[0], P_SOMME[1], (t - T_SOM) / 0.4)
        p = glisse(P_TOTAUX, P_SOMME, (t - T_CAP5) / 0.75)
    fleche(d, p[0], p[1])
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    noms = ["Ctrl", "Q"]
    lt = largeur_touches(d, F_KEY_L, noms)
    touches(d, (W - lt) / 2, 500 + dy, F_KEY_L, noms, 0.0, ombre=JAUNE, couleur_plus=PAPIER)
    y = 690
    for l in ["Analyse", "rapide"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    for i, note in enumerate(["Totaux, graphiques, couleurs :", "tout est à un clic"]):
        w = d.textlength(note, font=F_NOTE)
        d.text(((W - w) / 2, y + 16 + i * 58), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1200 + int((1 - k2) * 40)
        d.text((90, yb), "Dans Google Sheets", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Sélectionnez les nombres : la somme", "s'affiche en bas à droite"]):
            d.text((120, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.8
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.034 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("clic", _D + T_CLIC), ("pop", _D + T_CAP2), ("touche", _D + T_Q), ("pop", _D + T_Q + 0.3),
           ("pop", _D + T_CAP3), ("pop", _D + T_CAP4), ("clic", _D + T_TOT), ("pop", _D + T_CAP5),
           ("clic", _D + T_SOM), ("carillon", _D + T_SOM + 0.3), ("pop", _D + T_CAP6), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 0.4), (s_demo, 0.7), (s_demo, 1.1), (s_demo, 1.7),
             (s_demo, 2.3), (s_demo, 2.8), (s_demo, 3.2), (s_demo, 4.5), (s_demo, 6.0), (s_demo, 6.6),
             (s_demo, 7.9), (s_demo, 8.2), (s_demo, 8.6), (s_demo, 9.5), (s_demo, 11.3), (s_fin, 0.5), (s_fin, 3.0)]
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
