"""Vidéo verticale « Aller directement à une cellule avec la zone Nom » — Tableur Malin.

Usage : python3 astuce_aller_a_une_cellule_zone_nom.py <dossier_polices> <sortie.mp4> [--apercu dossier]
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



# ---------- données : une longue liste de commandes (500 lignes), dont on ne voit que sept lignes ----------
CLIENTS = ["Martin", "Bernard", "Dubois", "Thomas", "Robert", "Richard", "Petit", "Durand", "Leroy", "Moreau",
           "Simon", "Laurent", "Lefebvre"]
TITRES = ("Numéro", "Client", "Montant")
NV = 7                      # lignes visibles
CIBLE = "A250"
L_CIBLE = 250
DEBUT_FIN = L_CIBLE - 3     # première ligne visible après le saut : la ligne 250 est au milieu


def ligne(r):
    """Contenu de la ligne r de la feuille (r = 1 : titres)."""
    if r == 1:
        return TITRES
    return (f"C-{r - 1:04d}", CLIENTS[(r * 7) % len(CLIENTS)], f"{40 + (r * 37) % 360} €")


assert ligne(L_CIBLE)[0] == "C-0249"


def y_ligne(i):
    """i : position à l'écran, de 1 à NV."""
    return Y0 + RH * i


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


def tableau(d, debut, actif, eclat=0.0):
    """debut : numéro de la première ligne visible. actif : numéro de ligne de la cellule active (colonne A).
    eclat : 0 → 1, surlignage jaune de la ligne d'arrivée."""
    X = XS
    bas = Y0 + RH * (NV + 1)
    d.rectangle((X0 + 14, Y0 + 14, X_DROITE + 14, bas + 14), fill=VERT_NUIT)
    d.rectangle((X0, Y0, X_DROITE, bas), fill=PAPIER)
    d.rectangle((X0, Y0, X_DROITE, Y0 + RH), fill=ENTETE)
    d.rectangle((X0, Y0, X[1], bas), fill=ENTETE)
    for i, lettre in enumerate("ABC"):
        w = d.textlength(lettre, font=F_HEAD)
        d.text(((X[i + 1] + X[i + 2] - w) / 2, Y0 + 26), lettre, font=F_HEAD, fill=GRIS)
    for i in range(1, NV + 1):
        r = debut + i - 1
        y = y_ligne(i)
        v = ligne(r)
        if r == 1:
            d.rectangle((X[1], y, X[4], y + RH), fill=mix(PAPIER, VERT, 0.14))
        if r == actif and eclat > 0:
            d.rectangle((X[1], y, X[4], y + RH), fill=mix(PAPIER, JAUNE, 0.45 * eclat))
            d.rectangle((X0, y, X[1], y + RH), fill=mix(ENTETE, JAUNE, eclat))
        w = d.textlength(str(r), font=F_HEAD)
        d.text((X0 + (W_NUM - w) / 2, y + 26), str(r), font=F_HEAD, fill=ENCRE if r == actif and eclat > 0 else GRIS)
        gras = r == 1
        f = F_CELL_B if gras else F_CELL
        c = VERT_NUIT if gras else ENCRE
        d.text((X[1] + 18, y + 18), v[0], font=f, fill=c)
        d.text((X[2] + 18, y + 18), v[1], font=f, fill=c)
        w = d.textlength(v[2], font=f)
        d.text((X[4] - 18 - w, y + 18), v[2], font=f, fill=c)
    for i in range(1, NV + 1):
        d.line((X0, y_ligne(i), X_DROITE, y_ligne(i)), fill=TRAIT, width=2)
    for x in X:
        d.line((x, Y0, x, bas), fill=TRAIT, width=2)
    d.rectangle((X0, Y0, X_DROITE, bas), outline=VERT_NUIT, width=3)
    i_act = actif - debut + 1
    if 1 <= i_act <= NV:
        d.rectangle((X[1], y_ligne(i_act), X[2], y_ligne(i_act) + RH), outline=VERT, width=8)
        d.rectangle((X[2] - 13, y_ligne(i_act) + RH - 13, X[2] + 11, y_ligne(i_act) + RH + 11), fill=VERT,
                    outline=PAPIER, width=3)


# ---------- scènes : chacune renvoie une image pour l'instant t (secondes) ----------

ACCROCHE = ["Ligne 250 ?", "Arrêtez de", "faire défiler"]
SOUS_ACCROCHE = "Tapez son adresse"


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
T_CAP2, T_ZONE = 1.9, 2.8           # « Cliquez dans la zone Nom » : clic dans la zone Nom
T_CAP3 = 3.5                        # « Tapez l'adresse : A250 »
T_TAPE, PAS = 4.1, 0.28             # frappe de A, 2, 5, 0
T_CAP4, T_ENT = 5.6, 6.3            # « Validez » + Entrée : la feuille saute à la ligne 250
D_SAUT = 0.55
T_CAP5 = 7.5                        # « Vous y êtes »
D_DEMO = 10.0
P_DEPART = (700, 1450)
P_ZONE = (X0 + 96, Y_FX + 44)
P_REPOS = (760, 1436)


def entre(a, b, k):
    k = ease(k)
    return (a[0] + (b[0] - a[0]) * k, a[1] + (b[1] - a[1]) * k)


def s_demo(t, tg):
    im = FOND_CLAIR.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg)

    if t < T_CAP2:
        legende(d, ["Aller en A250", "sans défiler ?"], ease(t / 0.3))
    elif t < T_CAP3:
        legende(d, ["Cliquez dans", "la zone Nom"], ease((t - T_CAP2) / 0.3))
    elif t < T_CAP4:
        legende(d, ["Tapez l'adresse :", CIBLE], ease((t - T_CAP3) / 0.3))
    elif t < T_CAP5:
        legende(d, ["Validez"], ease((t - T_CAP4) / 0.3), ["Entrée"],
                1.0 if T_ENT <= t < T_ENT + 0.25 else 0.0)
    else:
        legende(d, ["Vous y êtes :", "cellule A250 !"], ease((t - T_CAP5) / 0.3))

    n = max(0, min(len(CIBLE), int((t - T_TAPE) / PAS) + 1)) if t >= T_TAPE else 0
    debut, actif, eclat = 1, 1, 0.0
    if t < T_ZONE:
        barre_formule(d, "A1", TITRES[0])
    elif t < T_ENT:
        barre_formule(d, CIBLE[:n] if n else "A1", TITRES[0], zone=ease((t - T_ZONE) / 0.2),
                      curseur_ref=n > 0 and (int(t * 3) % 2 == 0 or n < len(CIBLE)))
    else:
        k = ease((t - T_ENT) / D_SAUT)
        debut = 1 + int(round((DEBUT_FIN - 1) * k))
        actif = L_CIBLE
        eclat = max(0.0, min(1.0, (t - T_ENT - D_SAUT) / 0.25)) * (1 - 0.55 * ease((t - T_ENT - 1.6) / 0.5))
        barre_formule(d, CIBLE, ligne(L_CIBLE)[0], zone=1 - ease((t - T_ENT - 0.7) / 0.3))
    tableau(d, debut, actif, eclat)

    # pointeur de souris
    if t < 0.3:
        p = P_DEPART
    elif t < T_CAP2:
        p = entre(P_DEPART, P_REPOS, (t - 0.3) / 0.8)
    elif t < T_ZONE:
        p = entre(P_REPOS, P_ZONE, (t - T_CAP2) / (T_ZONE - T_CAP2 - 0.1))
    elif t < T_CAP3:
        p = P_ZONE
    else:
        p = entre(P_ZONE, P_REPOS, (t - T_CAP3) / 0.5)
    onde(d, P_ZONE[0], P_ZONE[1], (t - T_ZONE) / 0.45)
    fleche(d, int(p[0]), int(p[1]))
    return im


def s_fin(t, tg):
    im = FOND_SOMBRE.copy()
    d = ImageDraw.Draw(im)
    entete(d, tg, sombre=True)
    k = ease(t / 0.35)
    dy = int((1 - k) * 40)
    lib = "Zone Nom"
    w = d.textlength(lib, font=F_SUB)
    bx = (X0 + X1 - w) / 2 - 44
    d.rectangle((bx + 12, 452 + dy, bx + w + 100, 592 + dy), fill=JAUNE)
    d.rectangle((bx, 440 + dy, bx + w + 88, 580 + dy), fill=PAPIER, outline=ENCRE, width=5)
    d.text((bx + 44, 474 + dy), lib, font=F_SUB, fill=ENCRE)
    y = 700
    for l in ["Tapez " + CIBLE, "puis Entrée"]:
        w = d.textlength(l, font=F_FIN)
        d.text(((X0 + X1 - w) / 2, y), l, font=F_FIN, fill=mix(VERT_NUIT, PAPIER, k))
        y += 112
    note = "Excel : ou F5, la fenêtre Atteindre"
    w = d.textlength(note, font=F_NOTE)
    d.text(((X0 + X1 - w) / 2, y + 16), note, font=F_NOTE, fill=mix(VERT_NUIT, (190, 214, 202), k))
    if t > 0.9:
        k2 = ease((t - 0.9) / 0.3)
        yb = 1170 + int((1 - k2) * 40)
        d.text((70, yb), "Et dans Google Sheets ?", font=F_SHEETS, fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((82, yb + 82, 962, yb + 236), fill=mix(VERT_NUIT, JAUNE, k2))
        d.rectangle((70, yb + 70, 950, yb + 224), fill=mix(VERT_NUIT, PAPIER, k2), outline=TRAIT, width=3)
        for i, l in enumerate(["Même zone, à gauche de la barre", "de formule : A250, puis Entrée."]):
            d.text((100, yb + 88 + i * 60), l, font=F_NOTE, fill=mix(VERT_NUIT, ENCRE, k2))
    return im


D_ACC = 2.9
SCENES = [(s_accroche, D_ACC), (s_demo, D_DEMO), (s_fin, 4.0)]
DUREE_TOTALE = sum(x[1] for x in SCENES)

# Bruitages : (type, instant depuis le début de la vidéo).
_D, _F = D_ACC, D_ACC + D_DEMO
SONS = ([("frappe", 0.15 + k * 0.036 * 3) for k in range(sum(len(l) for l in ACCROCHE) // 3)] + [("pop", 1.6)]
        + [("pop", _D), ("pop", _D + T_CAP2), ("clic", _D + T_ZONE), ("pop", _D + T_CAP3)]
        + [("frappe", _D + T_TAPE + i * PAS) for i in range(len(CIBLE))]
        + [("pop", _D + T_CAP4), ("touche", _D + T_ENT)]
        + [("frappe", _D + T_ENT + 0.08 + 0.09 * i) for i in range(5)]      # la feuille défile
        + [("carillon", _D + T_ENT + D_SAUT), ("pop", _D + T_CAP5), ("fin", _F)])


def apercu(dossier):
    os.makedirs(dossier, exist_ok=True)
    plans = [(s_accroche, 1.0), (s_accroche, 2.5), (s_demo, 1.2), (s_demo, 2.5), (s_demo, 3.0), (s_demo, 3.9),
             (s_demo, 4.5), (s_demo, 5.3), (s_demo, 6.0), (s_demo, 6.4), (s_demo, 6.6), (s_demo, 7.0),
             (s_demo, 7.3), (s_demo, 8.0), (s_demo, 9.7), (s_fin, 0.5), (s_fin, 3.0)]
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
