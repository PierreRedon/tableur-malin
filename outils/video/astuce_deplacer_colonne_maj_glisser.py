"""Vidéo verticale « Déplacer une colonne avec Maj + glisser » — Tableur Malin.

Usage : python3 astuce_deplacer_colonne_maj_glisser.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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

TITRES = {"nom": "Nom", "ville": "Ville", "prenom": "Prénom"}
DATA = {"nom": ["Martin", "Bernard", "Dubois", "Petit", "Moreau"],
        "ville": ["Poitiers", "Nantes", "Lyon", "Lille", "Tours"],
        "prenom": ["Camille", "Lucas", "Inès", "Hugo", "Léa"]}
NL = len(DATA["nom"])

X0, X1 = 60, 960          # largeur utile (les boutons des applis recouvrent le bord droit)
COLS = [72, 276, 276, 276]
XS = [X0]
for c in COLS:
    XS.append(XS[-1] + c)
Y_CAP, H_CAP = 250, 290   # cellule de légende
Y_FX = 590                # barre de formule
Y0, RH = 700, 84          # tableau : lettres, titres, cinq lignes
BAS = Y0 + RH * (NL + 2)
DUREE_TOTALE = 0.0        # renseignée plus bas (barre de progression)
VERT_PALE = (214, 238, 224)
ROUGE = (196, 72, 48)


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


def colonne(col):
    return XS[col], Y0, XS[col + 1], BAS


def pointeur_deplacement(d, x, y):
    """Flèche à quatre pointes : le pointeur de déplacement du tableur."""
    def forme(e, coul):
        d.rectangle((x - 30, y - 4 - e, x + 30, y + 4 + e), fill=coul)
        d.rectangle((x - 4 - e, y - 30, x + 4 + e, y + 30), fill=coul)
        t = 15 + e
        for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            px, py = x + dx * (40 + e), y + dy * (40 + e)
            if dx:
                d.polygon([(px, py), (px - dx * t, py - t), (px - dx * t, py + t)], fill=coul)
            else:
                d.polygon([(px, py), (px - t, py - dy * t), (px + t, py - dy * t)], fill=coul)
    forme(4, PAPIER)
    forme(0, ENCRE)


def touche_maj(d, k, tenue):
    """Touche Maj dessinée sous le tableau. k : apparition 0 → 1 ; tenue : touche enfoncée."""
    if k <= 0:
        return
    x1, y1 = X0, BAS + 60 + int((1 - k) * 30)
    x2, y2 = x1 + 250, y1 + 120
    dec = 4 if tenue else 12
    d.rectangle((x1 + 12, y1 + 12, x2 + 12, y2 + 12), fill=mix(PAPIER, VERT_NUIT, k))
    d.rectangle((x1 + 12 - dec, y1 + 12 - dec, x2 + 12 - dec, y2 + 12 - dec),
                fill=mix(PAPIER, JAUNE if tenue else PAPIER, k), outline=mix(PAPIER, VERT_NUIT, k), width=6)
    w = d.textlength("Maj", font=F_KEY)
    d.text((x1 + 12 - dec + (250 - w) / 2, y1 + 12 - dec + 22), "Maj", font=F_KEY, fill=mix(PAPIER, VERT_NUIT, k))
    if tenue:
        d.text((x2 + 44, y1 + 36), "maintenue", font=F_NOTE, fill=VERT_NUIT)


def tableau(d, pos, sel_col, barre=None, flash=0.0, ordre_dessin=("nom", "ville", "prenom")):
    """pos : {clé: x du bord gauche du contenu}. sel_col : colonne sélectionnée (1 à 3) ou None.
    barre : x du trait d'insertion. flash : surbrillance jaune de la colonne sélectionnée (0 → 1)."""
    d.rectangle((X0 + 14, Y0 + 14, XS[4] + 14, BAS + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, XS[4], BAS), fill=PAPIER)
    d.rectangle((X0, Y0, XS[4], Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, XS[1], BAS), fill=ENTETE)
    if sel_col:
        a, b, c, e = colonne(sel_col)
        d.rectangle((a, b + RH, c, e), fill=mix(VERT_PALE, JAUNE, flash))
        d.rectangle((a, b, c, b + RH), fill=VERT)
    for i, lettre in enumerate("ABC"):
        w = d.textlength(lettre, font=F_HEAD)
        d.text(((XS[i + 1] + XS[i + 2] - w) / 2, Y0 + 26), lettre, font=F_HEAD,
               fill=PAPIER if sel_col == i + 1 else GRIS)
    for r in range(1, NL + 2):
        w = d.textlength(str(r), font=F_HEAD)
        d.text((X0 + (COLS[0] - w) / 2, Y0 + RH * r + 26), str(r), font=F_HEAD, fill=GRIS)
    for x in XS:
        d.line((x, Y0, x, BAS), fill=TRAIT, width=2)
    for r in range(NL + 3):
        d.line((X0, Y0 + RH * r, XS[4], Y0 + RH * r), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, XS[4], BAS), outline=VERT_NUIT, width=3)
    for cle in ordre_dessin:
        x = pos[cle]
        if x not in XS:      # colonne en cours de glissement : fond opaque pour ne pas mêler les textes
            d.rectangle((x + 2, Y0 + RH + 2, x + COLS[1] - 2, BAS - 2),
                        fill=mix(VERT_PALE, JAUNE, flash) if cle == "prenom" else PAPIER)
        d.text((x + 18, Y0 + RH + 20), TITRES[cle], font=F_CELL_B, fill=VERT_NUIT)
        for r, v in enumerate(DATA[cle]):
            d.text((x + 18, Y0 + RH * (r + 2) + 20), v, font=F_CELL, fill=ENCRE)
    if sel_col:
        a, b, c, e = colonne(sel_col)
        d.rectangle((a, b, c, e), outline=VERT, width=8)
    if barre is not None:
        d.rectangle((barre - 7, Y0 - 16, barre + 7, BAS + 16), fill=VERT, outline=PAPIER, width=2)
        d.rectangle((barre - 26, Y0 - 24, barre + 26, Y0 - 12), fill=VERT)
        d.rectangle((barre - 26, BAS + 12, barre + 26, BAS + 24), fill=VERT)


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

ACCROCHE = ["Une colonne", "au mauvais", "endroit ?"]
SOUS = "Maj + glisser"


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
T_CLIC = 1.2                                   # clic sur la lettre C
T_CAP2, T_MAJ, T_BORD = 2.3, 3.0, 3.8          # Maj enfoncée, le pointeur rejoint le bord de la sélection
T_CAP3, T_DRAG0, T_DRAG1, T_LACHE = 4.5, 5.0, 6.5, 7.0
T_CAP4 = 7.2                                   # « Colonne déplacée »
T_CAP5 = 9.6                                   # « Sans Maj… »
D_DEMO = 12.2
C_LETTRE = ((XS[3] + XS[4]) / 2, Y0 + RH / 2 + 4)
P_BORD = (XS[3], Y0 + RH * 4.5)                # bord gauche de la colonne C
P_CIBLE = (XS[2] + 14, Y0 + RH * 4.5)          # limite entre A et B
POS_AVANT = {"nom": XS[1], "ville": XS[2], "prenom": XS[3]}
POS_APRES = {"nom": XS[1], "prenom": XS[2], "ville": XS[3]}


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Cliquez la lettre", "de la colonne"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Maj enfoncée,", "visez le bord"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Glissez jusqu'au", "trait vert"], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Colonne déplacée,", "rien d'écrasé"], ease((t - T_CAP4) / 0.3))
    else:
        legende(d, ["Sans Maj, elle", "remplace l'autre"], ease((t - T_CAP5) / 0.3))

    k_move = ease((t - T_LACHE) / 0.45)
    pos = {c: POS_AVANT[c] + (POS_APRES[c] - POS_AVANT[c]) * k_move for c in POS_AVANT}
    sel = None if t < T_CLIC else (3 if t < T_LACHE else 2)
    flash = 0.0
    if T_LACHE <= t < T_LACHE + 1.6:
        flash = 1 - ease((t - T_LACHE - 0.5) / 1.1)

    # Pointeur et trait d'insertion
    k_drag = ease((t - T_DRAG0) / (T_DRAG1 - T_DRAG0))
    px = P_BORD[0] + (P_CIBLE[0] - P_BORD[0]) * k_drag
    barre = None
    if T_DRAG0 + 0.15 <= t < T_LACHE:
        barre = min((XS[2], XS[3]), key=lambda b: abs(b - px))

    barre_formule(d, {None: "A1", 3: "C1", 2: "B1"}[sel], "Prénom" if sel else "Nom")
    tableau(d, pos, sel, barre, flash, ordre_dessin=("nom", "ville", "prenom"))
    touche_maj(d, ease((t - T_CAP2 - 0.2) / 0.3) if t < T_CAP5 else 1, T_MAJ <= t < T_LACHE + 0.25)
    if t >= T_CAP5:
        k = ease((t - T_CAP5 - 0.2) / 0.3)
        d.text((X0 + 310, BAS + 96), "à ne pas oublier", font=F_NOTE, fill=mix(PAPIER, VERT_NUIT, k))

    if t < T_CLIC:
        fleche(d, *glisse((760, 1380), C_LETTRE, t / 0.9))
    elif t < T_MAJ:
        onde(d, C_LETTRE[0], C_LETTRE[1], (t - T_CLIC) / 0.4)
        fleche(d, *C_LETTRE)
    elif t < T_DRAG0:
        k = (t - T_MAJ) / (T_BORD - T_MAJ)
        x, y = glisse(C_LETTRE, P_BORD, k)
        (pointeur_deplacement if k >= 0.92 else fleche)(d, x, y)
    elif t < T_LACHE + 0.5:
        onde(d, P_BORD[0], P_BORD[1], (t - T_DRAG0) / 0.35)
        pointeur_deplacement(d, px, P_BORD[1])
    else:
        fleche(d, *glisse(P_CIBLE, (P_CIBLE[0] + 330, P_CIBLE[1] + 330), (t - T_LACHE - 0.5) / 0.7))
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    # Touche Maj en grand, puis le pointeur de déplacement
    x1, y1, x2, y2 = 150, 400 + dy, 560, 640 + dy
    d.rectangle((x1 + 18, y1 + 18, x2 + 18, y2 + 18), fill=JAUNE)
    d.rectangle((x1, y1, x2, y2), fill=PAPIER, outline=VERT, width=12)
    w = d.textlength("Maj", font=F_KEY_XL)
    d.text(((x1 + x2 - w) / 2, y1 + 22), "Maj", font=F_KEY_XL, fill=VERT_NUIT)
    w = d.textlength("+", font=F_HOOK)
    d.text((640 - w / 2, 455 + dy), "+", font=F_HOOK, fill=JAUNE)
    d.ellipse((720, 420 + dy, 920, 620 + dy), fill=PAPIER, outline=JAUNE, width=10)
    pointeur_deplacement(d, 820, 520 + dy)
    y = 760
    for l in ["Maj +", "glisser"]:
        w = d.textlength(l, font=F_HOOK)
        d.text(((W - w) / 2, y), l, font=F_HOOK, fill=mix(VERT_NUIT, PAPIER, k))
        y += 118
    note = "Déplace la colonne sans rien écraser"
    w = d.textlength(note, font=F_NOTE)
    d.text(((W - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1200 + int((1 - k2) * 40)
        d.text((90, yb), "Dans Google Sheets", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((102, yb + 82, 1002, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((90, yb + 70, 990, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Cliquez la lettre de la colonne, puis", "faites-la glisser : pas besoin de Maj."]):
            d.text((120, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.8
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo). La démonstration commence à D_ACC.
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.034 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.7)]
        + [("clic", _D + T_CLIC), ("pop", _D + T_CAP2), ("touche", _D + T_MAJ), ("pop", _D + T_CAP3),
           ("clic", _D + T_DRAG0)]
        + [("frappe", _D + T_DRAG0 + 0.3 + 0.3 * i) for i in range(4)]
        + [("clic", _D + T_LACHE), ("carillon", _D + T_LACHE + 0.15), ("pop", _D + T_CAP4), ("pop", _D + T_CAP5),
           ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 0.6), (s_demo, 1.6), (s_demo, 2.8), (s_demo, 3.9),
             (s_demo, 5.4), (s_demo, 6.7), (s_demo, 7.2), (s_demo, 8.5), (s_demo, 10.5), (s_demo, 12.0),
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
