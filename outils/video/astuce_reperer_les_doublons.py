"""Vidéo verticale « Repérer les doublons en couleur » (mise en forme conditionnelle) — Tableur Malin.

Usage : python3 astuce_reperer_les_doublons.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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

# Tableau : une liste de clients où « Martin » figure deux fois. La règle « Valeurs en double » les colore.
DONNEES = {(1, 1): "Client", (2, 1): "Montant",
           (1, 2): "Martin", (2, 2): "120",
           (1, 3): "Durand", (2, 3): "85",
           (1, 4): "Petit", (2, 4): "240",
           (1, 5): "Martin", (2, 5): "60",
           (1, 6): "Leroy", (2, 6): "150"}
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
ROUGE_CLAIR = (255, 199, 206)   # « Remplissage rouge clair avec texte rouge foncé »
ROUGE_FONCE = (156, 0, 6)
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


def doublons(valeurs):
    """Cellules de A2:A6 dont le contenu figure plus d'une fois (sans tenir compte de la casse)."""
    noms = {}
    for (c, l), v in valeurs.items():
        if c == 1 and l >= 2 and v.strip() == v and v:
            noms.setdefault(v.lower(), []).append((c, l))
    return {p for ps in noms.values() if len(ps) > 1 for p in ps}


def tableau(d, valeurs, sel=None, regle=False, flash=(), k_flash=0.0):
    """valeurs : contenu des cellules. sel : plage sélectionnée (c1, l1, c2, l2). regle : la règle « Valeurs en
    double » est appliquée à A2:A6. flash : cellules qui viennent de changer de couleur."""
    d.rectangle((X0 + 14, Y0 + 14, XS[-1] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[-1], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[-1], Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, XS[1], BAS), fill=ENTETE)
    rouges = doublons(valeurs) if regle else set()
    for (c, l) in rouges:
        d.rectangle(cellule(c, l), fill=mix(ROUGE_CLAIR, JAUNE, k_flash * 0.8) if (c, l) in flash else ROUGE_CLAIR)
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
    for (c, l), v in valeurs.items():
        x1, y1, x2, _ = cellule(c, l)
        f = F_CELL_B if l == 1 or (c, l) in rouges else F_CELL
        coul = ROUGE_FONCE if (c, l) in rouges else ENCRE
        if est_nombre(v):
            d.text((x2 - 24 - d.textlength(v, font=f), y1 + 14), v, font=f, fill=coul)
        else:
            d.text((x1 + 18, y1 + 14), v, font=f, fill=coul)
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


# Zone sous le tableau : le bouton du ruban, puis le menu, puis la boîte « Valeurs en double ».
ZX, ZY = X0, BAS + 86
BT_L, BT_H = 640, 104
P_BOUTON = (ZX + 420, ZY + 58)
M_L, M_H = 760, 86                      # menu : deux lignes
P_MENU1 = (ZX + 560, ZY - 46 + 50)
P_MENU2 = (ZX + 300, ZY - 46 + M_H + 50)
BD = (ZX, ZY - 50, X1 - 12, ZY + 186)   # boîte de dialogue
OK_BOX = (BD[2] - 170, BD[1] + 108, BD[2] - 30, BD[1] + 194)
P_OK = ((OK_BOX[0] + OK_BOX[2]) / 2, (OK_BOX[1] + OK_BOX[3]) / 2 + 6)


def icone_mfc(d, x, y):
    """Petite icône : trois barres dont une rouge, comme le bouton du ruban."""
    d.rectangle((x, y, x + 60, y + 64), fill=PAPIER, outline=VERT_NUIT, width=3)
    d.rectangle((x + 8, y + 10, x + 52, y + 22), fill=ROUGE_CLAIR, outline=ROUGE_FONCE, width=2)
    d.rectangle((x + 8, y + 28, x + 40, y + 38), fill=TRAIT)
    d.rectangle((x + 8, y + 44, x + 46, y + 54), fill=TRAIT)


def bouton_ruban(d, actif):
    d.text((ZX, ZY - 50), "Onglet Accueil :", font=F_MENU, fill=GRIS)
    d.rectangle((ZX + 12, ZY + 12, ZX + BT_L + 12, ZY + BT_H + 12), fill=VERT_NUIT)
    d.rectangle((ZX, ZY, ZX + BT_L, ZY + BT_H), fill=JAUNE if actif else PAPIER, outline=VERT_NUIT, width=6)
    icone_mfc(d, ZX + 24, ZY + 20)
    d.text((ZX + 104, ZY + 30), "Mise en forme conditionnelle", font=F_MENU_B, fill=VERT_NUIT)


def menu(d, survol):
    """Deux lignes de menu. survol : 0 (aucune), 1 ou 2."""
    y = ZY - 46
    d.rectangle((ZX + 12, y + 12, ZX + M_L + 12, y + 2 * M_H + 12), fill=VERT_NUIT)
    d.rectangle((ZX, y, ZX + M_L, y + 2 * M_H), fill=PAPIER, outline=VERT_NUIT, width=5)
    for i, txt in enumerate(["Règles de mise en surbrillance des cellules", "Valeurs en double…"], 1):
        y1 = y + (i - 1) * M_H
        if survol == i:
            d.rectangle((ZX + 5, y1 + 5, ZX + M_L - 5, y1 + M_H - 3), fill=JAUNE if i == 2 else SURVOL)
        d.text((ZX + 28, y1 + 22), txt, font=F_MENU_B if survol == i else F_MENU, fill=VERT_NUIT)
        if i == 1:
            d.polygon([(ZX + M_L - 44, y1 + 28), (ZX + M_L - 24, y1 + 43), (ZX + M_L - 44, y1 + 58)], fill=VERT_NUIT)
    d.line((ZX + 5, y + M_H, ZX + M_L - 5, y + M_H), fill=TRAIT, width=2)


def dialogue(d, ok_enfonce):
    x1, y1, x2, y2 = BD
    d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=VERT_NUIT)
    d.rectangle(BD, fill=PAPIER, outline=VERT_NUIT, width=6)
    d.rectangle((x1, y1, x2, y1 + 66), fill=VERT_NUIT)
    d.text((x1 + 26, y1 + 12), "Valeurs en double", font=F_MENU_B, fill=PAPIER)
    # liste « en double » (l'autre choix est « uniques »)
    d.rectangle((x1 + 26, y1 + 108, x1 + 244, y1 + 194), fill=PAPIER, outline=VERT, width=5)
    d.text((x1 + 40, y1 + 130), "en double", font=F_MENU_B, fill=ENCRE)
    d.polygon([(x1 + 210, y1 + 142), (x1 + 232, y1 + 142), (x1 + 221, y1 + 158)], fill=VERT_NUIT)
    d.text((x1 + 256, y1 + 130), "avec", font=F_MENU, fill=GRIS)
    # format proposé
    d.rectangle((x1 + 334, y1 + 108, x1 + 706, y1 + 194), fill=ROUGE_CLAIR, outline=ROUGE_FONCE, width=3)
    d.text((x1 + 348, y1 + 116), "Remplissage rouge clair", font=F_PUCE, fill=ROUGE_FONCE)
    d.text((x1 + 348, y1 + 152), "avec texte rouge foncé", font=F_PUCE, fill=ROUGE_FONCE)
    # bouton OK
    dec = 3 if ok_enfonce else 8
    d.rectangle((OK_BOX[0] + 8, OK_BOX[1] + 8, OK_BOX[2] + 8, OK_BOX[3] + 8), fill=VERT_NUIT)
    d.rectangle((OK_BOX[0] + 8 - dec, OK_BOX[1] + 8 - dec, OK_BOX[2] + 8 - dec, OK_BOX[3] + 8 - dec),
                fill=JAUNE if ok_enfonce else VERT, outline=VERT_NUIT, width=5)
    w = d.textlength("OK", font=F_MENU_B)
    d.text(((OK_BOX[0] + OK_BOX[2] - w) / 2 + 8 - dec, OK_BOX[1] + 22 + 8 - dec), "OK", font=F_MENU_B,
           fill=VERT_NUIT if ok_enfonce else PAPIER)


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

ACCROCHE = ["Des doublons", "dans votre", "liste ?"]
SOUS = "Excel les repère en couleur"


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
T_SEL, T_SELF = 0.7, 1.3                       # on fait glisser de A2 à A6
T_CAP2, T_BT = 1.8, 2.6                        # clic sur « Mise en forme conditionnelle »
T_CAP3, T_M1, T_M2 = 3.3, 3.9, 4.7             # survol de la première ligne, clic sur « Valeurs en double… »
T_DLG = T_M2 + 0.15                            # la boîte s'ouvre : l'aperçu colore déjà les doublons
T_CAP4, T_OK = 5.5, 6.5                        # OK
T_CAP5 = 7.1                                   # résultat
T_CAP6, T_A4, T_TAPE = 8.9, 9.5, 10.0          # on tape un nom déjà présent : il est repéré
NOUVEAU = "Leroy"
PAS = 0.22
T_ENT = T_TAPE + PAS * len(NOUVEAU) + 0.2
T_CAP7 = T_ENT + 0.2
D_DEMO = 13.4


def centre(c, l, dx=0, dy=0):
    x1, y1, x2, y2 = cellule(c, l)
    return ((x1 + x2) / 2 + dx, (y1 + y2) / 2 + dy)


C_A2, C_A6, C_A4 = centre(1, 2, 40, 8), centre(1, 6, 40, 8), centre(1, 4, 60, 8)
P_DEPART = (780, 1400)
P_REPOS = (XS[2] + 60, BAS + 90)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Sélectionnez", "la colonne"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Mise en forme", "conditionnelle"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Surbrillance, puis", "Valeurs en double"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Validez", "par OK"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Les doublons", "sont en rouge"], ease((t - T_CAP5) / 0.3))
    elif t < T_CAP7:
        legende(d, ["Tapez un nom", "déjà présent…"], ease((t - T_CAP6) / 0.3))
    else:
        legende(d, ["Repéré", "aussitôt"], ease((t - T_CAP7) / 0.3))

    # Contenu des cellules et saisie en cours dans A4
    valeurs = dict(DONNEES)
    saisie = None
    if T_TAPE <= t < T_ENT:
        n = min(len(NOUVEAU), int((t - T_TAPE) / PAS) + 1)
        saisie = NOUVEAU[:n]
        valeurs[(1, 4)] = saisie + " "          # pendant la saisie, la cellule n'est pas encore évaluée
    elif t >= T_ENT:
        valeurs[(1, 4)] = NOUVEAU

    # Sélection
    sel = None
    if T_SEL <= t < T_A4:
        fin = 2 + min(4, int(ease((t - T_SEL) / (T_SELF - T_SEL)) * 4.99))
        sel = (1, 2, 1, fin)
    elif T_A4 <= t < T_ENT:
        sel = (1, 4, 1, 4)
    elif t >= T_ENT:
        sel = (1, 5, 1, 5)

    # La règle agit dès l'ouverture de la boîte (aperçu), puis pour de bon après OK
    regle = t >= T_DLG
    flash, k_flash = (), 0.0
    if T_DLG <= t < T_DLG + 1.1:
        flash, k_flash = ((1, 2), (1, 5)), 1 - ease((t - T_DLG - 0.2) / 0.9)
    elif T_ENT <= t < T_ENT + 1.1:
        flash, k_flash = ((1, 4), (1, 6)), 1 - ease((t - T_ENT - 0.2) / 0.9)

    if sel is None or sel[3] > sel[1] or t < T_SELF:
        ref, contenu = "A2", "Martin"
    elif sel == (1, 4, 1, 4):
        ref, contenu = "A4", (saisie if saisie is not None else valeurs[(1, 4)])
    else:
        ref, contenu = "A5", "Martin"
    barre_formule(d, ref, contenu, curseur=saisie is not None)
    tableau(d, valeurs, sel, regle=regle, flash=flash, k_flash=k_flash)
    if saisie is not None:
        x1, y1, x2, _ = cellule(1, 4)
        w = d.textlength(saisie, font=F_CELL)
        d.rectangle((x1 + 22 + w, y1 + 12, x1 + 26 + w, y1 + 60), fill=ENCRE)

    # Zone sous le tableau
    if t < T_BT + 0.15:
        bouton_ruban(d, T_BT <= t)
    elif t < T_DLG:
        menu(d, 2 if t >= T_M2 - 0.35 else (1 if t >= T_M1 else 0))
    elif t < T_OK + 0.25:
        dialogue(d, t >= T_OK)
    elif t >= T_CAP6:
        touches(d, ["Entrée"], ease((t - T_CAP6 - 0.1) / 0.3), T_ENT <= t < T_ENT + 0.6, x=ZX, y=ZY - 30)

    # Pointeur
    if t < T_SEL:
        p = glisse(P_DEPART, C_A2, t / 0.6)
    elif t < T_CAP2:
        onde(d, C_A2[0], C_A2[1], (t - T_SEL) / 0.4)
        p = glisse(C_A2, C_A6, (t - T_SEL) / (T_SELF - T_SEL))
    elif t < T_CAP3:
        onde(d, P_BOUTON[0], P_BOUTON[1], (t - T_BT) / 0.4)
        p = glisse(C_A6, P_BOUTON, (t - T_CAP2) / 0.7)
    elif t < T_M1 + 0.3:
        p = glisse(P_BOUTON, P_MENU1, (t - T_CAP3) / 0.55)
    elif t < T_CAP4:
        onde(d, P_MENU2[0], P_MENU2[1], (t - T_M2) / 0.4)
        p = glisse(P_MENU1, P_MENU2, (t - T_M1 - 0.3) / 0.4)
    elif t < T_CAP5:
        onde(d, P_OK[0], P_OK[1], (t - T_OK) / 0.4)
        p = glisse(P_MENU2, P_OK, (t - T_CAP4) / 0.7)
    elif t < T_CAP6:
        p = glisse(P_OK, P_REPOS, (t - T_CAP5) / 0.7)
    elif t < T_TAPE:
        onde(d, C_A4[0], C_A4[1], (t - T_A4) / 0.4)
        p = glisse(P_REPOS, C_A4, (t - T_CAP6) / 0.55)
    else:
        p = glisse(C_A4, (XS[2] + 40, BAS + 60), (t - T_TAPE) / 0.6)
    fleche(d, p[0], p[1])
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    # Deux cellules identiques, toutes deux en rouge, reliées par un signe égal
    for x in (130, 680):
        d.rectangle((x + 14, 444 + dy, x + 284, 594 + dy), fill=JAUNE)
        box = (x, 430 + dy, x + 270, 580 + dy)
        d.rectangle(box, fill=ROUGE_CLAIR, outline=PAPIER, width=8)
        w = d.textlength("Martin", font=F_KEY)
        d.text(((box[0] + box[2] - w) / 2, 466 + dy), "Martin", font=F_KEY, fill=ROUGE_FONCE)
    d.rectangle((490, 478 + dy, 590, 494 + dy), fill=JAUNE)
    d.rectangle((490, 516 + dy, 590, 532 + dy), fill=JAUNE)
    y = 720
    for l in ["Valeurs", "en double"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    note = "Accueil, Mise en forme conditionnelle"
    w = d.textlength(note, font=F_NOTE)
    d.text(((W - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1200 + int((1 - k2) * 40)
        d.text((90, yb), "Dans Google Sheets", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Format, Mise en forme conditionnelle,", "formule personnalisée avec NB.SI"]):
            d.text((120, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.8
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.034 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("clic", _D + T_SEL), ("pop", _D + T_CAP2), ("clic", _D + T_BT), ("pop", _D + T_CAP3),
           ("clic", _D + T_M2), ("carillon", _D + T_DLG + 0.1), ("pop", _D + T_CAP4),
           ("clic", _D + T_OK), ("pop", _D + T_CAP5), ("pop", _D + T_CAP6), ("clic", _D + T_A4)]
        + [("frappe", _D + T_TAPE + k * PAS) for k in range(len(NOUVEAU))]
        + [("touche", _D + T_ENT), ("carillon", _D + T_ENT + 0.1), ("pop", _D + T_CAP7), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 0.4), (s_demo, 1.0), (s_demo, 1.5), (s_demo, 2.3),
             (s_demo, 2.7), (s_demo, 3.6), (s_demo, 4.1), (s_demo, 4.6), (s_demo, 5.0), (s_demo, 6.0), (s_demo, 6.6),
             (s_demo, 8.0), (s_demo, 9.7), (s_demo, 10.6), (s_demo, 11.2), (s_demo, 11.5), (s_demo, 13.0),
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
