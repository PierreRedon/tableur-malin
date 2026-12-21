"""Vidéo verticale « Bloquer une cellule dans une formule avec F4 » — Tableur Malin.

Usage : python3 astuce_bloquer_cellule_formule_dollar_f4.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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
F_KEY_S = titre(50, 750)
F_MONO = mono(40, True)
F_MONO_L = mono(40)
F_NOTE = titre(42, 500)
F_SHEETS = titre(44, 700)
F_MENU = titre(32, 600)
F_MENU_B = titre(32, 800)
F_ICONE = titre(24, 800)
F_PUCE = titre(29, 800)

# Tableau : le taux de TVA est saisi une seule fois en B1 ; la formule de B3 est recopiée jusqu'en B6.
PRIX = [50, 80, 120, 200]
BONS = ["10", "16", "24", "40"]                       # =A3*$B$1 recopiée
FAUX = ["10", "#VALEUR!", "1200", "#VALEUR!"]         # =A3*B1 recopiée : B1 devient B2 (du texte), B3, B4
NL = 6                    # lignes 1 à 6

X0, X1 = 60, 960          # largeur utile (les boutons des applis recouvrent le bord droit)
COLS = [72, 414, 414]
XS = [X0]
for c in COLS:
    XS.append(XS[-1] + c)
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 84          # tableau : lettres puis six lignes
BAS = Y0 + RH * (NL + 1)
DUREE_TOTALE = 0.0        # renseignée plus bas (barre de progression)
ECLAT = (255, 240, 170)
ROUGE = (200, 62, 48)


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
    return bw


def barre_formule(d, ref, morceaux, y=Y_FX, x1=X0, x2=X1, curseur=None, k_eclat=0.0):
    """morceaux : liste de (texte, surligné). curseur : nombre de caractères avant le trait, ou None."""
    if k_eclat > 0:
        d.rectangle((x1 + 12, y + 12, x2 + 12, y + 96), fill=mix(PAPIER, JAUNE, k_eclat))
    d.rectangle((x1, y, x2, y + 84), fill=PAPIER, outline=TRAIT, width=3)
    d.text((x1 + 24, y + 18), ref, font=F_MONO_L, fill=GRIS)
    d.line((x1 + 110, y + 14, x1 + 110, y + 70), fill=TRAIT, width=3)
    d.text((x1 + 134, y + 18), "fx", font=F_MONO, fill=VERT)
    x = x1 + 210
    tout = "".join(m for m, _ in morceaux)
    for texte, fort in morceaux:
        w = d.textlength(texte, font=F_MONO)
        if fort:
            d.rectangle((x - 4, y + 12, x + w + 4, y + 72), fill=JAUNE)
        d.text((x, y + 18), texte, font=F_MONO, fill=ENCRE)
        x += w
    if curseur is not None:
        w = d.textlength(tout[:curseur], font=F_MONO)
        d.rectangle((x1 + 211 + w, y + 14, x1 + 215 + w, y + 70), fill=VERT)


def legende(d, lignes, k, nom_touche=None, enfonce=0.0):
    """Cellule active contenant la consigne. k : apparition 0 → 1. nom_touche : touche dessinée après la 1re ligne."""
    boite(d, (X0, Y_CAP, X1, Y_CAP + H_CAP), ombre=JAUNE, decal=14, poignee=True)
    dy = int((1 - k) * 26)
    c = mix(PAPIER, VERT_NUIT, k)
    y = Y_CAP + 46 + dy
    for i, l in enumerate(lignes):
        d.text((X0 + 44, y), l, font=F_CAPTION, fill=c)
        if nom_touche and i == 0 and k > 0.5:
            w = d.textlength(l + " ", font=F_CAPTION)
            touche(d, X0 + 44 + w + 10, y + 40, nom_touche, F_KEY_S, enfonce)
        y += 96


def cellule(col, ligne):
    return XS[col], Y0 + RH * ligne, XS[col + 1], Y0 + RH * (ligne + 1)


def plage(c1, l1, c2, l2):
    return XS[c1], Y0 + RH * l1, XS[c2 + 1], Y0 + RH * (l2 + 1)


def tableau(d, valeurs, sel=None, etendue=None, k_flash=0.0, k_taux=0.0, k_val=1.0):
    """valeurs : textes de B3 à B6 (None = vide). sel : cellule active. etendue : dernière ligne de la plage
    en cours de recopie. k_flash : éclat sur B3:B6. k_taux : cadre jaune autour de B1. k_val : apparition."""
    d.rectangle((X0 + 14, Y0 + 14, XS[-1] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[-1], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[-1], Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, XS[1], BAS), fill=ENTETE)
    if k_flash > 0:
        d.rectangle(plage(2, 3, 2, 6), fill=mix(PAPIER, ECLAT, k_flash))
    if k_taux > 0:
        d.rectangle(cellule(2, 1), fill=mix(PAPIER, ECLAT, k_taux))
    for i, lettre in enumerate("AB"):
        w = d.textlength(lettre, font=F_HEAD)
        actif = sel and sel[0] == i + 1
        d.text(((XS[i + 1] + XS[i + 2] - w) / 2, Y0 + 26), lettre, font=F_HEAD, fill=VERT if actif else GRIS)
    for r in range(1, NL + 1):
        w = d.textlength(str(r), font=F_HEAD)
        actif = sel and sel[1] == r
        d.text((X0 + (COLS[0] - w) / 2, Y0 + RH * r + 26), str(r), font=F_HEAD, fill=VERT if actif else GRIS)
    for x in XS:
        d.line((x, Y0, x, BAS), fill=TRAIT, width=2)
    for r in range(NL + 2):
        d.line((X0, Y0 + RH * r, XS[-1], Y0 + RH * r), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, XS[-1], BAS), outline=VERT_NUIT, width=3)

    def droite(col, ligne, texte, police=F_CELL, coul=ENCRE):
        x1, y1, x2, _ = cellule(col, ligne)
        w = d.textlength(texte, font=police)
        d.text((x2 - 18 - w, y1 + 20), texte, font=police, fill=coul)

    d.text((XS[1] + 18, Y0 + RH + 20), "Taux de TVA", font=F_CELL_B, fill=ENCRE)
    droite(2, 1, "20 %", F_CELL_B)
    d.text((XS[1] + 18, Y0 + RH * 2 + 20), "Prix HT", font=F_CELL_B, fill=ENCRE)
    d.text((XS[2] + 18, Y0 + RH * 2 + 20), "TVA", font=F_CELL_B, fill=ENCRE)
    for i, p in enumerate(PRIX):
        droite(1, 3 + i, str(p))
        v = valeurs[i]
        if v:
            faux = v.startswith("#") or v == "1200"
            base = ROUGE if faux else ENCRE
            if v == "1200":
                droite(2, 3 + i, v, F_CELL_B, mix(PAPIER, base, k_val))
            elif faux:
                x1, y1, _, _ = cellule(2, 3 + i)
                d.text((x1 + 18, y1 + 20), v, font=F_CELL_B, fill=mix(PAPIER, base, k_val))
            else:
                droite(2, 3 + i, v, coul=mix(PAPIER, base, k_val) if i else ENCRE)
    if k_taux > 0:
        d.rectangle(cellule(2, 1), outline=mix(PAPIER, JAUNE, k_taux), width=8)
        x1, y1, x2, y2 = cellule(2, 1)
        d.rectangle((x1 + 8, y1 + 8, x2 - 8, y2 - 8), outline=mix(PAPIER, VERT_NUIT, k_taux), width=3)
    if sel:
        if etendue and etendue > sel[1]:
            x1, y1, x2, _ = cellule(*sel)
            y2 = Y0 + RH * etendue
            d.rectangle((x1, y1, x2, y2), outline=VERT, width=8)
            d.rectangle((x2 - 12, y2 - 12, x2 + 10, y2 + 10), fill=VERT, outline=PAPIER, width=3)
        else:
            x1, y1, x2, y2 = cellule(*sel)
            d.rectangle((x1, y1, x2, y2), outline=VERT, width=8)
            d.rectangle((x2 - 12, y2 - 12, x2 + 10, y2 + 10), fill=VERT, outline=PAPIER, width=3)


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

ACCROCHE = ["Votre formule", "déraille quand", "vous la copiez ?"]
SOUS = "Une touche suffit : F4"


def s_accroche(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)
    barre_formule(d, "A1", [("=ASTUCE(AUJOURDHUI())", False)], y=470, x1=70, x2=1010)
    boite(d, (70, 590, 1010, 1060), ombre=JAUNE, decal=16, poignee=True)
    reste = int(max(0, t - 0.15) / 0.03)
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
    if t > 1.8:
        k = ease((t - 1.8) / 0.3)
        dy = int((1 - k) * 40)
        x1, y1 = 70, 1160 + dy
        x2, y2 = x1 + 80 + int(d.textlength(SOUS, font=F_SUB)), y1 + 130
        d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=mix(PAPIER, JAUNE, k))
        d.rectangle((x1, y1, x2, y2), fill=mix(PAPIER, VERT_NUIT, k))
        d.text((x1 + 40, y1 + 30), SOUS, font=F_SUB, fill=mix(VERT_NUIT, PAPIER, k))
    return im


# Repères de la démonstration
T_ERR = 0.5                         # les résultats faux apparaissent
T_CAP2, T_CLIC = 2.6, 3.5           # clic sur B1 dans la barre de formule
T_CAP3, T_F4 = 4.4, 5.3             # appui sur F4 : B1 devient $B$1
T_CAP4, T_ENT = 6.9, 7.5            # Entrée
T_TIRE, D_TIRE = 8.0, 1.0           # recopie par la poignée, de B3 à B6
T_CAP5 = T_TIRE + D_TIRE + 0.2      # résultat
T_CAP6, T_SEL6 = 11.0, 11.5         # clic sur B6 : la formule pointe toujours $B$1
D_DEMO = 14.0


def centre(c, l, dx=0, dy=0):
    x1, y1, x2, y2 = cellule(c, l)
    return ((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy)


P_DEPART = (780, 1420)
P_REPOS = (800, 1400)
P_FX = (X0 + 210 + 150, Y_FX + 52)             # dans la barre de formule, sur « B1 »
P_POIGNEE = (XS[3] - 2, Y0 + RH * 4 - 2)       # coin bas droit de B3
P_BAS = (XS[3] - 2, Y0 + RH * 7 - 2)           # coin bas droit de B6
C_B6 = centre(2, 6, -60, 6)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    appui = 0.0
    if T_F4 <= t < T_F4 + 0.35:
        appui = 1.0 if t < T_F4 + 0.25 else 1 - (t - T_F4 - 0.25) / 0.1
    if t < T_CAP2:
        legende(d, ["Recopiée, la formule", "se décale : erreur"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Dans la formule,", "cliquez sur B1"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Appuyez sur", "B1 devient $B$1"] if t >= T_F4 + 0.1 else ["Appuyez sur"],
                ease((t - T_CAP3) / 0.3), "F4", appui)
    elif t < T_CAP5:
        legende(d, ["Entrée, puis", "recopiez vers le bas"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Tout est juste :", "B1 reste bloquée"], ease((t - T_CAP5) / 0.3))
    else:
        legende(d, ["Le $ empêche", "le décalage"], ease((t - T_CAP6) / 0.3))

    # État du tableau et de la barre de formule
    if t < T_CAP2:
        vals = FAUX if t >= T_ERR else [FAUX[0], None, None, None]
        k_val = ease((t - T_ERR) / 0.3) if t >= T_ERR else 1.0
        barre_formule(d, "B4", [("=A4*", False), ("B2", t >= T_ERR + 0.3)])
        tableau(d, vals, sel=(2, 4), k_val=k_val)
    elif t < T_CAP4:
        bloque = t >= T_F4 + 0.1
        ref = [("=A3*", False), ("$B$1", True)] if bloque else [("=A3*", False), ("B1", t >= T_CLIC)]
        k_e = 1 - ease((t - T_F4 - 0.1) / 0.9) if bloque else 0.0
        barre_formule(d, "B3", ref, curseur=(8 if bloque else 6) if t >= T_CLIC else None, k_eclat=k_e)
        tableau(d, [FAUX[0], None, None, None], sel=(2, 3), k_taux=ease((t - T_CLIC) / 0.3) if t >= T_CLIC else 0.0)
    elif t < T_CAP6:
        k_t = max(0.0, min(1.0, (t - T_TIRE) / D_TIRE))
        n = 0 if t < T_TIRE else 1 + int(ease(k_t) * 3 + 0.001)
        etendue = None if t < T_TIRE else 4 + (0 if k_t <= 0 else ease(k_t) * 3)
        fini = t >= T_TIRE + D_TIRE
        vals = BONS if fini else [BONS[0], None, None, None]
        k_flash = 1 - ease((t - T_TIRE - D_TIRE) / 1.0) if fini and t < T_TIRE + D_TIRE + 1.0 else 0.0
        barre_formule(d, "B3", [("=A3*", False), ("$B$1", True)])
        tableau(d, vals, sel=(2, 3), etendue=etendue if etendue and etendue > 4 else (7 if fini else None),
                k_flash=k_flash, k_val=ease((t - T_TIRE - D_TIRE) / 0.25) if fini else 1.0, k_taux=1.0)
    else:
        clique = t >= T_SEL6
        barre_formule(d, "B6" if clique else "B3", [("=A6*" if clique else "=A3*", False), ("$B$1", True)])
        tableau(d, BONS, sel=(2, 6) if clique else (2, 3), etendue=None if clique else 7, k_taux=1.0)

    # Pointeur
    if t < T_CAP2:
        p = P_DEPART
    elif t < T_CAP3:
        onde(d, P_FX[0], P_FX[1], (t - T_CLIC) / 0.4)
        p = glisse(P_DEPART, P_FX, (t - T_CAP2) / 0.8)
    elif t < T_CAP4:
        p = glisse(P_FX, P_REPOS, (t - T_CAP3) / 0.6)
    elif t < T_TIRE:
        p = glisse(P_REPOS, P_POIGNEE, (t - T_CAP4 - 0.2) / 0.7)
    elif t < T_CAP6:
        p = glisse(P_POIGNEE, P_BAS, (t - T_TIRE) / D_TIRE)
    else:
        onde(d, C_B6[0], C_B6[1], (t - T_SEL6) / 0.4)
        p = glisse(P_BAS, C_B6, (t - T_CAP6) / 0.45)
    fleche(d, p[0], p[1])
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    pad = int(F_KEY_XL.size * 0.55)
    bw = d.textlength("F4", font=F_KEY_XL) + pad * 2
    touche(d, (W - bw) / 2, 500 + dy, "F4", F_KEY_XL, 0.0)
    y = 700
    for l in ["Bloquer", "une cellule"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    note = "B1 devient $B$1 : elle ne bouge plus"
    w = d.textlength(note, font=F_NOTE)
    d.text(((W - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1200 + int((1 - k2) * 40)
        d.text((90, yb), "Dans Google Sheets", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["F4 aussi, pendant la saisie", "de la formule (Fn + F4 sur Mac)"]):
            d.text((120, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 3.0
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.03 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.8)]
        + [("pop", _D + T_ERR), ("pop", _D + T_CAP2), ("clic", _D + T_CLIC), ("pop", _D + T_CAP3),
           ("touche", _D + T_F4), ("carillon", _D + T_F4 + 0.12), ("pop", _D + T_CAP4), ("touche", _D + T_ENT),
           ("clic", _D + T_TIRE), ("carillon", _D + T_TIRE + D_TIRE), ("pop", _D + T_CAP5),
           ("pop", _D + T_CAP6), ("clic", _D + T_SEL6), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.8), (s_demo, 0.3), (s_demo, 1.8), (s_demo, 3.2), (s_demo, 4.0),
             (s_demo, 5.0), (s_demo, 5.35), (s_demo, 6.0), (s_demo, 7.3), (s_demo, 8.5), (s_demo, 9.1),
             (s_demo, 10.5), (s_demo, 11.3), (s_demo, 13.0), (s_fin, 0.5), (s_fin, 3.0)]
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
