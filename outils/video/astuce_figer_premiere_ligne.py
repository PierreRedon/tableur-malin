"""Vidéo verticale « Figer la ligne de titres » — Tableur Malin.

Usage : python3 astuce_figer_premiere_ligne.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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

# Tableau : une liste de factures assez longue pour devoir défiler. Sans volets figés, la ligne de titres
# sort de l'écran ; une fois figée, elle reste en haut pendant que les autres lignes passent dessous.
TITRES = ("Client", "Ville", "Montant")
LIGNES = [("Martin", "Lyon", 420), ("Bernard", "Nantes", 185), ("Petit", "Lille", 760), ("Durand", "Paris", 95),
          ("Moreau", "Tours", 310), ("Roux", "Brest", 540), ("Garnier", "Dijon", 230), ("Faure", "Nice", 615),
          ("Lambert", "Rennes", 150), ("Girard", "Reims", 480), ("Bonnet", "Angers", 275), ("Mercier", "Metz", 390),
          ("Blanc", "Pau", 820)]
NL = 6                    # lignes visibles à l'écran

X0, X1 = 60, 960          # largeur utile (les boutons des applis recouvrent le bord droit)
COLS = [72, 300, 290, 238]
XS = [X0]
for c in COLS:
    XS.append(XS[-1] + c)
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 72          # tableau : lettres puis six lignes visibles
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


def ligne_feuille(d, y, r, k_flash=0.0):
    """Dessine la ligne r de la feuille (1 = titres) à la hauteur y, dans un calque de la largeur du tableau."""
    l = XS[-1] - X0
    d.rectangle((0, y, l, y + RH), fill=mix(PAPIER, ECLAT, k_flash) if k_flash > 0 else PAPIER)
    d.rectangle((0, y, COLS[0], y + RH), fill=ENTETE)
    w = d.textlength(str(r), font=F_HEAD)
    d.text(((COLS[0] - w) / 2, y + 20), str(r), font=F_HEAD, fill=GRIS)
    vals = TITRES if r == 1 else LIGNES[r - 2]
    police = F_CELL_B if r == 1 else F_CELL
    for c in (1, 2):
        d.text((XS[c] - X0 + 18, y + 14), vals[c - 1], font=police, fill=ENCRE)
    v = str(vals[2])
    d.text((XS[4] - X0 - 22 - d.textlength(v, font=police), y + 14), v, font=police, fill=ENCRE)
    for x in XS:
        d.line((x - X0, y, x - X0, y + RH), fill=TRAIT, width=2)
    d.line((0, y, l, y), fill=TRAIT, width=2)
    d.line((0, y + RH, l, y + RH), fill=TRAIT, width=2)


def tableau(im, d, defil, fige, k_flash=0.0):
    """defil : nombre de lignes défilées (peut être fractionnaire). fige : la ligne 1 reste en haut."""
    d.rectangle((X0 + 14, Y0 + 14, XS[-1] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[-1], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[-1], Y0 + RH), fill=ENTETE)
    for i, lettre in enumerate("ABC"):
        w = d.textlength(lettre, font=F_HEAD)
        d.text(((XS[i + 1] + XS[i + 2] - w) / 2, Y0 + 20), lettre, font=F_HEAD, fill=GRIS)
    for x in XS:
        d.line((x, Y0, x, Y0 + RH), fill=TRAIT, width=2)
    # zone qui défile : sous les lettres, ou sous la ligne 1 quand elle est figée
    haut = Y0 + RH * (2 if fige else 1)
    premiere = 2 if fige else 1
    calque = Image.new("RGB", (XS[-1] - X0, BAS - haut), PAPIER)
    dc = ImageDraw.Draw(calque)
    for r in range(premiere, len(LIGNES) + 2):
        y = (r - premiere - defil) * RH
        if -RH < y < BAS - haut:
            ligne_feuille(dc, int(round(y)), r)
    im.paste(calque, (X0, haut))
    if fige:
        calque1 = Image.new("RGB", (XS[-1] - X0, RH), PAPIER)
        ligne_feuille(ImageDraw.Draw(calque1), 0, 1, k_flash)
        im.paste(calque1, (X0, Y0 + RH))
        d.rectangle((X0, Y0 + 2 * RH - 3, XS[-1], Y0 + 2 * RH + 3), fill=VERT_NUIT)   # trait des volets figés
    d.line((X0, Y0 + RH, XS[-1], Y0 + RH), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, XS[-1], BAS), outline=VERT_NUIT, width=3)


# Zone sous le tableau : le bouton « Figer les volets » de l'onglet Affichage et son menu.
ZX, ZY = X0, BAS + 86
BT = (ZX, ZY, ZX + 372, ZY + 104)
P_BT = (BT[0] + 282, BT[1] + 66)
MENU_X, MENU_Y, MENU_L, ITEM_H = BT[2] + 40, ZY - 20, X1 - 12 - (BT[2] + 40), 62
ITEMS = ["Figer les volets", "Figer la ligne supérieure", "Figer la première colonne"]
P_ITEM = (MENU_X + 418, MENU_Y + ITEM_H + 30)


def ruban(d, survol_bt=False, enfonce=False, k_menu=0.0, survol_item=None, clic_item=False):
    d.text((ZX, ZY - 52), "Onglet Affichage :", font=F_MENU, fill=GRIS)
    x1, y1, x2, y2 = BT
    dec = 4 if enfonce else 12
    d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=VERT_NUIT)
    b = (x1 + 12 - dec, y1 + 12 - dec, x2 + 12 - dec, y2 + 12 - dec)
    d.rectangle(b, fill=JAUNE if enfonce else (SURVOL if survol_bt else PAPIER), outline=VERT_NUIT, width=6)
    # pictogramme : une grille dont la première ligne est pleine
    gx, gy = b[0] + 24, b[1] + 26
    d.rectangle((gx, gy, gx + 60, gy + 50), fill=PAPIER, outline=VERT_NUIT, width=4)
    d.rectangle((gx, gy, gx + 60, gy + 17), fill=VERT)
    d.line((gx + 30, gy + 17, gx + 30, gy + 50), fill=VERT_NUIT, width=3)
    d.line((gx, gy + 33, gx + 60, gy + 33), fill=VERT_NUIT, width=3)
    d.text((b[0] + 102, b[1] + 16), "Figer", font=F_MENU_B, fill=VERT_NUIT)
    d.text((b[0] + 102, b[1] + 52), "les volets", font=F_MENU_B, fill=VERT_NUIT)
    xf, yf = b[2] - 44, b[1] + 46
    d.polygon([(xf - 14, yf), (xf + 14, yf), (xf, yf + 18)], fill=VERT_NUIT)
    if k_menu > 0:
        mh = int(ITEM_H * len(ITEMS) * k_menu)
        d.rectangle((MENU_X + 10, MENU_Y + 10, MENU_X + MENU_L + 10, MENU_Y + mh + 10), fill=JAUNE)
        d.rectangle((MENU_X, MENU_Y, MENU_X + MENU_L, MENU_Y + mh), fill=PAPIER, outline=VERT_NUIT, width=4)
        if k_menu >= 1:
            for i, texte in enumerate(ITEMS):
                y = MENU_Y + i * ITEM_H
                actif = survol_item == i
                if actif:
                    d.rectangle((MENU_X + 4, y + 4, MENU_X + MENU_L - 4, y + ITEM_H - 4),
                                fill=JAUNE if clic_item else VERT_NUIT)
                couleur = (VERT_NUIT if clic_item else PAPIER) if actif else ENCRE
                d.text((MENU_X + 22, y + 11), texte, font=F_MENU_B if actif else F_MENU, fill=couleur)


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

ACCROCHE = ["Vos titres", "disparaissent", "en descendant ?"]
SOUS = "Figez la première ligne"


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
T_DEF1, D_DEF1, N_DEF1 = 0.5, 1.3, 6           # premier défilement : les titres sortent de l'écran
T_CAP2 = 2.0                                   # « Où sont les titres ? »
T_RET, D_RET = 3.5, 0.7                        # retour en haut de la feuille
T_CAP3 = 3.6                                   # onglet Affichage, Figer les volets
T_BT = 5.0                                     # clic sur le bouton : le menu s'ouvre
T_SURV, T_IT = 5.7, 6.4                        # survol puis clic sur « Figer la ligne supérieure »
T_CAP4 = T_IT + 0.35                           # le trait apparaît sous la ligne 1
T_CAP5 = 8.3                                   # second défilement, titres figés
T_DEF2, D_DEF2, N_DEF2 = 8.7, 1.8, 8
D_DEMO = 12.6

P_DEPART = (800, 1440)
P_GRILLE = (640, Y0 + RH * 4 + 30)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Descendez", "dans la liste..."], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Où sont passés", "les titres ?"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Onglet Affichage,", "Figer les volets"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Figer la ligne", "supérieure"], ease((t - T_CAP4) / 0.3))
    else:
        legende(d, ["Les titres", "restent en haut"], ease((t - T_CAP5) / 0.3))

    fige = t >= T_IT + 0.2
    if t < T_RET:
        defil = N_DEF1 * ease((t - T_DEF1) / D_DEF1) if t > T_DEF1 else 0.0
    elif t < T_DEF2:
        defil = N_DEF1 * (1 - ease((t - T_RET) / D_RET))
    else:
        x = max(0.0, min(1.0, (t - T_DEF2) / D_DEF2))
        defil = N_DEF2 * (x * x * (3 - 2 * x))
    k_flash = 1 - ease((t - T_IT - 0.2) / 1.2) if fige and t < T_IT + 1.4 else 0.0

    barre_formule(d, "A1", TITRES[0])
    tableau(im, d, defil, fige, k_flash)

    # Ruban
    menu_ouvert = T_BT <= t < T_IT + 0.3
    k_menu = ease((t - T_BT) / 0.18) if menu_ouvert else 0.0
    survol_item = 1 if menu_ouvert and t >= T_SURV else None
    ruban(d, survol_bt=(T_BT - 0.5 <= t < T_SURV), enfonce=(T_BT <= t < T_BT + 0.3), k_menu=k_menu,
          survol_item=survol_item, clic_item=(t >= T_IT))

    # Pointeur
    if t < T_CAP3:
        p = glisse(P_DEPART, P_GRILLE, t / 0.5)
    elif t < T_BT + 0.4:
        onde(d, P_BT[0], P_BT[1], (t - T_BT) / 0.4)
        p = glisse(P_GRILLE, P_BT, (t - T_CAP3 - 0.5) / 0.7)
    elif t < T_CAP5:
        onde(d, P_ITEM[0], P_ITEM[1], (t - T_IT) / 0.4)
        p = glisse(P_BT, P_ITEM, (t - T_BT - 0.4) / 0.5)
    else:
        p = glisse(P_ITEM, P_GRILLE, (t - T_CAP5) / 0.5)
    fleche(d, p[0], p[1])
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    # Une petite feuille dont la première ligne, figée, est en jaune
    x, y = 330, 380 + dy
    d.rectangle((x + 12, y + 12, x + 432, y + 252), fill=mix(VERT_NUIT, PAPIER, 0.25))
    d.rectangle((x, y, x + 420, y + 240), fill=PAPIER)
    d.rectangle((x, y, x + 420, y + 60), fill=JAUNE)
    for i in range(1, 4):
        d.line((x, y + 60 * i, x + 420, y + 60 * i), fill=VERT_NUIT if i == 1 else TRAIT, width=6 if i == 1 else 3)
    for i in (1, 2):
        d.line((x + 140 * i, y, x + 140 * i, y + 240), fill=TRAIT, width=3)
    y = 700
    for l in ["Figer la ligne", "de titres"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    for i, note in enumerate(["Onglet Affichage, Figer les volets,", "Figer la ligne supérieure"]):
        w = d.textlength(note, font=F_NOTE)
        d.text(((W - w) / 2, y + 16 + i * 58), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1200 + int((1 - k2) * 40)
        d.text((90, yb), "Dans Google Sheets", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Menu Affichage, Figer,", "puis 1 ligne"]):
            d.text((120, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.8
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
# Les défilements sont rendus par une série de petits clics de molette.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.034 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("frappe", _D + T_DEF1 + 0.1 + k * 0.16) for k in range(6)]
        + [("pop", _D + T_CAP2), ("pop", _D + T_CAP3)]
        + [("frappe", _D + T_RET + 0.05 + k * 0.14) for k in range(4)]
        + [("clic", _D + T_BT), ("clic", _D + T_IT), ("carillon", _D + T_IT + 0.2), ("pop", _D + T_CAP4),
           ("pop", _D + T_CAP5)]
        + [("frappe", _D + T_DEF2 + 0.15 + k * 0.18) for k in range(8)]
        + [("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 0.4), (s_demo, 1.1), (s_demo, 1.9), (s_demo, 2.8),
             (s_demo, 3.8), (s_demo, 4.8), (s_demo, 5.1), (s_demo, 5.5), (s_demo, 6.0), (s_demo, 6.5),
             (s_demo, 7.0), (s_demo, 8.0), (s_demo, 9.4), (s_demo, 10.0), (s_demo, 12.0), (s_fin, 0.5), (s_fin, 3.0)]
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
