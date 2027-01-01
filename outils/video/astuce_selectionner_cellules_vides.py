"""Vidéo verticale « Sélectionner et remplir les cellules vides d'un coup » — Tableur Malin.

Usage : python3 astuce_selectionner_cellules_vides.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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
W_NUM, W_A, W_B, W_C = 70, 300, 220, 310
XS = [X0, X0 + W_NUM, X0 + W_NUM + W_A, X0 + W_NUM + W_A + W_B, X0 + W_NUM + W_A + W_B + W_C]
X_DROITE = XS[-1]
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 88          # tableau : ligne des lettres, puis sept lignes visibles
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


# ---------- données : un suivi de factures dont la colonne Statut a des cellules vides ----------
TITRES = ("Client", "Montant", "Statut")
LIGNES = [("Martin", "120 €", "Payé"), ("Bernard", "85 €", ""), ("Dubois", "240 €", "Payé"),
          ("Thomas", "60 €", ""), ("Robert", "310 €", ""), ("Petit", "95 €", "Payé")]
VIDES = [i + 2 for i, l in enumerate(LIGNES) if not l[2]]      # numéros de ligne des cellules vides : 3, 5, 6
SAISIE = "À relancer"
NL = len(LIGNES) + 1                                            # lignes 1 à 7
BAS = Y0 + RH * (NL + 1)
TEINTE = (214, 236, 224)                                        # cellules sélectionnées
SURVOL = (226, 240, 232)


def y_ligne(r):
    """r : numéro de ligne de la feuille, de 1 à NL."""
    return Y0 + RH * r


def tableau(d, sel, actif, n_saisie=0, rempli=0.0, eclat=0.0, curseur=False):
    """sel : lignes sélectionnées dans la colonne C. actif : ligne de la cellule active (colonne C).
    n_saisie : nombre de caractères tapés dans la cellule active. rempli : 0 ou 1, les cellules vides sont remplies.
    eclat : 0 → 1, surlignage jaune des cellules qui viennent d'être remplies."""
    X = XS
    d.rectangle((X0 + 14, Y0 + 14, X_DROITE + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, X_DROITE, BAS), fill=PAPIER)
    d.rectangle((X0, Y0, X_DROITE, Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, X[1], BAS), fill=ENTETE)
    for i, lettre in enumerate("ABC"):
        w = d.textlength(lettre, font=F_HEAD)
        d.text(((X[i + 1] + X[i + 2] - w) / 2, Y0 + 26), lettre, font=F_HEAD, fill=GRIS)
    d.rectangle((X[1], y_ligne(1), X[4], y_ligne(1) + RH), fill=mix(PAPIER, VERT, 0.14))
    for r in range(1, NL + 1):
        y = y_ligne(r)
        v = TITRES if r == 1 else LIGNES[r - 2]
        if r in sel and r != actif:
            d.rectangle((X[3], y, X[4], y + RH), fill=TEINTE)
        if r in VIDES and eclat > 0:
            d.rectangle((X[3], y, X[4], y + RH), fill=mix(TEINTE if r != actif else PAPIER, JAUNE, 0.75 * eclat))
        w = d.textlength(str(r), font=F_HEAD)
        d.text((X0 + (W_NUM - w) / 2, y + 26), str(r), font=F_HEAD, fill=GRIS)
        gras = r == 1
        f = F_CELL_B if gras else F_CELL
        c = VERT_NUIT if gras else ENCRE
        d.text((X[1] + 18, y + 18), v[0], font=f, fill=c)
        w = d.textlength(v[1], font=f)
        d.text((X[3] - 18 - w, y + 18), v[1], font=f, fill=c)
        statut = v[2]
        if r in VIDES:
            statut = SAISIE if rempli else (SAISIE[:n_saisie] if r == actif else "")
        d.text((X[3] + 18, y + 18), statut, font=F_CELL_B if r in VIDES else f, fill=VERT if r in VIDES else c)
        if curseur and r == actif and not rempli:
            w = d.textlength(statut, font=F_CELL_B)
            d.rectangle((X[3] + 22 + w, y + 16, X[3] + 26 + w, y + RH - 16), fill=ENCRE)
    for r in range(1, NL + 1):
        d.line((X0, y_ligne(r), X_DROITE, y_ligne(r)), fill=TRAIT, width=2)
    for x in X:
        d.line((x, Y0, x, BAS), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, X_DROITE, BAS), outline=VERT_NUIT, width=3)
    # contour de la sélection : un bloc par suite de lignes voisines
    blocs, courant = [], []
    for r in sorted(sel):
        if courant and r != courant[-1] + 1:
            blocs.append(courant)
            courant = []
        courant.append(r)
    if courant:
        blocs.append(courant)
    for b in blocs:
        d.rectangle((X[3], y_ligne(b[0]), X[4], y_ligne(b[-1]) + RH), outline=VERT, width=5)
    if actif:
        d.rectangle((X[3], y_ligne(actif), X[4], y_ligne(actif) + RH), outline=VERT, width=8)


# ---------- bouton du ruban, menu et boîte de dialogue ----------
BT = (X0 + 70, 716, X1 - 40, 800)                       # bouton « Rechercher et sélectionner »
ELEMENTS = ["Rechercher…", "Remplacer…", "Atteindre…", "Sélectionner les cellules…"]
H_EL = 78
MENU = (BT[0], BT[3], BT[2], BT[3] + 16 + H_EL * len(ELEMENTS))
P_BT = (BT[0] + 520, BT[1] + 44)
P_EL = (MENU[0] + 430, MENU[1] + 8 + H_EL * 3 + 42)
DLG = (X0 + 50, 780, X1 - 30, 1330)
OPTIONS = ["Constantes", "Formules", "Cellules vides"]
H_OPT = 86
Y_OPT = DLG[1] + 112
P_RADIO = (DLG[0] + 66, Y_OPT + H_OPT * 2 + 44)
OK = (DLG[2] - 250, DLG[3] - 118, DLG[2] - 40, DLG[3] - 36)
P_OK = (OK[0] + 120, OK[1] + 46)


def loupe(d, x, y, c):
    d.ellipse((x, y, x + 30, y + 30), outline=c, width=6)
    d.line((x + 26, y + 26, x + 42, y + 42), fill=c, width=7)


def bouton_ruban(d, k, survol=False, enfonce=False):
    """Bouton du ruban (onglet Accueil). k : apparition 0 → 1."""
    if k <= 0:
        return
    x1, y1, x2, y2 = BT
    dy = int((1 - k) * 20)
    d.rectangle((x1 + 10, y1 + 10 + dy, x2 + 10, y2 + 10 + dy), fill=JAUNE)
    d.rectangle((x1, y1 + dy, x2, y2 + dy), fill=JAUNE if enfonce else (SURVOL if survol else PAPIER), outline=ENCRE,
                width=5)
    loupe(d, x1 + 26, y1 + 22 + dy, VERT_NUIT)
    d.text((x1 + 88, y1 + 17 + dy), "Rechercher et sélectionner", font=F_MENU_B, fill=ENCRE)
    d.polygon([(x2 - 58, y1 + 34 + dy), (x2 - 30, y1 + 34 + dy), (x2 - 44, y1 + 52 + dy)], fill=ENCRE)


def menu(d, survol=-1):
    x1, y1, x2, y2 = MENU
    d.rectangle((x1 + 10, y1 + 10, x2 + 10, y2 + 10), fill=VERT_NUIT)
    d.rectangle(MENU, fill=PAPIER, outline=ENCRE, width=5)
    for i, e in enumerate(ELEMENTS):
        y = y1 + 8 + H_EL * i
        if i == survol:
            d.rectangle((x1 + 8, y + 2, x2 - 8, y + H_EL - 2), fill=mix(PAPIER, JAUNE, 0.8))
        d.text((x1 + 36, y + 14), e, font=F_MENU_B if i == survol else F_MENU, fill=ENCRE)


def dialogue(d, coche=False, survol_ok=False, enfonce=False):
    x1, y1, x2, y2 = DLG
    d.rectangle((x1 + 14, y1 + 14, x2 + 14, y2 + 14), fill=VERT_NUIT)
    d.rectangle(DLG, fill=PAPIER, outline=ENCRE, width=5)
    d.rectangle((x1, y1, x2, y1 + 84), fill=VERT_NUIT)
    d.text((x1 + 34, y1 + 17), "Sélectionner les cellules", font=F_MENU_B, fill=PAPIER)
    for i, o in enumerate(OPTIONS):
        y = Y_OPT + H_OPT * i
        choisi = coche and i == 2
        if choisi:
            d.rectangle((x1 + 18, y + 4, x2 - 18, y + H_OPT - 4), fill=mix(PAPIER, JAUNE, 0.7))
        cx, cy = x1 + 66, y + 43
        d.ellipse((cx - 19, cy - 19, cx + 19, cy + 19), fill=PAPIER, outline=ENCRE, width=4)
        if choisi:
            d.ellipse((cx - 9, cy - 9, cx + 9, cy + 9), fill=VERT)
        d.text((x1 + 112, y + 17), o, font=F_MENU_B if choisi else F_MENU, fill=ENCRE)
    d.rectangle((OK[0] + 8, OK[1] + 8, OK[2] + 8, OK[3] + 8), fill=JAUNE)
    d.rectangle(OK, fill=JAUNE if enfonce else (SURVOL if survol_ok else PAPIER), outline=ENCRE, width=5)
    w = d.textlength("OK", font=F_MENU_B)
    d.text(((OK[0] + OK[2] - w) / 2, OK[1] + 16), "OK", font=F_MENU_B, fill=ENCRE)


# ---------- scènes : chacune renvoie une image pour l'instant t (secondes) ----------

ACCROCHE = ["Des cellules", "vides", "partout ?"]
SOUS_ACCROCHE = "Remplissez-les d'un coup"


def s_accroche(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)
    barre_formule(d, "A1", "=ASTUCE(AUJOURDHUI())", y=470, x1=70, x2=1010)
    boite(d, (70, 590, 1010, 1060), ombre=JAUNE, decal=16, poignee=True)
    reste = int(max(0, t - 0.15) / 0.036)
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
    if t > 1.6:
        k = ease((t - 1.6) / 0.3)
        dy = int((1 - k) * 40)
        x1, y1 = 70, 1160 + dy
        x2, y2 = x1 + 80 + int(d.textlength(SOUS_ACCROCHE, font=F_SUB)), y1 + 130
        d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=mix(PAPIER, JAUNE, k))
        d.rectangle((x1, y1, x2, y2), fill=mix(PAPIER, VERT_NUIT, k))
        d.text((x1 + 40, y1 + 30), SOUS_ACCROCHE, font=F_SUB, fill=mix(VERT_NUIT, PAPIER, k))
    return im


# Repères de la démonstration
T_CAP2, T_BT = 1.9, 2.8             # « Rechercher et sélectionner » : clic sur le bouton, le menu s'ouvre
T_EL = 3.8                          # clic sur « Sélectionner les cellules… » : la boîte s'ouvre
T_CAP3, T_RADIO, T_OK = 4.0, 4.9, 5.8   # « Cochez Cellules vides », clic sur l'option, clic sur OK
T_FERME = T_OK + 0.2                # la boîte se ferme : seules les cellules vides restent sélectionnées
T_CAP4 = 6.5                        # « Tapez le texte »
T_TAPE, PAS = 7.1, 0.12             # frappe de « À relancer »
T_CAP5, T_CE = 8.6, 9.5             # « Validez avec Ctrl + Entrée »
T_CAP6 = 10.6                       # « Tout est rempli d'un coup ! »
D_DEMO = 12.8
P_DEPART = (760, 1440)
P_REPOS = (640, 1436)


def entre(a, b, k):
    k = ease(k)
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Des cellules", "vides à remplir ?"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Rechercher et", "sélectionner"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Cochez", "Cellules vides"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Tapez le texte", "une seule fois"], ease((t - T_CAP4) / 0.3))
    elif t < T_CAP6:
        legende(d, ["Validez avec"], ease((t - T_CAP5) / 0.3), ["Ctrl", "Entrée"],
                1.0 if T_CE <= t < T_CE + 0.25 else 0.0)
    else:
        legende(d, ["Tout est rempli", "d'un coup !"], ease((t - T_CAP6) / 0.3))

    n = max(0, min(len(SAISIE), int((t - T_TAPE) / PAS) + 1)) if t >= T_TAPE else 0
    rempli = t >= T_CE
    if t < T_FERME:
        sel, actif, ref, contenu = set(range(2, NL + 1)), 2, "C2", LIGNES[0][2]
    else:
        sel, actif, ref = set(VIDES), VIDES[0], f"C{VIDES[0]}"
        contenu = SAISIE if rempli else SAISIE[:n]
    eclat = 0.0
    if rempli:
        eclat = ease((t - T_CE) / 0.15) * (1 - 0.6 * ease((t - T_CE - 1.3) / 0.5))
    barre_formule(d, ref, contenu, curseur=0 < n and not rempli)
    tableau(d, sel, actif, n, rempli, eclat, curseur=n > 0)

    # bouton du ruban, menu, boîte de dialogue
    if T_CAP2 <= t < T_EL + 0.2:
        bouton_ruban(d, ease((t - T_CAP2) / 0.3), survol=t > T_BT - 0.25, enfonce=T_BT <= t < T_BT + 0.2 or t >= T_BT)
        if t >= T_BT + 0.1:
            menu(d, survol=3 if t > T_EL - 0.45 else -1)
    elif T_EL + 0.2 <= t < T_FERME:
        dialogue(d, coche=t >= T_RADIO, survol_ok=t > T_OK - 0.3, enfonce=t >= T_OK)

    # pointeur de souris
    if t < 0.3:
        p = P_DEPART
    elif t < T_CAP2:
        p = entre(P_DEPART, P_REPOS, (t - 0.3) / 0.8)
    elif t < T_BT:
        p = entre(P_REPOS, P_BT, (t - T_CAP2 - 0.15) / (T_BT - T_CAP2 - 0.25))
    elif t < T_EL:
        p = entre(P_BT, P_EL, (t - T_BT - 0.25) / (T_EL - T_BT - 0.4))
    elif t < T_RADIO:
        p = entre(P_EL, P_RADIO, (t - T_EL - 0.35) / (T_RADIO - T_EL - 0.5))
    elif t < T_OK:
        p = entre(P_RADIO, P_OK, (t - T_RADIO - 0.2) / (T_OK - T_RADIO - 0.35))
    else:
        p = entre(P_OK, P_REPOS, (t - T_FERME) / 0.6)
    for pt, tc in ((P_BT, T_BT), (P_EL, T_EL), (P_RADIO, T_RADIO), (P_OK, T_OK)):
        onde(d, pt[0], pt[1], (t - tc) / 0.4)
    fleche(d, int(p[0]), int(p[1]))
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    lib = "Cellules vides"
    w = d.textlength(lib, font=F_SUB)
    bx = (X0 + X1 - w) / 2 - 44
    d.rectangle((bx + 12, 452 + dy, bx + w + 100, 592 + dy), fill=JAUNE)
    d.rectangle((bx, 440 + dy, bx + w + 88, 580 + dy), fill=PAPIER, outline=ENCRE, width=5)
    d.text((bx + 44, 474 + dy), lib, font=F_SUB, fill=ENCRE)
    y = 700
    for l in ["Tapez le texte,", "Ctrl + Entrée"]:
        w = d.textlength(l, font=F_FIN)
        d.text(((X0 + X1 - w) / 2, y), l, font=F_FIN, fill=mix(VERT_NUIT, PAPIER, k))
        y += 112
    note = "Accueil › Rechercher et sélectionner"
    w = d.textlength(note, font=F_NOTE)
    d.text(((X0 + X1 - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1170 + int((1 - k2) * 40)
        d.text((70, yb), "Et dans Google Sheets ?", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((82, yb + 82, 962, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((70, yb + 70, 950, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Pas de commande équivalente :", "sélectionnez les vides avec Ctrl + clic."]):
            d.text((100, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.9
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo).
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.036 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.6)]
        + [("pop", _D), ("pop", _D + T_CAP2), ("clic", _D + T_BT), ("clic", _D + T_EL), ("pop", _D + T_CAP3),
           ("clic", _D + T_RADIO), ("clic", _D + T_OK), ("pop", _D + T_FERME), ("pop", _D + T_CAP4)]
        + [("frappe", _D + T_TAPE + i * PAS) for i in range(len(SAISIE))]
        + [("pop", _D + T_CAP5), ("touche", _D + T_CE), ("carillon", _D + T_CE + 0.05), ("pop", _D + T_CAP6),
           ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.6), (s_demo, 1.2), (s_demo, 2.5), (s_demo, 3.0), (s_demo, 3.7),
             (s_demo, 4.5), (s_demo, 5.2), (s_demo, 5.9), (s_demo, 6.3), (s_demo, 7.0), (s_demo, 7.8),
             (s_demo, 8.5), (s_demo, 9.2), (s_demo, 9.6), (s_demo, 10.4), (s_demo, 12.0), (s_fin, 0.5), (s_fin, 3.0)]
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
