"""Vidéo verticale « Un mini-graphique dans une cellule » (graphiques sparkline) — Tableur Malin.

Usage : python3 astuce_graphique_sparkline.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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
F_CELL = titre(36, 500)
F_CELL_B = titre(34, 750)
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

# Tableau : des ventes par mois, une ligne par produit. Le sparkline dessine la tendance de la ligne en colonne F.
DONNEES = {(1, 1): "Produit", (2, 1): "Jan", (3, 1): "Fév", (4, 1): "Mar", (5, 1): "Avr", (6, 1): "Tendance",
           (1, 2): "Café", (2, 2): "120", (3, 2): "150", (4, 2): "140", (5, 2): "210",
           (1, 3): "Thé", (2, 3): "200", (3, 3): "160", (4, 3): "150", (5, 3): "90",
           (1, 4): "Jus", (2, 4): "80", (3, 4): "190", (4, 4): "110", (5, 4): "170",
           (1, 5): "Eau", (2, 5): "130", (3, 5): "150", (4, 5): "125", (5, 5): "160"}
NL = 5                    # lignes 1 à 5

X0, X1 = 60, 960          # largeur utile (les boutons des applis recouvrent le bord droit)
COLS = [72, 168, 110, 110, 110, 110, 220]
XS = [X0]
for c in COLS:
    XS.append(XS[-1] + c)
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 84          # tableau : lettres puis cinq lignes
BAS = Y0 + RH * (NL + 1)
DUREE_TOTALE = 0.0        # renseignée plus bas (barre de progression)
COURBE = (30, 142, 90)
PLAGE = (255, 182, 40)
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


def serie(ligne):
    return [int(DONNEES[(c, ligne)]) for c in range(2, 6)]


def courbe(d, box, vals, k=1.0, coul=COURBE, epais=6):
    """Mini-graphique en courbe dans le rectangle box. k : part de la courbe déjà tracée (0 → 1)."""
    x1, y1, x2, y2 = box
    mn, mx = min(vals), max(vals)
    pts = [(x1 + (x2 - x1) * i / (len(vals) - 1), y2 - (y2 - y1) * (v - mn) / ((mx - mn) or 1))
           for i, v in enumerate(vals)]
    k = max(0.0, min(1.0, k))
    if k <= 0:
        return
    pos = k * (len(pts) - 1)
    n = int(pos)
    trace = pts[: n + 1]
    if n < len(pts) - 1:
        a, b = pts[n], pts[n + 1]
        trace.append((a[0] + (b[0] - a[0]) * (pos - n), a[1] + (b[1] - a[1]) * (pos - n)))
    if len(trace) > 1:
        d.line(trace, fill=coul, width=epais, joint="curve")
    for p in trace:
        d.ellipse((p[0] - epais / 2, p[1] - epais / 2, p[0] + epais / 2, p[1] + epais / 2), fill=coul)


def tableau(d, valeurs, sel=None, courbes=None, source=None, poignee=False):
    """valeurs : contenu des cellules. sel : plage sélectionnée (c1, l1, c2, l2). courbes : {ligne: k} mini-graphiques
    tracés en colonne F. source : plage de données entourée (pointillés jaunes) pendant la saisie de la plage."""
    d.rectangle((X0 + 14, Y0 + 14, XS[-1] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[-1], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[-1], Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, XS[1], BAS), fill=ENTETE)
    for i, lettre in enumerate("ABCDEF"):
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
    for (c, l), v in valeurs.items():
        x1, y1, x2, _ = cellule(c, l)
        f = F_CELL_B if l == 1 else F_CELL
        if est_nombre(v):
            d.text((x2 - 18 - d.textlength(v, font=f), y1 + 22), v, font=f, fill=ENCRE)
        elif l == 1 and c > 1:
            d.text(((x1 + x2 - d.textlength(v, font=f)) / 2, y1 + 24), v, font=f, fill=ENCRE)
        else:
            d.text((x1 + 16, y1 + (24 if l == 1 else 22)), v, font=f, fill=ENCRE)
    for l, k in (courbes or {}).items():
        x1, y1, x2, y2 = cellule(6, l)
        courbe(d, (x1 + 26, y1 + 20, x2 - 26, y2 - 20), serie(l), k)
    if source:
        x1, y1, x2, y2 = plage(*source)
        for x in range(x1, x2, 28):
            d.rectangle((x, y1 - 3, min(x + 16, x2), y1 + 3), fill=PLAGE)
            d.rectangle((x, y2 - 3, min(x + 16, x2), y2 + 3), fill=PLAGE)
        for y in range(y1, y2, 28):
            d.rectangle((x1 - 3, y, x1 + 3, min(y + 16, y2)), fill=PLAGE)
            d.rectangle((x2 - 3, y, x2 + 3, min(y + 16, y2)), fill=PLAGE)
    if sel:
        x1, y1, x2, y2 = plage(*sel)
        d.rectangle((x1, y1, x2, y2), outline=VERT, width=8)
        if poignee:
            d.rectangle((x2 - 14, y2 - 14, x2 + 12, y2 + 12), fill=VERT, outline=PAPIER, width=4)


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


# Zone sous le tableau : le bouton du ruban, puis la boîte de dialogue « Créer des graphiques sparkline ».
ZX, ZY = X0, BAS + 86
BT_L, BT_H = 330, 104
P_BOUTON = (ZX + 286, ZY + 72)
DG_Y, DG_L, DG_H = BAS + 44, 820, 236
CH_X1, CH_X2 = ZX + 330, ZX + 590              # champ « Plage de données »
OK_BOX = (ZX + 630, DG_Y + 84, ZX + 790, DG_Y + 156)
P_CHAMP = (CH_X1 + 150, DG_Y + 126)
P_OK = ((OK_BOX[0] + OK_BOX[2]) / 2, OK_BOX[3] - 22)


def icone_courbe(d, x, y):
    """Petite icône : une cellule avec une courbe, comme le bouton du ruban."""
    d.rectangle((x, y, x + 76, y + 64), fill=PAPIER, outline=VERT_NUIT, width=3)
    courbe(d, (x + 12, y + 14, x + 64, y + 50), [2, 5, 3, 8], epais=5)


def bouton_ruban(d, actif):
    d.text((ZX, ZY - 50), "Onglet Insertion, graphiques sparkline :", font=F_MENU, fill=GRIS)
    d.rectangle((ZX + 12, ZY + 12, ZX + BT_L + 12, ZY + BT_H + 12), fill=VERT_NUIT)
    d.rectangle((ZX, ZY, ZX + BT_L, ZY + BT_H), fill=JAUNE if actif else PAPIER, outline=VERT_NUIT, width=6)
    icone_courbe(d, ZX + 24, ZY + 20)
    d.text((ZX + 124, ZY + 30), "Courbe", font=F_MENU_B, fill=VERT_NUIT)


def dialogue(d, saisie, curseur, ok_actif):
    """Boîte de dialogue simplifiée : le champ « Plage de données » et le bouton OK."""
    y = DG_Y
    d.rectangle((ZX + 12, y + 12, ZX + DG_L + 12, y + DG_H + 12), fill=VERT_NUIT)
    d.rectangle((ZX, y, ZX + DG_L, y + DG_H), fill=PAPIER, outline=VERT_NUIT, width=5)
    d.rectangle((ZX, y, ZX + DG_L, y + 62), fill=VERT_NUIT)
    d.text((ZX + 24, y + 10), "Créer des graphiques sparkline", font=F_MENU_B, fill=PAPIER)
    d.text((ZX + 28, y + 102), "Plage de données :", font=F_MENU, fill=VERT_NUIT)
    d.rectangle((CH_X1, y + 88, CH_X2, y + 152), fill=PAPIER, outline=VERT if curseur else TRAIT, width=4)
    d.text((CH_X1 + 16, y + 96), saisie, font=F_MONO, fill=ENCRE)
    if curseur:
        w = d.textlength(saisie, font=F_MONO)
        d.rectangle((CH_X1 + 20 + w, y + 98, CH_X1 + 24 + w, y + 142), fill=ENCRE)
    d.text((ZX + 28, y + 176), "Emplacement : $F$2", font=F_MENU, fill=GRIS)
    x1, y1, x2, y2 = OK_BOX
    d.rectangle((x1 + 8, y1 + 8, x2 + 8, y2 + 8), fill=VERT_NUIT)
    d.rectangle(OK_BOX, fill=JAUNE if ok_actif else PAPIER, outline=VERT_NUIT, width=5)
    w = d.textlength("OK", font=F_MENU_B)
    d.text(((x1 + x2 - w) / 2, y1 + 16), "OK", font=F_MENU_B, fill=VERT_NUIT)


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

ACCROCHE = ["Une tendance", "en un", "coup d'œil ?"]
SOUS = "Un mini-graphique par ligne"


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
T_CLIC = 0.7                                   # clic dans la cellule vide F2
T_CAP2, T_BT = 1.5, 2.3                        # clic sur « Courbe »
T_CAP3, T_TAPE, T_OK = 3.0, 3.7, 5.2           # la boîte de dialogue : on tape B2:E2, puis OK
T_CAP4 = 5.5                                   # la courbe se trace
T_CAP5, T_TIRE, T_TIREF = 7.3, 8.2, 9.2        # on tire la poignée de recopie jusqu'en F5
T_CAP6 = 9.6
D_DEMO = 11.8
SAISIE = "B2:E2"
PAS = 0.2


def centre(c, l, dx=0, dy=0):
    x1, y1, x2, y2 = cellule(c, l)
    return ((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy)


def coin(c, l):
    _, _, x2, y2 = cellule(c, l)
    return (x2 - 4, y2 - 4)


C_F2 = centre(6, 2, 10, 6)
P_DEPART = (700, 1420)
P_REPOS = (XS[5] + 30, BAS + 80)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Cliquez dans", "une cellule vide"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Onglet Insertion,", "bouton Courbe"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Indiquez la ligne", "de nombres"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Une courbe", "dans la cellule"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Tirez la poignée", "vers le bas"], ease((t - T_CAP5) / 0.3))
    else:
        legende(d, ["Une tendance", "par ligne"], ease((t - T_CAP6) / 0.3))

    # Saisie de la plage dans la boîte de dialogue
    saisie = None
    if T_CAP3 <= t < T_OK + 0.2:
        n = 0 if t < T_TAPE else min(len(SAISIE), int((t - T_TAPE) / PAS) + 1)
        saisie = SAISIE[:n]

    # Sélection : F2 après le clic, puis F2:F5 pendant que l'on tire la poignée
    sel = None
    if t >= T_CLIC:
        sel = (6, 2, 6, 2)
    if t >= T_TIRE:
        sel = (6, 2, 6, 2 + min(3, int(ease((t - T_TIRE) / (T_TIREF - T_TIRE)) * 3.99)))

    # Courbes : celle de F2 après OK, les suivantes au fur et à mesure de la recopie
    courbes = {}
    if t >= T_OK + 0.2:
        courbes[2] = ease((t - T_OK - 0.2) / 0.7)
    for l in (3, 4, 5):
        tl = T_TIRE + (T_TIREF - T_TIRE) * (l - 2.4) / 3
        if t >= tl:
            courbes[l] = ease((t - tl) / 0.4)

    barre_formule(d, "F2", "")
    tableau(d, DONNEES, sel, courbes=courbes, poignee=t >= T_CLIC,
            source=(2, 2, 5, 2) if saisie is not None and len(saisie) == len(SAISIE) else None)

    # Zone sous le tableau
    if T_CAP2 - 0.1 <= t < T_BT + 0.25:
        bouton_ruban(d, T_BT <= t)
    elif T_CAP3 <= t < T_OK + 0.2:
        dialogue(d, saisie, t < T_OK - 0.5, T_OK <= t)

    # Pointeur
    P_POIGNEE, P_BAS = coin(6, 2), coin(6, 5)
    if t < T_CLIC:
        p = glisse(P_DEPART, C_F2, t / 0.6)
    elif t < T_CAP2:
        onde(d, C_F2[0], C_F2[1], (t - T_CLIC) / 0.4)
        p = C_F2
    elif t < T_CAP3:
        onde(d, P_BOUTON[0], P_BOUTON[1], (t - T_BT) / 0.4)
        p = glisse(C_F2, P_BOUTON, (t - T_CAP2) / 0.7)
    elif t < T_OK - 0.5:
        p = glisse(P_BOUTON, P_CHAMP, (t - T_CAP3) / 0.5)
    elif t < T_CAP4:
        onde(d, P_OK[0], P_OK[1], (t - T_OK) / 0.4)
        p = glisse(P_CHAMP, P_OK, (t - T_OK + 0.5) / 0.4)
    elif t < T_CAP5:
        p = glisse(P_OK, P_REPOS, (t - T_CAP4) / 0.7)
    elif t < T_TIRE:
        p = glisse(P_REPOS, P_POIGNEE, (t - T_CAP5) / 0.7)
    elif t < T_CAP6:
        onde(d, P_POIGNEE[0], P_POIGNEE[1], (t - T_TIRE) / 0.4)
        p = glisse(P_POIGNEE, P_BAS, (t - T_TIRE) / (T_TIREF - T_TIRE))
    else:
        p = glisse(P_BAS, (XS[5] + 40, BAS + 70), (t - T_CAP6) / 0.7)
    fleche(d, p[0], p[1])
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    # Une cellule avec sa courbe, qui se trace
    x1, x2, y0, h = 300, 780, 400 + dy, 200
    d.rectangle((x1 + 14, y0 + 14, x2 + 14, y0 + h + 14), fill=JAUNE)
    d.rectangle((x1, y0, x2, y0 + h), fill=PAPIER, outline=VERT, width=8)
    courbe(d, (x1 + 50, y0 + 44, x2 - 50, y0 + h - 44), [120, 150, 140, 210], ease((t - 0.2) / 0.8), epais=10)
    y = 690
    for l in ["Graphiques", "sparkline"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    for i, note in enumerate(["Onglet Insertion :", "Courbe, Histogramme, Positif/Négatif"]):
        w = d.textlength(note, font=F_NOTE)
        d.text(((W - w) / 2, y + 16 + i * 56), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1190 + int((1 - k2) * 40)
        d.text((90, yb), "Dans Google Sheets", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        d.text((120, yb + 90), "=SPARKLINE(B2:E2)", font=F_MONO, fill=mix(VERT_NUIT, ENCRE, k2))
        d.text((120, yb + 152), "trace la même courbe", font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.8
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.034 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("clic", _D + T_CLIC), ("pop", _D + T_CAP2), ("clic", _D + T_BT), ("pop", _D + T_CAP3)]
        + [("frappe", _D + T_TAPE + k * PAS) for k in range(len(SAISIE))]
        + [("clic", _D + T_OK), ("carillon", _D + T_OK + 0.25), ("pop", _D + T_CAP4), ("pop", _D + T_CAP5),
           ("clic", _D + T_TIRE)]
        + [("touche", _D + T_TIRE + (T_TIREF - T_TIRE) * (l - 2.4) / 3) for l in (3, 4, 5)]
        + [("carillon", _D + T_TIREF + 0.1), ("pop", _D + T_CAP6), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 0.4), (s_demo, 1.2), (s_demo, 2.0), (s_demo, 2.4),
             (s_demo, 3.4), (s_demo, 4.2), (s_demo, 5.0), (s_demo, 5.3), (s_demo, 5.8), (s_demo, 6.8),
             (s_demo, 8.0), (s_demo, 8.7), (s_demo, 9.3), (s_demo, 11.0), (s_fin, 0.5), (s_fin, 3.0)]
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
