"""Vidéo verticale « Grouper des lignes pour les replier : Données, Grouper » — Tableur Malin.

Usage : python3 astuce_grouper_des_lignes.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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
W_NUM, W_A, W_B, W_C = 70, 260, 240, 280
XS = [X0, X0 + W_NUM, X0 + W_NUM + W_A, X0 + W_NUM + W_A + W_B, X0 + W_NUM + W_A + W_B + W_C]
X_DROITE = XS[-1]
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 88          # tableau : ligne des lettres, ligne de titres, six factures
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


def barre_formule(d, ref, contenu, y=Y_FX, x1=X0, x2=X1, curseur=False, zone=0.0, curseur_ref=False):
    """zone : 0 → 1, surlignage de la zone Nom (à gauche). curseur_ref : curseur de saisie dans la zone Nom."""
    d.rectangle((x1, y, x2, y + 84), fill=PAPIER, outline=TRAIT, width=3)
    xs = x1 + 150                       # séparateur placé pour une référence de quatre caractères (A250)
    if zone > 0:
        d.rectangle((x1 + 10, y + 10, xs + 2, y + 86), fill=mix(PAPIER, JAUNE, zone))
        d.rectangle((x1, y, xs - 8, y + 76), fill=mix(PAPIER, (255, 247, 214), zone), outline=mix(TRAIT, VERT, zone),
                    width=6)
    d.text((x1 + 24, y + 18), ref, font=F_MONO if zone > 0 else F_MONO_L, fill=ENCRE if zone > 0 else GRIS)
    if curseur_ref:
        w = d.textlength(ref, font=F_MONO)
        d.rectangle((x1 + 27 + w, y + 16, x1 + 31 + w, y + 62), fill=ENCRE)
    if zone <= 0:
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



# ---------- données : un petit budget, dont on veut replier les trois lignes de détail ----------
LIGNES = [("Dépense", "Montant"), ("Loyer", "650 €"), ("Courses", "320 €"), ("Transport", "80 €"),
          ("Total", "1 050 €")]
NV = len(LIGNES)
Y_RUB, H_RUB = 700, 92            # bandeau « ruban » simplifié : onglet Données et bouton Grouper
Y0, RH = 840, 88                  # tableau : ligne des lettres, puis cinq lignes
W_GOUT = 78                       # marge du plan, à gauche des numéros de ligne
W_A2 = 330
X_DROITE = 900
BAS = Y0 + RH * (NV + 1)
SEL = mix(PAPIER, VERT, 0.16)
SEL_TETE = mix(PAPIER, VERT, 0.45)
DETAIL = (2, 3, 4)                # lignes groupées


def bouton_plan(d, cx, cy, plus, eclat=0.0):
    """Petit bouton carré du plan : signe moins (groupe ouvert) ou plus (groupe replié)."""
    r = 22
    if eclat > 0:
        d.rectangle((cx - r - 10, cy - r - 10, cx + r + 10, cy + r + 10), fill=mix(ENTETE, JAUNE, eclat))
    d.rectangle((cx - r, cy - r, cx + r, cy + r), fill=PAPIER, outline=VERT_NUIT, width=4)
    d.line((cx - 11, cy, cx + 11, cy), fill=VERT_NUIT, width=5)
    if plus:
        d.line((cx, cy - 11, cx, cy + 11), fill=VERT_NUIT, width=5)


def feuille(g, n_sel, eclat):
    """Tableau complet, lignes dépliées, dessiné sur une image à part (découpée ensuite).
    g : 0 → 1, apparition de la marge du plan. n_sel : nombre de lignes de détail sélectionnées (0 à 3)."""
    wg = int(round(W_GOUT * g))
    larg, haut = X_DROITE - X0, BAS - Y0
    im = Image.new("RGB", (larg, haut), PAPIER)
    d = ImageDraw.Draw(im)
    x_num = wg
    x_a = x_num + W_NUM
    x_b = x_a + W_A2
    d.rectangle((0, 0, larg, RH), fill=ENTETE)
    d.rectangle((0, 0, x_a, haut), fill=ENTETE)
    for i, lettre in enumerate("AB"):
        xa, xb = (x_a, x_b) if i == 0 else (x_b, larg)
        w = d.textlength(lettre, font=F_HEAD)
        d.text(((xa + xb - w) / 2, 26), lettre, font=F_HEAD, fill=GRIS)
    for r, v in enumerate(LIGNES, 1):
        y = RH * r
        choisi = r in DETAIL[:n_sel]
        if choisi:
            d.rectangle((x_num, y, x_a, y + RH), fill=SEL_TETE)
            d.rectangle((x_a, y, larg, y + RH), fill=SEL)
        elif r == 1:
            d.rectangle((x_a, y, larg, y + RH), fill=mix(PAPIER, VERT, 0.14))
        w = d.textlength(str(r), font=F_HEAD)
        d.text((x_num + (W_NUM - w) / 2, y + 26), str(r), font=F_HEAD, fill=VERT_NUIT if choisi else GRIS)
        gras = r in (1, NV)
        f = F_CELL_B if gras else F_CELL
        d.text((x_a + 18, y + 18), v[0], font=f, fill=VERT_NUIT if gras else ENCRE)
        w = d.textlength(v[1], font=f)
        d.text((x_b + 18 if r == 1 else larg - 22 - w, y + 18), v[1], font=f, fill=VERT_NUIT if gras else ENCRE)
        d.line((x_num, y, larg, y), fill=TRAIT, width=2)
    for x in (x_num, x_a, x_b):
        d.line((x, 0, x, haut), fill=TRAIT, width=2)
    if n_sel:
        d.rectangle((x_num, RH * 2, larg - 2, RH * (2 + n_sel)), outline=VERT, width=6)
    if wg > 40:                      # crochet du plan : trait le long des lignes 2 à 4, bouton en face du total
        cx = wg // 2
        d.line((cx, RH * 2 + 10, cx, RH * 5 + 22), fill=VERT_NUIT, width=4)
        d.line((cx, RH * 2 + 10, cx + 16, RH * 2 + 10), fill=VERT_NUIT, width=4)
        bouton_plan(d, cx, RH * 5 + RH // 2, False, eclat)
    return im, wg


def tableau(im, d, g=0.0, n_sel=0, pli=0.0, eclat=0.0, active=True):
    """pli : 0 → 1, lignes 2 à 4 repliées. eclat : halo jaune autour du bouton du plan."""
    src, wg = feuille(g, n_sel, eclat if pli == 0 else 0.0)
    h_det = int(round(3 * RH * (1 - pli)))
    bas = Y0 + RH * 2 + h_det + RH
    d.rectangle((X0 + 14, Y0 + 14, X_DROITE + 14, bas + 14), fill=VERT_NUIT)
    im.paste(src.crop((0, 0, X_DROITE - X0, RH * 2)), (X0, Y0))
    if h_det > 0:
        im.paste(src.crop((0, RH * 2, X_DROITE - X0, RH * 2 + h_det)), (X0, Y0 + RH * 2))
    im.paste(src.crop((0, RH * 5, X_DROITE - X0, RH * 6)), (X0, Y0 + RH * 2 + h_det))
    if pli > 0 and wg > 40:          # bouton en face du total : moins tant que ça se replie, plus une fois replié
        cx, cy = X0 + wg // 2, Y0 + RH * 2 + h_det + RH // 2
        d.rectangle((X0 + 2, cy - RH // 2, X0 + wg - 2, cy + RH // 2), fill=ENTETE)
        if h_det > 30:
            d.line((cx, cy - RH // 2, cx, cy - 22), fill=VERT_NUIT, width=4)
        bouton_plan(d, cx, cy, pli >= 1, eclat)
    if pli >= 1:                     # trait plus marqué entre 1 et 5 : des lignes sont repliées ici
        d.line((X0 + wg, Y0 + RH * 2, X_DROITE, Y0 + RH * 2), fill=mix(TRAIT, VERT_NUIT, 0.5), width=4)
    if active and not n_sel:         # cellule active : A1
        x_a = X0 + wg + W_NUM
        d.rectangle((x_a, Y0 + RH, x_a + W_A2, Y0 + RH * 2), outline=VERT, width=8)
        d.rectangle((x_a + W_A2 - 13, Y0 + RH * 2 - 13, x_a + W_A2 + 11, Y0 + RH * 2 + 11), fill=VERT,
                    outline=PAPIER, width=3)
    d.rectangle((X0, Y0, X_DROITE, bas), outline=VERT_NUIT, width=3)


RUBAN = ["Trier", "Filtrer", "Grouper"]
X_GROUPER = 0                      # bord gauche du bouton Grouper, calculé au premier dessin


def ruban(d, survol=0.0, enfonce=False):
    """Bandeau simplifié : onglet Données actif, puis trois commandes dont Grouper. survol : 0 → 1."""
    global X_GROUPER
    d.rectangle((X0 + 10, Y_RUB + 10, X1 + 10, Y_RUB + H_RUB + 10), fill=TRAIT)
    d.rectangle((X0, Y_RUB, X1, Y_RUB + H_RUB), fill=PAPIER, outline=VERT_NUIT, width=3)
    d.text((X0 + 26, Y_RUB + 20), "Données", font=F_MENU_B, fill=VERT_NUIT)
    w = d.textlength("Données", font=F_MENU_B)
    d.rectangle((X0 + 26, Y_RUB + H_RUB - 16, X0 + 26 + w, Y_RUB + H_RUB - 9), fill=VERT)
    x = X0 + 26 + w + 34
    d.line((x, Y_RUB + 16, x, Y_RUB + H_RUB - 16), fill=TRAIT, width=3)
    x += 34
    for nom in RUBAN:
        w = d.textlength(nom, font=F_MENU)
        if nom == "Grouper":
            X_GROUPER = x - 22
            box = (x - 22, Y_RUB + 12, x + w + 22, Y_RUB + H_RUB - 12)
            if survol > 0:
                d.rounded_rectangle(box, 12, fill=mix(PAPIER, JAUNE, survol), outline=ENCRE if enfonce else VERT_NUIT,
                                    width=5 if enfonce else 3)
            else:
                d.rounded_rectangle(box, 12, fill=PAPIER, outline=TRAIT, width=3)
            d.text((x, Y_RUB + 20), nom, font=F_MENU_B if survol > 0 else F_MENU, fill=ENCRE)
        else:
            d.text((x, Y_RUB + 20), nom, font=F_MENU, fill=GRIS)
        x += w + 60


def legende(d, lignes, k):
    """Cellule active contenant la consigne. k : apparition 0 → 1."""
    boite(d, (X0, Y_CAP, X1, Y_CAP + H_CAP), ombre=JAUNE, decal=14, poignee=True)
    dy = int((1 - k) * 26)
    c = mix(PAPIER, VERT_NUIT, k)
    y = Y_CAP + 46 + dy
    for l in lignes:
        d.text((X0 + 44, y), l, font=F_CAPTION, fill=c)
        y += 96


def glisse(a, b, k):
    k = ease(k)
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)


# ---------- scènes : chacune renvoie une image pour l'instant t (secondes) ----------

ACCROCHE = ["Replier des", "lignes en", "un clic ?"]
SOUS_ACCROCHE = "Groupez-les"


def s_accroche(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)
    barre_formule(d, "A1", "=ASTUCE(AUJOURDHUI())", y=470, x1=60, x2=960)
    boite(d, (60, 590, 950, 1060), ombre=JAUNE, decal=16, poignee=True)
    reste = int(max(0, t - 0.15) / 0.036)
    y = 640
    for i, l in enumerate(ACCROCHE):
        vis = l[: max(0, min(len(l), reste))]
        d.text((100, y), vis, font=F_HOOK, fill=VERT_NUIT)
        en_cours = 0 <= reste <= len(l) and not (reste == len(l) and i < 2)
        fini = i == 2 and reste > len(l)
        if en_cours or (fini and int(t * 3) % 2 == 0):
            w = d.textlength(vis, font=F_HOOK)
            d.rectangle((108 + w, y + 14, 116 + w, y + 112), fill=VERT)
        reste -= len(l)
        y += 124
    if t > 1.7:
        k = ease((t - 1.7) / 0.3)
        dy = int((1 - k) * 40)
        x1, y1 = 60, 1160 + dy
        x2, y2 = x1 + 80 + int(d.textlength(SOUS_ACCROCHE, font=F_SUB)), y1 + 130
        d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=mix(PAPIER, JAUNE, k))
        d.rectangle((x1, y1, x2, y2), fill=mix(PAPIER, VERT_NUIT, k))
        d.text((x1 + 40, y1 + 30), SOUS_ACCROCHE, font=F_SUB, fill=mix(VERT_NUIT, PAPIER, k))
    return im


# Repères de la démonstration (secondes depuis le début de la scène)
T_S = 1.1                   # appui sur le numéro 2, puis glissement jusqu'au 4
T_S_FIN = 1.9
T_CAP2 = 2.4                # « Onglet Données, bouton Grouper »
T_G = 3.8                   # clic sur Grouper
T_CAP3 = 4.8                # « Un bouton apparaît à gauche »
T_CAP4 = 6.6                # « Un clic : les lignes se replient »
T_R = 7.8                   # clic sur le bouton moins
T_CAP5 = 9.2                # « Un clic sur + : elles reviennent »
T_D = 10.4                  # clic sur le bouton plus
D_DEMO = 12.2
P_DEPART = (760, 1440)
P_NUM2 = (X0 + W_NUM // 2, Y0 + RH * 2 + 44)
P_NUM4 = (X0 + W_NUM // 2, Y0 + RH * 4 + 44)
P_GROUPER = (720, Y_RUB + 50)
P_REPOS = (700, 1440)
P_MOINS = (X0 + W_GOUT // 2, Y0 + RH * 5 + 44)
P_PLUS = (X0 + W_GOUT // 2, Y0 + RH * 2 + 44)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)
    if t < T_CAP2:
        legende(d, ["Sélectionnez", "les lignes 2 à 4"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Onglet Données,", "bouton Grouper"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Un bouton apparaît", "dans la marge"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Un clic : les", "lignes se replient"], ease((t - T_CAP4) / 0.3))
    else:
        legende(d, ["Un clic sur +", "et elles reviennent"], ease((t - T_CAP5) / 0.3))
    # état du tableau
    if t < T_S:
        n_sel = 0
    elif t < T_R:
        n_sel = min(3, 1 + int((t - T_S) / (T_S_FIN - T_S) * 2.2))
    else:
        n_sel = 0
    g = ease((t - T_G - 0.05) / 0.4) if t >= T_G + 0.05 else 0.0
    if t < T_R + 0.05:
        pli = 0.0
    elif t < T_D + 0.05:
        pli = ease((t - T_R - 0.05) / 0.45)
    else:
        pli = 1 - ease((t - T_D - 0.05) / 0.45)
    eclat = 0.0
    if T_CAP3 <= t < T_R:          # le bouton du plan clignote doucement pour qu'on le remarque
        eclat = 0.55 + 0.45 * (1 if int((t - T_CAP3) * 2.5) % 2 == 0 else 0.3)
    elif T_CAP5 <= t < T_D:
        eclat = 0.55 + 0.45 * (1 if int((t - T_CAP5) * 2.5) % 2 == 0 else 0.3)
    barre_formule(d, "A2" if T_S <= t < T_R else "A1", "Loyer" if T_S <= t < T_R else "Dépense")
    survol = ease((t - T_CAP2 - 0.75) / 0.2) if T_CAP2 + 0.75 <= t < T_G + 0.5 else 0.0
    ruban(d, survol, T_G <= t < T_G + 0.15)
    tableau(im, d, g, n_sel, pli, eclat, active=n_sel == 0)
    # pointeur
    p_grouper = (X_GROUPER + 110, Y_RUB + 52)
    if t < T_S:
        p = glisse(P_DEPART, P_NUM2, (t - 0.3) / 0.7)
    elif t < T_CAP2 + 0.1:
        p = glisse(P_NUM2, P_NUM4, (t - T_S) / (T_S_FIN - T_S))
    elif t < T_G + 0.6:
        p = glisse(P_NUM4, p_grouper, (t - T_CAP2 - 0.1) / 0.8)
    elif t < T_CAP4 + 0.2:
        p = glisse(p_grouper, P_REPOS, (t - T_G - 0.6) / 0.8)
    elif t < T_R + 0.7:
        p = glisse(P_REPOS, P_MOINS, (t - T_CAP4 - 0.2) / 0.8)
    elif t < T_D + 1.0:
        p = glisse(P_MOINS, P_PLUS, (t - T_R - 0.1) / 0.5)
    else:
        p = glisse(P_PLUS, P_REPOS, (t - T_D - 1.0) / 0.7)
    for a, pt in ((T_S, P_NUM2), (T_G, p_grouper), (T_R, P_MOINS), (T_D, P_PLUS)):
        onde(d, pt[0], pt[1], (t - a) / 0.45)
    fleche(d, int(p[0]), int(p[1]))
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    chemin = "Données  >  Grouper"
    w = d.textlength(chemin, font=F_KEY)
    x = (X0 + X1 - w) / 2 - 40
    d.rounded_rectangle((x + 12, 430 + dy + 12, x + w + 80 + 12, 560 + dy + 12), 16, fill=JAUNE)
    d.rounded_rectangle((x, 430 + dy, x + w + 80, 560 + dy), 16, fill=PAPIER, outline=ENCRE, width=5)
    d.text((x + 40, 456 + dy), chemin, font=F_KEY, fill=ENCRE)
    y = 680
    for l in ["Repliez vos lignes", "sans rien effacer"]:
        w = d.textlength(l, font=F_FIN)
        d.text(((X0 + X1 - w) / 2, y), l, font=F_FIN, fill=mix(VERT_NUIT, PAPIER, k))
        y += 112
    note = "Pour annuler : Données, Dissocier"
    w = d.textlength(note, font=F_NOTE)
    d.text(((X0 + X1 - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1150 + int((1 - k2) * 40)
        d.text((70, yb), "Et dans Google Sheets ?", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((82, yb + 82, 962, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((70, yb + 70, 950, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Menu Affichage, Regrouper,", "puis Regrouper les lignes."]):
            d.text((100, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.9
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). Un clic par clic visible, un carillon par résultat.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.036 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("pop", _D), ("pop", _D + T_CAP2), ("pop", _D + T_CAP3), ("pop", _D + T_CAP4), ("pop", _D + T_CAP5)]
        + [("clic", _D + T_S), ("clic", _D + T_G), ("carillon", _D + T_G + 0.4)]
        + [("clic", _D + T_R), ("carillon", _D + T_R + 0.45)]
        + [("clic", _D + T_D), ("carillon", _D + T_D + 0.45), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.6), (s_demo, 0.9), (s_demo, 1.5), (s_demo, 2.1), (s_demo, 3.5),
             (s_demo, 3.85), (s_demo, 4.4), (s_demo, 5.4), (s_demo, 7.5), (s_demo, 8.0), (s_demo, 8.8),
             (s_demo, 9.9), (s_demo, 10.6), (s_demo, 11.9), (s_fin, 0.5), (s_fin, 3.0)]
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
