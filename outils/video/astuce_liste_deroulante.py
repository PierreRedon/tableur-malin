"""Vidéo verticale « Liste déroulante » — Tableur Malin.

Usage : python3 astuce_liste_deroulante.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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
F_MONO_S = mono(34, True)

# Tableau : un suivi de factures dont la colonne Statut doit proposer trois choix, toujours écrits pareil.
TITRES = ("Client", "Montant", "Statut")
LIGNES = [("Martin", 420), ("Bernard", 185), ("Petit", 760), ("Durand", 95)]
CHOIX = ["Payé", "En attente", "En retard"]
SOURCE = "Payé;En attente;En retard"
NL = len(LIGNES)

X0, X1 = 60, 960          # largeur utile (les boutons des applis recouvrent le bord droit)
COLS = [72, 270, 210, 280]   # le tableau s'arrête à x = 892 : la flèche de liste tient à droite de la cellule
XS = [X0]
for c in COLS:
    XS.append(XS[-1] + c)
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 72          # tableau : lettres, titres, quatre lignes
BAS = Y0 + RH * (NL + 2)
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


def y_ligne(r):
    """Haut de la ligne r de la feuille (1 = titres)."""
    return Y0 + RH * r


def tableau(d, statuts, sel=0, active=None, k_flash=None):
    """statuts : texte de C2 à C5. sel : nombre de cellules de la colonne C sélectionnées depuis C2.
    active : numéro de ligne de la cellule active de la colonne C. k_flash : {ligne: intensité}."""
    k_flash = k_flash or {}
    d.rectangle((X0 + 14, Y0 + 14, XS[-1] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[-1], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[-1], Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, XS[1], BAS), fill=ENTETE)
    for i, lettre in enumerate("ABC"):
        w = d.textlength(lettre, font=F_HEAD)
        d.text(((XS[i + 1] + XS[i + 2] - w) / 2, Y0 + 20), lettre, font=F_HEAD, fill=GRIS)
    if sel > 1:
        d.rectangle((XS[3], y_ligne(3), XS[4], y_ligne(1 + sel)), fill=SURVOL)
    for r in range(1, NL + 2):
        y = y_ligne(r)
        if r in k_flash and k_flash[r] > 0:
            d.rectangle((XS[3], y, XS[4], y + RH), fill=mix(PAPIER, ECLAT, k_flash[r]))
        w = d.textlength(str(r), font=F_HEAD)
        d.text(((X0 + XS[1] - w) / 2, y + 20), str(r), font=F_HEAD, fill=GRIS)
        if r == 1:
            vals, police = TITRES, F_CELL_B
        else:
            vals, police = (LIGNES[r - 2][0], str(LIGNES[r - 2][1]), statuts[r - 2]), F_CELL
        d.text((XS[1] + 18, y + 14), vals[0], font=police, fill=ENCRE)
        if r == 1:
            d.text((XS[2] + 18, y + 14), vals[1], font=police, fill=ENCRE)
        else:
            d.text((XS[3] - 22 - d.textlength(vals[1], font=police), y + 14), vals[1], font=police, fill=ENCRE)
        d.text((XS[3] + 18, y + 14), vals[2], font=police, fill=ENCRE)
    for x in XS:
        d.line((x, Y0, x, BAS), fill=TRAIT, width=2)
    for r in range(1, NL + 2):
        d.line((X0, y_ligne(r), XS[-1], y_ligne(r)), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, XS[-1], BAS), outline=VERT_NUIT, width=3)
    if sel > 0:
        d.rectangle((XS[3], y_ligne(2), XS[4], y_ligne(2 + sel)), outline=VERT, width=7)
    elif active:
        d.rectangle((XS[3], y_ligne(active), XS[4], y_ligne(active + 1)), outline=VERT, width=7)


# Flèche de liste : petit bouton à droite de la cellule active, comme dans Excel.
def bouton_liste(d, r, enfonce=False):
    x, y = XS[4] + 4, y_ligne(r) + 8
    d.rectangle((x + 6, y + 6, x + 62, y + 62), fill=VERT_NUIT)
    d.rectangle((x, y, x + 56, y + 56), fill=JAUNE if enfonce else PAPIER, outline=VERT_NUIT, width=5)
    d.polygon([(x + 14, y + 22), (x + 42, y + 22), (x + 28, y + 40)], fill=VERT_NUIT)


def p_bouton_liste(r):
    return (XS[4] + 30, y_ligne(r) + 40)


ITEM_H = 62


def liste_ouverte(d, r, k, survol=None, clic=False):
    """Liste des choix déroulée sous la cellule de la ligne r."""
    x1, x2, y = XS[3], XS[4] + 60, y_ligne(r + 1) + 4
    h = int(ITEM_H * len(CHOIX) * k)
    d.rectangle((x1 + 10, y + 10, x2 + 10, y + h + 10), fill=JAUNE)
    d.rectangle((x1, y, x2, y + h), fill=PAPIER, outline=VERT_NUIT, width=4)
    if k >= 1:
        for i, texte in enumerate(CHOIX):
            yi = y + i * ITEM_H
            actif = survol == i
            if actif:
                d.rectangle((x1 + 4, yi + 4, x2 - 4, yi + ITEM_H - 4), fill=JAUNE if clic else VERT_NUIT)
            couleur = (VERT_NUIT if clic else PAPIER) if actif else ENCRE
            d.text((x1 + 22, yi + 9), texte, font=F_CELL_B if actif else F_CELL, fill=couleur)


def p_choix(r, i):
    return (XS[3] + 262, y_ligne(r + 1) + 4 + i * ITEM_H + 34)


# Zone sous le tableau : le bouton « Validation des données » de l'onglet Données, puis la boîte de dialogue.
ZX, ZY = X0, BAS + 96
BT = (ZX, ZY, ZX + 470, ZY + 104)
P_BT = (BT[0] + 330, BT[1] + 66)


def ruban(d, survol_bt=False, enfonce=False):
    d.text((ZX, ZY - 52), "Onglet Données :", font=F_MENU, fill=GRIS)
    x1, y1, x2, y2 = BT
    dec = 4 if enfonce else 12
    d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=VERT_NUIT)
    b = (x1 + 12 - dec, y1 + 12 - dec, x2 + 12 - dec, y2 + 12 - dec)
    d.rectangle(b, fill=JAUNE if enfonce else (SURVOL if survol_bt else PAPIER), outline=VERT_NUIT, width=6)
    # pictogramme : une cellule cochée
    gx, gy = b[0] + 24, b[1] + 26
    d.rectangle((gx, gy, gx + 60, gy + 50), fill=PAPIER, outline=VERT_NUIT, width=4)
    d.line([(gx + 14, gy + 26), (gx + 26, gy + 38), (gx + 46, gy + 12)], fill=VERT, width=7)
    d.text((b[0] + 102, b[1] + 16), "Validation", font=F_MENU_B, fill=VERT_NUIT)
    d.text((b[0] + 102, b[1] + 52), "des données", font=F_MENU_B, fill=VERT_NUIT)


# Boîte de dialogue simplifiée : champ Autoriser, champ Source, bouton OK.
DX1, DY1, DX2, DY2 = X0, BAS + 50, X1 - 14, BAS + 330
CH_X = DX1 + 240
AUT = (CH_X, DY1 + 84, CH_X + 300, DY1 + 150)
SRC = (CH_X, DY1 + 174, DX2 - 28, DY1 + 240)
OK = (DX2 - 190, DY1 + 82, DX2 - 28, DY1 + 152)
P_AUT = (AUT[0] + 250, AUT[1] + 40)
P_SRC = (SRC[0] + 566, SRC[1] + 40)
P_OK = (OK[0] + 80, OK[1] + 44)


def dialogue(d, k, autoriser="Tout", k_aut=0.0, source="", curseur=False, src_actif=False, ok_enfonce=False):
    dy = int((1 - k) * 30)
    x1, y1, x2, y2 = DX1, DY1 + dy, DX2, DY2 + dy
    d.rectangle((x1 + 14, y1 + 14, x2 + 14, y2 + 14), fill=mix(PAPIER, JAUNE, k))
    d.rectangle((x1, y1, x2, y2), fill=PAPIER, outline=VERT_NUIT, width=5)
    d.rectangle((x1, y1, x2, y1 + 62), fill=VERT_NUIT)
    d.text((x1 + 24, y1 + 11), "Validation des données", font=F_MENU_B, fill=PAPIER)
    d.text((x1 + 28, AUT[1] + dy + 12), "Autoriser :", font=F_MENU_B, fill=VERT_NUIT)
    a = (AUT[0], AUT[1] + dy, AUT[2], AUT[3] + dy)
    d.rectangle(a, fill=mix(PAPIER, ECLAT, k_aut), outline=VERT if autoriser == "Liste" else TRAIT,
                width=5 if autoriser == "Liste" else 3)
    d.text((a[0] + 18, a[1] + 12), autoriser, font=F_MENU_B if autoriser == "Liste" else F_MENU, fill=ENCRE)
    xf, yf = a[2] - 34, a[1] + 26
    d.polygon([(xf - 12, yf), (xf + 12, yf), (xf, yf + 16)], fill=GRIS)
    d.text((x1 + 28, SRC[1] + dy + 12), "Source :", font=F_MENU_B, fill=VERT_NUIT)
    s = (SRC[0], SRC[1] + dy, SRC[2], SRC[3] + dy)
    d.rectangle(s, fill=PAPIER, outline=VERT if src_actif else TRAIT, width=5 if src_actif else 3)
    d.text((s[0] + 18, s[1] + 10), source, font=F_MONO_S, fill=ENCRE)
    if curseur:
        w = d.textlength(source, font=F_MONO_S)
        d.rectangle((s[0] + 22 + w, s[1] + 12, s[0] + 26 + w, s[1] + 54), fill=ENCRE)
    o = (OK[0], OK[1] + dy, OK[2], OK[3] + dy)
    dec = 3 if ok_enfonce else 9
    d.rectangle((o[0] + 9, o[1] + 9, o[2] + 9, o[3] + 9), fill=VERT_NUIT)
    ob = (o[0] + 9 - dec, o[1] + 9 - dec, o[2] + 9 - dec, o[3] + 9 - dec)
    d.rectangle(ob, fill=JAUNE if ok_enfonce else VERT, outline=VERT_NUIT, width=5)
    w = d.textlength("OK", font=F_MENU_B)
    d.text(((ob[0] + ob[2] - w) / 2, ob[1] + 14), "OK", font=F_MENU_B, fill=VERT_NUIT if ok_enfonce else PAPIER)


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

ACCROCHE = ["Payé, payée,", "paye, OK...", "Quel bazar !"]
SOUS = "Créez une liste déroulante"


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
T_SEL, D_SEL = 0.5, 0.8                        # glisser de C2 à C5
T_CAP2 = 1.7                                   # onglet Données, Validation des données
T_BT = 2.9                                     # clic sur le bouton : la boîte s'ouvre
T_CAP3 = 3.3                                   # Autoriser : Liste
T_AUT = 4.2                                    # clic sur le champ Autoriser : il passe à Liste
T_CAP4 = 4.9                                   # Source : les choix séparés par des points-virgules
T_SRC, PAS = 5.3, 0.065                        # frappe de la source
T_FIN_SRC = T_SRC + len(SOURCE) * PAS
T_OK = 7.5                                     # clic sur OK
T_CAP5 = 7.9                                   # la flèche apparaît
T_FL = 9.0                                     # clic sur la flèche : la liste se déroule
T_SURV, T_CH = 9.5, 10.1                       # survol puis clic sur « Payé »
T_CAP6 = T_CH + 0.3
T_AUTRES = [(3, 11.1, "En attente"), (4, 11.6, "En retard"), (5, 12.1, "Payé")]
D_DEMO = 13.4

P_DEPART = (760, 1440)
P_C2 = (XS[3] + 120, y_ligne(2) + 36)
P_C5 = (XS[3] + 150, y_ligne(5) + 40)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Sélectionnez", "les cellules"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Onglet Données,", "Validation"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Autoriser :", "Liste"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Source : vos choix", "séparés par ;"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Une flèche", "apparaît : cliquez"], ease((t - T_CAP5) / 0.3))
    else:
        legende(d, ["Plus de fautes", "de frappe !"], ease((t - T_CAP6) / 0.3))

    # État de la feuille
    statuts = ["", "", "", ""]
    flash = {}
    if t >= T_CH:
        statuts[0] = "Payé"
        flash[2] = 1 - ease((t - T_CH) / 1.0)
    active = 2
    for r, ti, v in T_AUTRES:
        if t >= ti:
            statuts[r - 2] = v
            flash[r] = 1 - ease((t - ti) / 0.8)
            active = r
    if t < T_SEL:
        sel = 1 if t > 0.3 else 0
    elif t < T_OK + 0.25:
        sel = 1 + int(round(3 * ease((t - T_SEL) / D_SEL)))
    else:
        sel = 0
    barre_formule(d, "C%d" % active, statuts[active - 2])
    tableau(d, statuts, sel=sel, active=active if t >= T_OK + 0.25 else None, k_flash=flash)
    if t >= T_OK + 0.25:
        bouton_liste(d, active, enfonce=(T_FL <= t < T_FL + 0.25))

    # Ruban ou boîte de dialogue
    boite_ouverte = T_BT + 0.15 <= t < T_OK + 0.25
    if boite_ouverte:
        n = int(max(0, t - T_SRC) / PAS) if t >= T_SRC else 0
        dialogue(d, ease((t - T_BT - 0.15) / 0.2), autoriser="Liste" if t >= T_AUT else "Tout",
                 k_aut=1 - ease((t - T_AUT) / 0.9) if t >= T_AUT else 0.0,
                 source=SOURCE[:n], curseur=(T_CAP4 <= t < T_OK and int(t * 4) % 2 == 0) or T_SRC <= t < T_FIN_SRC,
                 src_actif=t >= T_CAP4, ok_enfonce=t >= T_OK)
    else:
        ruban(d, survol_bt=(T_BT - 0.5 <= t < T_BT), enfonce=(T_BT <= t < T_BT + 0.15))

    # Liste déroulée sous C2
    if T_FL <= t < T_CH + 0.25:
        liste_ouverte(d, 2, ease((t - T_FL) / 0.18), survol=0 if t >= T_SURV else None, clic=t >= T_CH)

    # Pointeur
    pf, pc = p_bouton_liste(2), p_choix(2, 0)
    if t < T_SEL:
        p = glisse(P_DEPART, P_C2, t / 0.4)
    elif t < T_CAP2:
        p = glisse(P_C2, P_C5, (t - T_SEL) / D_SEL)
    elif t < T_BT + 0.5:
        onde(d, P_BT[0], P_BT[1], (t - T_BT) / 0.4)
        p = glisse(P_C5, P_BT, (t - T_CAP2 - 0.4) / 0.6)
    elif t < T_AUT + 0.5:
        onde(d, P_AUT[0], P_AUT[1], (t - T_AUT) / 0.4)
        p = glisse(P_BT, P_AUT, (t - T_BT - 0.5) / 0.6)
    elif t < T_FIN_SRC + 0.1:
        p = glisse(P_AUT, P_SRC, (t - T_AUT - 0.5) / 0.4)
    elif t < T_OK + 0.5:
        onde(d, P_OK[0], P_OK[1], (t - T_OK) / 0.4)
        p = glisse(P_SRC, P_OK, (t - T_FIN_SRC - 0.1) / 0.4)
    elif t < T_FL + 0.4:
        onde(d, pf[0], pf[1], (t - T_FL) / 0.4)
        p = glisse(P_OK, pf, (t - T_CAP5 - 0.3) / 0.6)
    elif t < T_CAP6 + 0.3:
        onde(d, pc[0], pc[1], (t - T_CH) / 0.4)
        p = glisse(pf, pc, (t - T_FL - 0.4) / 0.4)
    else:
        p = glisse(pc, (820, 1330), (t - T_CAP6 - 0.3) / 0.5)
    fleche(d, p[0], p[1])
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    # Une cellule avec sa flèche, et la liste déroulée dessous
    x, y = 300, 330 + dy
    d.rectangle((x + 12, y + 12, x + 492, y + 82), fill=mix(VERT_NUIT, PAPIER, 0.25))
    d.rectangle((x, y, x + 400, y + 70), fill=PAPIER, outline=VERT, width=7)
    d.rectangle((x + 410, y, x + 480, y + 70), fill=JAUNE)
    d.polygon([(x + 427, y + 26), (x + 463, y + 26), (x + 445, y + 48)], fill=VERT_NUIT)
    d.rectangle((x, y + 84, x + 480, y + 264), fill=PAPIER)
    d.rectangle((x, y + 84, x + 480, y + 144), fill=JAUNE)
    for i in range(3):
        d.rectangle((x + 24, y + 106 + 60 * i, x + 250 - 40 * i, y + 122 + 60 * i), fill=VERT_NUIT if i == 0 else TRAIT)
    y = 700
    for l in ["Liste", "déroulante"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    for i, note in enumerate(["Données, Validation des données,", "Autoriser : Liste"]):
        w = d.textlength(note, font=F_NOTE)
        d.text(((W - w) / 2, y + 16 + i * 58), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1200 + int((1 - k2) * 40)
        d.text((90, yb), "Dans Google Sheets", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Menu Insertion,", "puis Menu déroulant"]):
            d.text((120, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.8
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.034 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("clic", _D + T_SEL), ("pop", _D + T_CAP2), ("clic", _D + T_BT), ("pop", _D + T_CAP3),
           ("clic", _D + T_AUT), ("pop", _D + T_CAP4)]
        + [("frappe", _D + T_SRC + k * PAS * 2) for k in range(len(SOURCE) // 2)]
        + [("clic", _D + T_OK), ("pop", _D + T_CAP5), ("clic", _D + T_FL), ("clic", _D + T_CH),
           ("carillon", _D + T_CH + 0.1)]
        + [("touche", _D + ti) for _, ti, _ in T_AUTRES]
        + [("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 0.4), (s_demo, 1.4), (s_demo, 2.5), (s_demo, 3.0),
             (s_demo, 3.8), (s_demo, 4.5), (s_demo, 5.2), (s_demo, 6.2), (s_demo, 7.2), (s_demo, 7.6),
             (s_demo, 8.6), (s_demo, 9.3), (s_demo, 9.8), (s_demo, 10.2), (s_demo, 10.9), (s_demo, 11.7),
             (s_demo, 13.0), (s_fin, 0.5), (s_fin, 3.0)]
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
