"""Vidéo verticale « Zoom sur la sélection : le tableau en plein écran » — Tableur Malin.

Usage : python3 astuce_zoom_sur_la_selection.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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



# ---------- données : un petit tableau perdu dans une grande feuille, que l'on agrandit d'un clic ----------
LIGNES = [("Produit", "Prix", "Stock"), ("Stylo", "1,20 €", "48"), ("Cahier", "2,90 €", "31"),
          ("Classeur", "4,50 €", "12"), ("Agenda", "7,90 €", "9")]
NV, NC = len(LIGNES), 3
VX0, VY0, VW, VH = X0, 790, 900, 630      # fenêtre de la feuille
H_ETAT = 64                               # barre d'état (curseur de zoom) sous la feuille
WN1, CW1, RH1 = 40, 120, 40               # tailles à 100 % : colonne des numéros, colonne, ligne
S_MAX = 2.25                              # zoom pour que A1:C5 remplisse la fenêtre
SEL = mix(PAPIER, VERT, 0.16)
SEL_TETE = mix(PAPIER, VERT, 0.45)
_POLICES = {}


def police(taille, graisse):
    cle = (int(taille), graisse)
    if cle not in _POLICES:
        _POLICES[cle] = titre(cle[0], graisse)
    return _POLICES[cle]


def vue(s, sel):
    """Image de la feuille au zoom s (1 = 100 %). sel : 0 → 1, étendue de la sélection de A1 vers C5."""
    im = Image.new("RGB", (VW, VH), PAPIER)
    d = ImageDraw.Draw(im)
    wn, cw, rh = WN1 * s, CW1 * s, RH1 * s
    f_tete, f_cell, f_gras = police(15 * s, 600), police(18 * s, 500), police(18 * s, 750)
    nc_sel = 1 + int(round((NC - 1) * sel)) if sel > 0 else 0
    nl_sel = 1 + int(round((NV - 1) * sel)) if sel > 0 else 0
    d.rectangle((0, 0, VW, rh), fill=ENTETE)
    d.rectangle((0, 0, wn, VH), fill=ENTETE)
    if sel > 0:
        d.rectangle((wn, 0, wn + cw * nc_sel, rh), fill=SEL_TETE)
        d.rectangle((0, rh, wn, rh + rh * nl_sel), fill=SEL_TETE)
    d.rectangle((wn, rh, wn + cw * NC, 2 * rh), fill=mix(PAPIER, VERT, 0.14))
    if sel > 0:
        d.rectangle((wn, rh, wn + cw * nc_sel, rh + rh * nl_sel), fill=SEL)
        d.rectangle((wn, rh, wn + cw, 2 * rh), fill=PAPIER)          # cellule de départ, restée blanche
    # lettres et numéros
    c = 0
    while wn + c * cw < VW:
        lettre = "ABCDEFGHIJ"[c]
        w = d.textlength(lettre, font=f_tete)
        d.text((wn + c * cw + (cw - w) / 2, (rh - f_tete.size) / 2 - 2 * s), lettre, font=f_tete,
               fill=VERT_NUIT if c < nc_sel else GRIS)
        c += 1
    r = 1
    while r * rh < VH:
        w = d.textlength(str(r), font=f_tete)
        d.text(((wn - w) / 2, r * rh + (rh - f_tete.size) / 2 - 2 * s), str(r), font=f_tete,
               fill=VERT_NUIT if r <= nl_sel else GRIS)
        r += 1
    # contenu
    for i, ligne in enumerate(LIGNES):
        y = rh * (i + 1) + (rh - f_cell.size) / 2 - 3 * s
        for j, v in enumerate(ligne):
            f = f_gras if i == 0 else f_cell
            w = d.textlength(v, font=f)
            x = wn + j * cw + (8 * s if (j == 0 or i == 0) else cw - 8 * s - w)
            d.text((x, y), v, font=f, fill=VERT_NUIT if i == 0 else ENCRE)
    # quadrillage
    x = wn
    while x < VW:
        d.line((x, 0, x, VH), fill=TRAIT, width=2)
        x += cw
    y = rh
    while y < VH:
        d.line((0, y, VW, y), fill=TRAIT, width=2)
        y += rh
    ep = max(5, int(3.2 * s))
    if sel > 0:
        d.rectangle((wn, rh, wn + cw * nc_sel, rh + rh * nl_sel), outline=VERT, width=ep)
    else:
        d.rectangle((wn, rh, wn + cw, 2 * rh), outline=VERT, width=ep)
    return im


def feuille(im, d, s, sel):
    bas = VY0 + VH + H_ETAT
    d.rectangle((VX0 + 14, VY0 + 14, VX0 + VW + 14, bas + 14), fill=VERT_NUIT)
    im.paste(vue(s, sel), (VX0, VY0))
    # barre d'état : curseur de zoom et pourcentage
    d.rectangle((VX0, VY0 + VH, VX0 + VW, bas), fill=ENTETE)
    d.line((VX0, VY0 + VH, VX0 + VW, VY0 + VH), fill=TRAIT, width=3)
    yc = VY0 + VH + H_ETAT // 2
    pct = f"{int(round(100 * s / 5.0)) * 5} %"
    w = d.textlength(pct, font=F_HEAD)
    d.text((VX0 + VW - 24 - w, yc - 20), pct, font=F_HEAD, fill=VERT_NUIT)
    xa, xb = VX0 + 440, VX0 + 720
    d.text((xa - 34, yc - 22), "–", font=F_HEAD, fill=GRIS)
    d.text((xb + 14, yc - 20), "+", font=F_HEAD, fill=GRIS)
    d.line((xa, yc, xb, yc), fill=GRIS, width=4)
    xk = xa + (xb - xa) * (0.25 + 0.5 * (s - 1) / (S_MAX - 1))
    d.rectangle((xk - 7, yc - 16, xk + 7, yc + 16), fill=VERT, outline=PAPIER, width=2)
    d.rectangle((VX0, VY0, VX0 + VW, bas), outline=VERT_NUIT, width=3)


# ruban simplifié : onglet Affichage et les trois boutons du groupe Zoom
Y_RUB, H_RUB = 590, 160
ONGLETS = ["Accueil", "Insertion", "Données", "Affichage"]
BOUTONS = ["Zoom", "100 %", "Zoom sur la sélection"]


def _boites_boutons():
    d = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    x, res = X0 + 20, []
    for b in BOUTONS:
        w = int(d.textlength(b, font=F_MENU_B)) + 48
        res.append((x, Y_RUB + 70, x + w, Y_RUB + 144))
        x += w + 18
    return res


B_BOUTONS = _boites_boutons()


def ruban(d, actif=None):
    """actif : indice du bouton survolé ou cliqué (fond jaune)."""
    d.rectangle((X0, Y_RUB, X1, Y_RUB + H_RUB), fill=PAPIER, outline=TRAIT, width=3)
    x = X0 + 24
    for o in ONGLETS:
        ici = o == "Affichage"
        f = police(30, 800) if ici else F_HEAD
        d.text((x, Y_RUB + 12), o, font=f, fill=VERT_NUIT if ici else GRIS)
        w = d.textlength(o, font=f)
        if ici:
            d.rectangle((x, Y_RUB + 52, x + w, Y_RUB + 58), fill=VERT)
        x += w + 44
    for i, (b, bx) in enumerate(zip(BOUTONS, B_BOUTONS)):
        d.rectangle(bx, fill=JAUNE if i == actif else ENTETE, outline=VERT_NUIT if i == actif else TRAIT, width=3)
        d.text((bx[0] + 24, bx[1] + 12), b, font=F_MENU_B if i == actif else F_MENU, fill=ENCRE)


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

ACCROCHE = ["Un tableau", "trop petit", "à l'écran ?"]
SOUS_ACCROCHE = "Zoomez pile dessus"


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
T_S0, T_S1 = 1.0, 2.0       # sélection de A1 à C5 en faisant glisser
T_CAP2 = 2.5                # « Affichage : Zoom sur la sélection »
T_Z = 4.0                   # clic sur Zoom sur la sélection
T_CAP3 = 5.0                # « Le tableau remplit l'écran »
T_CAP4 = 7.4                # « Pour revenir : bouton 100 % »
T_100 = 9.0                 # clic sur 100 %
D_DEMO = 11.2
D_ZOOM = 0.6
P_DEPART = (700, 1300)
P_A1 = (VX0 + WN1 + CW1 // 2, VY0 + RH1 + RH1 // 2)
P_C5 = (VX0 + WN1 + CW1 * 2 + 80, VY0 + RH1 * NV + 24)
P_BZ = ((B_BOUTONS[2][0] + B_BOUTONS[2][2]) // 2 + 60, B_BOUTONS[2][1] + 44)
P_B100 = ((B_BOUTONS[1][0] + B_BOUTONS[1][2]) // 2 + 20, B_BOUTONS[1][1] + 44)
P_REPOS = (830, 1350)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)
    if t < T_CAP2:
        legende(d, ["Sélectionnez", "votre tableau"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Affichage : Zoom", "sur la sélection"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Le tableau", "remplit l'écran"], ease((t - T_CAP3) / 0.3))
    else:
        legende(d, ["Pour revenir :", "bouton 100 %"], ease((t - T_CAP4) / 0.3))
    if t < T_Z + 0.05:
        s = 1.0
    elif t < T_100 + 0.05:
        s = 1 + (S_MAX - 1) * ease((t - T_Z - 0.05) / D_ZOOM)
    else:
        s = S_MAX - (S_MAX - 1) * ease((t - T_100 - 0.05) / D_ZOOM)
    sel = 0.0 if t < T_S0 else max(0.01, min(1.0, (t - T_S0) / (T_S1 - T_S0)))
    actif = None
    if T_CAP2 + 1.0 < t < T_Z + 0.45:
        actif = 2
    elif T_CAP4 + 1.1 < t < T_100 + 0.45:
        actif = 1
    ruban(d, actif)
    feuille(im, d, s, sel)
    # pointeur
    if t < T_S0:
        p = glisse(P_DEPART, P_A1, (t - 0.2) / 0.7)
    elif t < T_CAP2 + 0.1:
        k = min(1.0, (t - T_S0) / (T_S1 - T_S0))
        p = (P_A1[0] + (P_C5[0] - P_A1[0]) * k, P_A1[1] + (P_C5[1] - P_A1[1]) * k)
    elif t < T_Z + 0.7:
        p = glisse(P_C5, P_BZ, (t - T_CAP2 - 0.1) / 0.9)
    elif t < T_CAP4 + 0.2:
        p = glisse(P_BZ, P_REPOS, (t - T_Z - 0.7) / 0.8)
    elif t < T_100 + 0.7:
        p = glisse(P_REPOS, P_B100, (t - T_CAP4 - 0.2) / 0.9)
    else:
        p = glisse(P_B100, P_REPOS, (t - T_100 - 0.7) / 0.8)
    for a, pt in ((T_S0, P_A1), (T_Z, P_BZ), (T_100, P_B100)):
        onde(d, pt[0], pt[1], (t - a) / 0.45)
    fleche(d, int(p[0]), int(p[1]))
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    chemin = "Zoom sur la sélection"
    w = d.textlength(chemin, font=F_KEY)
    x = (X0 + X1 - w) / 2 - 40
    d.rounded_rectangle((x + 12, 430 + dy + 12, x + w + 80 + 12, 560 + dy + 12), 16, fill=JAUNE)
    d.rounded_rectangle((x, 430 + dy, x + w + 80, 560 + dy), 16, fill=PAPIER, outline=ENCRE, width=5)
    d.text((x + 40, 456 + dy), chemin, font=F_KEY, fill=ENCRE)
    y = 680
    for l in ["Votre tableau", "en plein écran"]:
        w = d.textlength(l, font=F_FIN)
        d.text(((X0 + X1 - w) / 2, y), l, font=F_FIN, fill=mix(VERT_NUIT, PAPIER, k))
        y += 112
    note = "Onglet Affichage. Pour revenir : bouton 100 %"
    w = d.textlength(note, font=F_NOTE)
    d.text(((X0 + X1 - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1150 + int((1 - k2) * 40)
        d.text((70, yb), "Et dans Google Sheets ?", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((82, yb + 82, 962, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((70, yb + 70, 950, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Pas de zoom sur la sélection :", "menu Affichage, puis Zoom."]):
            d.text((100, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.9
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). Un clic par clic visible, un carillon par résultat.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.036 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("pop", _D), ("pop", _D + T_CAP2), ("pop", _D + T_CAP3), ("pop", _D + T_CAP4)]
        + [("clic", _D + T_S0), ("clic", _D + T_S1)]
        + [("clic", _D + T_Z), ("carillon", _D + T_Z + 0.5)]
        + [("clic", _D + T_100), ("carillon", _D + T_100 + 0.5), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.6), (s_demo, 0.8), (s_demo, 1.5), (s_demo, 2.2), (s_demo, 3.8),
             (s_demo, 4.05), (s_demo, 4.3), (s_demo, 4.8), (s_demo, 6.0), (s_demo, 8.8), (s_demo, 9.05),
             (s_demo, 9.3), (s_demo, 10.8), (s_fin, 0.5), (s_fin, 3.0)]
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
