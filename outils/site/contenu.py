"""Contenu du site Tableur Malin. Ajouter une astuce = ajouter une entrée à ASTUCES, puis relancer build.py."""

SITE = {
    "nom": "Tableur Malin",
    "url": "https://tableurmalin.fr",
    "email": "tableurmalin@gmail.com",
    "accroche": "Une astuce Excel ou Google Sheets par jour, expliquée simplement.",
    # Pack en vente depuis le 11/11/2026 (lien de paiement Stripe fourni par Pierre).
    "stripe_lien": "https://buy.stripe.com/8x26oH8Vq46ZdYcaBq3gk02",
    "pack_prix": "9 €",
    "editeur": "Pierre Redon, entrepreneur individuel",
    "siret": "981 175 714 00030",
    "adresse": "46 route de Vouillé, 86170 Cissé",
}

PACK_MODELES = [
    ("Budget mensuel", "Revenus, dépenses fixes et variables, reste à vivre calculé tout seul."),
    ("Budget annuel", "Douze mois côte à côte, solde du mois et solde cumulé."),
    ("Suivi des dépenses", "Une ligne par achat, le total par catégorie et par mois se met à jour."),
    ("Objectifs d'épargne", "Avancement de chaque objectif et effort mensuel pour tenir l'échéance."),
    ("Suivi des abonnements", "Coût réel sur un an et alerte avant chaque renouvellement."),
    ("Simulateur de prêt", "Mensualité, coût des intérêts et échéancier mois par mois."),
    ("Comptes partagés", "Colocation, couple, vacances : qui doit combien à qui."),
    ("Facture et devis", "Totaux et TVA calculés, mention de franchise affichée si besoin."),
    ("Suivi des factures clients", "Factures payées, en attente, en retard, avec les jours de retard."),
    ("Chiffre d'affaires micro-entreprise", "Cumul, part du plafond et cotisations estimées."),
    ("Suivi de stock", "Entrées, sorties, stock restant et alerte quand il faut recommander."),
    ("Feuille d'heures", "Heures travaillées, heures supplémentaires ou manquantes sur la semaine."),
    ("Planning hebdomadaire", "Une grille par semaine, couleurs automatiques selon le type d'activité."),
    ("Rétroplanning de projet", "Un diagramme en barres qui se dessine à partir des dates."),
    ("Liste de tâches", "Tâches faites barrées, retards signalés en rouge, avancement en pourcentage."),
    ("Suivi d'habitudes", "Une case par jour et un taux de réussite par habitude."),
    ("Suivi de recherche d'emploi", "Candidatures, entretiens et relances à faire."),
    ("Comparateur d'offres", "Notes pondérées par vos priorités pour départager trois options."),
    ("Menus et liste de courses", "Repas de la semaine et courses classées par rayon."),
    ("Organisation d'événement", "Liste d'invités, réponses reçues et budget prévu contre réel."),
    ("Bonus : aide-mémoire", "36 formules en français avec exemple, et 15 raccourcis clavier."),
]

ASTUCES = [
    {
        "slug": "supprimer-les-lignes-vides", "etapes_excel": True,
        "titre": "Supprimer toutes les lignes vides d'un tableau Excel d'un coup",
        "court": "Supprimer les lignes vides d'un coup",
        "description": "Sélectionnez une colonne toujours remplie, puis Accueil, Rechercher et sélectionner, "
                       "Sélectionner les cellules, Cellules vides. Clic droit sur une cellule sélectionnée, "
                       "Supprimer, Ligne entière : toutes les lignes vides disparaissent. Étapes, Google Sheets "
                       "et pièges.",
        "bref": "Sélectionnez une colonne qui est remplie sur toutes les vraies lignes de votre liste, par exemple "
                "celle des noms. Dans l'onglet Accueil, cliquez sur Rechercher et sélectionner, puis sur "
                "Sélectionner les cellules, cochez Cellules vides et validez avec OK. Faites un clic droit sur "
                "l'une des cellules sélectionnées, choisissez Supprimer, puis Ligne entière, et validez : toutes "
                "les lignes vides sont supprimées en une fois.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2027-01-02",
        "video": "supprimer-les-lignes-vides",
        "etapes": [
            "Sélectionnez une colonne qui est remplie sur toutes les vraies lignes de la liste, par exemple la colonne des noms (A1:A7). Ne sélectionnez pas tout le tableau.",
            "Dans l'onglet Accueil, à droite du ruban, cliquez sur Rechercher et sélectionner, puis sur Sélectionner les cellules.",
            "Cochez Cellules vides, puis validez avec OK : seules les cellules vides de la colonne restent sélectionnées.",
            "Sans cliquer ailleurs, faites un clic droit sur l'une des cellules sélectionnées, puis choisissez Supprimer.",
            "Dans la petite fenêtre Supprimer, choisissez Ligne entière, puis validez avec OK.",
            "Vérifiez le résultat : les lignes vides ont disparu et la liste est d'un seul tenant. En cas d'erreur, Ctrl + Z rétablit tout.",
        ],
        "formules": [],
        "texte": "<p>Un export de logiciel qui saute une ligne entre chaque client, un copier-coller venu d'un "
                 "courriel, des lignes effacées au fil des mois : les lignes vides coupent une liste en morceaux. "
                 "Le tri, le filtre et la sélection du tableau s'arrêtent alors à la première ligne vide. Les "
                 "supprimer une par une est long ; Excel peut les sélectionner toutes, puis les supprimer en une "
                 "fois.</p>"
                 "<p><strong>Le principe.</strong> La méthode reprend celle de l'astuce "
                 "<a href=\"/astuces/selectionner-cellules-vides/\">sélectionner toutes les cellules vides</a> : "
                 "Excel repère les cellules vides d'une colonne, puis on supprime la ligne entière de chacune "
                 "d'elles. La page d'aide de Microsoft sur la sélection de cellules précises décrit cette "
                 "fenêtre, que l'on ouvre aussi avec la touche F5.</p>"
                 "<p><strong>Pourquoi une seule colonne.</strong> Excel supprime la ligne de chaque cellule vide "
                 "sélectionnée, même si le reste de la ligne est rempli. Si vous sélectionnez tout le tableau, "
                 "une ligne où il manque seulement un téléphone ou un montant sera supprimée elle aussi. "
                 "Choisissez donc une colonne qui n'est vide que sur les lignes réellement vides : le nom, "
                 "la référence, la date.</p>"
                 "<p><strong>Par le ruban ou au clavier.</strong> Une fois les cellules vides sélectionnées, "
                 "l'onglet Accueil propose aussi un bouton Supprimer : sa liste contient une commande qui "
                 "supprime les lignes de la feuille (l'aide de Microsoft en français l'écrit « Supprimer des "
                 "lignes de feuille » ; le libellé peut varier légèrement selon la version). Au clavier, "
                 "<kbd>Ctrl</kbd> + <kbd>-</kbd> ouvre la même petite fenêtre Supprimer que le clic droit, où "
                 "l'on choisit Ligne entière : voyez "
                 "<a href=\"/astuces/inserer-ligne-ctrl-plus/\">insérer et supprimer une ligne au clavier</a>.</p>"
                 "<p><strong>Une méthode plus prudente : le filtre.</strong> Si aucune colonne n'est remplie "
                 "partout, passez par un <a href=\"/astuces/filtrer-liste-ctrl-maj-l/\">filtre</a>. "
                 "Sélectionnez toute la liste, lignes vides comprises, avant de l'activer, sinon le filtre "
                 "s'arrête à la première ligne vide. Dans la flèche d'une colonne, ne gardez cochée que la "
                 "ligne (Vides), tout en bas de la liste des valeurs. Contrôlez que les lignes affichées sont "
                 "bien vides dans toutes les colonnes, sélectionnez-les, supprimez-les par un clic droit, puis "
                 "retirez le filtre.</p>"
                 "<p><strong>Ce qu'Excel appelle « vide ».</strong> Une cellule qui contient un espace, ou une "
                 "formule qui n'affiche rien, n'est pas vide pour Excel : sa ligne ne sera pas supprimée.</p>"
                 "<p><strong>Versions.</strong> Les pages d'aide de Microsoft sur la sélection de cellules "
                 "précises et sur la suppression de lignes couvrent Excel pour Microsoft 365, Excel 2024, 2021, "
                 "2019 et 2016. La démarche décrite ici est celle d'Excel sur ordinateur ; les libellés "
                 "peuvent varier légèrement selon la version.</p>",
        "sheets": "<p>Google Sheets ne propose pas de commande équivalente à Cellules vides dans ses menus. "
                  "Passez par un filtre : sélectionnez toute la liste, lignes vides comprises, puis ouvrez le "
                  "menu Données et créez un filtre. Dans le filtre d'une colonne toujours remplie, ne gardez "
                  "cochée que la ligne des cellules vides, en général libellée (Vides). Sélectionnez les lignes "
                  "affichées par leurs numéros, faites un clic droit et choisissez la commande qui supprime les "
                  "lignes sélectionnées, puis retirez le filtre. Pour quelques lignes seulement, cliquez sur "
                  "leurs numéros en maintenant Ctrl (⌘ sur Mac), puis supprimez-les par un clic droit ; la liste "
                  "des raccourcis de Google indique aussi Ctrl + Alt + - pour supprimer des lignes. Les libellés "
                  "peuvent varier légèrement selon la version de l'interface.</p>",
        "pieges": [
            "Ne sélectionnez pas tout le tableau : une ligne où il manque une seule information serait supprimée avec les lignes vides.",
            "Choisissez une colonne remplie sur toutes les vraies lignes ; si une cellule y est vide par oubli, sa ligne entière disparaît.",
            "Dans la fenêtre Supprimer, choisissez bien Ligne entière : les deux premiers choix ne font que décaler les cellules, ce qui mélange les lignes.",
            "La ligne est supprimée sur toute la largeur de la feuille : ce qui se trouve à droite du tableau, sur la même ligne, disparaît aussi.",
            "Après OK dans Sélectionner les cellules, ne cliquez pas ailleurs avec le bouton gauche : la sélection des cellules vides serait perdue.",
            "Vérifiez le nombre de lignes avant et après, et gardez Ctrl + Z sous la main : il rétablit toutes les lignes d'un coup.",
        ],
    },
    {
        "slug": "fusionner-des-cellules",
        "titre": "Fusionner des cellules dans Excel (et quand préférer « Centré sur plusieurs colonnes »)",
        "court": "Fusionner des cellules",
        "description": "Sélectionnez les cellules, puis onglet Accueil, Fusionner et centrer. Seul le contenu de "
                       "la cellule en haut à gauche est conservé. Pour un titre, « Centré sur plusieurs colonnes » "
                       "donne le même aspect sans fusion. Étapes, annulation, Google Sheets et pièges.",
        "bref": "Sélectionnez les cellules voisines à réunir, puis, dans l'onglet Accueil, cliquez sur Fusionner "
                "et centrer : elles ne forment plus qu'une seule grande cellule, au texte centré. Attention : "
                "seul le contenu de la cellule en haut à gauche est conservé, celui des autres est supprimé. "
                "Pour centrer un titre au-dessus d'un tableau sans rien fusionner, préférez le réglage "
                "« Centré sur plusieurs colonnes » de la fenêtre Format de cellule, onglet Alignement.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2027-01-02",
        "etapes": [
            "Vérifiez que seule la cellule en haut à gauche contient quelque chose : le contenu des autres cellules sera supprimé.",
            "Sélectionnez les cellules voisines à fusionner, par exemple A1:D1 pour un titre au-dessus de quatre colonnes.",
            "Dans l'onglet Accueil, groupe Alignement, cliquez sur Fusionner et centrer.",
            "Pour fusionner sans centrer, cliquez plutôt sur la flèche à droite du bouton, puis choisissez Fusionner les cellules.",
            "Pour revenir en arrière, sélectionnez la cellule fusionnée, rouvrez cette flèche et choisissez la commande qui annule la fusion.",
        ],
        "formules": [],
        "texte": "<p>Un titre qui s'étale au-dessus de tout un tableau, un intitulé commun à trois colonnes : "
                 "fusionner des cellules sert surtout à la présentation. C'est simple à faire, mais une fusion "
                 "mal placée gêne ensuite le tri, la sélection et le copier-coller. Voici comment s'y prendre, "
                 "et la solution de rechange à connaître.</p>"
                 "<p><strong>Ce que dit Microsoft.</strong> La page d'aide « Fusionner des cellules et annuler "
                 "la fusion » indique de sélectionner les cellules, puis d'utiliser le bouton Fusionner et "
                 "centrer. Elle prévient que, lorsque l'on fusionne plusieurs cellules, seul le contenu d'une "
                 "cellule apparaît dans la cellule fusionnée, celle en haut à gauche pour une langue écrite de "
                 "gauche à droite, et que le contenu des autres cellules est supprimé.</p>"
                 "<p><strong>Les choix de la flèche.</strong> La flèche à droite du bouton ouvre une courte "
                 "liste. Dans Excel en français, elle contient en général Fusionner et centrer, Fusionner "
                 "horizontalement (chaque ligne de la sélection est fusionnée séparément), Fusionner les "
                 "cellules (sans centrage) et Annuler Fusionner cellules. Les libellés peuvent varier "
                 "légèrement selon la version.</p>"
                 "<p><strong>Sans fusion : « Centré sur plusieurs colonnes ».</strong> Pour un titre, ce réglage "
                 "donne le même aspect en laissant les cellules séparées. Tapez le titre dans la première "
                 "cellule, par exemple A1, puis sélectionnez A1:D1. Ouvrez la fenêtre "
                 "<a href=\"/astuces/format-de-cellule-ctrl-1/\">Format de cellule</a> (clic droit, Format de "
                 "cellule), onglet Alignement. Dans la liste Horizontal, choisissez Centré sur plusieurs "
                 "colonnes, puis validez avec OK. Le titre s'affiche au milieu de A1:D1, mais il reste rangé "
                 "dans A1, et chaque colonne se sélectionne, se trie et se déplace normalement. Ce réglage ne "
                 "fonctionne que dans le sens de la largeur : il n'existe pas d'équivalent pour centrer sur "
                 "plusieurs lignes.</p>"
                 "<p><strong>Pourquoi se méfier des fusions dans une liste.</strong> Dans un tableau de données, "
                 "une cellule fusionnée complique presque tout : le tri peut être refusé, la sélection d'une "
                 "colonne s'étend à toutes les colonnes touchées par la fusion, et "
                 "<a href=\"/astuces/deplacer-colonne-maj-glisser/\">le déplacement d'une colonne</a> peut "
                 "échouer. Pour un <a href=\"/astuces/tableau-croise-dynamique-pas-a-pas/\">tableau croisé "
                 "dynamique</a>, la liste de départ ne doit pas en contenir. Réservez donc la fusion aux "
                 "titres et à la mise en page, en dehors des données.</p>"
                 "<p><strong>Retrouver les cellules fusionnées.</strong> L'aide de Microsoft précise qu'une "
                 "cellule fusionnée peut être de nouveau séparée en cellules distinctes, et que la commande "
                 "Rechercher permet de localiser les cellules fusionnées d'une feuille quand on ne sait plus "
                 "où elles se trouvent. En revanche, on ne peut pas fractionner une cellule qui n'a jamais "
                 "été fusionnée.</p>"
                 "<p><strong>Fusionner n'est pas réunir.</strong> Pour rassembler dans une seule cellule le "
                 "prénom de la colonne A et le nom de la colonne B, la fusion ne convient pas, puisqu'elle "
                 "efface le second. Utilisez une formule : voyez "
                 "<a href=\"/astuces/reunir-deux-cellules-concatener/\">réunir le contenu de deux "
                 "cellules</a>.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft couvre Excel pour Microsoft 365, "
                 "Excel 2024, 2021, 2019 et 2016, sur Windows, sur Mac et sur le web.</p>",
        "sheets": "<p>Dans Google Sheets, sélectionnez les cellules, puis ouvrez le menu Format et choisissez "
                  "Fusionner les cellules. Le sous-menu propose en général de tout fusionner, de fusionner "
                  "horizontalement ou verticalement, et d'annuler la fusion ; un bouton de fusion figure aussi "
                  "dans la barre d'outils. Comme dans Excel, seul le contenu de la cellule en haut à gauche est "
                  "conservé, et Google Sheets affiche un avertissement avant de fusionner des cellules qui "
                  "contiennent plusieurs valeurs. Google Sheets ne propose pas de réglage équivalent à « Centré "
                  "sur plusieurs colonnes ». Les libellés peuvent varier légèrement selon la version de "
                  "l'interface.</p>",
        "pieges": [
            "Seul le contenu de la cellule en haut à gauche est conservé : déplacez ou copiez les autres valeurs avant de fusionner.",
            "Évitez les fusions à l'intérieur d'une liste de données : elles gênent le tri, le filtre et la sélection des colonnes.",
            "Pour un simple titre, « Centré sur plusieurs colonnes » donne le même aspect sans aucun de ces inconvénients.",
            "« Centré sur plusieurs colonnes » ne fonctionne que si les cellules à droite du titre sont vides.",
            "Annuler la fusion ne fait pas revenir les contenus supprimés : seul Ctrl + Z, juste après, les rétablit.",
            "Dans une liste mise sous forme de tableau (Ctrl + T), le bouton de fusion n'est en général pas disponible.",
        ],
    },
    {
        "slug": "selectionner-cellules-vides", "etapes_excel": True,
        "titre": "Sélectionner toutes les cellules vides d'un tableau Excel et les remplir d'un coup",
        "court": "Sélectionner et remplir les cellules vides",
        "description": "Sélectionnez la colonne, puis onglet Accueil, Rechercher et sélectionner, Sélectionner les "
                       "cellules, Cellules vides : Excel ne garde que les cellules vides. Tapez le texte, puis "
                       "Ctrl + Entrée pour les remplir toutes. Étapes, Google Sheets et pièges.",
        "bref": "Sélectionnez la zone à compléter, par exemple une colonne de votre tableau. Dans l'onglet Accueil, "
                "cliquez sur Rechercher et sélectionner, puis sur Sélectionner les cellules. Cochez Cellules vides "
                "et validez avec OK : seules les cellules vides restent sélectionnées. Tapez alors le texte une "
                "seule fois et validez avec Ctrl + Entrée au lieu d'Entrée : toutes les cellules vides le "
                "reçoivent en même temps.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2027-01-01",
        "video": "selectionner-cellules-vides",
        "etapes": [
            "Sélectionnez la zone où se trouvent les cellules vides, par exemple C2:C7. Ne sélectionnez pas toute la feuille.",
            "Dans l'onglet Accueil, à droite du ruban, cliquez sur Rechercher et sélectionner.",
            "Dans le menu, cliquez sur Sélectionner les cellules.",
            "Dans la fenêtre qui s'ouvre, cochez Cellules vides, puis validez avec OK : seules les cellules vides de la zone restent sélectionnées.",
            "Sans cliquer ailleurs, tapez le texte voulu, par exemple À relancer : il s'écrit dans la première cellule vide.",
            "Validez avec Ctrl + Entrée (et non Entrée seule) : toutes les cellules vides sélectionnées sont remplies d'un coup.",
        ],
        "formules": [],
        "texte": "<p>Un suivi de factures où le statut manque une ligne sur deux, une liste où la ville n'a pas été "
                 "saisie partout : remplir ces trous un par un est long, et l'on en oublie toujours. Excel sait "
                 "sélectionner d'un coup toutes les cellules vides d'une zone ; il ne reste plus qu'à taper une "
                 "seule fois.</p>"
                 "<p><strong>Un autre chemin : la touche F5.</strong> D'après l'aide de Microsoft, la touche F5 "
                 "ouvre la fenêtre Atteindre, et un bouton de cette fenêtre permet de trouver rapidement les "
                 "cellules d'un certain type ou répondant à des critères précis. La page d'aide en français nomme "
                 "ce bouton « Spécial » ; dans Excel en français, il est en général libellé Cellules. Il ouvre "
                 "la même fenêtre Sélectionner les cellules, où l'on coche Cellules vides. Voyez aussi "
                 "<a href=\"/astuces/aller-a-une-cellule-zone-nom/\">la zone Nom et la touche F5</a>.</p>"
                 "<p><strong>Pourquoi Ctrl + Entrée.</strong> L'aide de Microsoft l'indique pour saisir les mêmes "
                 "données dans plusieurs cellules : on tape dans la cellule active, puis on appuie sur "
                 "Ctrl + Entrée. Avec Entrée seule, une seule cellule serait remplie. Le détail est dans "
                 "<a href=\"/astuces/remplir-plusieurs-cellules-ctrl-entree/\">remplir plusieurs cellules avec "
                 "Ctrl + Entrée</a>.</p>"
                 "<p><strong>Répéter la valeur du dessus.</strong> Dans un tableau où le nom d'une catégorie n'est "
                 "écrit que sur la première ligne de chaque groupe, on peut combler les vides avec la valeur "
                 "située juste au-dessus. Une fois les cellules vides sélectionnées, tapez le signe =, appuyez "
                 "sur la flèche vers le haut, puis validez avec Ctrl + Entrée : chaque cellule vide reçoit une "
                 "formule qui reprend la cellule du dessus. Pour figer le résultat, copiez la colonne puis "
                 "<a href=\"/astuces/coller-les-valeurs-ctrl-maj-v/\">collez seulement les valeurs</a>.</p>"
                 "<p><strong>Ce qu'Excel appelle « vide ».</strong> Une cellule qui contient un espace, ou une "
                 "formule qui n'affiche rien, n'est pas vide pour Excel : elle ne sera pas sélectionnée. Si "
                 "aucune cellule vide n'est trouvée dans la zone, Excel affiche un message pour le signaler.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft sur la sélection de cellules précises "
                 "couvre Excel pour Microsoft 365, Excel pour le web, Excel 2024, 2021, 2019 et 2016. La démarche "
                 "décrite ici est celle d'Excel sur ordinateur ; les libellés peuvent varier légèrement selon "
                 "la version.</p>",
        "sheets": "<p>Google Sheets ne propose pas de commande équivalente dans ses menus, et la liste des "
                  "raccourcis clavier de Google n'en mentionne pas pour sélectionner les cellules vides. "
                  "Sélectionnez-les à la main : cliquez sur la première, puis maintenez Ctrl (⌘ sur Mac) en "
                  "cliquant sur les autres. Tapez ensuite le texte et validez avec Ctrl + Entrée, que l'aide de "
                  "Google indique sous le nom « Remplir une plage ». Vérifiez le résultat sur quelques lignes "
                  "avant de continuer. Dans une longue liste, un filtre sur la colonne aide à regrouper les "
                  "lignes dont la cellule est vide.</p>",
        "pieges": [
            "Sélectionnez d'abord la zone à compléter : avec une seule cellule sélectionnée, Excel cherche les cellules vides dans toute la partie utilisée de la feuille.",
            "Après OK, ne cliquez nulle part : un clic annule la sélection des cellules vides, et il faut recommencer.",
            "Entrée seule ne remplit que la première cellule : c'est Ctrl + Entrée qui remplit toute la sélection.",
            "Une cellule qui contient un espace ou une formule au résultat vide n'est pas considérée comme vide.",
            "Toutes les cellules reçoivent exactement la même saisie : si les valeurs doivent être différentes, cette méthode ne convient pas.",
            "En cas d'erreur, Ctrl + Z annule le remplissage de toutes les cellules d'un coup.",
        ],
    },
    {
        "slug": "mot-de-passe-classeur-excel",
        "titre": "Mettre un mot de passe sur un fichier Excel",
        "court": "Mot de passe sur un classeur",
        "description": "Fichier, Informations, Protéger le classeur, Chiffrer avec mot de passe : tapez le mot de "
                       "passe, confirmez-le, enregistrez. Il sera demandé à chaque ouverture du fichier. Étapes, "
                       "précautions, différence avec la protection d'une feuille, Google Sheets et pièges.",
        "bref": "Ouvrez le fichier, cliquez sur l'onglet Fichier, puis sur Informations. Cliquez sur Protéger le "
                "classeur et choisissez Chiffrer avec mot de passe. Tapez le mot de passe, validez avec OK, "
                "tapez-le une seconde fois pour le confirmer, validez de nouveau, puis enregistrez le fichier. "
                "Désormais, Excel demande ce mot de passe à chaque ouverture. Attention : Microsoft ne peut pas "
                "retrouver un mot de passe oublié.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2027-01-01",
        "etapes": [
            "Ouvrez le classeur à protéger dans Excel.",
            "Cliquez sur l'onglet Fichier, puis sur Informations.",
            "Cliquez sur Protéger le classeur, puis choisissez Chiffrer avec mot de passe.",
            "Tapez le mot de passe dans la zone Mot de passe, puis validez avec OK.",
            "Tapez-le une seconde fois pour le confirmer, puis validez avec OK.",
            "Enregistrez le fichier (Ctrl + S), fermez-le, puis rouvrez-le pour vérifier qu'Excel demande bien le mot de passe.",
        ],
        "formules": [],
        "texte": "<p>Un budget, une liste de salaires, un fichier de clients : certains classeurs ne doivent pas "
                 "être ouverts par n'importe qui. Excel peut chiffrer le fichier : sans le mot de passe, il "
                 "ne s'ouvre pas.</p>"
                 "<p><strong>Ce que dit Microsoft.</strong> La page d'aide « Protéger un fichier Excel » décrit "
                 "ce chemin : Fichier, Informations, Protéger le classeur, Chiffrer avec mot de passe, puis la "
                 "saisie du mot de passe et sa confirmation. Elle précise que les mots de passe respectent la "
                 "casse : une majuscule n'est pas une minuscule. Elle prévient aussi que Microsoft n'est pas en "
                 "mesure de récupérer un mot de passe oublié.</p>"
                 "<p><strong>Trois protections à ne pas confondre.</strong> D'après l'aide d'Excel, il existe "
                 "trois niveaux. Le chiffrement du fichier, décrit ici, empêche les autres d'ouvrir le classeur. "
                 "La protection du classeur verrouille sa structure : on ne peut plus ajouter, déplacer, "
                 "supprimer, masquer ni renommer les feuilles. La protection d'une feuille limite ce que l'on "
                 "peut modifier à l'intérieur de cette feuille : voyez "
                 "<a href=\"/astuces/proteger-une-feuille-verrouiller-cellules/\">protéger une feuille et "
                 "verrouiller certaines cellules</a>. Seul le chiffrement empêche de lire le contenu.</p>"
                 "<p><strong>Retirer le mot de passe.</strong> En pratique, on repasse par le même chemin : "
                 "Fichier, Informations, Protéger le classeur, Chiffrer avec mot de passe. On efface le mot de "
                 "passe affiché dans la zone, on valide avec OK, puis on enregistre. Il faut bien sûr avoir "
                 "ouvert le fichier, donc connaître le mot de passe.</p>"
                 "<p><strong>Les limites.</strong> Microsoft recommande la prudence avant de distribuer un "
                 "fichier contenant des informations sensibles, comme des numéros de carte bancaire, même "
                 "protégé par mot de passe : le mot de passe peut être transmis à des personnes imprévues. "
                 "Envoyez-le par un autre moyen que le fichier lui-même, par exemple par téléphone plutôt que "
                 "dans le même courriel.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft couvre Excel pour Microsoft 365, "
                 "Excel 2024, 2021, 2019 et 2016, ainsi que les versions pour Mac, où le chemin peut être "
                 "différent. Elle ne mentionne pas Excel pour le web.</p>",
        "sheets": "<p>Google Sheets ne permet pas de mettre un mot de passe sur un fichier : l'accès dépend du "
                  "compte Google de chaque personne. Pour limiter qui peut ouvrir une feuille de calcul, cliquez "
                  "sur Partager, en haut à droite. Sous Accès général, choisissez Limité : seules les personnes "
                  "que vous ajoutez avec leur adresse peuvent ouvrir le fichier. Pour chacune, choisissez un "
                  "rôle : Lecteur, Commentateur ou Éditeur. Les libellés peuvent varier légèrement selon la "
                  "version de l'interface.</p>",
        "pieges": [
            "Un mot de passe oublié ne peut pas être récupéré par Microsoft : notez-le en lieu sûr, par exemple dans un gestionnaire de mots de passe.",
            "Les majuscules et les minuscules comptent : vérifiez la touche Verr. maj au moment de la saisie.",
            "Le mot de passe n'est pris en compte qu'une fois le fichier enregistré.",
            "Protéger une feuille ou la structure du classeur (onglet Révision) n'empêche pas d'ouvrir le fichier ni de le lire : seul le chiffrement le fait.",
            "N'envoyez pas le mot de passe dans le même message que le fichier.",
            "Une copie du fichier enregistrée avant la mise en place du mot de passe reste lisible par tous : pensez aux anciennes versions et aux pièces jointes déjà envoyées.",
        ],
    },
    {
        "slug": "aller-a-une-cellule-zone-nom", "etapes_excel": True,
        "titre": "Aller directement à une cellule dans Excel : la zone Nom et la touche F5",
        "court": "Aller à une cellule (zone Nom, F5)",
        "description": "Cliquez dans la zone Nom, à gauche de la barre de formule, tapez l'adresse de la cellule, "
                       "par exemple A250, puis Entrée : Excel s'y rend aussitôt, sans faire défiler. Étapes, "
                       "fenêtre Atteindre (F5), Google Sheets et pièges.",
        "bref": "Cliquez dans la zone Nom, la petite case située à gauche de la barre de formule, qui affiche "
                "l'adresse de la cellule sélectionnée. Tapez l'adresse voulue, par exemple A250, puis appuyez sur "
                "Entrée : Excel affiche cette partie de la feuille et sélectionne la cellule. Autre chemin : la "
                "touche F5 ouvre la fenêtre Atteindre, où l'on tape la même adresse dans la zone Référence.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-31",
        "video": "aller-a-une-cellule-zone-nom",
        "etapes": [
            "Repérez la zone Nom : c'est la petite case à gauche de la barre de formule, qui affiche l'adresse de la cellule sélectionnée, par exemple A1.",
            "Cliquez dans cette zone : l'adresse affichée est sélectionnée, prête à être remplacée.",
            "Tapez l'adresse de la cellule à atteindre, par exemple A250 (la lettre de la colonne, puis le numéro de la ligne).",
            "Appuyez sur Entrée : Excel affiche la ligne 250 et sélectionne la cellule A250.",
            "Variante : appuyez sur F5 pour ouvrir la fenêtre Atteindre, tapez A250 dans la zone Référence, puis validez avec OK.",
        ],
        "formules": [],
        "texte": "<p>Dans une liste de plusieurs centaines de lignes, faire tourner la molette jusqu'à la bonne "
                 "ligne prend du temps, et l'on dépasse souvent l'endroit cherché. Quand vous connaissez "
                 "l'adresse de la cellule, autant la donner directement à Excel.</p>"
                 "<p><strong>Ce que dit Microsoft.</strong> D'après l'aide d'Excel, on peut atteindre et "
                 "sélectionner une cellule ou une plage en tapant son nom ou sa référence dans la zone Nom, "
                 "située à gauche de la barre de formule, puis en appuyant sur Entrée. La même page indique "
                 "que la touche F5 ouvre la boîte de dialogue Atteindre : on y tape la référence dans la zone "
                 "Référence.</p>"
                 "<p><strong>Une plage entière.</strong> La zone Nom accepte aussi une plage : tapez A1:C20 "
                 "puis Entrée, et Excel sélectionne ces soixante cellules d'un coup. C'est pratique pour "
                 "sélectionner une zone trop grande pour être balayée à la souris.</p>"
                 "<p><strong>Un nom plutôt qu'une adresse.</strong> Si vous avez donné un nom à une cellule ou à "
                 "une plage, tapez ce nom, ou choisissez-le dans la liste qui s'ouvre avec la petite flèche de "
                 "la zone Nom : Excel s'y rend de la même façon. Voyez "
                 "<a href=\"/astuces/nommer-une-cellule/\">nommer une cellule</a>.</p>"
                 "<p><strong>Et le raccourci Ctrl + G ?</strong> La page d'aide de Microsoft cite aussi "
                 "Ctrl + G pour ouvrir la fenêtre Atteindre. Dans un Excel en français, cette combinaison peut "
                 "servir à autre chose (la mise en gras) : la touche F5 est la plus sûre. Sur un ordinateur "
                 "portable, il faut parfois maintenir la touche Fn pour obtenir F5.</p>"
                 "<p><strong>Pour aller au bout d'une liste.</strong> Si vous ne connaissez pas le numéro de la "
                 "ligne et voulez simplement la dernière, le plus rapide est "
                 "<a href=\"/astuces/aller-en-bas-liste-ctrl-fleche/\">Ctrl + flèche vers le bas</a>.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft sur la sélection de cellules "
                 "précises couvre Excel pour Microsoft 365, Excel pour le web, Excel 2024, 2021, 2019 et "
                 "2016.</p>",
        "sheets": "<p>Google Sheets possède la même zone, à gauche de la barre de formule : d'après Google, elle "
                  "permet d'aller directement à des coordonnées ou à une plage nommée. Cliquez dedans, tapez "
                  "A250, puis Entrée. La liste des raccourcis clavier de Google mentionne aussi une boîte de "
                  "dialogue « Accéder à la plage », ouverte par Ctrl + G ; pour vérifier le raccourci sur votre "
                  "ordinateur, ouvrez le menu Aide, puis Raccourcis clavier. Les libellés peuvent varier "
                  "légèrement selon la version de l'interface.</p>",
        "pieges": [
            "Tapez bien l'adresse dans la zone Nom, à gauche de la barre de formule, et non dans une cellule : sinon vous écrivez simplement « A250 » dans la feuille.",
            "Sans la touche Entrée, rien ne se passe : c'est elle qui lance le déplacement.",
            "Si vous tapez un mot qui n'est pas une adresse, par exemple Total, Excel ne cherche pas ce mot : il donne ce nom à la cellule sélectionnée. Pour chercher un texte, utilisez Ctrl + F.",
            "L'adresse commence par la lettre de la colonne, puis le numéro de la ligne, sans espace : A250, et non 250A.",
            "La zone Nom ne dit pas où se trouve une information : elle suppose que vous connaissez déjà l'adresse ou le numéro de la ligne.",
            "Si la cellule visée se trouve dans une ligne ou une colonne masquée, elle est bien sélectionnée, mais vous ne la voyez pas à l'écran.",
        ],
    },
    {
        "slug": "proteger-une-feuille-verrouiller-cellules",
        "titre": "Protéger une feuille Excel et verrouiller seulement certaines cellules",
        "court": "Protéger une feuille, verrouiller des cellules",
        "description": "Déverrouillez d'abord les cellules à remplir (Format de cellule, onglet Protection), puis "
                       "onglet Révision, Protéger la feuille : tout le reste, formules comprises, ne peut plus être "
                       "modifié. Étapes, mot de passe, Google Sheets et pièges.",
        "bref": "Dans Excel, toutes les cellules sont verrouillées au départ, mais ce verrou ne s'applique que "
                "lorsque la feuille est protégée. Sélectionnez donc les cellules qui doivent rester modifiables, "
                "ouvrez Format de cellule, onglet Protection, et décochez Verrouillée. Puis, dans l'onglet "
                "Révision, cliquez sur Protéger la feuille et validez avec OK : seules les cellules déverrouillées "
                "peuvent encore être remplies. Le mot de passe est facultatif.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-31",
        "etapes": [
            "Sélectionnez les cellules que les autres devront pouvoir remplir, par exemple B2:B20 (maintenez Ctrl pour ajouter d'autres zones).",
            "Faites un clic droit sur la sélection et choisissez Format de cellule.",
            "Dans l'onglet Protection, décochez la case Verrouillée, puis validez avec OK.",
            "Ouvrez l'onglet Révision et cliquez sur Protéger la feuille.",
            "Dans la liste « Autoriser tous les utilisateurs de cette feuille à », cochez ce qui reste permis, par exemple Sélectionner les cellules déverrouillées, Trier ou Utiliser le filtre automatique.",
            "Facultatif : saisissez un mot de passe, qui sera demandé pour ôter la protection. Notez-le en lieu sûr.",
            "Validez avec OK, puis essayez de modifier une formule : Excel refuse et affiche un message.",
            "Pour modifier la feuille plus tard : onglet Révision, Ôter la protection de la feuille.",
        ],
        "formules": [],
        "texte": "<p>Vous envoyez un tableau à remplir et il revient avec une formule écrasée par un chiffre tapé "
                 "au mauvais endroit : la protection de la feuille sert à éviter cela. On laisse libres les "
                 "cellules de saisie, et l'on bloque tout le reste.</p>"
                 "<p><strong>Le principe, en deux temps.</strong> Chaque cellule possède une case Verrouillée, "
                 "cochée au départ, dans la fenêtre Format de cellule, onglet Protection. Cette case n'a aucun "
                 "effet tant que la feuille n'est pas protégée. Il faut donc d'abord la décocher pour les "
                 "cellules à remplir, puis protéger la feuille. Pour ouvrir cette fenêtre au clavier, voyez "
                 "<a href=\"/astuces/format-de-cellule-ctrl-1/\">Format de cellule</a>. Selon les pages d'aide, "
                 "la case est écrite Verrouillée ou Verrouillé.</p>"
                 "<p><strong>Ce que dit Microsoft.</strong> D'après l'aide d'Excel, la commande Protéger la "
                 "feuille se trouve dans l'onglet Révision. La fenêtre propose une liste d'actions que l'on "
                 "peut laisser permises : Sélectionner les cellules verrouillées, Sélectionner les cellules "
                 "déverrouillées, Format de cellule, Insérer des lignes, Supprimer les lignes, Trier, Utiliser "
                 "le filtre automatique, entre autres. Une fois la feuille protégée, le bouton devient Ôter la "
                 "protection de la feuille : c'est aussi le moyen de savoir si une feuille est protégée.</p>"
                 "<p><strong>Le mot de passe.</strong> Il est facultatif. Sans mot de passe, n'importe qui peut "
                 "ôter la protection d'un clic : cela suffit contre les erreurs de manipulation. Avec un mot de "
                 "passe, il faut le connaître pour ôter la protection. Microsoft prévient : si vous l'oubliez, "
                 "il ne peut pas être récupéré.</p>"
                 "<p><strong>Ce n'est pas un coffre-fort.</strong> Microsoft précise que la protection d'une "
                 "feuille n'est pas conçue comme une fonctionnalité de sécurité : elle empêche de modifier les "
                 "cellules verrouillées, pas de lire leur contenu. Ne comptez pas sur elle pour cacher des "
                 "informations confidentielles.</p>"
                 "<p><strong>Pour aller plus loin.</strong> La protection bloque les modifications ; pour "
                 "contrôler ce qui est tapé dans les cellules restées libres, ajoutez une "
                 "<a href=\"/astuces/validation-des-donnees/\">validation des données</a>.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft sur la protection d'une feuille "
                 "couvre Excel pour Microsoft 365, Excel pour le web, Excel 2024, 2021, 2019 et 2016. Celle sur "
                 "le verrouillage de zones précises couvre les versions pour ordinateur, de 2016 à "
                 "Microsoft 365.</p>",
        "sheets": "<p>Dans Google Sheets, la logique est inversée : rien n'est verrouillé au départ, et l'on "
                  "protège ce que l'on veut. Ouvrez le menu Données, puis Protéger des feuilles et des plages : "
                  "un panneau s'ouvre à droite. Cliquez sur Ajouter une feuille ou une plage, choisissez Plage "
                  "ou Feuille (pour une feuille, une option permet d'exclure certaines cellules, qui resteront "
                  "modifiables), puis cliquez sur Définir les autorisations. Vous pouvez soit afficher un simple "
                  "avertissement avant toute modification, soit limiter la modification à vous seul ou à "
                  "certaines personnes. D'après Google, il n'est pas possible de protéger des données par mot de "
                  "passe, et cette protection n'est pas une mesure de sécurité : les personnes qui ont accès au "
                  "fichier peuvent toujours en copier le contenu. Les libellés peuvent varier légèrement selon "
                  "la version de l'interface.</p>",
        "pieges": [
            "Si vous protégez la feuille sans avoir rien déverrouillé, plus aucune cellule n'est modifiable : ôtez la protection, déverrouillez les cellules de saisie, puis protégez de nouveau.",
            "Décocher Verrouillée ne change rien tant que la feuille n'est pas protégée : les deux étapes vont ensemble.",
            "Un mot de passe oublié ne peut pas être récupéré par Microsoft : notez-le, ou n'en mettez pas si le but est seulement d'éviter les erreurs.",
            "La protection ne cache rien : les cellules verrouillées restent lisibles, et peuvent en général être copiées.",
            "La protection vaut pour une seule feuille : les autres onglets du classeur restent modifiables tant que vous ne les protégez pas un par un.",
            "Sur une feuille protégée, le tri et le filtre ne fonctionnent que si vous les avez cochés dans la liste des actions permises, et le tri peut encore être refusé si la plage contient des cellules verrouillées.",
            "Plusieurs boutons deviennent gris sur une feuille protégée : ce n'est pas une panne, ôtez la protection le temps de faire vos modifications.",
        ],
    },
    {
        "slug": "zoom-sur-la-selection", "etapes_excel": True,
        "titre": "Zoomer sur un tableau dans Excel : le bouton Zoom sur la sélection",
        "court": "Zoom sur la sélection",
        "description": "Sélectionnez votre tableau, puis onglet Affichage, Zoom sur la sélection : Excel règle le zoom "
                       "pour que ces cellules remplissent la fenêtre. Le bouton 100 % revient à la taille normale. "
                       "Étapes, autres façons de zoomer, Google Sheets et pièges.",
        "bref": "Sélectionnez les cellules à agrandir, par exemple tout votre tableau. Dans l'onglet Affichage, "
                "groupe Zoom, cliquez sur Zoom sur la sélection : Excel choisit lui-même le pourcentage pour que "
                "ces cellules occupent toute la fenêtre. Pour revenir à la taille normale, cliquez sur le bouton "
                "100 %, juste à côté. Le zoom ne change que l'affichage : ni les données ni l'impression ne sont "
                "modifiées.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-30",
        "video": "zoom-sur-la-selection",
        "etapes": [
            "Sélectionnez les cellules que vous voulez voir en grand : faites glisser la souris de la première à la dernière cellule du tableau, par exemple de A1 à C5.",
            "Cliquez sur l'onglet Affichage, dans le ruban.",
            "Dans le groupe Zoom, cliquez sur Zoom sur la sélection : le tableau s'agrandit jusqu'à remplir la fenêtre.",
            "Regardez en bas à droite de la fenêtre : le pourcentage de zoom a changé, par exemple 225 % au lieu de 100 %.",
            "Pour revenir à la taille normale, cliquez sur le bouton 100 % du même groupe Zoom.",
        ],
        "formules": [],
        "texte": "<p>Un petit tableau perdu dans un coin de la feuille, une réunion où l'on partage son écran, des "
                 "chiffres trop petits pour être lus de loin : plutôt que de tâtonner avec le curseur de zoom, "
                 "Excel sait régler le zoom tout seul sur les cellules que vous avez sélectionnées.</p>"
                 "<p><strong>Ce que dit Microsoft.</strong> D'après l'aide d'Excel, le groupe Zoom de l'onglet "
                 "Affichage contient trois boutons. Zoom sur la sélection agrandit au maximum l'affichage des "
                 "cellules sélectionnées. 100 % ramène la feuille à sa taille normale. Zoom ouvre une petite "
                 "fenêtre où l'on choisit un pourcentage précis.</p>"
                 "<p><strong>Dans les deux sens.</strong> La commande ne fait pas que grossir. Si vous "
                 "sélectionnez une très grande plage, Excel réduit au contraire l'affichage pour qu'elle tienne "
                 "entière dans la fenêtre : pratique pour voir d'un coup d'œil un grand planning. Pour "
                 "sélectionner rapidement tout le tableau avant de zoomer, voyez "
                 "<a href=\"/astuces/selectionner-tableau-ctrl-a/\">Ctrl + A</a>.</p>"
                 "<p><strong>Les autres façons de zoomer.</strong> En bas à droite de la fenêtre, dans la barre "
                 "d'état, un curseur de zoom se fait glisser vers la gauche ou la droite ; les boutons – et + "
                 "placés à ses extrémités changent le zoom par petits pas. Beaucoup d'utilisateurs zooment "
                 "aussi en maintenant la touche Ctrl et en faisant tourner la molette de la souris.</p>"
                 "<p><strong>Le zoom ne touche pas au fichier.</strong> Il change seulement la taille à "
                 "l'écran : la taille des caractères, la largeur des colonnes et le résultat à l'impression "
                 "restent les mêmes. Pour faire tenir un tableau sur une page imprimée, le réglage se trouve "
                 "dans la mise en page, pas dans le zoom. Et si ce sont les colonnes qui sont trop étroites, "
                 "voyez plutôt <a href=\"/astuces/ajuster-toutes-les-colonnes/\">élargir toutes les colonnes "
                 "d'un coup</a>.</p>"
                 "<p><strong>Feuille par feuille.</strong> Le zoom se règle pour la feuille affichée : les "
                 "autres onglets du classeur gardent le leur. D'après Microsoft, le niveau de zoom choisi est "
                 "conservé si vous enregistrez le classeur ensuite.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft sur le zoom couvre Excel pour "
                 "Microsoft 365, Excel 2024, 2021, 2019 et 2016. Elle précise qu'Excel pour le web n'a pas de "
                 "groupe Zoom dans son onglet Affichage : dans le navigateur, utilisez le zoom du navigateur "
                 "lui-même, ou ouvrez le fichier dans l'application Excel.</p>",
        "sheets": "<p>À notre connaissance, Google Sheets ne propose pas de commande qui règle le zoom sur les "
                  "cellules sélectionnées. Le zoom se choisit dans le menu Affichage, puis Zoom, ou dans la liste "
                  "de pourcentages de la barre d'outils : il faut donc essayer deux ou trois valeurs pour que "
                  "le tableau remplisse l'écran. Le zoom du navigateur, lui, grossit aussi les menus. Les "
                  "libellés peuvent varier légèrement selon la version de l'interface.</p>",
        "pieges": [
            "Avec une seule cellule sélectionnée, le zoom monte très haut et l'on ne voit plus qu'elle : cliquez sur 100 % pour revenir, puis sélectionnez tout le tableau avant de recommencer.",
            "Le zoom ne change rien à l'impression : une feuille affichée à 225 % s'imprime à la même taille qu'avant.",
            "Le zoom ne s'applique qu'à la feuille affichée : en changeant d'onglet, vous retrouvez le zoom propre à cet onglet.",
            "Si la fenêtre d'Excel est petite, le tableau sera agrandi d'autant moins : agrandissez d'abord la fenêtre, puis cliquez de nouveau sur Zoom sur la sélection.",
            "Dans Excel pour le web, le groupe Zoom n'existe pas dans l'onglet Affichage : ne le cherchez pas, utilisez le zoom du navigateur.",
            "Si vous enregistrez le classeur avec un zoom très fort, la personne qui l'ouvrira le verra ainsi : pensez à revenir à 100 % avant de l'envoyer.",
        ],
    },
    {
        "slug": "validation-des-donnees",
        "titre": "Empêcher la saisie d'une valeur incorrecte dans Excel (validation des données)",
        "court": "Empêcher une saisie incorrecte",
        "description": "Sélectionnez les cellules, puis Données, Validation des données : choisissez ce qui est "
                       "autorisé (nombre entier, date, longueur du texte...) et le message affiché en cas d'erreur. "
                       "Étapes, exemples, Google Sheets et pièges.",
        "bref": "Sélectionnez les cellules à protéger des erreurs de saisie. Dans l'onglet Données, cliquez sur "
                "Validation des données. Dans la zone Autoriser, choisissez le type de valeur accepté, par exemple "
                "Nombre entier, puis fixez les limites, par exemple entre 1 et 100. Validez avec OK : toute valeur "
                "qui sort de ces limites est refusée, avec un message d'erreur que vous pouvez écrire vous-même "
                "dans l'onglet Alerte d'erreur.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-30",
        "etapes": [
            "Sélectionnez les cellules où la saisie doit être contrôlée : par exemple B2:B50, la colonne des quantités.",
            "Dans l'onglet Données, cliquez sur Validation des données.",
            "Dans la zone Autoriser du premier onglet de la fenêtre, choisissez le type de valeur accepté : Nombre entier, Décimal, Liste, Date, Heure, Longueur du texte ou Personnalisé.",
            "Dans la zone Données, choisissez la condition, par exemple « comprise entre », puis saisissez les limites : 1 pour le minimum et 100 pour le maximum.",
            "Facultatif : dans l'onglet Message de saisie, écrivez la consigne qui s'affichera quand on cliquera sur la cellule, par exemple « Quantité entre 1 et 100 ».",
            "Facultatif : dans l'onglet Alerte d'erreur, écrivez le message affiché en cas de saisie incorrecte et choisissez son style.",
            "Validez avec OK, puis essayez de saisir 500 dans une des cellules : Excel refuse la valeur et affiche votre message.",
        ],
        "formules": [
            ("=B2>=AUJOURDHUI()", "Avec Autoriser : Personnalisé. N'accepte qu'une date égale ou postérieure à la date du jour."),
            ("=NB.SI($A$2:$A$100;A2)=1", "Avec Personnalisé, sur la plage A2:A100. Refuse une valeur déjà présente dans la colonne (pas de doublon)."),
            ("=ESTNUM(B2)", "Avec Personnalisé. N'accepte que des nombres, sans limite de valeur."),
            ("=NBCAR(C2)=5", "Avec Personnalisé. N'accepte qu'une saisie de cinq caractères exactement, comme un code postal."),
        ],
        "texte": "<p>Une quantité à 1 000 au lieu de 100, une date tapée comme du texte, un code postal à quatre "
                 "chiffres : ces erreurs de saisie faussent ensuite les totaux et les tris. La validation des "
                 "données les arrête au moment où elles sont tapées.</p>"
                 "<p><strong>Ce que dit Microsoft.</strong> D'après l'aide d'Excel, la zone Autoriser propose : "
                 "Nombre entier, pour n'accepter que des nombres entiers ; Décimal, pour les nombres à "
                 "virgule ; Liste, pour choisir dans une liste déroulante ; Date ; Heure ; Longueur du texte, "
                 "pour limiter le nombre de caractères ; et Personnalisé, pour une formule de votre choix. "
                 "On choisit ensuite une condition dans la zone Données, puis les valeurs demandées. Selon les "
                 "versions, le premier onglet de la fenêtre s'appelle Options ou Paramètres.</p>"
                 "<p><strong>Le message d'erreur.</strong> Dans l'onglet Alerte d'erreur, la zone Style règle "
                 "la sévérité. Toujours d'après Microsoft, le style Arrêt (écrit « Arrêter » dans certaines "
                 "pages d'aide) empêche la saisie d'une valeur non conforme. Les styles Avertissement et "
                 "Informations affichent un message mais n'empêchent pas la saisie. Pour un vrai blocage, "
                 "gardez donc le premier.</p>"
                 "<p><strong>La consigne avant la saisie.</strong> L'onglet Message de saisie affiche une petite "
                 "bulle dès que l'on sélectionne la cellule : c'est le bon endroit pour dire ce qui est attendu, "
                 "avant même l'erreur.</p>"
                 "<p><strong>Avec une formule.</strong> Le type Personnalisé accepte une formule qui répond "
                 "VRAI ou FAUX, écrite pour la première cellule de la sélection : la saisie est acceptée quand "
                 "la réponse est VRAI. C'est le même principe que pour "
                 "<a href=\"/astuces/colorer-ligne-entiere-mise-en-forme-conditionnelle/\">une mise en forme "
                 "conditionnelle avec formule</a>. Quelques exemples figurent plus bas.</p>"
                 "<p><strong>Et la liste déroulante ?</strong> C'est une validation des données de type Liste. "
                 "Elle a sa propre page : <a href=\"/astuces/liste-deroulante/\">créer une liste "
                 "déroulante</a>, et, pour deux listes liées, "
                 "<a href=\"/astuces/liste-deroulante-dependante/\">la liste déroulante dépendante</a>.</p>"
                 "<p><strong>Modifier ou supprimer une règle.</strong> Sélectionnez les cellules, rouvrez "
                 "Données, Validation des données, puis changez les réglages. Le bouton Effacer tout de cette "
                 "fenêtre retire la règle des cellules sélectionnées.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft sur la validation des données couvre "
                 "Excel pour Microsoft 365, Excel pour le web, Excel 2024, 2021, 2019 et 2016, sous Windows "
                 "comme sur Mac.</p>",
        "sheets": "<p>Dans Google Sheets, sélectionnez les cellules, puis cliquez sur Données, Validation des "
                  "données : un panneau s'ouvre à droite. Cliquez sur Ajouter une règle, choisissez un critère "
                  "dans la liste Critères (par exemple un nombre compris entre deux valeurs, une date, ou une "
                  "formule personnalisée), puis ouvrez Options avancées. Sous « Si les données ne sont pas "
                  "valides », choisissez soit d'afficher un simple avertissement, soit de refuser la saisie "
                  "(l'option s'appelle Refuser la saisie ou Rejeter la saisie selon les versions). Terminez "
                  "avec le bouton Terminé. Les libellés peuvent varier légèrement selon la version de "
                  "l'interface.</p>",
        "pieges": [
            "La règle ne contrôle que ce qui est tapé au clavier : une valeur collée depuis une autre cellule peut passer, et le collage peut même remplacer la règle. Collez plutôt les valeurs seules.",
            "Les valeurs déjà présentes avant la création de la règle ne sont pas corrigées ni signalées : vérifiez-les à part.",
            "Avec le style Avertissement ou Informations, la valeur incorrecte peut quand même être validée : pour bloquer, gardez le style Arrêt.",
            "Si le bouton Validation des données est grisé, la feuille est peut-être protégée ou partagée, ou vous êtes en train de modifier une cellule : terminez la saisie avec Entrée ou Échap.",
            "Dans une formule de validation en français, les arguments se séparent par un point-virgule : =NB.SI($A$2:$A$100;A2)=1.",
            "La formule d'une règle Personnalisé s'écrit pour la première cellule de la sélection : si la sélection commence en ligne 2, écrivez A2, pas A1.",
            "Une cellule vide est en général acceptée : la règle ne rend pas la saisie obligatoire.",
        ],
    },
    {
        "slug": "grouper-des-lignes", "etapes_excel": True,
        "titre": "Grouper des lignes dans Excel pour les replier et les déplier d'un clic",
        "court": "Grouper des lignes (Données, Grouper)",
        "description": "Sélectionnez les lignes, puis onglet Données, Grouper : un bouton − apparaît dans la marge "
                       "et replie les lignes d'un clic, sans rien effacer. Étapes, raccourci, niveaux, Dissocier, "
                       "équivalent Google Sheets et pièges.",
        "bref": "Sélectionnez les lignes de détail en faisant glisser la souris sur leurs numéros, ouvrez l'onglet "
                "Données et cliquez sur Grouper. Un bouton − apparaît dans la marge de gauche : un clic replie les "
                "lignes, un clic sur le + qui le remplace les fait revenir. Rien n'est effacé, et les formules "
                "gardent leur résultat. Pour retirer le groupe : Données, Dissocier.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-29",
        "video": "grouper-des-lignes",
        "etapes": [
            "Repérez les lignes de détail à replier : par exemple les lignes 2 à 4, qui contiennent le loyer, les courses et le transport, juste au-dessus de la ligne Total.",
            "Sélectionnez ces lignes entières en faisant glisser la souris sur leurs numéros, à gauche de la feuille. Ne prenez pas la ligne Total.",
            "Ouvrez l'onglet Données puis, dans le groupe Plan, tout à droite du ruban, cliquez sur Grouper.",
            "Si une petite fenêtre vous demande de choisir entre Lignes et Colonnes, laissez Lignes et validez avec OK.",
            "Un trait et un bouton − apparaissent dans la marge, à gauche des numéros : cliquez sur ce bouton pour replier les lignes.",
            "Le bouton devient un + : cliquez dessus pour faire revenir les lignes.",
        ],
        "formules": [],
        "texte": "<p>Un budget détaillé, un devis poste par poste, un suivi mois par mois : le détail est utile "
                 "quand on saisit, et encombrant quand on veut seulement lire les totaux. Grouper des lignes "
                 "ajoute un bouton pour les replier et les rouvrir à volonté, sans passer par un menu.</p>"
                 "<p><strong>Ce que dit Microsoft.</strong> L'aide d'Excel décrit cette fonction sous le nom de "
                 "plan : sous l'onglet Données, dans le groupe Plan, cliquez sur Grouper, sur Lignes, puis sur "
                 "OK. Les symboles du plan apparaissent alors à côté du groupe : les boutons plus et moins "
                 "développent ou réduisent un groupe, et les petits chiffres 1, 2, 3 affichés au-dessus de la "
                 "marge montrent toutes les lignes d'un même niveau d'un seul clic. Sur un écran étroit, le "
                 "groupe Plan peut être réduit à un seul bouton nommé Plan : cliquez dessus pour trouver "
                 "Grouper.</p>"
                 "<p><strong>Des groupes dans des groupes.</strong> Vous pouvez grouper des lignes à l'intérieur "
                 "d'un groupe existant : les mois dans un trimestre, les trimestres dans l'année. D'après "
                 "Microsoft, un plan peut compter jusqu'à huit niveaux.</p>"
                 "<p><strong>Où se place le bouton ?</strong> Par défaut, Excel considère que la ligne de total "
                 "se trouve sous le détail : le bouton s'affiche donc en face de la ligne située juste sous le "
                 "groupe. Si vos totaux sont au-dessus du détail, ouvrez les réglages du plan (la petite flèche "
                 "dans le coin du groupe Plan) et décochez « Lignes de synthèse sous les lignes de détail ».</p>"
                 "<p><strong>Au clavier.</strong> Le raccourci habituellement indiqué sous Windows est "
                 "<kbd>Maj</kbd> + <kbd>Alt</kbd> + <kbd>→</kbd> pour grouper la sélection, et "
                 "<kbd>Maj</kbd> + <kbd>Alt</kbd> + <kbd>←</kbd> pour la dissocier. Nous ne l'avons pas trouvé "
                 "dans la page d'aide de Microsoft consacrée au plan : essayez-le sur votre poste ; s'il ne "
                 "répond pas, le bouton du ruban fonctionne toujours. Si vous avez sélectionné de simples "
                 "cellules et non des lignes entières, Excel demande d'abord s'il faut grouper des lignes ou des "
                 "colonnes.</p>"
                 "<p><strong>Pour les colonnes, c'est pareil.</strong> Sélectionnez des colonnes entières par "
                 "leurs lettres, puis Données, Grouper : le bouton apparaît alors au-dessus des lettres.</p>"
                 "<p><strong>Retirer un groupe.</strong> Sélectionnez les mêmes lignes, puis Données, Dissocier. "
                 "Pour tout enlever d'un coup, Microsoft indique : Données, Dissocier, puis Effacer le plan. "
                 "Dans les deux cas, vos données ne bougent pas : seuls les boutons disparaissent.</p>"
                 "<p><strong>Grouper ou masquer ?</strong> Le résultat à l'écran est le même, mais "
                 "<a href=\"/astuces/masquer-une-colonne/\">masquer une ligne ou une colonne</a> ne laisse qu'un "
                 "discret double trait, alors que le groupe affiche un bouton bien visible : préférez-le pour "
                 "ce que vous ouvrez et refermez souvent. Pour n'afficher que certaines lignes selon leur "
                 "contenu, utilisez plutôt <a href=\"/astuces/filtrer-liste-ctrl-maj-l/\">le filtre</a>. Et "
                 "pour un total qui ne compte que les lignes visibles, voyez "
                 "<a href=\"/astuces/ligne-des-totaux-tableau/\">la ligne des totaux d'un tableau</a>.</p>",
        "sheets": "<p>Dans Google Sheets, sélectionnez les lignes, puis ouvrez le menu Affichage, Regrouper, et "
                  "choisissez Regrouper les lignes (on trouve aussi la commande par un clic droit sur les numéros "
                  "sélectionnés). Un bouton − apparaît dans la marge et replie les lignes d'un clic. Au clavier, "
                  "l'aide de Google indique, sous Windows : Alt + Maj + Flèche vers la droite pour regrouper, "
                  "Alt + Maj + Flèche vers la gauche pour dégrouper, Alt + Maj + Flèche vers le haut pour réduire "
                  "le groupe et Alt + Maj + Flèche vers le bas pour le développer. Sur Mac, remplacez Alt par "
                  "Option. Les libellés peuvent varier légèrement selon la version de l'interface.</p>",
        "pieges": [
            "Ne mettez pas la ligne Total dans le groupe : elle se replierait avec le détail, et il ne resterait rien à lire.",
            "Replier n'est pas protéger : les lignes repliées restent dans le fichier, et n'importe qui peut les rouvrir d'un clic.",
            "Les lignes repliées comptent toujours : une formule SOMME qui porte sur elles donne le même résultat qu'avant.",
            "Le bouton Grouper est grisé ou refuse d'agir à l'intérieur d'un tableau créé avec Ctrl + T : les tableaux ne prennent pas en charge le plan. Utilisez les filtres ou les segments, ou reconvertissez le tableau en plage.",
            "Si vous sélectionnez des cellules au lieu de lignes entières, Excel ouvre une fenêtre : vérifiez que Lignes est bien choisi avant de valider.",
            "Des numéros de lignes qui sautent, par exemple de 1 à 5, avec un + dans la marge : des lignes sont repliées à cet endroit, pas supprimées.",
            "Si les boutons du plan n'apparaissent pas alors que le groupe existe, vérifiez dans Fichier, Options, Options avancées que l'affichage des symboles du plan est coché pour la feuille.",
        ],
    },
    {
        "slug": "liste-deroulante-dependante",
        "titre": "Créer une liste déroulante dépendante d'une autre dans Excel (listes en cascade)",
        "court": "Liste déroulante dépendante (INDIRECT)",
        "description": "Nommez chaque liste de choix comme la catégorie correspondante, puis indiquez "
                       "=INDIRECT(A2) comme source de la deuxième liste déroulante : elle ne propose plus que les "
                       "choix de la catégorie retenue en A2. Étapes, espaces dans les noms, Google Sheets et pièges.",
        "bref": "Préparez une colonne de choix par catégorie, avec le nom de la catégorie en titre, et donnez à "
                "chaque colonne de choix le nom exact de sa catégorie (onglet Formules, Depuis sélection). Créez "
                "la première liste déroulante avec les catégories, par exemple en A2. Pour la seconde, en B2, "
                "choisissez Données, Validation des données, Autoriser : Liste, et saisissez dans Source "
                "=INDIRECT(A2). La liste de B2 ne propose plus que les choix de la catégorie sélectionnée en A2.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-29",
        "etapes": [
            "Dans un coin de la feuille ou sur un autre onglet, préparez vos choix : en E1 Fruits, avec dessous Pomme, Poire, Fraise ; en F1 Légumes, avec dessous Carotte, Poireau, Tomate.",
            "Sélectionnez ces deux colonnes, titres compris (E1:F4), puis ouvrez l'onglet Formules et cliquez sur Depuis sélection, dans le groupe Noms définis.",
            "Dans la fenêtre Créer des noms à partir de la sélection, ne laissez cochée que la case Ligne du haut, puis validez avec OK : la plage E2:E4 s'appelle désormais Fruits, et F2:F4 Légumes.",
            "Cliquez sur A2, puis Données, Validation des données. Dans Autoriser, choisissez Liste ; dans Source, sélectionnez les deux titres, soit <code>=$E$1:$F$1</code>. Validez avec OK.",
            "Choisissez une catégorie en A2, par exemple Fruits : cela évite un message d'erreur à l'étape suivante.",
            "Cliquez sur B2, puis de nouveau Données, Validation des données, Autoriser : Liste. Dans Source, saisissez <code>=INDIRECT(A2)</code> et validez avec OK.",
            "Testez : avec Fruits en A2, la liste de B2 propose Pomme, Poire, Fraise ; avec Légumes, elle propose Carotte, Poireau, Tomate.",
        ],
        "formules": [
            ("=INDIRECT(A2)", "Source de la deuxième liste : renvoie la plage qui porte le nom écrit en A2."),
            ("=INDIRECT($A2)", "Même chose pour toute une colonne : le $ garde la colonne A, le numéro de ligne suit."),
            ("=INDIRECT(SUBSTITUE(A2;\" \";\"_\"))", "Quand la catégorie contient une espace (Fruits rouges), car le nom de plage s'écrit Fruits_rouges."),
            ("=$E$1:$F$1", "Source de la première liste : la ligne de titres des catégories."),
        ],
        "texte": "<p>Choisir une catégorie, puis ne voir dans la cellule voisine que les choix de cette "
                 "catégorie : un rayon puis un produit, un pays puis une ville, un service puis une personne. "
                 "C'est ce qu'on appelle des listes déroulantes dépendantes, ou en cascade. Excel n'a pas de "
                 "bouton pour cela, mais deux outils courants suffisent : les plages nommées et la fonction "
                 "INDIRECT.</p>"
                 "<p><strong>Le principe.</strong> D'après l'aide de Microsoft, INDIRECT « renvoie la référence "
                 "spécifiée par une chaîne de caractères ». Autrement dit, elle transforme un texte en plage. Si "
                 "A2 contient le mot Fruits et qu'une plage s'appelle Fruits, =INDIRECT(A2) désigne cette plage. "
                 "Placée dans la source d'une liste déroulante, la formule fait donc changer la liste chaque "
                 "fois que A2 change.</p>"
                 "<p><strong>Nommer les plages d'un seul geste.</strong> La commande de l'onglet Formules, "
                 "affichée Depuis sélection dans le ruban (Microsoft parle de créer des noms à partir de la "
                 "sélection), donne à chaque colonne le nom écrit dans sa première cellule. Vous pouvez aussi "
                 "nommer chaque plage à la main dans la zone Nom, comme expliqué sur la page "
                 "<a href=\"/astuces/nommer-une-cellule/\">nommer une cellule</a>. Le Gestionnaire de noms, dans "
                 "le même onglet, permet de vérifier ce qui a été créé.</p>"
                 "<p><strong>Attention aux espaces et aux accents.</strong> Un nom de plage ne peut pas contenir "
                 "d'espace : quand le titre est Fruits rouges, Excel crée le nom Fruits_rouges, et "
                 "=INDIRECT(A2) ne le retrouve plus. Deux solutions : écrire les catégories sans espace, ou "
                 "remplacer l'espace à la volée avec =INDIRECT(SUBSTITUE(A2;\" \";\"_\")). Les lettres accentuées "
                 "sont acceptées, mais le nom doit commencer par une lettre et ne pas ressembler à une référence "
                 "de cellule : une catégorie nommée T1 ou 2026 ne peut pas servir de nom.</p>"
                 "<p><strong>Sur toute une colonne.</strong> Pour que chaque ligne ait sa paire de listes, "
                 "sélectionnez B2:B50 avant d'ouvrir la validation et saisissez =INDIRECT($A2) : sans $ devant "
                 "le numéro, la référence s'adapte à chaque ligne, comme l'explique la page "
                 "<a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">bloquer une cellule dans une "
                 "formule</a>.</p>"
                 "<p><strong>Des colonnes de longueurs différentes.</strong> Si vos listes n'ont pas le même "
                 "nombre de choix, nommer toutes les colonnes d'un seul geste inclut des cellules vides dans les "
                 "plus courtes, et la liste déroulante affiche alors des lignes vides à la fin. Dans ce cas, "
                 "nommez chaque colonne séparément, en ne sélectionnant que ses cellules remplies.</p>"
                 "<p><strong>Avec Microsoft 365.</strong> Si vos données sont rangées en deux colonnes (la "
                 "catégorie, puis le choix), la fonction FILTRE peut produire la liste des choix dans une zone à "
                 "part, par exemple =FILTRE(F2:F20;E2:E20=A2) saisie en H2 ; la source de la liste déroulante "
                 "devient alors =$H$2#. Cette méthode évite les noms, mais elle ne sert qu'une seule cellule à "
                 "la fois et demande Excel 2021 ou Microsoft 365. Voyez "
                 "<a href=\"/astuces/unique-trier-filtre-fonctions-dynamiques/\">UNIQUE, TRIER et FILTRE</a>.</p>"
                 "<p><strong>Versions.</strong> La validation des données, les noms et INDIRECT existent dans "
                 "toutes les versions courantes : la page d'aide de Microsoft sur INDIRECT cite Excel pour "
                 "Microsoft 365, Excel pour le web, Excel 2024, 2021, 2019 et 2016. Les bases de la liste "
                 "déroulante simple sont détaillées sur la page "
                 "<a href=\"/astuces/liste-deroulante/\">créer une liste déroulante</a>.</p>",
        "sheets": "<p>Dans Google Sheets, la méthode INDIRECT ne se transpose pas telle quelle : le critère "
                  "Menu déroulant (depuis une plage) attend une plage, pas une formule. La solution la plus "
                  "répandue passe par une zone intermédiaire. Dans une cellule libre, par exemple H2, saisissez "
                  "<code>=FILTER(F2:F20;E2:E20=A2)</code>, avec les catégories en colonne E et les choix en "
                  "colonne F : la zone affiche les choix de la catégorie retenue en A2. Créez ensuite le menu "
                  "déroulant de B2 (Insertion, Menu déroulant, ou Données, Validation des données) avec le "
                  "critère Menu déroulant (depuis une plage) et la plage H2:H20. Cette méthode sert une ligne à "
                  "la fois : pour une colonne entière, il faut une zone intermédiaire par ligne. Les libellés "
                  "peuvent varier légèrement selon la version de l'interface.</p>",
        "pieges": [
            "Le nom de la plage doit être écrit exactement comme la catégorie de la première liste : Legumes et Légumes ne sont pas le même nom.",
            "Une espace dans la catégorie fait échouer INDIRECT, car le nom de plage contient un trait de soulignement à la place : utilisez SUBSTITUE ou évitez les espaces.",
            "Si A2 est vide quand vous créez la seconde liste, Excel prévient que la source est en erreur : acceptez de continuer, ou choisissez d'abord une catégorie.",
            "Changer la catégorie ne vide pas la cellule voisine : après être passé de Fruits à Légumes, l'ancien choix Pomme reste affiché tant que vous ne le remplacez pas.",
            "Dans Excel en français, les arguments se séparent par un point-virgule : =INDIRECT(SUBSTITUE(A2;\" \";\"_\")).",
            "INDIRECT ne lit pas un classeur fermé : gardez les listes de choix dans le même fichier que les listes déroulantes.",
            "Renommer ou supprimer une plage nommée casse la liste sans avertissement : vérifiez le Gestionnaire de noms si une liste ne s'ouvre plus.",
        ],
    },
    {
        "slug": "masquer-une-colonne", "etapes_excel": True,
        "titre": "Masquer une colonne dans Excel sans la supprimer (et la réafficher)",
        "court": "Masquer une colonne (clic droit)",
        "description": "Clic droit sur la lettre de la colonne, puis Masquer : la colonne disparaît de l'écran sans "
                       "être effacée. Pour la revoir, double-cliquez sur le double trait. Étapes, lignes, "
                       "raccourcis, équivalent Google Sheets et pièges.",
        "bref": "Cliquez avec le bouton droit sur la lettre de la colonne, en haut de la feuille, puis sur Masquer. "
                "La colonne disparaît de l'écran, mais ses données restent dans le classeur et les formules qui "
                "s'en servent continuent de fonctionner. Pour la faire revenir, double-cliquez sur le double trait "
                "qui a pris sa place entre les deux lettres voisines. La même méthode fonctionne pour une ligne.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-28",
        "video": "masquer-une-colonne",
        "etapes": [
            "Repérez la lettre de la colonne à cacher, tout en haut de la feuille : par exemple B, qui contient vos prix d'achat.",
            "Cliquez avec le bouton droit sur cette lettre : la colonne entière est sélectionnée et un menu s'ouvre.",
            "Dans ce menu, cliquez sur Masquer : la colonne disparaît, et les lettres passent directement de A à C.",
            "Un double trait apparaît entre A et C : il signale qu'une colonne est masquée à cet endroit.",
            "Pour la faire revenir, double-cliquez sur ce double trait. Autre méthode : sélectionnez les colonnes A et C en faisant glisser la souris sur leurs lettres, cliquez avec le bouton droit sur la sélection, puis sur Afficher.",
        ],
        "formules": [],
        "texte": "<p>Une colonne de prix d'achat, de marges ou de calculs intermédiaires n'a pas toujours sa place "
                 "à l'écran : on veut montrer le tableau à un client, l'imprimer, ou simplement y voir plus clair. "
                 "La supprimer casserait les formules qui s'en servent. La masquer la retire seulement de "
                 "l'affichage.</p>"
                 "<p><strong>Ce que dit Microsoft.</strong> D'après l'aide d'Excel : sélectionnez une ou plusieurs "
                 "colonnes, cliquez avec le bouton droit sur la sélection, puis choisissez Masquer. Pour les "
                 "réafficher, sélectionnez les colonnes adjacentes aux colonnes masquées, cliquez avec le bouton "
                 "droit et choisissez Afficher ; vous pouvez aussi double-cliquer sur la ligne double située "
                 "entre les deux colonnes. La même page précise que cette ligne double indique qu'une colonne "
                 "est masquée.</p>"
                 "<p><strong>Plusieurs colonnes d'un coup.</strong> Faites glisser la souris sur plusieurs lettres "
                 "pour sélectionner des colonnes voisines. Pour des colonnes qui ne se touchent pas, maintenez la "
                 "touche Ctrl enfoncée en cliquant sur chaque lettre. Un seul clic droit, puis Masquer, les cache "
                 "toutes.</p>"
                 "<p><strong>Pour une ligne, c'est pareil.</strong> Cliquez avec le bouton droit sur le numéro de "
                 "la ligne, à gauche de la feuille, puis sur Masquer. Un double trait apparaît entre les deux "
                 "numéros voisins, et les commandes pour la réafficher sont les mêmes.</p>"
                 "<p><strong>Par le ruban.</strong> Le même réglage se trouve dans l'onglet Accueil : bouton "
                 "Format du groupe Cellules, puis Masquer et afficher. Ce chemin est pratique quand la colonne A "
                 "ou la ligne 1 est masquée, car il n'y a alors rien à sélectionner à sa gauche ou au-dessus.</p>"
                 "<p><strong>Au clavier.</strong> La liste des raccourcis d'Excel publiée par Microsoft indique "
                 "Ctrl + 0 pour masquer les colonnes sélectionnées et Ctrl + 9 pour masquer les lignes "
                 "sélectionnées. Microsoft précise que cette liste est écrite pour la disposition de clavier "
                 "américaine : sur un clavier français, où les chiffres du haut demandent la touche Maj, ces "
                 "raccourcis peuvent ne pas répondre de la même façon. Essayez-les sur votre poste ; s'ils ne "
                 "font rien, le clic droit fonctionne partout.</p>"
                 "<p><strong>Masquer n'est pas grouper, ni filtrer.</strong> Une colonne masquée reste dans la "
                 "feuille : une somme qui porte sur elle garde le même résultat. Si vous cachez et rouvrez "
                 "souvent les mêmes colonnes, la commande Grouper de l'onglet Données ajoute un petit bouton pour "
                 "les replier et les déplier d'un clic. Et pour n'afficher que certaines lignes selon leur "
                 "contenu, utilisez plutôt <a href=\"/astuces/filtrer-liste-ctrl-maj-l/\">le filtre</a>.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft sur le masquage des lignes et des "
                 "colonnes couvre Excel pour Microsoft 365, Excel 2024, 2021, 2019 et 2016, sous Windows comme "
                 "sur Mac. Pour garder vos titres visibles pendant que vous faites défiler la feuille, voyez "
                 "aussi <a href=\"/astuces/figer-premiere-ligne/\">figer la première ligne</a>.</p>",
        "sheets": "<p>Dans Google Sheets, cliquez avec le bouton droit sur la lettre de la colonne, puis sur "
                  "Masquer la colonne. De petites flèches apparaissent alors de part et d'autre de l'endroit où "
                  "elle se trouvait : un clic dessus la réaffiche. Au clavier, l'aide de Google donne, sous "
                  "Windows : Ctrl + Alt + 0 pour masquer la colonne et Ctrl + Alt + 9 pour masquer la ligne, "
                  "puis Ctrl + Maj + 0 et Ctrl + Maj + 9 pour les réafficher. Sur Mac, remplacez Ctrl par ⌘ et "
                  "Alt par Option. Là aussi, selon votre clavier, ces combinaisons peuvent ne pas répondre : "
                  "le clic droit reste le plus sûr.</p>",
        "pieges": [
            "Masquer ne protège rien : toute personne qui ouvre le fichier peut réafficher la colonne en deux clics. N'envoyez pas un classeur qui contient des données confidentielles simplement masquées.",
            "Les données masquées comptent toujours : une formule SOMME qui porte sur une colonne ou une ligne masquée donne le même résultat qu'avant.",
            "Si vous copiez une plage qui enjambe une colonne masquée, cette colonne est en général copiée avec le reste : vérifiez ce que vous collez ailleurs.",
            "Des lettres qui sautent, par exemple de A à C, ne sont pas un bug : repérez le double trait, une colonne est masquée à cet endroit.",
            "Si la colonne A est masquée, il n'y a rien à sélectionner à sa gauche : passez par Accueil, Format, Masquer et afficher, ou sélectionnez toute la feuille avant de choisir Afficher.",
            "Ne confondez pas avec une colonne très étroite : si le double-clic ne suffit pas, élargissez-la en faisant glisser son bord droit.",
        ],
    },
    {
        "slug": "colorer-ligne-entiere-mise-en-forme-conditionnelle",
        "titre": "Colorer une ligne entière selon la valeur d'une cellule dans Excel",
        "court": "Colorer une ligne entière selon une cellule",
        "description": "Sélectionnez le tableau, puis Accueil, Mise en forme conditionnelle, Nouvelle règle, "
                       "« Utiliser une formule », et saisissez =$C2=\"Payé\" : toute la ligne se colore. "
                       "Étapes, rôle du signe $, exemples, Google Sheets et pièges.",
        "bref": "Sélectionnez toutes les lignes de données, par exemple A2:D20. Dans l'onglet Accueil, cliquez sur "
                "Mise en forme conditionnelle, puis Nouvelle règle, et choisissez « Utiliser une formule pour "
                "déterminer pour quelles cellules le format sera appliqué ». Saisissez =$C2=\"Payé\", choisissez "
                "une couleur avec le bouton Format et validez. Le signe $ devant la lettre C est la clé : il "
                "oblige chaque cellule de la ligne à regarder la colonne C.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-28",
        "etapes": [
            "Sélectionnez toutes les lignes à colorer, sans la ligne de titres : par exemple A2:D20, avec le client en A, le montant en B, le statut en C et l'échéance en D.",
            "Dans l'onglet Accueil, cliquez sur Mise en forme conditionnelle, puis sur Nouvelle règle.",
            "Dans la fenêtre, choisissez le type de règle « Utiliser une formule pour déterminer pour quelles cellules le format sera appliqué ».",
            "Dans la zone « Appliquer une mise en forme aux valeurs pour lesquelles cette formule est vraie », saisissez <code>=$C2=\"Payé\"</code> : un signe $ devant la lettre C, aucun devant le 2.",
            "Cliquez sur le bouton Format, choisissez une couleur de remplissage, puis validez avec OK.",
            "Validez encore avec OK : toutes les lignes dont la colonne C contient Payé se colorent sur toute leur largeur.",
            "Modifiez un statut pour vérifier : la couleur de la ligne suit aussitôt.",
        ],
        "formules": [
            ("=$C2=\"Payé\"", "Colore la ligne quand la colonne C contient le mot Payé."),
            ("=$D2<AUJOURDHUI()", "Colore la ligne quand la date d'échéance de la colonne D est dépassée."),
            ("=ET($C2<>\"Payé\";$D2<AUJOURDHUI())", "Colore seulement les lignes en retard : échéance dépassée et statut différent de Payé."),
            ("=$B2>=1000", "Colore la ligne quand le montant de la colonne B atteint 1 000."),
            ("=$C2=\"\"", "Colore les lignes dont le statut n'est pas encore rempli."),
        ],
        "texte": "<p>Les règles toutes faites de la mise en forme conditionnelle colorent la cellule qui contient "
                 "la valeur, et elle seule. Pour qu'une facture payée passe en vert d'un bout à l'autre, ou "
                 "qu'une tâche en retard ressorte sur toute sa ligne, il faut une règle fondée sur une "
                 "formule.</p>"
                 "<p><strong>Le principe.</strong> D'après l'aide de Microsoft, ce type de règle attend une "
                 "formule qui commence par le signe égal et qui répond VRAI ou FAUX. Excel applique la couleur "
                 "partout où la réponse est VRAI. La formule s'écrit pour la première cellule de la sélection, "
                 "ici A2, et Excel l'adapte à toutes les autres, exactement comme une formule que l'on "
                 "recopie.</p>"
                 "<p><strong>Tout tient au signe $.</strong> Dans =$C2=\"Payé\", le $ placé devant la lettre "
                 "fige la colonne : qu'il s'agisse de A2, B2 ou D2, chaque cellule de la ligne va lire C2. "
                 "Le numéro de ligne, lui, n'a pas de $ : il doit changer, pour que la ligne 3 lise C3 et la "
                 "ligne 4, C4. Avec $C$2, tout le tableau dépendrait de la seule cellule C2 ; avec C2 sans $, "
                 "chaque colonne regarderait une colonne différente. Le fonctionnement du signe $ est détaillé "
                 "sur la page <a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">bloquer une cellule dans "
                 "une formule</a>.</p>"
                 "<p><strong>Attention à la saisie.</strong> Si vous cliquez sur une cellule pendant que vous "
                 "écrivez la formule dans la fenêtre, Excel insère une référence entièrement figée, du type "
                 "$C$2. Retirez alors le $ placé devant le numéro de ligne.</p>"
                 "<p><strong>Plusieurs couleurs.</strong> Créez une règle par cas : une pour Payé en vert, une "
                 "pour En retard en rouge. Toutes les règles se retrouvent dans Accueil, Mise en forme "
                 "conditionnelle, Gérer les règles. Cette fenêtre, le Gestionnaire des règles de mise en forme "
                 "conditionnelle, permet de modifier une règle, de la supprimer et de corriger la plage "
                 "concernée dans la colonne « S'applique à ».</p>"
                 "<p><strong>Majuscules et texte exact.</strong> La comparaison avec le signe égal ne tient pas "
                 "compte des majuscules : payé et Payé donnent le même résultat. En revanche, une espace en trop "
                 "à la fin du mot suffit à faire échouer la règle. Une "
                 "<a href=\"/astuces/liste-deroulante/\">liste déroulante</a> dans la colonne du statut évite ce "
                 "genre d'écart.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft sur la mise en forme conditionnelle "
                 "couvre Excel pour Microsoft 365, Excel pour le web, Excel 2024, 2021, 2019 et 2016. Pour "
                 "colorer seulement les cellules, et non la ligne, les règles toutes faites suffisent : voyez "
                 "<a href=\"/astuces/valeurs-negatives-en-rouge/\">les valeurs négatives en rouge</a> ou "
                 "<a href=\"/astuces/reperer-les-doublons/\">repérer les doublons</a>.</p>",
        "sheets": "<p>Dans Google Sheets, la méthode est la même. D'après l'aide de Google : sélectionnez la "
                  "plage, cliquez sur Format, puis sur Mise en forme conditionnelle ; un panneau s'ouvre à droite. "
                  "Dans le menu « Mettre en forme les cellules si », choisissez « La formule personnalisée est », "
                  "saisissez la formule, par exemple <code>=$C2=\"Payé\"</code>, choisissez la couleur, puis "
                  "cliquez sur OK. L'aide de Google donne elle-même l'exemple d'une ligne entière colorée avec "
                  "une formule de ce type, et rappelle que le signe $ sert à figer la référence. Les libellés "
                  "peuvent varier légèrement selon la version de l'interface.</p>",
        "pieges": [
            "Sans le $ devant la lettre de colonne, seule une partie de la ligne se colore, ou les couleurs paraissent décalées : écrivez $C2, pas C2.",
            "Avec $C$2, tout le tableau se colore ou reste blanc d'un bloc, car toutes les lignes lisent la même cellule : retirez le $ devant le numéro.",
            "Le numéro de ligne de la formule doit être celui de la première ligne sélectionnée : si la sélection commence en ligne 2, écrivez $C2. Sinon la couleur tombe une ligne trop haut ou trop bas.",
            "N'oubliez pas le signe égal au début, ni les guillemets autour du texte : =$C2=\"Payé\".",
            "Dans Excel en français, les arguments d'une fonction se séparent par un point-virgule : =ET($C2<>\"Payé\";$D2<AUJOURDHUI()).",
            "Une couleur de remplissage posée à la main reste en dessous : la règle la recouvre quand elle s'applique, et la couleur d'origine réapparaît quand elle ne s'applique plus.",
            "Quand plusieurs règles colorent la même ligne, l'ordre de la liste dans Gérer les règles décide laquelle l'emporte : placez en haut la plus importante.",
        ],
    },
    {
        "slug": "changer-onglet-ctrl-page-suivante", "etapes_excel": True,
        "titre": "Changer d'onglet au clavier dans Excel : Ctrl + Page suivante",
        "court": "Changer d'onglet (Ctrl + Pg suiv)",
        "description": "Appuyez sur Ctrl + Page suivante pour passer à la feuille suivante du classeur, et sur "
                       "Ctrl + Page précédente pour revenir. Étapes, ordinateurs portables, sélection de plusieurs "
                       "feuilles, équivalent Google Sheets (Alt + Flèche bas) et pièges.",
        "bref": "Maintenez la touche Ctrl et appuyez sur Page suivante (Pg suiv) : Excel affiche la feuille "
                "suivante du classeur, celle dont l'onglet est juste à droite. Ctrl + Page précédente (Pg préc) "
                "revient à la feuille de gauche. En gardant Ctrl enfoncée, vous pouvez appuyer plusieurs fois de "
                "suite pour parcourir tous les onglets. Dans Google Sheets, le raccourci est Alt + Flèche bas "
                "et Alt + Flèche haut.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-27",
        "video": "changer-onglet-ctrl-page-suivante",
        "etapes": [
            "Ouvrez un classeur qui contient plusieurs feuilles, par exemple Janvier, Février et Mars.",
            "Maintenez la touche <kbd>Ctrl</kbd> enfoncée et appuyez sur <kbd>Pg suiv</kbd> (Page suivante) : Excel affiche la feuille suivante, celle dont l'onglet se trouve juste à droite.",
            "Appuyez de nouveau sur <kbd>Pg suiv</kbd> sans relâcher <kbd>Ctrl</kbd> pour avancer encore d'un onglet.",
            "Pour revenir en arrière, appuyez sur <kbd>Ctrl</kbd> + <kbd>Pg préc</kbd> (Page précédente) : Excel affiche la feuille de gauche.",
            "Relâchez <kbd>Ctrl</kbd> quand vous êtes sur la bonne feuille : vous pouvez saisir ou lire vos données tout de suite.",
        ],
        "formules": [],
        "texte": "<p>Un classeur avec une feuille par mois, par client ou par projet oblige à passer sans cesse "
                 "d'un onglet à l'autre. À la souris, il faut viser un petit onglet en bas de l'écran, puis "
                 "revenir à ses cellules. Au clavier, deux touches suffisent, et les mains ne quittent pas "
                 "le clavier.</p>"
                 "<p><strong>Les deux raccourcis.</strong> La liste des raccourcis clavier d'Excel publiée par "
                 "Microsoft les donne ainsi : Ctrl + Pg. suiv. pour atteindre la feuille suivante d'un classeur, "
                 "Ctrl + Pg. préc pour atteindre la feuille précédente. « Suivante » veut dire l'onglet situé "
                 "à droite, « précédente » celui de gauche.</p>"
                 "<p><strong>Où sont ces touches ?</strong> Sur un clavier complet, Page suivante et Page "
                 "précédente se trouvent dans le petit bloc de six touches, au-dessus des flèches. Selon les "
                 "claviers, elles sont marquées Pg suiv et Pg préc, Page Down et Page Up (PgDn, PgUp), ou d'une "
                 "flèche barrée de petits traits. Sur beaucoup d'ordinateurs portables, elles partagent la "
                 "touche des flèches haut et bas : il faut alors ajouter la touche Fn, ce qui donne "
                 "Ctrl + Fn + Flèche bas et Ctrl + Fn + Flèche haut.</p>"
                 "<p><strong>Parcourir tout le classeur.</strong> Rien n'oblige à relâcher Ctrl entre deux "
                 "appuis. Gardez-la enfoncée et appuyez plusieurs fois sur Pg suiv : les feuilles défilent une "
                 "à une. Arrivé au dernier onglet, le raccourci ne fait plus rien : il ne revient pas au "
                 "premier, il faut repartir dans l'autre sens avec Pg préc.</p>"
                 "<p><strong>Avec Maj, on sélectionne.</strong> D'après la même liste de Microsoft, "
                 "Ctrl + Maj + Page suivante sélectionne la feuille active et la feuille suivante. C'est utile "
                 "pour agir sur plusieurs feuilles à la fois, mais c'est aussi un piège : tant que plusieurs "
                 "feuilles sont sélectionnées, ce que vous tapez est écrit dans toutes (voir les pièges plus "
                 "bas).</p>"
                 "<p><strong>Ajouter une feuille au clavier.</strong> Toujours d'après Microsoft, Maj + F11 "
                 "insère une nouvelle feuille de calcul.</p>"
                 "<p><strong>Sur Mac.</strong> Les listes de raccourcis d'Excel pour Mac indiquent en général "
                 "Option + Flèche droite pour la feuille suivante et Option + Flèche gauche pour la précédente. "
                 "Nous n'avons pas pu le contrôler sur toutes les versions : essayez-le sur la vôtre.</p>"
                 "<p><strong>Pour aller plus loin au clavier.</strong> À l'intérieur d'une feuille, "
                 "<a href=\"/astuces/aller-en-bas-liste-ctrl-fleche/\">Ctrl + Flèche</a> saute au bout d'une "
                 "liste, et <a href=\"/astuces/selectionner-tableau-ctrl-a/\">Ctrl + A</a> sélectionne tout le "
                 "tableau autour de la cellule.</p>",
        "sheets": "<p>Dans Google Sheets, le raccourci est différent. D'après l'aide de Google, sous Windows : "
                  "Alt + Flèche bas pour passer à la feuille suivante, Alt + Flèche haut pour la feuille "
                  "précédente. Sur Mac : Option + Flèche bas et Option + Flèche haut (Option + Flèche droite et "
                  "Option + Flèche gauche sur un MacBook). Sur un Chromebook : Ctrl + Maj + Recherche + Flèche "
                  "bas ou Flèche haut. Autre raccourci pratique quand les feuilles sont nombreuses : "
                  "Alt + Maj + K (Option + Maj + K sur Mac) affiche la liste de toutes les feuilles.</p>",
        "pieges": [
            "Sans la touche Ctrl, Page suivante fait seulement défiler la feuille d'un écran vers le bas : c'est bien Ctrl qui fait changer d'onglet.",
            "Sur un ordinateur portable, si rien ne se passe, cherchez la mention Pg suiv ou PgDn sur les touches fléchées et ajoutez la touche Fn.",
            "Ne confondez pas avec Ctrl + Maj + Page suivante, qui sélectionne plusieurs feuilles : le mot Groupe apparaît alors dans la barre de titre, et toute saisie s'applique à toutes les feuilles sélectionnées. Pour en sortir, cliquez avec le bouton droit sur un onglet sélectionné, puis sur Dissocier les feuilles.",
            "Arrivé au dernier onglet, le raccourci ne revient pas au premier : repartez dans l'autre sens avec Ctrl + Page précédente.",
            "Les feuilles masquées sont ignorées : le raccourci passe directement à la feuille visible suivante.",
            "Dans Google Sheets, Ctrl + Page suivante ne change pas de feuille : dans la plupart des navigateurs, cette combinaison passe à l'onglet suivant du navigateur. Utilisez Alt + Flèche bas.",
        ],
    },
    {
        "slug": "graphique-deux-axes-axe-secondaire",
        "titre": "Graphique à deux axes dans Excel : ajouter un axe secondaire",
        "court": "Graphique à deux axes (axe secondaire)",
        "description": "Cliquez sur le graphique, puis Création de graphique, Modifier le type de graphique, "
                       "Graphique combiné, et cochez Axe secondaire pour la série à placer à droite. Étapes, "
                       "titres des axes, quand l'utiliser, Google Sheets et pièges.",
        "bref": "Cliquez sur le graphique, ouvrez l'onglet Création de graphique et cliquez sur Modifier le type "
                "de graphique. Choisissez Graphique combiné, cochez la case Axe secondaire en face de la série "
                "dont les valeurs sont très différentes des autres, donnez-lui le type Courbes, puis validez "
                "avec OK. Cette série se lit alors sur une deuxième échelle, à droite du graphique.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-27",
        "etapes": [
            "Créez d'abord un graphique avec vos deux séries : par exemple les mois en colonne A, le chiffre d'affaires en colonne B et le nombre de commandes en colonne C.",
            "Cliquez sur le graphique pour le sélectionner : les onglets propres aux graphiques apparaissent dans le ruban.",
            "Ouvrez l'onglet Création de graphique (appelé Création dans certaines versions) et cliquez sur Modifier le type de graphique.",
            "Dans la fenêtre, choisissez la catégorie Graphique combiné.",
            "En bas de la fenêtre, chaque série a sa ligne : cochez la case Axe secondaire en face de la série à lire sur la deuxième échelle.",
            "Dans la liste déroulante de cette même série, choisissez un type en courbes, et laissez l'autre série en colonnes.",
            "Cliquez sur OK : la deuxième échelle s'affiche à droite du graphique.",
        ],
        "formules": [],
        "texte": "<p>Un chiffre d'affaires en dizaines de milliers d'euros et un nombre de commandes qui tourne "
                 "autour de cent : placées sur la même échelle, les commandes deviennent une ligne plate collée "
                 "en bas du graphique. L'axe secondaire règle le problème en donnant à cette série sa propre "
                 "échelle, affichée à droite.</p>"
                 "<p><strong>Quand s'en servir.</strong> D'après l'aide de Microsoft, un axe vertical secondaire "
                 "est utile dans deux cas : quand les valeurs varient beaucoup d'une série à l'autre, ou quand "
                 "le graphique mélange des données de nature différente, par exemple un prix et un volume. "
                 "Microsoft précise que cet axe convient bien à un graphique qui combine des colonnes et une "
                 "courbe.</p>"
                 "<p><strong>Pourquoi mélanger colonnes et courbe.</strong> Si les deux séries sont dessinées "
                 "de la même façon, le lecteur ne sait plus laquelle se lit à gauche et laquelle se lit à "
                 "droite. Avec des colonnes pour l'une et une courbe pour l'autre, la différence saute aux "
                 "yeux.</p>"
                 "<p><strong>Dès la création.</strong> Vous pouvez aussi partir directement d'un graphique "
                 "combiné : sélectionnez vos données, ouvrez l'onglet Insertion et, dans le groupe Graphiques, "
                 "utilisez le bouton du graphique combiné, puis « Créer un graphique combiné personnalisé ». "
                 "Vous retrouvez la même fenêtre, avec la case Axe secondaire pour chaque série.</p>"
                 "<p><strong>Par le clic droit.</strong> Autre chemin : cliquez avec le bouton droit sur la "
                 "série dans le graphique, choisissez Mettre en forme une série de données, puis l'option Axe "
                 "secondaire dans le volet qui s'ouvre à droite.</p>"
                 "<p><strong>Nommez les deux axes.</strong> Un graphique à deux échelles sans titres d'axes est "
                 "presque toujours mal lu. Cliquez sur le graphique puis, dans l'onglet Création de graphique, "
                 "sur Ajouter un élément de graphique et Titres des axes : ajoutez un titre à l'axe vertical "
                 "principal et un autre à l'axe vertical secondaire, par exemple « Chiffre d'affaires (€) » et "
                 "« Nombre de commandes ».</p>"
                 "<p><strong>Retirer l'axe secondaire.</strong> Refaites le même chemin et décochez la case Axe "
                 "secondaire : la série revient sur l'échelle de gauche.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft sur l'axe secondaire couvre Excel "
                 "pour Microsoft 365, Excel 2024 et Excel 2021, sous Windows comme sur Mac. Les libellés "
                 "peuvent varier légèrement d'une version à l'autre. Si vous débutez avec les graphiques, "
                 "commencez par la page <a href=\"/astuces/creer-un-graphique-choisir-le-type/\">créer un "
                 "graphique et choisir le bon type</a>.</p>",
        "sheets": "<p>Dans Google Sheets, d'après l'aide de Google : double-cliquez sur le graphique, puis, dans "
                  "le panneau qui s'ouvre à droite, cliquez sur Personnaliser et sur Séries. À côté de "
                  "« Appliquer à », choisissez la série à déplacer, puis, sous « Axe », choisissez l'axe de "
                  "droite. Une rubrique consacrée à l'axe vertical de droite permet ensuite de le régler. "
                  "L'aide précise que ce deuxième axe vertical est proposé pour les graphiques en courbes, en "
                  "aires et en colonnes, et qu'il n'est pas possible d'ajouter un deuxième axe horizontal.</p>",
        "pieges": [
            "Avec deux échelles, l'endroit où les deux tracés se croisent ne veut rien dire : il dépend seulement du réglage des axes. Ne tirez pas de conclusion d'un croisement.",
            "Sans titres d'axes, personne ne sait quelle série se lit à gauche et laquelle à droite : ajoutez toujours les deux titres.",
            "Ne dessinez pas les deux séries de la même façon : gardez des colonnes pour l'une et une courbe pour l'autre.",
            "Un axe secondaire n'a d'intérêt que pour des ordres de grandeur ou des unités différents. Pour deux séries comparables, il fausse la comparaison.",
            "Si la case Axe secondaire n'apparaît pas, vérifiez le type du graphique : elle est proposée pour les graphiques combinés, pas pour un graphique en secteurs par exemple.",
            "Au-delà de deux mesures, le graphique devient difficile à lire : préférez deux graphiques placés côte à côte.",
        ],
    },
    {
        "slug": "nommer-une-cellule", "etapes_excel": True,
        "titre": "Nommer une cellule dans Excel pour écrire =B4*TVA au lieu de =B4*$B$1",
        "court": "Nommer une cellule (=B4*TVA)",
        "description": "Cliquez sur la cellule, tapez un nom dans la zone Nom, à gauche de la barre de formule, puis "
                       "validez avec Entrée : vous pouvez ensuite écrire =B4*TVA. Étapes, règles des noms, "
                       "Gestionnaire de noms, plages nommées de Google Sheets et pièges.",
        "bref": "Cliquez sur la cellule à nommer, par exemple B1, qui contient le taux de TVA. Cliquez dans la zone "
                "Nom, à l'extrémité gauche de la barre de formule, tapez TVA et validez avec Entrée. Vous pouvez "
                "maintenant écrire =B4*TVA au lieu de =B4*$B$1 : la formule se lit toute seule, et le nom ne se "
                "décale pas quand vous la recopiez.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-26",
        "video": "nommer-une-cellule",
        "etapes": [
            "Cliquez sur la cellule à nommer, par exemple B1, qui contient le taux de TVA (20 %).",
            "Cliquez dans la zone Nom, à l'extrémité gauche de la barre de formule : c'est la case qui affiche B1.",
            "Tapez le nom voulu, sans espace, par exemple TVA.",
            "Validez avec <kbd>Entrée</kbd>. Sans cette touche, le nom n'est pas enregistré.",
            "Dans une autre cellule, écrivez votre formule avec le nom : =B4*TVA, puis validez avec <kbd>Entrée</kbd>.",
            "Recopiez la formule vers le bas : B4 devient B5, B6, B7, mais TVA désigne toujours la cellule B1.",
        ],
        "formules": [
            ("=B4*TVA", "Le prix hors taxes de B4 multiplié par la cellule nommée TVA : le montant de la TVA."),
            ("=B4*(1+TVA)", "Le prix toutes taxes comprises."),
            ("=B4*$B$1", "La même formule sans nom : elle fonctionne aussi, mais il faut aller voir ce que contient B1."),
            ("=SOMME(Ventes)", "Un nom peut aussi désigner une plage entière, ici une plage nommée Ventes."),
        ],
        "texte": "<p>Une formule comme =B4*$B$1 est juste, mais elle ne dit pas ce qu'elle calcule : il faut "
                 "aller voir ce qui se trouve en B1. En donnant un nom à cette cellule, la même formule devient "
                 "=B4*TVA. Vous la relirez sans effort dans six mois, et la personne qui reprendra votre fichier "
                 "aussi.</p>"
                 "<p><strong>La zone Nom.</strong> C'est la petite case située à l'extrémité gauche de la barre "
                 "de formule, celle qui affiche d'habitude la référence de la cellule sélectionnée. D'après "
                 "l'aide de Microsoft, il suffit de sélectionner la cellule, de taper un nom dans cette zone et "
                 "d'appuyer sur Entrée. Une fois le nom créé, la zone Nom l'affiche à la place de B1 quand vous "
                 "cliquez sur la cellule.</p>"
                 "<p><strong>Un nom ne se décale pas.</strong> L'aide de Microsoft le précise : par défaut, les "
                 "noms utilisent des références absolues. Autrement dit, TVA se comporte comme $B$1 : quand vous "
                 "recopiez la formule vers le bas, le nom continue de désigner la même cellule. Vous n'avez plus "
                 "à penser aux dollars, ni à la touche "
                 "<a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">F4</a>.</p>"
                 "<p><strong>Les règles à respecter.</strong> Toujours d'après Microsoft : le premier caractère "
                 "doit être une lettre, un trait de soulignement (_) ou une barre oblique inverse ; le nom ne "
                 "peut pas contenir d'espace ; il ne peut pas être identique à une référence de cellule, comme "
                 "Z$100 ; il peut compter jusqu'à 255 caractères ; et Excel ne fait pas de différence entre "
                 "majuscules et minuscules. Pour séparer deux mots, écrivez Taux_TVA ou TauxTVA.</p>"
                 "<p><strong>Le nom dans la formule.</strong> Quand vous tapez les premières lettres d'un nom "
                 "dans une formule, Excel le propose dans la liste qui s'affiche sous la cellule, au milieu des "
                 "fonctions : vous pouvez le choisir dans cette liste au lieu de le taper en entier.</p>"
                 "<p><strong>Modifier ou supprimer un nom.</strong> Ouvrez l'onglet Formules et, dans le groupe "
                 "Noms définis, cliquez sur Gestionnaire de noms. La fenêtre liste tous les noms du classeur : "
                 "le bouton Modifier permet de changer un nom ou la cellule qu'il désigne, le bouton Supprimer "
                 "de le retirer. Le bouton Définir un nom, dans le même groupe, est l'autre façon de créer un "
                 "nom, avec plus d'options que la zone Nom.</p>"
                 "<p><strong>Aller quelque part.</strong> La zone Nom sert aussi à se déplacer : ouvrez sa "
                 "liste déroulante et choisissez un nom, Excel sélectionne aussitôt la cellule ou la plage "
                 "correspondante.</p>"
                 "<p><strong>Versions.</strong> Les pages d'aide de Microsoft sur les noms couvrent Excel pour "
                 "Microsoft 365, Excel 2024, Excel 2021, Excel 2019 et Excel 2016, sous Windows comme sur Mac, "
                 "ainsi qu'Excel pour le web. Pour calculer une TVA pas à pas, voyez aussi la page "
                 "<a href=\"/astuces/calculer-tva-ht-ttc/\">passer du HT au TTC</a>.</p>",
        "sheets": "<p>Dans Google Sheets, on parle de plages nommées. D'après l'aide de Google : sélectionnez la "
                  "ou les cellules à nommer, ouvrez le menu Données et cliquez sur « Plages nommées ». Un panneau "
                  "s'affiche à droite : saisissez le nom, puis cliquez sur OK. Le nom s'utilise ensuite de la "
                  "même façon dans une formule, par exemple =B4*TVA. Les règles sont un peu plus strictes que "
                  "dans Excel : seulement des lettres, des chiffres et des traits de soulignement, pas d'espace "
                  "ni de ponctuation, pas de chiffre en premier caractère, 250 caractères au plus, et rien qui "
                  "ressemble à une référence comme A1.</p>",
        "pieges": [
            "Vous avez tapé le nom puis cliqué ailleurs ? Il n'est pas enregistré : il faut valider avec Entrée dans la zone Nom.",
            "Les espaces sont interdits : « Taux TVA » est refusé, écrivez Taux_TVA ou TauxTVA.",
            "Un nom ne peut pas ressembler à une référence de cellule : TVA1 ou AB12 sont refusés, car ce sont des cellules de la feuille.",
            "Si vous tapez dans la zone Nom un nom qui existe déjà, Excel ne le déplace pas : il sélectionne la cellule qui porte déjà ce nom. Pour le modifier, passez par le Gestionnaire de noms.",
            "Une formule qui utilise un nom supprimé ou mal orthographié affiche l'erreur #NOM? : vérifiez l'orthographe, ou recréez le nom.",
            "D'après Microsoft, les lettres C et R seules (ainsi que c et r) ne peuvent pas servir de nom.",
        ],
    },
    {
        "slug": "creer-un-graphique-choisir-le-type",
        "titre": "Créer un graphique dans Excel et choisir le bon type",
        "court": "Créer un graphique et choisir son type",
        "description": "Sélectionnez vos données, ouvrez l'onglet Insertion et cliquez sur Graphiques recommandés : "
                       "Excel propose des graphiques adaptés. Colonnes, courbes, secteurs ou barres : quel type "
                       "pour quelles données, comment en changer, Google Sheets et pièges.",
        "bref": "Sélectionnez vos données, titres compris, ouvrez l'onglet Insertion et cliquez sur Graphiques "
                "recommandés. Cliquez sur une proposition pour voir son aperçu, puis sur OK. Pour comparer des "
                "catégories, choisissez des colonnes ou des barres ; pour une évolution dans le temps, une "
                "courbe ; pour les parts d'un total, un graphique en secteurs.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-26",
        "etapes": [
            "Sélectionnez les cellules à représenter, en incluant la ligne de titres et la colonne des libellés : par exemple de A1 à B7 pour des mois et des ventes.",
            "Ouvrez l'onglet Insertion et, dans le groupe Graphiques, cliquez sur Graphiques recommandés.",
            "Dans l'onglet Graphiques recommandés de la fenêtre, cliquez sur une proposition pour afficher son aperçu avec vos données.",
            "Si aucune proposition ne convient, cliquez sur l'onglet Tous les graphiques pour voir tous les types disponibles.",
            "Cliquez sur le graphique choisi, puis sur OK : il s'ajoute sur la feuille.",
            "Utilisez les boutons qui apparaissent en haut à droite du graphique (Éléments de graphique, Styles de graphique, Filtres de graphique) pour ajouter un titre ou des étiquettes, changer l'apparence ou masquer des données.",
        ],
        "formules": [],
        "texte": "<p>Créer un graphique prend quelques secondes. Le plus difficile est de choisir le bon : un "
                 "graphique mal choisi peut rendre des chiffres simples plus confus qu'un tableau. Le bouton "
                 "Graphiques recommandés fait une première sélection à partir de vos données, mais c'est à "
                 "vous de savoir ce que vous voulez montrer.</p>"
                 "<p><strong>Comparer des catégories : colonnes ou barres.</strong> Les ventes par produit, les "
                 "dépenses par poste : un graphique en colonnes convient presque toujours. Excel le range sous "
                 "le nom d'histogramme. Quand les libellés sont longs, préférez le graphique à barres, qui est "
                 "le même tourné à l'horizontale : d'après l'aide de Microsoft, il est indiqué lorsque les "
                 "étiquettes des axes sont longues.</p>"
                 "<p><strong>Montrer une évolution : courbes.</strong> Un chiffre d'affaires mois par mois, un "
                 "poids ou une température jour après jour : d'après Microsoft, les graphiques en courbes sont "
                 "idéaux pour afficher des tendances à intervalles réguliers. Le temps se lit de gauche à "
                 "droite, et la pente montre tout de suite si cela monte ou descend.</p>"
                 "<p><strong>Montrer les parts d'un total : secteurs.</strong> Le fameux camembert n'est adapté "
                 "que dans un cas précis. Microsoft le conseille quand vous n'avez qu'une seule série de "
                 "données, aucune valeur négative, presque aucune valeur nulle et pas plus de sept "
                 "catégories. Au-delà, les parts deviennent trop fines pour être comparées : un graphique à "
                 "barres trié sera plus lisible.</p>"
                 "<p><strong>Relier deux mesures : nuage de points.</strong> Pour voir si deux séries de nombres "
                 "varient ensemble, par exemple le budget publicitaire et les ventes, c'est le nuage de points "
                 "qu'il faut : chaque point est placé selon deux valeurs numériques.</p>"
                 "<p><strong>Changer d'avis.</strong> Rien n'est définitif. Cliquez sur le graphique, ouvrez "
                 "l'onglet Création de graphique qui apparaît dans le ruban (son nom varie un peu selon la "
                 "version) et cliquez sur Modifier le type de graphique : vous retrouvez la même fenêtre, et "
                 "vos données ne sont pas touchées.</p>"
                 "<p><strong>Plus vite encore.</strong> Pour un premier aperçu, le raccourci "
                 "<a href=\"/astuces/graphique-en-une-touche-alt-f1/\">Alt + F1</a> crée le graphique par "
                 "défaut en une touche. Et pour une simple tendance à côté d'un chiffre, un "
                 "<a href=\"/astuces/graphique-sparkline/\">mini-graphique dans une cellule</a> suffit "
                 "souvent.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft sur les graphiques recommandés "
                 "couvre Excel pour Microsoft 365, Excel 2024, Excel 2021, Excel 2019 et Excel 2016.</p>",
        "sheets": "<p>Dans Google Sheets, sélectionnez les cellules à inclure, ouvrez le menu Insertion et "
                  "cliquez sur Graphique. Sheets choisit un type lui-même et ouvre un panneau à droite. Pour en "
                  "changer, d'après l'aide de Google : double-cliquez sur le graphique, ouvrez l'onglet de "
                  "configuration du panneau, cliquez sur la flèche sous « Type de graphique » et choisissez un "
                  "graphique dans la liste. L'onglet Personnaliser sert ensuite à modifier le titre, dans la "
                  "rubrique « Titre du graphique et des axes ».</p>",
        "pieges": [
            "N'incluez pas la ligne de total dans la sélection : elle apparaîtrait comme une colonne géante qui écrase toutes les autres.",
            "Un graphique en secteurs avec dix ou quinze parts est illisible : au-delà de sept catégories, passez aux barres.",
            "Une courbe suppose un ordre, en général le temps. Pour des catégories sans ordre (des villes, des produits), utilisez des colonnes : relier les points n'aurait pas de sens.",
            "Méfiez-vous des effets 3D : ils déforment les proportions et rendent les valeurs plus difficiles à comparer.",
            "Sans la ligne de titres dans la sélection, la légende affiche Série1, Série2 : sélectionnez toujours les titres avec les données.",
            "Un graphique sans titre oblige à deviner ce qu'il montre : ajoutez-en un avec le bouton Éléments de graphique.",
        ],
    },
    {
        "slug": "segments-filtrer-tableau", "etapes_excel": True,
        "titre": "Segments dans Excel : des boutons pour filtrer un tableau en un clic",
        "court": "Segments : filtrer avec des boutons",
        "description": "Cliquez dans le tableau, ouvrez l'onglet Insertion, cliquez sur Segment et cochez une "
                       "colonne : Excel affiche un bouton par valeur, et un clic filtre le tableau. Étapes, "
                       "sélection multiple, effacer le filtre, Google Sheets et pièges.",
        "bref": "Cliquez dans un tableau créé avec Ctrl + T, ouvrez l'onglet Insertion et cliquez sur Segment. "
                "Dans la boîte Insérer des segments, cochez la colonne qui servira de filtre, par exemple Ville, "
                "puis validez avec OK. Un panneau apparaît avec un bouton par ville : cliquez sur Lyon, le "
                "tableau n'affiche plus que les lignes de Lyon. Maintenez Ctrl pour choisir plusieurs boutons.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-25",
        "video": "segments-filtrer-tableau",
        "etapes": [
            "Vos données doivent être dans un tableau : cliquez dans la liste et appuyez sur <kbd>Ctrl</kbd> + <kbd>T</kbd>, puis validez, si ce n'est pas déjà fait.",
            "Cliquez sur n'importe quelle cellule du tableau.",
            "Ouvrez l'onglet Insertion et cliquez sur Segment.",
            "Dans la boîte de dialogue Insérer des segments, cochez la ou les colonnes qui serviront de filtre, par exemple Ville, puis cliquez sur OK.",
            "Un segment apparaît pour chaque colonne cochée, avec un bouton par valeur. Cliquez sur un bouton, par exemple Lyon : le tableau n'affiche plus que les lignes correspondantes.",
            "Pour afficher plusieurs valeurs à la fois, maintenez la touche <kbd>Ctrl</kbd> enfoncée et cliquez sur les boutons voulus.",
            "Pour tout réafficher, cliquez sur l'icône Effacer le filtre, en haut à droite du segment.",
        ],
        "formules": [],
        "texte": "<p>Le filtre classique fonctionne bien, mais il oblige à ouvrir une petite flèche, à décocher, "
                 "à recocher, puis à valider. Un segment fait le même travail avec des boutons toujours "
                 "visibles : un clic sur Lyon, un clic sur Paris, et le tableau suit. C'est aussi beaucoup "
                 "plus lisible : on voit d'un coup d'œil quel filtre est actif.</p>"
                 "<p><strong>Il faut d'abord un tableau.</strong> Les segments s'appliquent aux données mises "
                 "sous forme de tableau et aux tableaux croisés dynamiques, pas à une simple plage de "
                 "cellules. Si votre liste n'est pas encore un tableau, transformez-la avec "
                 "<a href=\"/astuces/liste-en-tableau-ctrl-t/\">Ctrl + T</a>. Une fois dans le tableau, vous "
                 "trouverez aussi le bouton Insérer un segment dans l'onglet Création de tableau.</p>"
                 "<p><strong>Un segment par colonne.</strong> D'après l'aide de Microsoft, Excel crée un "
                 "segment pour chaque champ coché dans la boîte Insérer des segments. Avec un segment Ville et "
                 "un segment Produit, vous combinez les deux : un clic sur Lyon, un clic sur Stylos, et seules "
                 "les ventes de stylos à Lyon restent affichées.</p>"
                 "<p><strong>Plusieurs boutons à la fois.</strong> Maintenez Ctrl et cliquez sur chaque valeur "
                 "à afficher. Pour revenir à la liste complète, cliquez sur l'icône Effacer le filtre du "
                 "segment.</p>"
                 "<p><strong>Un total qui suit.</strong> Un segment applique un vrai filtre au tableau. Si vous "
                 "avez affiché la <a href=\"/astuces/ligne-des-totaux-tableau/\">ligne des totaux</a>, elle ne "
                 "compte donc que les lignes laissées visibles par le segment.</p>"
                 "<p><strong>Déplacer ou retirer le segment.</strong> Le segment est un objet posé sur la "
                 "feuille : faites-le glisser où vous voulez, à côté du tableau plutôt que dessus. Pour le "
                 "retirer, sélectionnez-le et appuyez sur Suppr, ou faites un clic droit et choisissez la "
                 "commande Supprimer. Vos données ne sont pas touchées.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft sur les segments couvre Excel pour "
                 "Microsoft 365, Excel 2024, Excel 2021 et Excel pour le web, sous Windows comme sur Mac. Les "
                 "segments de tableau existent depuis Excel 2013.</p>",
        "sheets": "<p>Google Sheets propose aussi des segments : menu Données, puis « Ajouter un segment ». "
                  "D'après l'aide de Google, on choisit ensuite, à droite, la colonne qui servira de filtre, "
                  "puis on clique sur le segment pour choisir « Filtrer par condition » ou « Filtrer par "
                  "valeurs », en décochant les valeurs à masquer. Ce n'est donc pas un bouton par valeur comme "
                  "dans Excel, mais une liste à cocher. Un segment ne filtre qu'une colonne : ajoutez-en "
                  "plusieurs pour filtrer sur plusieurs colonnes. Toujours d'après l'aide, le segment agit sur "
                  "les graphiques et les tableaux croisés dynamiques de la feuille qui utilisent les mêmes "
                  "données, mais pas sur les formules.</p>",
        "pieges": [
            "Votre liste n'est pas un tableau ? Le segment ne peut pas s'y appliquer : transformez-la d'abord avec Ctrl + T.",
            "Un bouton reste actif tant que vous ne l'avez pas effacé : si des lignes semblent avoir disparu, regardez d'abord vos segments et cliquez sur Effacer le filtre.",
            "Supprimer le segment ne supprime aucune donnée, mais pensez à effacer le filtre avant, pour être sûr de retrouver toutes vos lignes.",
            "Sans la touche Ctrl, un clic sur un deuxième bouton remplace le premier choix au lieu de s'y ajouter.",
            "Évitez les segments sur une colonne aux valeurs presque toutes différentes (montants, numéros de facture) : vous obtiendriez un bouton par ligne. Ils sont faits pour les catégories : ville, mois, statut, vendeur.",
            "Dans Google Sheets, le segment ne modifie pas le résultat des formules de la feuille : elles continuent de calculer sur toutes les lignes.",
        ],
    },
    {
        "slug": "tableau-croise-dynamique-pas-a-pas",
        "titre": "Créer un tableau croisé dynamique dans Excel, pas à pas",
        "court": "Créer un tableau croisé dynamique",
        "description": "Cliquez dans vos données, onglet Insertion, Tableau croisé dynamique, OK, puis cochez les "
                       "champs : Excel calcule les totaux par catégorie sans aucune formule. Préparation des "
                       "données, zones Lignes, Colonnes et Valeurs, actualisation, Google Sheets et pièges.",
        "bref": "Cliquez dans votre liste, ouvrez l'onglet Insertion et cliquez sur Tableau croisé dynamique. "
                "Gardez Nouvelle feuille de calcul et validez avec OK. Dans le volet Champs de tableau croisé "
                "dynamique, cochez par exemple Ville et Ventes : Excel affiche aussitôt le total des ventes "
                "par ville, sans formule. Vos données d'origine ne sont pas modifiées.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-25",
        "etapes": [
            "Préparez la liste : une ligne de titres tout en haut, un titre dans chaque colonne, pas de cellules fusionnées, une ligne par vente, par dépense ou par commande.",
            "Cliquez sur une cellule de la liste.",
            "Ouvrez l'onglet Insertion et cliquez sur Tableau croisé dynamique.",
            "Vérifiez la plage proposée, gardez l'option Nouvelle feuille de calcul et cliquez sur OK.",
            "Dans le volet Champs de tableau croisé dynamique, à droite, cochez le champ à regrouper, par exemple Ville : il se place dans la zone Lignes.",
            "Cochez le champ à additionner, par exemple Ventes : il se place dans la zone Valeurs, et le total par ville s'affiche.",
            "Pour croiser avec un second critère, faites glisser un autre champ, par exemple Produit, dans la zone Colonnes.",
        ],
        "formules": [],
        "texte": "<p>Un tableau croisé dynamique, souvent abrégé en TCD, sert à résumer une longue liste : le "
                 "total des ventes par ville, le nombre de commandes par mois, la dépense moyenne par "
                 "catégorie. Il fait peur à cause de son nom, mais il se construit en cochant des cases, et il "
                 "ne touche jamais aux données d'origine : si le résultat ne vous plaît pas, décochez et "
                 "recommencez.</p>"
                 "<p><strong>Des données bien rangées.</strong> D'après l'aide de Microsoft, les données "
                 "doivent être organisées en colonnes, chaque colonne ayant un en-tête non vide, sur une seule "
                 "ligne, sans double ligne de titres ni cellules fusionnées. Microsoft conseille aussi de "
                 "mettre la liste sous forme de tableau, par exemple avec "
                 "<a href=\"/astuces/liste-en-tableau-ctrl-t/\">Ctrl + T</a> : les lignes ajoutées plus tard "
                 "seront alors prises en compte à l'actualisation.</p>"
                 "<p><strong>Les zones.</strong> Le volet Champs de tableau croisé dynamique liste vos titres "
                 "de colonnes en haut, et des zones en bas. Lignes : les catégories affichées les unes sous "
                 "les autres. Colonnes : les catégories affichées côte à côte. Valeurs : les nombres à "
                 "calculer. Une dernière zone, Filtres, sert à n'afficher qu'une partie des données. Quand "
                 "vous cochez un champ, Excel le range lui-même : d'après l'aide, les champs non numériques "
                 "vont dans Lignes, les dates dans Colonnes et les champs numériques dans Valeurs. Vous pouvez "
                 "ensuite les faire glisser d'une zone à l'autre.</p>"
                 "<p><strong>Changer le calcul.</strong> Par défaut, un champ numérique est additionné, et un "
                 "champ de texte est compté. Pour obtenir une moyenne, un maximum ou un nombre, cliquez sur la "
                 "flèche à droite du champ dans la zone Valeurs, puis sur Paramètres des champs de valeurs, et "
                 "choisissez le calcul. La même boîte de dialogue contient un onglet Afficher les valeurs, "
                 "qui permet par exemple d'afficher chaque total en pourcentage du total général.</p>"
                 "<p><strong>Actualiser.</strong> C'est la différence majeure avec une formule : un tableau "
                 "croisé dynamique ne se recalcule pas tout seul. Après avoir modifié ou ajouté des données, "
                 "faites un clic droit dans le tableau croisé dynamique et choisissez Actualiser. Le bouton "
                 "Actualiser tout du ruban met à jour tous ceux du classeur.</p>"
                 "<p><strong>Aller plus loin.</strong> Pour filtrer le résultat avec des boutons, ajoutez un "
                 "<a href=\"/astuces/segments-filtrer-tableau/\">segment</a>. Et si vous préférez un résultat "
                 "qui se met à jour sans rien faire, les formules "
                 "<a href=\"/astuces/somme-si/\">SOMME.SI</a> et "
                 "<a href=\"/astuces/somme-si-ens/\">SOMME.SI.ENS</a> calculent elles aussi un total par "
                 "catégorie.</p>",
        "sheets": "<p>Dans Google Sheets, sélectionnez les cellules de vos données (chaque colonne doit avoir un "
                  "en-tête), puis ouvrez le menu Insertion et cliquez sur « Tableau croisé dynamique ». Dans "
                  "le panneau latéral, cliquez sur Ajouter à côté de Lignes ou de Colonnes pour choisir un "
                  "champ, puis sur Ajouter à côté de Valeurs pour choisir le nombre à calculer. D'après "
                  "l'aide de Google, le tableau croisé dynamique se met à jour quand vous modifiez les "
                  "cellules d'origine : il n'y a pas de bouton Actualiser à utiliser. Sheets peut aussi "
                  "proposer des tableaux tout faits dans la rubrique Suggestions du panneau.</p>",
        "pieges": [
            "Vous avez modifié les données et les totaux n'ont pas bougé ? Dans Excel, c'est normal : faites un clic droit dans le tableau croisé dynamique, puis Actualiser.",
            "Une colonne sans titre empêche la création : Excel signale un nom de champ non valide. Donnez un titre à chaque colonne.",
            "Les lignes ajoutées sous la liste ne sont pas prises en compte si la source est une simple plage : mettez la liste sous forme de tableau avant de créer le tableau croisé dynamique.",
            "Excel affiche un nombre de lignes au lieu d'une somme ? La colonne contient du texte ou des nombres enregistrés comme du texte : corrigez-les, ou changez le calcul dans Paramètres des champs de valeurs.",
            "Le volet des champs a disparu ? Cliquez simplement dans le tableau croisé dynamique : il ne s'affiche que lorsqu'une de ses cellules est sélectionnée.",
            "On ne peut pas taper une valeur à la main dans un tableau croisé dynamique : corrigez la donnée dans la liste d'origine, puis actualisez.",
        ],
    },
    {
        "slug": "ligne-des-totaux-tableau", "etapes_excel": True,
        "titre": "Ligne des totaux d'un tableau Excel : un total qui suit vos filtres, en une case à cocher",
        "court": "Ligne des totaux d'un tableau",
        "description": "Cliquez dans le tableau, ouvrez l'onglet Création de tableau et cochez Ligne des totaux : "
                       "Excel ajoute le total en bas, et il ne compte que les lignes affichées quand vous filtrez. "
                       "Étapes, autres calculs (moyenne, nombre, max), Google Sheets et pièges.",
        "bref": "Cliquez dans un tableau créé avec Ctrl + T, ouvrez l'onglet Création de tableau et cochez la case "
                "Ligne des totaux. Une ligne Total apparaît sous le tableau, avec la somme de la dernière colonne. "
                "Cliquez sur une cellule de cette ligne pour choisir un autre calcul dans la liste déroulante. "
                "Excel y écrit une formule SOUS.TOTAL : quand vous filtrez le tableau, le total ne tient compte "
                "que des lignes affichées.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-24",
        "video": "ligne-des-totaux-tableau",
        "etapes": [
            "Vos données doivent être dans un tableau : cliquez dans la liste et appuyez sur <kbd>Ctrl</kbd> + <kbd>T</kbd>, puis validez, si ce n'est pas déjà fait.",
            "Cliquez sur n'importe quelle cellule du tableau.",
            "Ouvrez l'onglet Création de tableau, qui n'apparaît dans le ruban que lorsqu'une cellule du tableau est sélectionnée. Dans les versions plus anciennes, il s'appelle Création, sous Outils de tableau.",
            "Cochez la case Ligne des totaux : une ligne Total s'ajoute en bas du tableau, avec la somme de la dernière colonne.",
            "Pour totaliser une autre colonne, cliquez sur sa cellule dans la ligne Total, puis sur la flèche qui apparaît, et choisissez Somme.",
            "Dans cette même liste, choisissez un autre calcul si besoin, par exemple Moyenne, Nombre, Max ou Min.",
        ],
        "formules": [
            ("=SOUS.TOTAL(109;[Ventes])", "La formule qu'Excel écrit lui-même dans la ligne des totaux : 109 désigne la somme, [Ventes] la colonne du tableau."),
        ],
        "texte": "<p>Sous une liste, le réflexe est d'écrire une formule SOMME. Elle fonctionne, mais elle a deux "
                 "défauts : elle continue d'additionner les lignes masquées par un filtre, et il faut la "
                 "déplacer ou la corriger quand la liste s'allonge. La ligne des totaux d'un tableau règle les "
                 "deux problèmes d'un coup, sans rien taper.</p>"
                 "<p><strong>Il faut d'abord un tableau.</strong> La case Ligne des totaux n'existe que pour "
                 "les données mises sous forme de tableau. Si votre liste est encore une simple plage, "
                 "transformez-la avec <a href=\"/astuces/liste-en-tableau-ctrl-t/\">Ctrl + T</a> : c'est "
                 "l'affaire de deux touches.</p>"
                 "<p><strong>Un total qui suit les filtres.</strong> D'après l'aide de Microsoft, la ligne des "
                 "totaux utilise par défaut la fonction SOUS.TOTAL, qui permet d'inclure ou d'ignorer les lignes "
                 "masquées. Pour une somme, Excel écrit =SOUS.TOTAL(109;[Ventes]). Résultat : si vous "
                 "<a href=\"/astuces/filtrer-liste-ctrl-maj-l/\">filtrez le tableau</a> pour n'afficher que les "
                 "ventes de Lyon, le total affiche la somme de Lyon, et il revient au total général dès que "
                 "vous retirez le filtre.</p>"
                 "<p><strong>Un calcul différent par colonne.</strong> Chaque cellule de la ligne Total possède "
                 "sa propre liste déroulante. Vous pouvez afficher la somme des montants dans une colonne, le "
                 "nombre de lignes dans une autre et une moyenne dans une troisième. La dernière entrée de la "
                 "liste (« Autres fonctions » ou « Plus de fonctions », selon la version) donne accès à toutes "
                 "les fonctions d'Excel, et vous pouvez aussi taper votre propre formule dans la cellule.</p>"
                 "<p><strong>Au clavier.</strong> Dans Excel pour Windows, le raccourci Ctrl + Maj + T affiche ou "
                 "masque en principe la ligne des totaux quand une cellule du tableau est sélectionnée. S'il ne "
                 "réagit pas dans votre version, la case à cocher fait le même travail.</p>"
                 "<p><strong>La retirer.</strong> Décochez simplement Ligne des totaux : la ligne disparaît, vos "
                 "données ne sont pas touchées.</p>",
        "sheets": "<p>Google Sheets propose aussi des tableaux : menu Format, puis « Convertir en tableau ». "
                  "D'après l'aide de Google, un pied de tableau peut être affiché : ouvrez le menu du tableau "
                  "(la flèche à côté de son nom), cliquez sur « Mise en forme du tableau » et cochez « Afficher "
                  "le pied de page du tableau ». L'aide ne détaille pas les calculs proposés dans ce pied de "
                  "page ; pour un total qui suit les filtres à coup sûr, écrivez sous vos données "
                  "=SOUS.TOTAL(109;C2:C7), la fonction existe dans Sheets avec la même écriture.</p>",
        "sheets_formule": "=SOUS.TOTAL(109;C2:C7)",
        "pieges": [
            "La case Ligne des totaux reste introuvable ? L'onglet Création de tableau ne s'affiche que si la cellule sélectionnée se trouve dans un tableau.",
            "Par défaut, seule la dernière colonne reçoit un total. Pour les autres, cliquez sur la cellule voulue dans la ligne Total et choisissez le calcul dans la liste.",
            "Quand la ligne des totaux est affichée, ce que vous tapez juste en dessous n'entre plus dans le tableau. Pour ajouter une ligne, placez-vous dans la dernière cellule de données et appuyez sur Tab, ou insérez une ligne dans le tableau.",
            "Si la dernière colonne contient du texte, Excel y affiche un nombre de lignes au lieu d'une somme : c'est normal, changez de calcul ou de colonne.",
            "Une formule SOMME écrite à côté du tableau continue, elle, de compter les lignes masquées par un filtre : ne soyez pas surpris de voir deux totaux différents.",
        ],
    },
    {
        "slug": "fractionner-texte-split",
        "titre": "FRACTIONNER.TEXTE dans Excel (SPLIT dans Google Sheets) : couper un texte avec une formule",
        "court": "FRACTIONNER.TEXTE et SPLIT",
        "description": "=FRACTIONNER.TEXTE(A2;\" \") coupe le texte de A2 à chaque espace et range les morceaux dans "
                       "les cellules voisines. Syntaxe, découpage en lignes, séparateurs répétés, versions "
                       "concernées, SPLIT dans Google Sheets et pièges.",
        "bref": "Tapez =FRACTIONNER.TEXTE(A2;\" \") : Excel coupe le contenu de A2 à chaque espace et place chaque "
                "morceau dans une cellule, vers la droite. Le deuxième argument est le séparateur, entre "
                "guillemets : une espace, une virgule, un tiret. Le résultat se met à jour quand le texte "
                "change. La fonction existe dans Microsoft 365, Excel 2024 et Excel pour le web. Dans Google "
                "Sheets, utilisez =SPLIT(A2;\" \").",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-24",
        "etapes": [
            "Vérifiez que les cellules situées à droite de la formule sont vides : le résultat s'y étend.",
            "Avec « Marie Dupont » en A2, tapez en B2 =FRACTIONNER.TEXTE(A2;\" \") puis validez avec <kbd>Entrée</kbd> : Marie s'affiche en B2, Dupont en C2.",
            "Changez le séparateur selon vos données : \"-\" pour une référence comme FR-2026-0417, \";\" pour une ligne de fichier CSV, \", \" pour une liste séparée par des virgules.",
            "Pour ranger les morceaux les uns sous les autres plutôt que côte à côte, laissez le deuxième argument vide et indiquez le séparateur en troisième position : =FRACTIONNER.TEXTE(A2;;\", \").",
            "Recopiez la formule vers le bas pour traiter les lignes suivantes.",
        ],
        "formules": [
            ("=FRACTIONNER.TEXTE(A2;\" \")", "Coupe A2 à chaque espace, un morceau par colonne."),
            ("=FRACTIONNER.TEXTE(A2;\"-\")", "FR-2026-0417 devient FR, 2026 et 0417 dans trois cellules."),
            ("=FRACTIONNER.TEXTE(A2;;\", \")", "Coupe à chaque virgule suivie d'une espace, un morceau par ligne."),
            ("=FRACTIONNER.TEXTE(A2;\" \";;VRAI)", "Le quatrième argument VRAI ignore les séparateurs qui se suivent : deux espaces d'affilée ne créent pas de cellule vide."),
        ],
        "texte": "<p>Découper un texte se faisait longtemps avec des assemblages de GAUCHE, DROITE, STXT et CHERCHE, "
                 "ou avec l'outil Convertir, qui n'agit qu'une fois. FRACTIONNER.TEXTE fait le même travail en "
                 "une seule formule, et le résultat suit les modifications du texte d'origine.</p>"
                 "<p><strong>La syntaxe.</strong> D'après l'aide de Microsoft, la fonction accepte six "
                 "arguments, dont deux seulement sont nécessaires au quotidien : le texte à couper et le "
                 "séparateur de colonnes. Viennent ensuite, tous facultatifs : le séparateur de lignes ; VRAI "
                 "pour ignorer les séparateurs consécutifs (par défaut, FAUX, ce qui crée une cellule vide) ; "
                 "1 pour ne pas tenir compte des majuscules et minuscules dans le séparateur (par défaut 0, "
                 "qui les distingue) ; enfin la valeur à afficher dans les cases manquantes d'un découpage en "
                 "lignes et en colonnes, qui est #N/A par défaut.</p>"
                 "<p><strong>Le séparateur peut compter plusieurs caractères.</strong> Avec \", \" (une virgule "
                 "et une espace), Excel coupe uniquement là où les deux caractères se suivent. Pour une liste "
                 "comme « Lyon, Paris, Nantes », cela évite de garder une espace au début de chaque ville.</p>"
                 "<p><strong>Le résultat s'étend tout seul.</strong> Comme "
                 "<a href=\"/astuces/unique-trier-filtre-fonctions-dynamiques/\">UNIQUE, TRIER et FILTRE</a>, "
                 "FRACTIONNER.TEXTE est une fonction dynamique : la formule est écrite dans une cellule, les "
                 "morceaux remplissent les cellules voisines. L'opération inverse se fait avec "
                 "<a href=\"/astuces/joindre-texte-assembler-avec-separateur/\">JOINDRE.TEXTE</a>.</p>"
                 "<p><strong>Si votre version ne l'a pas.</strong> La fonction n'est disponible que dans "
                 "Microsoft 365, Excel 2024 et Excel pour le web. Dans les versions plus anciennes, utilisez "
                 "l'outil <a href=\"/astuces/separer-colonne-en-deux-convertir/\">Convertir</a>, "
                 "<a href=\"/astuces/remplissage-instantane-ctrl-e/\">le remplissage instantané avec Ctrl + E</a> "
                 "ou les fonctions <a href=\"/astuces/extraire-texte-gauche-droite-stxt/\">GAUCHE, DROITE et "
                 "STXT</a>.</p>",
        "sheets": "<p>Dans Google Sheets, la fonction s'appelle SPLIT : =SPLIT(A2;\" \"). D'après l'aide de "
                  "Google, sa syntaxe est SPLIT(texte; délimiteur; [séparer_à_chaque]; "
                  "[supprimer_le_texte_vide]). Attention à une différence importante : par défaut, chaque "
                  "caractère du délimiteur est traité séparément. =SPLIT(A2;\", \") coupe donc à chaque virgule "
                  "et à chaque espace. Pour couper seulement là où la virgule et l'espace se suivent, ajoutez "
                  "FAUX en troisième argument : =SPLIT(A2;\", \";FAUX). Le quatrième argument vaut VRAI par "
                  "défaut : les séparateurs qui se suivent sont traités comme un seul, sans cellule vide.</p>",
        "sheets_formule": '=SPLIT(A2;" ")',
        "pieges": [
            "Si une cellule gêne la zone où le résultat doit s'étendre, Excel affiche l'erreur #PROPAGATION! : videz les cellules concernées.",
            "Dans Excel 2021, Excel 2019 et les versions antérieures, la fonction n'existe pas : la formule renvoie l'erreur #NOM?.",
            "Les morceaux obtenus sont du texte, même quand ils ressemblent à des nombres : pour calculer avec, convertissez-les, par exemple avec CNUM.",
            "Avec le séparateur Espace, « Jean Pierre Martin » occupe trois cellules : vérifiez les prénoms et les noms composés.",
            "Dans Google Sheets, n'oubliez pas FAUX en troisième argument quand le séparateur compte plusieurs caractères, sinon le texte est coupé à chacun d'eux.",
            "On ne peut pas modifier une seule cellule du résultat : tout se corrige dans la première cellule, celle qui contient la formule.",
        ],
    },
    {
        "slug": "analyse-rapide-ctrl-q", "etapes_excel": True,
        "titre": "Analyse rapide dans Excel : un total ou un graphique en deux clics avec Ctrl + Q",
        "court": "Analyse rapide (Ctrl + Q)",
        "description": "Sélectionnez vos données et appuyez sur Ctrl + Q : la galerie Analyse rapide propose "
                       "totaux, graphiques, mises en forme, tableaux et graphiques sparkline, avec un aperçu "
                       "avant de valider. Étapes, onglets, Google Sheets et pièges.",
        "bref": "Sélectionnez vos données, titres compris, puis appuyez sur Ctrl + Q ou cliquez sur le petit "
                "bouton Analyse rapide qui apparaît en bas à droite de la sélection. Une galerie s'ouvre avec "
                "cinq onglets : Mise en forme, Graphiques, Totaux, Tableaux et Graphiques sparkline. Cliquez "
                "sur Totaux puis sur Somme : la ligne de total s'ajoute sous vos données, sans formule à taper. "
                "Google Sheets n'a pas d'équivalent direct : la somme d'une sélection s'y lit en bas à droite.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-23",
        "video": "analyse-rapide-ctrl-q",
        "etapes": [
            "Sélectionnez la plage à analyser, par exemple A1 à B5, en incluant la ligne de titres.",
            "Appuyez sur <kbd>Ctrl</kbd> + <kbd>Q</kbd>, ou cliquez sur le bouton Analyse rapide qui apparaît en bas à droite de la sélection.",
            "Dans la galerie, cliquez sur l'onglet Totaux.",
            "Passez la souris sur Somme : Excel montre un aperçu du résultat directement dans la feuille.",
            "Cliquez sur Somme : la ligne de total est ajoutée sous les données.",
            "Pour un graphique, recommencez et choisissez l'onglet Graphiques : survolez les modèles proposés, puis cliquez sur celui qui vous convient.",
        ],
        "formules": [],
        "texte": "<p>L'Analyse rapide réunit au même endroit les gestes les plus courants sur un petit tableau de "
                 "chiffres : additionner, colorer, tracer un graphique. Son intérêt tient à l'aperçu : tant "
                 "que vous n'avez pas cliqué, rien n'est modifié, et il suffit de promener la souris sur les "
                 "boutons pour voir ce que chacun donnerait.</p>"
                 "<p><strong>Les cinq onglets.</strong> Mise en forme applique une "
                 "mise en forme conditionnelle, par exemple "
                 "<a href=\"/astuces/barres-de-donnees/\">des barres de données</a>. Graphiques propose des "
                 "modèles adaptés à la sélection, et un bouton pour afficher les autres. Totaux ajoute des "
                 "calculs comme la somme ou la moyenne. Tableaux transforme la plage en tableau, comme "
                 "<a href=\"/astuces/liste-en-tableau-ctrl-t/\">Ctrl + T</a>. Graphiques sparkline place "
                 "<a href=\"/astuces/graphique-sparkline/\">un mini-graphique</a> dans la cellule voisine de "
                 "chaque ligne.</p>"
                 "<p><strong>Total en bas ou total à droite.</strong> L'onglet Totaux contient deux séries de "
                 "boutons : les premiers écrivent le résultat sous chaque colonne, les suivants, accessibles "
                 "avec la petite flèche au bout de la galerie, l'écrivent à droite de chaque ligne. L'aperçu "
                 "lève le doute avant de cliquer.</p>"
                 "<p><strong>C'est une vraie formule.</strong> Le total ajouté n'est pas un nombre figé : "
                 "cliquez dessus et la barre de formule affiche une fonction SOMME. Il se recalcule donc quand "
                 "les montants changent. Pour un total sans la galerie, voyez "
                 "<a href=\"/astuces/somme-automatique-alt-egal/\">la somme automatique avec Alt + =</a>, et "
                 "pour un simple coup d'œil sans rien écrire, "
                 "<a href=\"/astuces/somme-sans-formule-barre-etat/\">la barre d'état</a>.</p>"
                 "<p><strong>Versions.</strong> La page d'aide de Microsoft sur l'Analyse rapide cite Excel 2016, "
                 "2019, 2021, 2024 et Microsoft 365. Si le bouton n'apparaît pas dans votre version, les mêmes "
                 "commandes restent disponibles dans les onglets Accueil et Insertion du ruban.</p>",
        "sheets": "<p>Google Sheets n'a pas de galerie équivalente à l'Analyse rapide. Pour un total, "
                  "sélectionnez les nombres : leur somme apparaît en bas à droite de la fenêtre, et un clic sur "
                  "ce résultat permet de choisir la moyenne, le minimum, le maximum ou le nombre de valeurs. "
                  "Pour un graphique, sélectionnez les données, ouvrez le menu Insertion, puis choisissez "
                  "Graphique : Google Sheets en propose un et ouvre un panneau à droite pour changer son type.</p>",
        "pieges": [
            "Le bouton n'apparaît que si la sélection contient des données : sur une seule cellule ou sur des cellules vides, Ctrl + Q ne propose rien.",
            "Les boutons de l'onglet Totaux écrivent dans la ligne située sous la sélection ou dans la colonne située à droite : vérifiez qu'elles sont vides.",
            "Si le bouton ne s'affiche jamais, regardez dans Fichier, Options, Général : la case « Afficher les options d'analyse rapide lors de la sélection » doit être cochée. Le libellé peut varier légèrement selon la version.",
            "Ne sélectionnez pas une ligne de total déjà présente, sinon elle sera comptée une seconde fois.",
            "Un clic de trop ? Ctrl + Z annule l'ajout.",
        ],
    },
    {
        "slug": "joindre-texte-assembler-avec-separateur",
        "titre": "JOINDRE.TEXTE dans Excel : assembler une liste avec un séparateur",
        "court": "JOINDRE.TEXTE",
        "description": "=JOINDRE.TEXTE(\", \";VRAI;A2:A8) réunit toute une plage en une seule cellule, en plaçant "
                       "une virgule entre chaque valeur et en sautant les cellules vides. Syntaxe, exemples "
                       "(adresses e-mail, adresse postale), Google Sheets et pièges.",
        "bref": "Tapez =JOINDRE.TEXTE(\", \";VRAI;A2:A8) : Excel réunit le contenu de A2 à A8 dans une seule "
                "cellule, avec une virgule et une espace entre chaque valeur. Le premier argument est le "
                "séparateur, entre guillemets ; le deuxième, VRAI, demande d'ignorer les cellules vides ; "
                "viennent ensuite les cellules ou les plages à assembler. La fonction existe dans Excel 2019, "
                "2021, 2024 et Microsoft 365. Dans Google Sheets, elle s'appelle TEXTJOIN.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-23",
        "etapes": [
            "Cliquez dans la cellule qui doit recevoir le texte assemblé.",
            "Tapez =JOINDRE.TEXTE( puis le séparateur entre guillemets, par exemple \", \" pour une virgule suivie d'une espace.",
            "Tapez un point-virgule, puis VRAI pour ignorer les cellules vides.",
            "Tapez un point-virgule, puis sélectionnez la plage à réunir, par exemple A2:A8.",
            "Fermez la parenthèse et validez avec <kbd>Entrée</kbd> : =JOINDRE.TEXTE(\", \";VRAI;A2:A8).",
        ],
        "formules": [
            ('=JOINDRE.TEXTE(", ";VRAI;A2:A8)', "Les valeurs de A2 à A8 à la suite, séparées par une virgule et une espace ; les cellules vides sont ignorées."),
            ('=JOINDRE.TEXTE(";";VRAI;C2:C50)', "Une liste d'adresses e-mail séparées par des points-virgules, prête à coller dans le champ destinataires d'un message."),
            ('=JOINDRE.TEXTE(" ";VRAI;A2:D2)', "Civilité, prénom, deuxième prénom et nom réunis par une espace, sans double espace quand une cellule est vide."),
            ('=JOINDRE.TEXTE(" - ";VRAI;A2;C2;E2)', "On peut aussi citer des cellules séparées, une par une, au lieu d'une plage."),
        ],
        "texte": "<p>Avec le signe &amp; ou la fonction CONCAT, réunir dix cellules en les séparant par une "
                 "virgule oblige à répéter dix fois le séparateur dans la formule. JOINDRE.TEXTE le demande "
                 "une seule fois, accepte une plage entière et sait sauter les cellules vides. C'est la "
                 "fonction à retenir dès qu'il y a plus de trois ou quatre éléments à assembler ; pour deux "
                 "cellules, <a href=\"/astuces/reunir-deux-cellules-concatener/\">le signe &amp;</a> reste le "
                 "plus simple.</p>"
                 "<p><strong>La syntaxe.</strong> D'après l'aide de Microsoft : =JOINDRE.TEXTE(séparateur;"
                 "ignorer_vide;texte1;[texte2];…). Le séparateur est un texte entre guillemets, qui peut "
                 "compter plusieurs caractères ou être vide (\"\"). Le deuxième argument vaut VRAI ou FAUX. Les "
                 "arguments suivants sont les éléments à joindre : des cellules, des plages ou des textes "
                 "entre guillemets, jusqu'à 252.</p>"
                 "<p><strong>VRAI ou FAUX ?</strong> Avec VRAI, une cellule vide est simplement sautée. Avec "
                 "FAUX, elle compte comme un élément vide et le séparateur apparaît deux fois de suite : "
                 "« Paris, , Lyon ». VRAI convient dans presque tous les cas ; FAUX sert quand la position de "
                 "chaque élément doit rester visible, par exemple pour fabriquer une ligne de fichier CSV.</p>"
                 "<p><strong>Une plage sur plusieurs colonnes.</strong> Avec une plage comme A2:B8, l'exemple "
                 "donné par Microsoft montre que les valeurs sont lues ligne par ligne : A2, B2, A3, B3, et "
                 "ainsi de suite.</p>"
                 "<p><strong>Assembler seulement certaines lignes.</strong> Dans les versions qui disposent "
                 "aussi de <a href=\"/astuces/unique-trier-filtre-fonctions-dynamiques/\">FILTRE et UNIQUE</a>, "
                 "les fonctions s'emboîtent : =JOINDRE.TEXTE(\", \";VRAI;FILTRE(A2:A100;B2:B100=\"Lyon\";\"\")) "
                 "donne sur une seule ligne tous les noms dont la ville est Lyon, et "
                 "=JOINDRE.TEXTE(\", \";VRAI;UNIQUE(B2:B100)) la liste des villes, chacune une seule fois.</p>"
                 "<p><strong>Les nombres et les dates.</strong> JOINDRE.TEXTE reprend la valeur brute des "
                 "cellules, pas leur format d'affichage : une date ressort sous la forme d'un nombre comme "
                 "46379. Pour l'afficher correctement, habillez-la avec "
                 "<a href=\"/astuces/fonction-texte-format/\">la fonction TEXTE</a> : "
                 "=JOINDRE.TEXTE(\" \";VRAI;\"Rendez-vous le\";TEXTE(A2;\"jj/mm/aaaa\")).</p>",
        "sheets": "<p>Google Sheets possède la même fonction, présentée dans son aide en français sous son nom "
                  "anglais : TEXTJOIN(délimiteur; ignorer_cellules_vides; texte1; [texte2; ...]). L'exemple "
                  "devient =TEXTJOIN(\", \";VRAI;A2:A8). Le fonctionnement est le même : un séparateur, VRAI "
                  "pour sauter les cellules vides, puis les cellules ou les plages à réunir.</p>",
        "pieges": [
            "N'oubliez pas le deuxième argument : =JOINDRE.TEXTE(\", \";A2:A8) ne fonctionne pas comme prévu, car Excel attend VRAI ou FAUX avant la plage.",
            "L'espace après la virgule fait partie du séparateur : \", \" donne « Paris, Lyon », \",\" donne « Paris,Lyon ».",
            "D'après l'aide de Microsoft, si le texte obtenu dépasse 32 767 caractères, la limite d'une cellule, la fonction renvoie l'erreur #VALEUR!.",
            "La fonction n'existe pas dans Excel 2016 et les versions antérieures : un classeur qui l'utilise y affichera #NOM?. Utilisez alors le signe & ou CONCATENER.",
            "Le résultat est un texte : même s'il ne contient que des chiffres, il ne peut plus servir tel quel dans une somme.",
        ],
    },
    {
        "slug": "separer-colonne-en-deux-convertir", "etapes_excel": True,
        "titre": "Séparer une colonne en deux dans Excel : prénom et nom avec l'outil Convertir",
        "court": "Séparer une colonne en deux (Convertir)",
        "description": "Sélectionnez la colonne, puis onglet Données, Convertir : choisissez Délimité, cochez le "
                       "séparateur (Espace, Virgule, Point-virgule) et cliquez sur Terminer. Étapes, colonne de "
                       "destination, codes postaux, Google Sheets et pièges.",
        "bref": "Sélectionnez les cellules à découper, ouvrez l'onglet Données et cliquez sur Convertir. Dans "
                "l'assistant, choisissez Délimité, cliquez sur Suivant, cochez le séparateur, par exemple Espace, "
                "puis cliquez sur Terminer : le premier mot reste en place et la suite passe dans la colonne de "
                "droite. Gardez cette colonne vide, sinon son contenu est remplacé. Dans Google Sheets : menu "
                "Données, Scinder le texte en colonnes.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-22",
        "video": "separer-colonne-en-deux-convertir",
        "etapes": [
            "Vérifiez que la ou les colonnes situées à droite sont vides : le résultat s'y inscrit. Au besoin, insérez d'abord une colonne vide.",
            "Sélectionnez les cellules à découper, par exemple A2 à A6. Une seule colonne à la fois, sans la ligne de titre.",
            "Ouvrez l'onglet Données, puis cliquez sur Convertir (groupe Outils de données). Selon la version, le bouton peut s'intituler « Convertir en colonnes » ou « Texte en colonnes ».",
            "Dans l'assistant, laissez l'option Délimité sélectionnée, puis cliquez sur Suivant.",
            "Cochez le séparateur qui se trouve entre les éléments, ici Espace, et décochez les autres. L'aperçu en bas de la fenêtre montre le découpage.",
            "Cliquez sur Terminer : le prénom reste en colonne A, le nom passe en colonne B.",
        ],
        "formules": [],
        "texte": "<p>Un export de logiciel, une liste copiée depuis un e-mail, un fichier d'inscriptions : très "
                 "souvent, le prénom et le nom, ou la ville et le code postal, arrivent dans une seule cellule. "
                 "Impossible alors de trier par nom ou de préparer un publipostage. L'outil Convertir découpe "
                 "toute la colonne en une fois, sans formule.</p>"
                 "<p><strong>Choisir le bon séparateur.</strong> L'assistant propose Tabulation, Point-virgule, "
                 "Virgule et Espace, ainsi qu'une case Autre pour saisir un autre caractère, par exemple un tiret "
                 "ou une barre oblique. Regardez l'aperçu avant de valider : chaque trait vertical correspond à "
                 "une future colonne.</p>"
                 "<p><strong>Choisir où écrire le résultat.</strong> Par défaut, le premier morceau remplace la "
                 "cellule d'origine. Pour conserver la colonne de départ intacte, cliquez sur Suivant une "
                 "seconde fois au lieu de Terminer, puis indiquez dans la zone Destination la première cellule "
                 "où écrire, par exemple B2.</p>"
                 "<p><strong>Codes postaux et numéros.</strong> À cette même dernière étape, vous pouvez "
                 "sélectionner une colonne dans l'aperçu et lui donner le format Texte. C'est utile pour un code "
                 "postal comme 01000 ou un numéro de téléphone : sans cela, Excel les lit comme des nombres et "
                 "supprime le zéro du début.</p>"
                 "<p><strong>Le découpage n'est pas dynamique.</strong> Convertir agit une fois, sur les cellules "
                 "sélectionnées. Si de nouvelles lignes arrivent, il faut recommencer. Pour un résultat qui se "
                 "met à jour, préférez une formule : voyez "
                 "<a href=\"/astuces/extraire-texte-gauche-droite-stxt/\">GAUCHE, DROITE et STXT</a>. Et si le "
                 "découpage n'est pas régulier, "
                 "<a href=\"/astuces/remplissage-instantane-ctrl-e/\">le remplissage instantané avec Ctrl + E</a> "
                 "devine souvent la règle à partir d'un seul exemple. L'opération inverse est expliquée dans "
                 "<a href=\"/astuces/reunir-deux-cellules-concatener/\">réunir deux cellules</a>.</p>",
        "sheets": "<p>Dans Google Sheets, sélectionnez les cellules, ouvrez le menu Données, puis cliquez sur "
                  "« Scinder le texte en colonnes ». Le découpage est immédiat. Un petit menu Séparateur apparaît "
                  "sous les données : d'après l'aide de Google, il permet de changer le caractère de séparation "
                  "ou de revenir à la détection automatique. Pour un découpage qui se met à jour, la fonction "
                  "SPLIT fait le même travail : =SPLIT(A2;\" \").</p>",
        "pieges": [
            "Si la colonne de droite contient déjà des données, elles sont remplacées. Insérez une colonne vide avant de commencer.",
            "Avec le séparateur Espace, « Jean Pierre Martin » ou « Paul De Souza » occupent trois colonnes : vérifiez les prénoms et les noms composés après coup.",
            "Deux espaces à la suite créent une colonne vide. La case « Interpréter des séparateurs identiques consécutifs comme uniques » règle le problème, ou nettoyez d'abord avec SUPPRESPACE.",
            "Ne sélectionnez pas la ligne de titre : « Nom complet » serait lui aussi coupé en deux.",
            "Le résultat ne vous convient pas ? Ctrl + Z annule le découpage tant que le classeur est ouvert.",
        ],
    },
    {
        "slug": "unique-trier-filtre-fonctions-dynamiques",
        "titre": "UNIQUE, TRIER et FILTRE dans Excel : des listes qui se mettent à jour toutes seules",
        "court": "UNIQUE, TRIER, FILTRE",
        "description": "=UNIQUE(A2:A100) donne la liste sans doublons, =TRIER(A2:B100;2;-1) la classe, "
                       "=FILTRE(A2:C100;C2:C100=\"Lyon\";\"\") n'en garde qu'une partie. Une seule formule, un "
                       "résultat sur plusieurs cellules. Syntaxe, exemples, Google Sheets et pièges.",
        "bref": "Ces trois fonctions s'écrivent dans une seule cellule et remplissent d'elles-mêmes les cellules "
                "voisines. =UNIQUE(A2:A100) affiche chaque valeur une seule fois, =TRIER(A2:B100;2;-1) classe le "
                "tableau selon sa deuxième colonne, du plus grand au plus petit, et "
                "=FILTRE(A2:C100;C2:C100=\"Lyon\";\"\") ne garde que les lignes de Lyon. Le résultat se met à jour "
                "dès que les données changent. Elles existent dans Excel 2021, Excel 2024 et Microsoft 365.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-22",
        "etapes": [
            "Prévoyez de la place : le résultat s'étend vers le bas et vers la droite, sur des cellules qui doivent être vides.",
            "Avec des clients en A2:A100, tapez dans une cellule libre =UNIQUE(A2:A100) puis validez avec <kbd>Entrée</kbd> : chaque client apparaît une seule fois.",
            "Pour classer un tableau A2:B100 selon les montants de la deuxième colonne, du plus grand au plus petit : =TRIER(A2:B100;2;-1).",
            "Pour n'afficher que les lignes dont la colonne C contient Lyon : =FILTRE(A2:C100;C2:C100=\"Lyon\";\"\").",
            "Modifiez ou ajoutez une donnée dans la plage d'origine : les résultats se recalculent aussitôt.",
        ],
        "formules": [
            ("=UNIQUE(A2:A100)", "La liste des valeurs de A2:A100, chacune une seule fois."),
            ("=TRIER(A2:B100;2;-1)", "Le tableau classé selon sa 2e colonne ; 1 pour l'ordre croissant, -1 pour l'ordre décroissant."),
            ("=FILTRE(A2:C100;C2:C100=\"Lyon\";\"\")", "Seulement les lignes où la colonne C vaut Lyon ; le dernier argument est ce qui s'affiche s'il n'y en a aucune."),
            ("=TRIER(UNIQUE(A2:A100))", "Les deux ensemble : la liste sans doublons, classée par ordre alphabétique."),
        ],
        "texte": "<p>Pendant longtemps, une formule Excel donnait un seul résultat, dans une seule cellule. Les "
                 "fonctions dites dynamiques changent la règle : la formule est écrite dans une cellule, et son "
                 "résultat se propage dans autant de cellules que nécessaire. Un cadre fin entoure la zone "
                 "remplie quand vous cliquez dedans, et seule la première cellule contient réellement la "
                 "formule.</p>"
                 "<p><strong>UNIQUE, pour la liste sans doublons.</strong> =UNIQUE(A2:A100) renvoie chaque valeur "
                 "une fois. Contrairement à l'outil "
                 "<a href=\"/astuces/supprimer-les-doublons/\">Supprimer les doublons</a>, rien n'est effacé : "
                 "la liste d'origine reste intacte et le résultat suit ses modifications.</p>"
                 "<p><strong>TRIER, pour classer sans toucher aux données.</strong> La syntaxe indiquée par "
                 "Microsoft est =TRIER(matrice;[index_tri];[ordre_tri];[par_col]). Le deuxième argument est le "
                 "numéro de la colonne qui sert au classement, le troisième vaut 1 pour l'ordre croissant (c'est "
                 "le choix par défaut) ou -1 pour l'ordre décroissant. Pour trier les données elles-mêmes, sur "
                 "place, voyez plutôt "
                 "<a href=\"/astuces/trier-du-plus-grand-au-plus-petit/\">le tri en deux clics</a>.</p>"
                 "<p><strong>FILTRE, pour extraire une partie du tableau.</strong> =FILTRE(tableau;inclure;"
                 "[si_vide]) garde les lignes pour lesquelles la condition est vraie. Pour exiger deux conditions "
                 "à la fois, multipliez-les : =FILTRE(A2:C100;(C2:C100=\"Lyon\")*(B2:B100>1000);\"\"). Pour "
                 "accepter l'une ou l'autre, additionnez-les avec le signe +. Chaque condition doit être entre "
                 "parenthèses.</p>"
                 "<p><strong>Les combiner.</strong> Ces fonctions s'emboîtent : =TRIER(FILTRE(A2:C100;"
                 "C2:C100=\"Lyon\";\"\");2;-1) affiche les lignes de Lyon, classées du plus gros montant au plus "
                 "petit. Avec <a href=\"/astuces/liste-deroulante/\">une liste déroulante</a> pour choisir la "
                 "ville, on obtient un petit moteur de recherche sans aucune macro.</p>",
        "sheets": "<p>Google Sheets propose les mêmes fonctions, avec des noms restés en anglais pour deux d'entre "
                  "elles : UNIQUE, SORT et FILTER. =UNIQUE(A2:A100) s'écrit de la même façon. Pour trier : "
                  "=SORT(A2:B100;2;FAUX), où le dernier argument indique si l'ordre est croissant (VRAI) ou non "
                  "(FAUX). Pour filtrer, d'après l'aide de Google, la syntaxe est FILTER(plage; condition1; "
                  "[condition2; …]) : les conditions s'ajoutent simplement les unes après les autres, par exemple "
                  "=FILTER(A2:C100;C2:C100=\"Lyon\";B2:B100>1000). Il n'y a pas d'argument « si vide » : quand "
                  "aucune ligne ne correspond, le résultat est #N/A, que vous pouvez habiller avec "
                  "<a href=\"/astuces/sierreur/\">SIERREUR</a>.</p>",
        "pieges": [
            "Si une cellule gêne la zone où le résultat doit s'étendre, Excel affiche l'erreur #PROPAGATION! : videz les cellules concernées et le résultat apparaît.",
            "D'après l'aide de Microsoft, ces formules ne fonctionnent pas à l'intérieur d'un tableau créé avec Ctrl + T : écrivez-les à côté, dans la grille ordinaire. Elles peuvent en revanche lire un tableau.",
            "Dans FILTRE, la plage de la condition doit avoir la même hauteur que le tableau filtré : A2:C100 avec C2:C100, pas avec C2:C50.",
            "Sans le troisième argument de FILTRE, Excel renvoie l'erreur #CALC! quand aucune ligne ne correspond. Ajoutez \"\" ou un texte comme \"Aucun résultat\".",
            "On ne peut pas modifier ni supprimer une seule cellule du résultat : tout se corrige dans la première cellule, celle qui contient la formule.",
            "Ces fonctions n'existent pas dans Excel 2019 et les versions antérieures : un classeur qui les utilise y affichera des erreurs.",
        ],
    },
    {
        "slug": "bloquer-cellule-formule-dollar-f4", "etapes_excel": True,
        "titre": "Bloquer une cellule dans une formule Excel avec F4 et le signe $",
        "court": "Bloquer une cellule avec $ (F4)",
        "description": "Dans la formule, cliquez sur la référence à bloquer et appuyez sur F4 : B1 devient $B$1 et ne "
                       "se décale plus quand vous recopiez la formule. Étapes, références absolues, relatives et "
                       "mixtes, Google Sheets et pièges.",
        "bref": "Dans la barre de formule, cliquez sur la référence à bloquer, par exemple B1, puis appuyez sur F4 : "
                "elle devient $B$1. Quand vous recopiez la formule, cette cellule ne bouge plus, alors que les "
                "autres références continuent de suivre la recopie. Vous pouvez aussi taper les deux signes $ à la "
                "main. La touche F4 fait la même chose dans Google Sheets.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-21",
        "video": "bloquer-cellule-formule-dollar-f4",
        "etapes": [
            "Saisissez le taux une seule fois, par exemple 20 % en B1, et vos prix à partir de A3.",
            "En B3, tapez la formule normalement : =A3*B1.",
            "Dans la barre de formule, cliquez sur la référence à bloquer, ici B1 (le curseur peut être dedans ou juste après).",
            "Appuyez sur <kbd>F4</kbd> : B1 devient $B$1. Vous pouvez aussi taper les deux signes $ à la main.",
            "Validez avec <kbd>Entrée</kbd>, puis recopiez la formule vers le bas avec la poignée de recopie, le petit carré en bas à droite de la cellule.",
            "Cliquez sur la dernière cellule pour vérifier : A3 est devenu A6, mais $B$1 est resté $B$1.",
        ],
        "formules": [("=A3*$B$1", "A3 suit la recopie ligne après ligne ; $B$1 désigne toujours la même cellule."),
                     ("=$A3*B$2", "Référence mixte : colonne A bloquée d'un côté, ligne 2 bloquée de l'autre, pour un tableau à double entrée.")],
        "texte": "<p>Un taux de TVA, un taux de change, un pourcentage de remise : on le saisit une seule fois, dans "
                 "une cellule à part, et toutes les formules doivent s'y reporter. Or, par défaut, une référence est "
                 "relative : quand on recopie la formule d'une ligne vers le bas, toutes ses références descendent "
                 "d'une ligne avec elle. =A3*B1 devient =A4*B2, puis =A5*B3, et le taux n'est plus au rendez-vous : "
                 "les résultats sont faux, ou la cellule affiche une erreur comme "
                 "<a href=\"/astuces/comprendre-les-erreurs-excel/\">#VALEUR!</a> si elle tombe sur du texte.</p>"
                 "<p><strong>Ce que fait le signe $.</strong> Placé devant la lettre, il bloque la colonne ; placé "
                 "devant le chiffre, il bloque la ligne. Avec les deux, la référence est dite absolue : $B$1 "
                 "désigne toujours la cellule B1, où que la formule soit recopiée.</p>"
                 "<p><strong>F4 fait défiler les quatre formes.</strong> Chaque appui sur F4 passe au type suivant : "
                 "$B$1 (tout est bloqué), B$1 (seule la ligne est bloquée), $B1 (seule la colonne est bloquée), "
                 "puis de nouveau B1. Les deux formes intermédiaires, dites mixtes, servent surtout dans les "
                 "tableaux à double entrée, par exemple une table de multiplication ou une grille de prix selon "
                 "la quantité et la remise.</p>"
                 "<p><strong>Sur une formule déjà écrite.</strong> Inutile de tout retaper : sélectionnez la "
                 "cellule, cliquez sur la référence dans la barre de formule, appuyez sur F4, puis validez et "
                 "recopiez de nouveau. Pour recopier rapidement jusqu'en bas de la liste, voyez "
                 "<a href=\"/astuces/recopier-formule-double-clic/\">le double-clic sur la poignée de recopie</a>.</p>"
                 "<p><strong>F4 a deux rôles.</strong> Pendant la saisie ou la modification d'une formule, F4 "
                 "ajoute les signes $. En dehors d'une formule, la même touche "
                 "<a href=\"/astuces/repeter-derniere-action-f4/\">répète la dernière action</a>.</p>",
        "sheets": "<p>Le signe $ fonctionne exactement de la même façon dans Google Sheets. D'après la liste des "
                  "raccourcis publiée par Google, la touche F4 y bascule aussi entre références absolues et "
                  "relatives pendant la saisie d'une formule ; sur Mac, le raccourci indiqué est Fn + F4.</p>",
        "pieges": [
            "Le signe $ n'a aucun rapport avec la monnaie et ne change pas le résultat de la formule : il agit seulement au moment de la recopie.",
            "Sur beaucoup d'ordinateurs portables, F4 règle d'abord le son ou la luminosité : essayez alors Fn + F4.",
            "F4 n'ajoute les $ que si vous êtes en train de modifier la formule, le curseur placé sur la référence. Sinon, la touche répète votre dernière action.",
            "Un appui de trop et vous obtenez B$1 ou $B1 : continuez d'appuyer sur F4 jusqu'à retrouver $B$1.",
            "Bloquer une cellule dans une formule ne la protège pas contre la modification : pour cela, il faut passer par la protection de la feuille.",
        ],
    },
    {
        "slug": "et-ou-dans-une-condition",
        "titre": "ET et OU dans Excel : tester plusieurs conditions dans une formule SI",
        "court": "ET, OU dans une condition",
        "description": "=SI(ET(B2>=10;C2>=10);\"Admis\";\"Refusé\") exige que toutes les conditions soient vraies ; "
                       "avec OU, une seule suffit. Syntaxe, exemples, combinaison de ET et OU, Google Sheets et pièges.",
        "bref": "Placez ET ou OU à l'intérieur de SI, à la place de la condition : "
                "=SI(ET(B2>=10;C2>=10);\"Admis\";\"Refusé\") affiche Admis seulement si les deux notes atteignent 10. "
                "Avec OU à la place de ET, une seule des deux suffit. Les conditions sont séparées par des "
                "points-virgules, et vous pouvez en mettre plus de deux.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-21",
        "etapes": [
            "Saisissez deux notes sur 20 : par exemple 12 en B2 et 8 en C2.",
            "En D2, tapez =SI(ET(B2>=10;C2>=10);\"Admis\";\"Refusé\") puis validez avec <kbd>Entrée</kbd>.",
            "La cellule affiche Refusé : la première note atteint 10, mais pas la seconde, et ET exige les deux.",
            "Remplacez ET par OU dans la formule : =SI(OU(B2>=10;C2>=10);\"Admis\";\"Refusé\"). La cellule affiche Admis, car une seule condition vraie suffit.",
            "Recopiez la formule vers le bas pour l'appliquer aux autres lignes.",
        ],
        "formules": [
            ("=SI(ET(B2>=10;C2>=10);\"Admis\";\"Refusé\")",
             "Admis seulement si les deux conditions sont vraies."),
            ("=SI(OU(B2>=10;C2>=10);\"Admis\";\"Refusé\")",
             "Admis dès qu'une des deux conditions est vraie."),
            ("=SI(ET(B2>=10;B2<=20);\"Dans la plage\";\"Hors plage\")",
             "Vérifie qu'une valeur est comprise entre deux bornes."),
            ("=SI(ET(C2>=100;OU(B2=\"Paris\";B2=\"Lyon\"));\"Livraison offerte\";\"\")",
             "ET et OU combinés : montant d'au moins 100, et ville égale à Paris ou à Lyon."),
        ],
        "texte": "<p>La <a href=\"/astuces/fonction-si/\">fonction SI</a> ne teste qu'une condition. Dès qu'il en "
                 "faut deux, « la note d'écrit ET la note d'oral », « un client de Paris OU de Lyon », on confie le "
                 "test à ET ou à OU, et on place cette fonction dans SI, à l'endroit de la condition.</p>"
                 "<p><strong>ET : toutes les conditions.</strong> D'après l'aide de Microsoft, ET renvoie VRAI si "
                 "tous ses arguments sont vrais. Il suffit donc d'une seule condition fausse pour que le résultat "
                 "soit FAUX.</p>"
                 "<p><strong>OU : au moins une.</strong> OU renvoie VRAI si au moins un argument est vrai. Le "
                 "résultat n'est FAUX que si toutes les conditions sont fausses. Attention, ce OU n'est pas "
                 "exclusif : si les deux conditions sont vraies, le résultat est VRAI aussi.</p>"
                 "<p><strong>Seules, elles répondent VRAI ou FAUX.</strong> Tapez =ET(B2>=10;C2>=10) dans une "
                 "cellule : elle affiche VRAI ou FAUX. C'est SI qui transforme cette réponse en texte ou en calcul "
                 "de votre choix.</p>"
                 "<p><strong>Combiner ET et OU.</strong> Une fonction peut en contenir une autre. Dans le dernier "
                 "exemple ci-dessus, OU vérifie la ville, puis ET exige à la fois un montant suffisant et une ville "
                 "acceptée. Avancez par étapes : écrivez d'abord le OU seul dans une cellule, vérifiez qu'il répond "
                 "bien VRAI ou FAUX, puis glissez-le dans le ET.</p>"
                 "<p><strong>Et NON ?</strong> La fonction NON inverse une réponse : =NON(B2>=10) vaut VRAI quand "
                 "la note est inférieure à 10. Elle sert surtout à écrire « sauf » : =SI(NON(B2=\"Annulé\");C2;0). "
                 "Excel propose aussi OUX, le « ou exclusif », d'un usage bien plus rare.</p>"
                 "<p><strong>Pour compter ou additionner.</strong> ET et OU donnent une réponse ligne par ligne. "
                 "Pour compter ou additionner les lignes qui remplissent plusieurs critères à la fois, utilisez "
                 "plutôt <a href=\"/astuces/nb-si-ens/\">NB.SI.ENS</a> ou "
                 "<a href=\"/astuces/somme-si-ens/\">SOMME.SI.ENS</a>. Et si vos conditions mènent à plus de deux "
                 "résultats différents, voyez <a href=\"/astuces/si-conditions-si-multiple/\">SI.CONDITIONS</a>.</p>",
        "sheets": "<p>Google Sheets propose les mêmes fonctions sous les mêmes noms en français, ET, OU et NON, et "
                  "elles se placent dans SI de la même façon : =SI(ET(B2>=10;C2>=10);\"Admis\";\"Refusé\"). L'aide "
                  "de Google précise que le nombre 0 est considéré comme FAUX et tous les autres nombres, même "
                  "négatifs, comme VRAI.</p>",
        "pieges": [
            "ET et OU s'écrivent avant la parenthèse, pas entre les conditions : =SI(B2>=10 ET C2>=10;...) ne fonctionne pas. Il faut =SI(ET(B2>=10;C2>=10);...).",
            "Pour tester « entre 10 et 20 », n'écrivez pas 10<=B2<=20 : le tableur ne le lit pas comme en mathématiques. Écrivez ET(B2>=10;B2<=20).",
            "Un texte se met entre guillemets (B2=\"Paris\"), un nombre non : avec B2=\"10\", vous comparez à un texte et non au nombre 10.",
            "Comptez les parenthèses : une pour fermer ET ou OU, une autre pour fermer SI. Excel colore les paires pour vous aider.",
            "« Paris ou Lyon » ne s'écrit pas B2=OU(\"Paris\";\"Lyon\") : chaque condition doit être complète, OU(B2=\"Paris\";B2=\"Lyon\").",
        ],
    },
    {
        "slug": "supprimer-les-doublons", "etapes_excel": True,
        "titre": "Supprimer les doublons dans Excel : nettoyer une liste en quelques clics",
        "court": "Supprimer les doublons",
        "description": "Cliquez dans la liste, puis onglet Données, Supprimer les doublons, cochez les colonnes à "
                       "comparer et validez avec OK : Excel garde la première occurrence et supprime les lignes "
                       "répétées. Étapes, choix des colonnes, fonction UNIQUE, Google Sheets et pièges.",
        "bref": "Cliquez dans votre liste, ouvrez l'onglet Données et cliquez sur Supprimer les doublons. Cochez "
                "les colonnes à comparer, puis validez avec OK : Excel conserve la première occurrence de chaque "
                "ligne et supprime les suivantes. En cas d'erreur, Ctrl + Z annule tout de suite. Dans Google "
                "Sheets : menu Données, Nettoyage des données, Supprimer les doublons.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-20",
        "video": "supprimer-les-doublons",
        "etapes": [
            "Faites d'abord une copie de votre onglet ou de votre liste : la suppression est définitive une fois le fichier enregistré et fermé.",
            "Cliquez dans une cellule de la liste, par exemple A2.",
            "Ouvrez l'onglet Données, puis cliquez sur Supprimer les doublons (groupe Outils de données).",
            "Cochez « Mes données ont des en-têtes » si la première ligne contient des titres, puis cochez les colonnes à comparer. Les boutons Sélectionner tout et Désélectionner tout évitent de cocher une à une.",
            "Cliquez sur OK. Excel indique combien de valeurs en double ont été supprimées et combien de valeurs uniques restent.",
            "Le résultat ne vous convient pas ? Appuyez tout de suite sur <kbd>Ctrl</kbd> + <kbd>Z</kbd> pour retrouver la liste d'origine.",
        ],
        "formules": [("=UNIQUE(A2:A100)",
                      "Affiche la liste sans doublons dans une autre colonne, sans toucher aux données d'origine.")],
        "texte": "<p>Un fichier clients fusionné, une liste d'adresses e-mail copiée deux fois, un export qui répète "
                 "des lignes : les doublons faussent les totaux et les comptages. L'outil Supprimer les doublons "
                 "les retire en une fois, sans formule.</p>"
                 "<p><strong>Le choix des colonnes compte.</strong> Si vous cochez seulement la colonne E-mail, "
                 "deux lignes avec le même e-mail sont des doublons, même si le reste diffère, et la ligne entière "
                 "est supprimée. Si vous cochez toutes les colonnes, seules les lignes entièrement identiques sont "
                 "supprimées. Dans tous les cas, c'est la première ligne rencontrée qui est conservée : triez la "
                 "liste au préalable si vous voulez garder, par exemple, la ligne la plus récente.</p>"
                 "<p><strong>Voir avant de supprimer.</strong> Pour vérifier ce qui va disparaître, commencez par "
                 "<a href=\"/astuces/reperer-les-doublons/\">repérer les doublons en couleur</a> avec la mise en "
                 "forme conditionnelle. Vous saurez ainsi si les doublons sont de vraies répétitions ou des "
                 "homonymes à conserver.</p>"
                 "<p><strong>Excel compare ce qui est affiché.</strong> D'après l'aide de Microsoft, la comparaison "
                 "porte sur ce qui apparaît dans la cellule, pas sur la valeur enregistrée : une même date "
                 "affichée « 08/03/2006 » dans une cellule et « 8 mars 2006 » dans une autre n'est pas vue comme "
                 "un doublon. Harmonisez le format des colonnes avant de lancer l'outil.</p>"
                 "<p><strong>Garder l'original intact.</strong> La fonction UNIQUE, disponible dans Excel 2021, "
                 "Microsoft 365 et Google Sheets, affiche la liste sans doublons dans une autre colonne. Elle se "
                 "met à jour quand la liste d'origine change, et rien n'est supprimé.</p>",
        "sheets": "<p>Dans Google Sheets, sélectionnez la plage, ouvrez le menu Données, puis Nettoyage des données, "
                  "et choisissez Supprimer les doublons. Indiquez si les données ont une ligne d'en-tête, cochez "
                  "les colonnes à analyser, puis validez : un message annonce le nombre de lignes en double "
                  "supprimées et le nombre de lignes uniques restantes. Les libellés exacts peuvent varier "
                  "légèrement d'une version à l'autre.</p>",
        "pieges": [
            "« Dupont » et « Dupont » suivi d'un espace ne sont pas des doublons pour le tableur. Nettoyez d'abord les espaces avec la fonction SUPPRESPACE.",
            "Ne cochez pas une seule colonne par habitude : avec la colonne Ville seule, Excel ne garderait qu'un client par ville.",
            "Ctrl + Z ne fonctionne que tant que le classeur est ouvert : une fois le fichier enregistré puis fermé, les lignes supprimées sont perdues. Gardez une copie.",
            "L'outil refuse de fonctionner sur des données en plan ou avec des sous-totaux : supprimez-les d'abord.",
        ],
    },
    {
        "slug": "si-conditions-si-multiple",
        "titre": "SI.CONDITIONS et SI.MULTIPLE dans Excel : plusieurs conditions sans imbriquer les SI",
        "court": "SI.CONDITIONS et SI.MULTIPLE",
        "description": "=SI.CONDITIONS(A2>=16;\"Très bien\";A2>=14;\"Bien\";A2>=10;\"Passable\";VRAI;\"Insuffisant\") "
                       "teste les conditions dans l'ordre et s'arrête à la première vraie. SI.MULTIPLE compare une "
                       "valeur à une liste de cas. Exemples, valeur par défaut, Google Sheets et pièges.",
        "bref": "SI.CONDITIONS remplace les SI imbriqués : =SI.CONDITIONS(A2>=16;\"Très bien\";A2>=14;\"Bien\";"
                "A2>=10;\"Passable\";VRAI;\"Insuffisant\"). Excel lit les conditions de gauche à droite et renvoie "
                "le résultat de la première qui est vraie ; le VRAI final sert de « sinon ». SI.MULTIPLE, elle, "
                "compare une valeur à une liste de cas précis. Les deux existent depuis Excel 2019.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-20",
        "etapes": [
            "Saisissez une note sur 20 en A2, par exemple 15.",
            "En B2, tapez =SI.CONDITIONS(A2>=16;\"Très bien\";A2>=14;\"Bien\";A2>=10;\"Passable\";VRAI;\"Insuffisant\") puis validez avec <kbd>Entrée</kbd>.",
            "Excel affiche Bien : 15 n'atteint pas 16, mais dépasse 14, et la lecture s'arrête là.",
            "Remplacez 15 par 7 : aucune des trois premières conditions n'est vraie, c'est le VRAI final qui répond et la cellule affiche Insuffisant.",
            "Pour un choix parmi des valeurs exactes, essayez SI.MULTIPLE : avec un code 1, 2 ou 3 en A2, =SI.MULTIPLE(A2;1;\"Or\";2;\"Argent\";3;\"Bronze\";\"Hors podium\").",
        ],
        "formules": [
            ("=SI.CONDITIONS(A2>=16;\"Très bien\";A2>=14;\"Bien\";A2>=10;\"Passable\";VRAI;\"Insuffisant\")",
             "Plusieurs seuils testés dans l'ordre ; VRAI en dernier sert de cas par défaut."),
            ("=SI.MULTIPLE(A2;1;\"Or\";2;\"Argent\";3;\"Bronze\";\"Hors podium\")",
             "Compare A2 à 1, 2 puis 3 ; le dernier argument, seul, est la valeur par défaut."),
            ("=SI.MULTIPLE(JOURSEM(A2;2);6;\"Samedi\";7;\"Dimanche\";\"Semaine\")",
             "Avec une date en A2 : Samedi, Dimanche, ou Semaine pour les cinq autres jours."),
        ],
        "texte": "<p>Avec la <a href=\"/astuces/fonction-si/\">fonction SI</a>, chaque cas supplémentaire oblige à "
                 "glisser un SI dans le précédent, et la formule se termine par une rangée de parenthèses où l'on "
                 "se perd vite. SI.CONDITIONS écrit la même chose à plat : une condition, son résultat, la "
                 "condition suivante, son résultat, et une seule parenthèse à la fin.</p>"
                 "<p><strong>L'ordre des conditions est décisif.</strong> Excel s'arrête à la première condition "
                 "vraie. Avec des seuils, commencez donc par le plus exigeant : si A2>=10 était placé en premier, "
                 "une note de 18 afficherait Passable, puisque 18 dépasse aussi 10.</p>"
                 "<p><strong>Prévoir le cas « sinon ».</strong> SI.CONDITIONS n'a pas d'argument « sinon ». "
                 "L'aide de Microsoft indique la marche à suivre : saisir VRAI comme dernière condition, suivie du "
                 "résultat par défaut. Sans cela, quand aucune condition n'est vraie, la fonction renvoie l'erreur "
                 "#N/A.</p>"
                 "<p><strong>SI.MULTIPLE, pour des valeurs exactes.</strong> SI.MULTIPLE ne teste pas des "
                 "comparaisons comme « supérieur à » : elle prend une valeur et la compare à une liste de cas, "
                 "valeur puis résultat. Le dernier argument, s'il est seul, est renvoyé quand rien ne correspond ; "
                 "s'il manque, la fonction renvoie #N/A. Elle convient bien pour traduire un code en libellé.</p>"
                 "<p><strong>Laquelle choisir ?</strong> Des seuils ou des conditions différentes d'un cas à "
                 "l'autre : SI.CONDITIONS. Une même cellule comparée à des valeurs précises : SI.MULTIPLE, plus "
                 "courte puisque la cellule n'est écrite qu'une fois. Au-delà de cinq ou six cas, un petit tableau "
                 "de correspondance avec <a href=\"/astuces/recherchex-remplacer-recherchev/\">RECHERCHEX</a> ou "
                 "<a href=\"/astuces/recherchev/\">RECHERCHEV</a> est plus facile à tenir à jour qu'une longue "
                 "formule.</p>"
                 "<p><strong>Versions.</strong> D'après l'aide de Microsoft, les deux fonctions sont disponibles "
                 "dans Excel 2019, 2021, 2024, Microsoft 365 et Excel pour le web. SI.CONDITIONS accepte jusqu'à "
                 "127 conditions et SI.MULTIPLE jusqu'à 126 paires valeur et résultat, bien plus qu'il n'est "
                 "raisonnable d'en écrire.</p>",
        "sheets": "<p>Google Sheets propose les deux fonctions. L'aide de Google en français nomme la première "
                  "SI.CONDITIONS, avec la même syntaxe : =SI.CONDITIONS(A2>=16;\"Très bien\";A2>=14;\"Bien\";VRAI;"
                  "\"Autre\"). La seconde correspond à la fonction que l'aide de Google appelle SWITCH : "
                  "=SWITCH(A2;1;\"Or\";2;\"Argent\";3;\"Bronze\";\"Hors podium\"). Nous n'avons pas pu "
                  "confirmer son nom dans l'interface en français : si SWITCH n'est pas reconnu dans votre "
                  "feuille, essayez SI.MULTIPLE, et inversement IFS à la place de SI.CONDITIONS.</p>",
        "pieges": [
            "Dans Excel 2016 et les versions plus anciennes, ces fonctions n'existent pas : la cellule affiche #NOM?. Revenez alors à des SI imbriqués.",
            "Sans VRAI en dernière condition (ou sans valeur par défaut dans SI.MULTIPLE), une valeur imprévue donne #N/A.",
            "Avec des seuils, placez toujours la condition la plus restrictive en premier : la lecture s'arrête à la première condition vraie.",
            "Chaque condition de SI.CONDITIONS doit être suivie de son résultat : s'il en manque un, Excel signale que vous avez entré trop peu d'arguments.",
            "SI.MULTIPLE ne compare que des égalités : pour « supérieur à » ou « inférieur à », utilisez SI.CONDITIONS.",
        ],
    },
    {
        "slug": "liste-deroulante", "etapes_excel": True,
        "titre": "Créer une liste déroulante dans Excel : limiter une cellule à quelques choix",
        "court": "Créer une liste déroulante",
        "description": "Sélectionnez les cellules, puis onglet Données, Validation des données, Autoriser : Liste, et "
                       "tapez vos choix séparés par des points-virgules dans Source. Une flèche propose alors les "
                       "choix dans chaque cellule. Étapes, source dans une plage, Google Sheets et pièges.",
        "bref": "Sélectionnez les cellules à remplir, ouvrez l'onglet Données et cliquez sur Validation des données. "
                "Dans Autoriser, choisissez Liste, puis tapez vos choix dans Source en les séparant par des "
                "points-virgules : Payé;En attente;En retard. Validez avec OK : une flèche apparaît à droite de la "
                "cellule sélectionnée et propose les trois choix. Dans Google Sheets : menu Insertion, Menu "
                "déroulant.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-19",
        "video": "liste-deroulante",
        "etapes": [
            "Sélectionnez les cellules qui doivent proposer la liste, par exemple C2:C5 dans une colonne Statut.",
            "Ouvrez l'onglet Données, puis cliquez sur Validation des données.",
            "Dans la boîte qui s'ouvre (onglet Options), cliquez sur le champ Autoriser et choisissez Liste.",
            "Dans le champ Source, tapez vos choix séparés par des points-virgules, sans signe égal : Payé;En attente;En retard. Vous pouvez aussi cliquer dans Source puis sélectionner une plage qui contient les choix.",
            "Laissez cochée la case Liste déroulante dans la cellule, puis cliquez sur OK.",
            "Cliquez sur une des cellules : une flèche apparaît à sa droite. Cliquez dessus et choisissez une valeur.",
        ],
        "formules": [
            ("Payé;En attente;En retard", "À saisir dans le champ Source, sans signe égal ni guillemets."),
            ("=$E$2:$E$4", "Autre possibilité pour Source : une plage de la feuille qui contient les choix."),
        ],
        "texte": "<p>« Payé », « payée », « paye », « OK » : quand chacun écrit le statut à sa façon, impossible "
                 "ensuite de filtrer la colonne ou de compter les factures réglées. Une liste déroulante règle le "
                 "problème à la source : la cellule n'accepte que les choix prévus, toujours écrits de la même "
                 "manière.</p>"
                 "<p><strong>Taper les choix ou désigner une plage ?</strong> Pour trois ou quatre choix qui ne "
                 "changeront pas (Oui;Non, ou Payé;En attente;En retard), tapez-les directement dans Source. Si la "
                 "liste risque d'évoluer, écrivez plutôt vos choix dans une colonne à part, sur un autre onglet "
                 "par exemple, et indiquez cette plage comme source. Vous n'aurez qu'à modifier la colonne pour "
                 "mettre à jour toutes les listes.</p>"
                 "<p><strong>Une liste qui s'allonge toute seule.</strong> Microsoft conseille de placer les "
                 "choix dans un <a href=\"/astuces/liste-en-tableau-ctrl-t/\">tableau créé avec Ctrl + T</a> : "
                 "quand vous ajoutez ou supprimez un élément dans ce tableau, les listes déroulantes qui s'appuient "
                 "dessus suivent automatiquement.</p>"
                 "<p><strong>Et si quelqu'un tape autre chose ?</strong> Par défaut, Excel refuse la saisie et "
                 "affiche un message. Ce comportement se règle dans l'onglet Alerte d'erreur de la même boîte : le "
                 "style Arrêter bloque la saisie, tandis que les styles Avertissement et Informations affichent un "
                 "message sans l'empêcher. L'onglet Message de saisie permet d'afficher une consigne quand la "
                 "cellule est sélectionnée.</p>"
                 "<p><strong>Au clavier.</strong> Dans une cellule qui contient une liste, "
                 "<kbd>Alt</kbd> + <kbd>↓</kbd> déroule les choix ; les flèches et <kbd>Entrée</kbd> permettent "
                 "ensuite de choisir sans la souris.</p>"
                 "<p><strong>Modifier ou retirer la liste.</strong> Sélectionnez les cellules, rouvrez Données, "
                 "Validation des données : vous pouvez corriger la source, ou cliquer sur Effacer tout pour "
                 "supprimer la règle. Les valeurs déjà saisies restent en place.</p>"
                 "<p><strong>Pour aller plus loin.</strong> Une fois les statuts toujours écrits pareil, vous "
                 "pouvez <a href=\"/astuces/filtrer-liste-ctrl-maj-l/\">filtrer la liste</a>, "
                 "<a href=\"/astuces/compter-cellules-nb-si/\">compter les lignes avec NB.SI</a> ou "
                 "<a href=\"/astuces/valeurs-negatives-en-rouge/\">colorer automatiquement</a> certaines "
                 "lignes. Pour un simple oui ou non, des "
                 "<a href=\"/astuces/cases-a-cocher/\">cases à cocher</a> sont parfois plus rapides.</p>",
        "sheets": "<p>Dans Google Sheets, sélectionnez les cellules puis ouvrez le menu Insertion et choisissez Menu "
                  "déroulant (on y arrive aussi par un clic droit, ou par Données, Validation des données, Ajouter "
                  "une règle). Saisissez chaque choix dans le panneau qui s'ouvre à droite ; vous pouvez attribuer "
                  "une couleur à chacun. Pour partir d'une plage, choisissez le critère Menu déroulant (depuis une "
                  "plage). Terminez avec OK. D'après l'aide de Google, une valeur absente de la liste est refusée "
                  "par défaut ; pour l'accepter avec un simple avertissement, ouvrez Options avancées. Les libellés "
                  "exacts peuvent varier légèrement d'une version à l'autre.</p>",
        "pieges": [
            "Dans Excel en français, le séparateur des choix est le point-virgule, pas la virgule : avec des virgules, toute la ligne devient un seul choix.",
            "Une liste déroulante n'empêche pas de coller une autre valeur par-dessus : le collage remplace aussi la règle de validation.",
            "La flèche n'apparaît que lorsque la cellule est sélectionnée. Si elle n'apparaît jamais, vérifiez que la case Liste déroulante dans la cellule est bien cochée.",
            "La règle ne corrige pas les valeurs déjà saisies avant sa création : relisez la colonne après avoir posé la liste.",
            "Si la source est une plage, n'y laissez pas de cellule vide au milieu : elle apparaîtrait comme un choix vide dans la liste.",
        ],
    },
    {
        "slug": "moyenne-ponderee-sommeprod",
        "titre": "Calculer une moyenne pondérée dans Excel avec SOMMEPROD (notes et coefficients)",
        "court": "Moyenne pondérée avec SOMMEPROD",
        "description": "=SOMMEPROD(B2:B5;C2:C5)/SOMME(C2:C5) multiplie chaque note par son coefficient, additionne "
                       "le tout, puis divise par le total des coefficients. Exemple chiffré, prix moyen pondéré, "
                       "Google Sheets et pièges.",
        "bref": "Avec les notes en B2:B5 et les coefficients en C2:C5, tapez "
                "=SOMMEPROD(B2:B5;C2:C5)/SOMME(C2:C5). SOMMEPROD multiplie chaque note par son coefficient et "
                "additionne les résultats ; il reste à diviser par la somme des coefficients. La fonction MOYENNE, "
                "elle, donne le même poids à toutes les lignes.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-19",
        "etapes": [
            "Saisissez quatre notes en B2:B5, par exemple 12, 15, 8 et 14.",
            "Saisissez leurs coefficients juste à côté, en C2:C5 : 2, 3, 1 et 4.",
            "Dans une cellule vide, tapez =SOMMEPROD(B2:B5;C2:C5)/SOMME(C2:C5) puis validez avec <kbd>Entrée</kbd>.",
            "Excel affiche 13,3 : (12×2 + 15×3 + 8×1 + 14×4) = 133, divisé par 10, le total des coefficients.",
            "Pour comparer, tapez =MOYENNE(B2:B5) : vous obtenez 12,25, la moyenne simple, qui ignore les coefficients.",
        ],
        "formules": [
            ("=SOMMEPROD(B2:B5;C2:C5)/SOMME(C2:C5)", "Moyenne des valeurs de B2:B5, pondérée par les coefficients de C2:C5."),
            ("=SOMMEPROD(B2:B5;C2:C5)", "Seulement le total des produits : 133 dans l'exemple."),
            ("=MOYENNE(B2:B5)", "Moyenne simple, pour comparer."),
        ],
        "texte": "<p>Un devoir coefficient 4 ne pèse pas autant qu'une interrogation coefficient 1. La moyenne "
                 "pondérée en tient compte : chaque valeur compte autant de fois que son coefficient. Dans "
                 "l'exemple, la note de 14 (coefficient 4) tire la moyenne vers le haut, et le 8 (coefficient 1) "
                 "pèse peu : 13,3 au lieu de 12,25.</p>"
                 "<p><strong>Comment lire la formule.</strong> SOMMEPROD(B2:B5;C2:C5) multiplie B2 par C2, B3 par "
                 "C3, et ainsi de suite, puis additionne tous ces produits. On divise ensuite par SOMME(C2:C5), "
                 "le total des coefficients. C'est exactement le calcul que l'on ferait à la main, sans colonne "
                 "intermédiaire.</p>"
                 "<p><strong>Pas seulement pour les notes.</strong> L'aide de Microsoft prend l'exemple d'un prix "
                 "moyen : avec le prix unitaire de chaque commande dans une colonne et le nombre d'unités dans "
                 "l'autre, la même formule donne le prix moyen réellement payé par unité. Elle sert aussi pour un "
                 "taux moyen pondéré par les montants, ou une note de satisfaction pondérée par le nombre de "
                 "réponses.</p>"
                 "<p><strong>Des pourcentages comme poids.</strong> Si vos poids sont des pourcentages dont le "
                 "total fait 100 %, la division par SOMME ne change rien, mais gardez-la : la formule reste juste "
                 "le jour où le total ne fait plus exactement 100 %.</p>"
                 "<p><strong>Pour aller plus loin.</strong> Pour la moyenne simple et la moyenne selon un critère, "
                 "voyez <a href=\"/astuces/calculer-une-moyenne/\">calculer une moyenne dans Excel</a> ; pour la "
                 "valeur du milieu, <a href=\"/astuces/mediane-difference-avec-moyenne/\">la médiane</a>.</p>",
        "sheets": "<p>Dans Google Sheets en français, la même formule fonctionne : "
                  "=SOMMEPROD(B2:B5;C2:C5)/SOMME(C2:C5). Google Sheets propose aussi une fonction dédiée, "
                  "AVERAGE.WEIGHTED, qui garde son nom anglais dans l'aide en français : "
                  "=AVERAGE.WEIGHTED(B2:B5;C2:C5), les valeurs d'abord, les pondérations ensuite. Cette fonction "
                  "n'existe pas dans Excel.</p>",
        "pieges": [
            "Les deux plages doivent avoir la même taille (B2:B5 et C2:C5) : sinon SOMMEPROD renvoie l'erreur #VALEUR!.",
            "Ne divisez pas par le nombre de lignes : on divise par la somme des coefficients, pas par le nombre de notes.",
            "Une cellule de texte dans une des plages est comptée comme zéro par SOMMEPROD : une note saisie comme du texte disparaît du calcul sans message d'erreur.",
            "Une note manquante dont le coefficient est rempli compte comme un zéro et fait baisser la moyenne : videz aussi le coefficient de cette ligne.",
            "Si tous les coefficients sont vides ou nuls, la formule renvoie #DIV/0!.",
        ],
    },
    {
        "slug": "figer-premiere-ligne",
        "titre": "Figer la première ligne dans Excel : garder les titres visibles quand on fait défiler",
        "court": "Figer la ligne de titres",
        "description": "Dans l'onglet Affichage, cliquez sur Figer les volets, puis sur Figer la ligne supérieure : la "
                       "ligne 1 reste à l'écran quand vous descendez dans le tableau. Première colonne, plusieurs "
                       "lignes, Libérer les volets, Google Sheets et pièges.",
        "bref": "Ouvrez l'onglet Affichage, cliquez sur Figer les volets, puis sur Figer la ligne supérieure. La "
                "ligne 1 reste affichée en haut de la feuille pendant que le reste défile, et un trait plus foncé "
                "apparaît juste en dessous. Pour revenir en arrière : Affichage, Figer les volets, Libérer les "
                "volets. Dans Google Sheets : menu Affichage, Figer, 1 ligne.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-18",
        "video": "figer-premiere-ligne", "etapes_excel": True,
        "etapes": [
            "Vérifiez que vos titres de colonnes sont bien sur la ligne 1 de la feuille.",
            "Ouvrez l'onglet Affichage.",
            "Cliquez sur Figer les volets : un petit menu s'ouvre.",
            "Choisissez Figer la ligne supérieure. Un trait plus foncé apparaît sous la ligne 1.",
            "Faites défiler la feuille vers le bas : la ligne 1 reste affichée, les autres lignes passent en dessous.",
            "Pour annuler : Affichage, Figer les volets, Libérer les volets.",
        ],
        "formules": [],
        "texte": "<p>Dans une liste de quelques dizaines de lignes, il suffit de descendre un peu pour ne plus voir "
                 "les titres : est-ce la colonne du montant hors taxes ou celle du montant payé ? Plutôt que de "
                 "remonter sans cesse, figez la ligne de titres : elle reste collée en haut de la fenêtre.</p>"
                 "<p><strong>Trois commandes dans le même menu.</strong> Le bouton Figer les volets de l'onglet "
                 "Affichage propose : Figer les volets, Figer la ligne supérieure et Figer la première colonne. "
                 "Figer la ligne supérieure garde la ligne 1, Figer la première colonne garde la colonne A, utile "
                 "quand le tableau est très large et que les noms sont à gauche.</p>"
                 "<p><strong>Figer plusieurs lignes, ou une ligne et une colonne.</strong> Cliquez d'abord sur la "
                 "cellule située juste sous les lignes et juste à droite des colonnes à garder, puis choisissez la "
                 "première commande, Figer les volets. Par exemple, B2 conserve la ligne 1 et la colonne A ; A4 "
                 "conserve les lignes 1 à 3 ; C3 conserve deux lignes et deux colonnes.</p>"
                 "<p><strong>Revenir en arrière.</strong> Tant que des volets sont figés, le même menu propose "
                 "Libérer les volets. Cliquez dessus : la feuille défile de nouveau en entier. C'est aussi "
                 "par là qu'il faut passer avant de figer d'autres lignes ou d'autres colonnes.</p>"
                 "<p><strong>Ce que cela ne change pas.</strong> Figer les volets ne modifie ni vos données ni "
                 "l'impression : c'est seulement une façon d'afficher la feuille. Le réglage est propre à chaque "
                 "onglet du classeur et il est conservé quand vous enregistrez.</p>"
                 "<p><strong>Autre solution.</strong> Si votre liste est un "
                 "<a href=\"/astuces/liste-en-tableau-ctrl-t/\">tableau créé avec Ctrl + T</a>, ses titres "
                 "remplacent les lettres A, B, C en haut de la grille quand vous descendez, à condition qu'une "
                 "cellule du tableau soit sélectionnée. Il n'y a alors rien à figer.</p>",
        "sheets": "<p>Dans Google Sheets, ouvrez le menu Affichage, puis Figer, et choisissez 1 ligne (ou 1 colonne). "
                  "Le même menu permet de figer deux lignes, ou toutes les lignes jusqu'à la cellule sélectionnée, "
                  "et de tout libérer avec Aucune ligne. Vous pouvez aussi faire glisser le trait épais gris situé "
                  "dans le coin en haut à gauche de la grille. Les libellés exacts peuvent varier légèrement d'une "
                  "version à l'autre.</p>",
        "pieges": [
            "Figer la ligne supérieure fige la première ligne visible à l'écran. Si vous avez déjà fait défiler la feuille, remontez tout en haut avant de cliquer, sinon ce n'est pas la ligne 1 qui sera figée.",
            "Si vos titres sont sur la ligne 3 (sous un grand titre, par exemple), cliquez en A4 puis choisissez Figer les volets, et non Figer la ligne supérieure.",
            "Figer les volets ne change rien à l'impression. Pour répéter les titres sur chaque page imprimée dans Excel : onglet Mise en page, Imprimer les titres.",
            "Le menu affiche Libérer les volets à la place de Figer les volets ? Des volets sont déjà figés dans cet onglet : libérez-les d'abord.",
            "Le réglage ne vaut que pour l'onglet affiché : refaites-le dans les autres feuilles du classeur si besoin.",
        ],
    },
    {
        "slug": "mediane-difference-avec-moyenne",
        "titre": "Calculer une médiane dans Excel avec MEDIANE (et la différence avec la moyenne)",
        "court": "Médiane et moyenne : la différence",
        "description": "=MEDIANE(B2:B6) renvoie la valeur du milieu : la moitié des nombres sont plus petits, l'autre "
                       "moitié plus grands. Contrairement à la moyenne, elle n'est pas tirée vers le haut par une "
                       "valeur exceptionnelle. Syntaxe, exemple, Google Sheets et pièges.",
        "bref": "Tapez =MEDIANE(B2:B6) : Excel renvoie la valeur située au milieu des nombres de la plage, une fois "
                "rangés du plus petit au plus grand. La moitié des valeurs sont au-dessous, l'autre moitié "
                "au-dessus. La moyenne, elle, additionne tout et divise : une seule valeur très élevée suffit à la "
                "faire grimper, alors que la médiane ne bouge presque pas. Inutile de trier la liste avant.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-18",
        "etapes": [
            "Saisissez cinq salaires en B2:B6, par exemple 1 500, 1 600, 1 700, 1 800 et 6 400.",
            "Dans une cellule vide, tapez =MEDIANE(B2:B6) puis validez avec <kbd>Entrée</kbd> : Excel affiche 1 700, la valeur du milieu.",
            "Juste à côté, tapez =MOYENNE(B2:B6) : Excel affiche 2 600, alors que quatre personnes sur cinq gagnent moins.",
            "Ajoutez un sixième salaire de 1 900 en B7 et tapez =MEDIANE(B2:B7) : le résultat est 1 750, la moyenne des deux valeurs du milieu (1 700 et 1 800).",
        ],
        "formules": [
            ("=MEDIANE(B2:B6)", "Valeur du milieu des nombres de B2:B6."),
            ("=MOYENNE(B2:B6)", "Moyenne des mêmes nombres, pour comparer."),
            ("=MEDIANE(B2:B6;D2:D6)", "Médiane de deux plages réunies, séparées par un point-virgule."),
            ("=MEDIANE(SI(A2:A20=\"Lyon\";B2:B20))", "Médiane des seules lignes de Lyon. Dans les versions anciennes d'Excel, validez avec Ctrl + Maj + Entrée."),
        ],
        "texte": "<p>« Le salaire moyen est de 2 600 € » : c'est exact, et pourtant presque personne dans l'exemple "
                 "ne gagne autant. Un seul salaire de 6 400 € tire la moyenne vers le haut. La médiane répond à une "
                 "autre question : quelle est la valeur qui partage le groupe en deux moitiés ? Ici, 1 700 €.</p>"
                 "<p><strong>La syntaxe.</strong> =MEDIANE(nombre1;nombre2;...) : indiquez une plage, plusieurs "
                 "plages ou des nombres, séparés par des points-virgules. D'après l'aide de Microsoft, la fonction "
                 "accepte jusqu'à 255 arguments.</p>"
                 "<p><strong>Nombre pair de valeurs.</strong> S'il y a un nombre impair de valeurs, la médiane est "
                 "celle du milieu. S'il y en a un nombre pair, il n'y a pas de valeur centrale : Excel fait la "
                 "moyenne des deux valeurs du milieu. L'exemple de Microsoft : avec 1, 2, 3, 4, 5, la médiane vaut "
                 "3 ; avec 1, 2, 3, 4, 5, 6, elle vaut 3,5.</p>"
                 "<p><strong>Quand préférer la médiane ?</strong> Dès que quelques valeurs sont très éloignées des "
                 "autres : salaires, prix de l'immobilier, délais de paiement, durées d'appels. La médiane décrit "
                 "alors mieux le cas habituel. Quand les valeurs sont réparties de façon régulière autour du "
                 "centre, moyenne et médiane sont proches, et afficher les deux côte à côte est un bon moyen de "
                 "repérer une valeur anormale. Pour la moyenne, voyez "
                 "<a href=\"/astuces/calculer-une-moyenne/\">calculer une moyenne dans Excel</a>.</p>"
                 "<p><strong>Ce qui est compté, ce qui ne l'est pas.</strong> Dans une plage, les cellules vides, "
                 "les textes et les valeurs VRAI ou FAUX sont ignorés. En revanche, une cellule qui contient 0 "
                 "compte comme une valeur : un zéro saisi « pour faire propre » fait baisser la médiane.</p>"
                 "<p><strong>Médiane selon un critère.</strong> Il n'existe pas de fonction MEDIANE.SI. On s'en "
                 "sort en plaçant un SI à l'intérieur : =MEDIANE(SI(A2:A20=\"Lyon\";B2:B20)) ne garde que les "
                 "montants des lignes où la colonne A contient Lyon. Dans Excel pour Microsoft 365 et les versions "
                 "récentes, validez simplement avec <kbd>Entrée</kbd>.</p>"
                 "<p><strong>Pour aller plus loin.</strong> La plus grande et la plus petite valeur s'obtiennent "
                 "avec <a href=\"/astuces/max-min-grande-valeur-petite-valeur/\">MAX et MIN</a>, et le classement "
                 "de chaque ligne avec <a href=\"/astuces/rang-classer-des-resultats/\">la fonction RANG</a>.</p>"
                 "<p><strong>Quelles versions ?</strong> La page d'aide de Microsoft concerne Excel pour "
                 "Microsoft 365, Excel 2024, 2021, 2019 et 2016.</p>",
        "sheets": "<p>Dans Google Sheets en français, la fonction s'appelle aussi MEDIANE et s'écrit de la même "
                  "façon : =MEDIANE(B2:B6). Avec un nombre pair de valeurs, elle renvoie également le milieu des "
                  "deux valeurs centrales, et les textes de la plage sont ignorés. La moyenne s'obtient avec "
                  "MOYENNE.</p>",
        "pieges": [
            "La médiane n'est pas la moyenne : ne remplacez pas l'une par l'autre dans un rapport sans le dire, les deux chiffres peuvent être très différents.",
            "Une cellule contenant 0 est comptée, une cellule vide ne l'est pas. Laissez vides les cellules sans donnée.",
            "Des nombres stockés comme du texte (alignés à gauche, parfois signalés par un petit triangle vert) sont ignorés : la médiane est alors calculée sur les autres valeurs seulement.",
            "Si une cellule de la plage contient une erreur (#N/A, #DIV/0!), MEDIANE renvoie elle aussi une erreur.",
            "Le séparateur entre deux plages est le point-virgule : =MEDIANE(B2:B6;D2:D6).",
        ],
    },
    {
        "slug": "trier-du-plus-grand-au-plus-petit",
        "titre": "Trier une liste du plus grand au plus petit dans Excel, en deux clics",
        "court": "Trier du plus grand au plus petit",
        "description": "Cliquez dans une cellule de la colonne à trier puis, dans l'onglet Données, cliquez sur le "
                       "bouton Trier du plus grand au plus petit (Z vers A) : tout le tableau se reclasse, chaque "
                       "ligne restant entière. Étapes, tri inverse, Google Sheets et pièges.",
        "bref": "Cliquez dans une seule cellule de la colonne à trier, par exemple un montant de la colonne Ventes. "
                "Dans l'onglet Données, cliquez sur le bouton marqué Z puis A, appelé Trier du plus grand au plus "
                "petit quand la colonne contient des nombres. Tout le tableau se reclasse et chaque ligne reste "
                "entière : les noms suivent leurs montants. Le bouton voisin, A puis Z, trie du plus petit au plus "
                "grand.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-17",
        "video": "trier-du-plus-grand-au-plus-petit", "etapes_excel": True,
        "etapes": [
            "Cliquez dans une seule cellule de la colonne à trier, par exemple B3 si vos ventes sont dans la colonne B. Ne sélectionnez pas toute la colonne.",
            "Ouvrez l'onglet Données et repérez le groupe Trier et filtrer.",
            "Cliquez sur le bouton marqué Z puis A avec une flèche vers le bas : pour une colonne de nombres, son info-bulle indique Trier du plus grand au plus petit.",
            "Le tableau se reclasse aussitôt : la plus grande valeur passe en haut, et chaque ligne se déplace en entier.",
            "Pour l'ordre inverse, cliquez sur le bouton voisin, marqué A puis Z : Trier du plus petit au plus grand.",
        ],
        "formules": [],
        "texte": "<p>Qui a fait la meilleure vente ? Quelle dépense pèse le plus lourd ? Plutôt que de parcourir la "
                 "colonne des yeux, triez-la : deux clics suffisent, et il n'y a aucune formule à écrire.</p>"
                 "<p><strong>Un même bouton, trois libellés.</strong> D'après l'aide de Microsoft, le bouton de tri "
                 "s'adapte au contenu de la colonne. Sur du texte, il s'appelle Trier de A à Z ou Trier de Z à A ; "
                 "sur des nombres, Trier du plus petit au plus grand ou Trier du plus grand au plus petit ; sur des "
                 "dates, Trier du plus ancien au plus récent ou Trier du plus récent au plus ancien. Le dessin du "
                 "bouton, lui, ne change pas : A au-dessus de Z pour l'ordre croissant, Z au-dessus de A pour "
                 "l'ordre décroissant.</p>"
                 "<p><strong>Pourquoi une seule cellule ?</strong> Quand une seule cellule est sélectionnée, Excel "
                 "repère lui-même les limites du tableau et déplace les lignes entières : le nom, la date et le "
                 "montant d'une même ligne restent ensemble. Si vous sélectionnez seulement une colonne au milieu "
                 "d'un tableau, Excel affiche un avertissement et propose d'étendre la sélection ou de continuer "
                 "avec la sélection en cours. Choisissez d'étendre la sélection : sinon, seule cette colonne serait "
                 "triée et les montants ne seraient plus en face des bons noms.</p>"
                 "<p><strong>La ligne de titres.</strong> En général, Excel reconnaît la ligne d'en-têtes et la "
                 "laisse en haut. Si elle se retrouve triée avec le reste, annulez avec <kbd>Ctrl</kbd> + "
                 "<kbd>Z</kbd>, puis passez par le bouton Trier de l'onglet Données : la fenêtre qui s'ouvre "
                 "contient la case « Mes données ont des en-têtes », à cocher.</p>"
                 "<p><strong>Le même bouton ailleurs.</strong> Ces commandes se trouvent aussi dans l'onglet "
                 "Accueil, sous Trier et filtrer, à droite du ruban. Et si votre liste a des flèches de filtre "
                 "(voir <a href=\"/astuces/filtrer-liste-ctrl-maj-l/\">filtrer une liste avec Ctrl + Maj + L</a>) "
                 "ou si c'est un <a href=\"/astuces/liste-en-tableau-ctrl-t/\">tableau créé avec Ctrl + T</a>, la "
                 "flèche placée dans le titre de chaque colonne propose les mêmes tris.</p>"
                 "<p><strong>Trier sur plusieurs colonnes.</strong> Pour classer par ville, puis par montant à "
                 "l'intérieur de chaque ville, utilisez le bouton Trier de l'onglet Données : la fenêtre permet "
                 "d'ajouter plusieurs niveaux, avec pour chacun la colonne, le critère (les valeurs, ou une couleur) "
                 "et l'ordre.</p>"
                 "<p><strong>Un tri modifie vraiment la feuille.</strong> Les lignes changent de place pour de bon. "
                 "<kbd>Ctrl</kbd> + <kbd>Z</kbd> annule le tri tant que le classeur est ouvert ; pour pouvoir "
                 "retrouver l'ordre de départ plus tard, ajoutez avant de trier une colonne numérotée 1, 2, 3 avec "
                 "la <a href=\"/astuces/suite-jours-poignee-recopie/\">poignée de recopie</a>. Si vous voulez "
                 "seulement connaître la plus grande valeur sans rien déplacer, voyez "
                 "<a href=\"/astuces/max-min-grande-valeur-petite-valeur/\">MAX et GRANDE.VALEUR</a> ; pour "
                 "afficher le classement de chacun à côté de sa ligne, voyez "
                 "<a href=\"/astuces/rang-classer-des-resultats/\">la fonction RANG</a>.</p>"
                 "<p><strong>Quelles versions ?</strong> Les pages d'aide de Microsoft concernent Excel pour "
                 "Microsoft 365, Excel pour le web, Excel 2024, 2021, 2019 et 2016.</p>",
        "sheets": "<p>Dans Google Sheets, le tri se trouve aussi dans le menu Données. Sélectionnez votre tableau, "
                  "ouvrez Données puis Trier la plage et ses options avancées : indiquez que les données ont une "
                  "ligne d'en-tête, choisissez la colonne et l'ordre, de A à Z (croissant) ou de Z à A "
                  "(décroissant). Pour un nombre, de Z à A signifie du plus grand au plus petit. Autre "
                  "possibilité : créez un filtre (menu Données), puis cliquez sur le symbole apparu dans le titre "
                  "de la colonne pour choisir le tri. Les libellés exacts peuvent varier légèrement d'une version à "
                  "l'autre.</p>",
        "pieges": [
            "Ne triez pas une colonne isolée au milieu d'un tableau : les autres colonnes ne suivraient pas. Si Excel affiche un avertissement, choisissez d'étendre la sélection.",
            "Une ligne ou une colonne entièrement vide coupe le tableau en deux : Excel ne trie alors que le bloc où se trouve la cellule active. Supprimez la ligne vide ou sélectionnez tout le tableau avant de trier.",
            "Les nombres stockés comme du texte (alignés à gauche, parfois signalés par un petit triangle vert) ne sont pas classés avec les vrais nombres. Convertissez-les avant de trier.",
            "D'après Microsoft, les lignes masquées ne sont pas déplacées par un tri. Affichez-les d'abord.",
            "Si la ligne de titres part au milieu de la liste, annulez puis cochez « Mes données ont des en-têtes » dans la fenêtre Trier.",
            "Le tri ne se refait pas tout seul : quand vous ajoutez une ligne ou qu'un montant change, cliquez de nouveau sur le bouton.",
        ],
    },
    {
        "slug": "rang-classer-des-resultats",
        "titre": "Classer des résultats dans Excel avec la fonction RANG (1er, 2e, 3e...)",
        "court": "Classer des résultats avec RANG",
        "description": "=RANG(B2;$B$2:$B$6) donne le classement de la valeur de B2 parmi celles de B2:B6 : 1 pour la "
                       "plus grande. Ajoutez ;1 pour classer de la plus petite à la plus grande. Syntaxe, ex æquo, "
                       "EQUATION.RANG, MOYENNE.RANG, Google Sheets et pièges.",
        "bref": "Tapez =RANG(B2;$B$2:$B$6) à côté de la première valeur, puis recopiez la formule vers le bas : "
                "chaque ligne affiche son classement, 1 pour la plus grande valeur. Pour qu'au contraire la plus "
                "petite valeur soit première (un temps de course, un prix), ajoutez un troisième argument : "
                "=RANG(B2;$B$2:$B$6;1). Les signes $ empêchent la plage de se décaler pendant la recopie.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-17",
        "etapes": [
            "Saisissez les noms en A2:A6 et les résultats en B2:B6, par exemple Léa 12, Hugo 17, Emma 9, Paul 17 et Nina 14.",
            "En C2, tapez =RANG(B2;$B$2:$B$6) puis validez avec <kbd>Entrée</kbd> : Excel affiche 4, car 12 est la quatrième meilleure note.",
            "Recopiez la formule jusqu'en C6 avec la poignée de recopie : Hugo et Paul sont 1ers, Nina 3e, Léa 4e et Emma 5e.",
            "Pour classer dans l'autre sens, de la plus petite valeur à la plus grande, ajoutez ;1 à la fin : =RANG(B2;$B$2:$B$6;1).",
        ],
        "formules": [
            ("=RANG(B2;$B$2:$B$6)", "Le classement de B2 parmi les valeurs de B2:B6, la plus grande étant première."),
            ("=RANG(B2;$B$2:$B$6;1)", "Le même classement dans l'ordre croissant : la plus petite valeur est première."),
            ("=EQUATION.RANG(B2;$B$2:$B$6)", "Le nom actuel de la même fonction dans Excel : même résultat que RANG."),
            ("=MOYENNE.RANG(B2;$B$2:$B$6)", "En cas d'ex æquo, renvoie le rang moyen : deux premiers ex æquo reçoivent chacun 1,5."),
            ("=RANG(B2;$B$2:$B$6)+NB.SI($B$2:B2;B2)-1", "Un classement sans ex æquo : à valeur égale, la ligne placée la plus haut passe devant."),
            ("=RANG(B2;$B$2:$B$6)&\"e\"", "Affiche 4e au lieu de 4. Le résultat devient un texte."),
        ],
        "texte": "<p>Un concours, des notes, les ventes d'une équipe : on veut souvent afficher à côté de chaque "
                 "résultat sa place dans le classement, sans changer l'ordre des lignes. C'est le rôle de RANG, et "
                 "le classement se met à jour dès qu'un résultat change.</p>"
                 "<p><strong>La syntaxe.</strong> RANG(nombre;référence;[ordre]) : le nombre à classer, la plage "
                 "qui contient tous les nombres, puis l'ordre, facultatif. D'après Microsoft, si l'ordre vaut 0 ou "
                 "s'il est omis, le classement se fait comme si la liste était triée par ordre décroissant : la "
                 "plus grande valeur a le rang 1. Avec toute autre valeur, 1 par exemple, la liste est considérée "
                 "en ordre croissant : la plus petite valeur a le rang 1. Les cellules de la plage qui ne "
                 "contiennent pas de nombre sont ignorées.</p>"
                 "<p><strong>Pourquoi les signes $ ?</strong> La formule est recopiée vers le bas. Sans les $, la "
                 "plage se décalerait d'une ligne à chaque fois (B3:B7, puis B4:B8) et le classement serait faux. "
                 "Écrire $B$2:$B$6 fige la plage ; la touche <kbd>F4</kbd> ajoute les $ pour vous, comme expliqué "
                 "dans <a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">Bloquer une cellule dans une "
                 "formule</a>.</p>"
                 "<p><strong>Les ex æquo.</strong> Deux valeurs égales reçoivent le même rang, et le rang suivant "
                 "est sauté. Dans l'exemple, Hugo et Paul ont 17 tous les deux : ils sont classés 1ers, et Nina, "
                 "avec 14, est 3e. Il n'y a pas de 2e. C'est la règle habituelle d'un classement sportif.</p>"
                 "<p><strong>RANG, EQUATION.RANG ou MOYENNE.RANG ?</strong> Microsoft a remplacé RANG par deux "
                 "fonctions plus récentes et ne conserve l'ancien nom que pour la compatibilité avec les anciens "
                 "classeurs : il fonctionne toujours. EQUATION.RANG donne exactement le même résultat que RANG. "
                 "MOYENNE.RANG ne diffère que pour les ex æquo : elle renvoie la moyenne des rangs qu'ils "
                 "occupent, soit 1,5 pour deux premiers ex æquo.</p>"
                 "<p><strong>Départager les ex æquo.</strong> Pour obtenir un classement de 1 à 5 sans doublon, "
                 "ajoutez à RANG le nombre de fois où la valeur est déjà apparue plus haut dans la liste, grâce à "
                 "<a href=\"/astuces/compter-cellules-nb-si/\">NB.SI</a> : "
                 "=RANG(B2;$B$2:$B$6)+NB.SI($B$2:B2;B2)-1. Dans l'exemple, Hugo reste 1er et Paul, placé plus bas "
                 "dans la liste, devient 2e.</p>"
                 "<p><strong>Classer ou trier ?</strong> RANG indique la place de chacun sans déplacer les lignes. "
                 "Pour mettre réellement le meilleur en haut de la liste, voyez "
                 "<a href=\"/astuces/trier-du-plus-grand-au-plus-petit/\">Trier du plus grand au plus petit</a>. "
                 "Et pour connaître seulement la valeur du premier ou du deuxième, voyez "
                 "<a href=\"/astuces/max-min-grande-valeur-petite-valeur/\">MAX et GRANDE.VALEUR</a>.</p>",
        "sheets": "<p>Google Sheets propose RANG avec la même syntaxe : RANG(valeur;données;[est_croissant]). "
                  "D'après l'aide de Google, sans troisième argument la plus grande valeur reçoit le rang 1, et "
                  "avec 1 c'est la plus petite. Si la valeur cherchée ne figure pas dans la plage, la fonction "
                  "renvoie l'erreur #N/A. Dans une feuille réglée sur la France, le séparateur est le "
                  "point-virgule. Les variantes EQUATION.RANG et MOYENNE.RANG existent en principe aussi dans "
                  "Sheets ; si l'un de ces noms est refusé, utilisez RANG.</p>",
        "pieges": [
            "Sans les signes $ autour de la plage, la formule recopiée vers le bas classe chaque valeur dans une plage décalée : les rangs sont faux sans qu'aucune erreur ne s'affiche.",
            "Par défaut, c'est la plus grande valeur qui est première. Pour des temps de course ou des prix, où le plus petit est le meilleur, ajoutez ;1 à la fin.",
            "Après des ex æquo, un rang est sauté : deux premiers, puis un troisième. Ce n'est pas une erreur.",
            "Si le nombre à classer ne figure pas dans la plage, RANG renvoie #N/A. Classez une cellule de la plage elle-même.",
            "Un nombre stocké comme du texte est ignoré dans la plage, et provoque une erreur s'il est le nombre à classer. Convertissez d'abord ces cellules en nombres.",
        ],
    },
    {
        "slug": "graphique-sparkline",
        "titre": "Mini-graphique dans une cellule Excel : les graphiques sparkline",
        "court": "Un mini-graphique dans une cellule",
        "description": "Cliquez dans une cellule vide au bout de la ligne puis, dans l'onglet Insertion, choisissez "
                       "Courbe parmi les graphiques sparkline et indiquez la plage des nombres : une petite courbe "
                       "se dessine dans la cellule. Étapes, réglages, fonction SPARKLINE de Google Sheets et pièges.",
        "bref": "Cliquez dans une cellule vide au bout de votre ligne de nombres puis, dans l'onglet Insertion, "
                "choisissez Courbe parmi les graphiques sparkline. Indiquez la plage de données, par exemple B2:E2, et "
                "validez par OK : une petite courbe apparaît dans la cellule. Tirez ensuite la poignée de recopie vers "
                "le bas pour obtenir une courbe par ligne. Dans Google Sheets, tapez =SPARKLINE(B2:E2).",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-16",
        "video": "graphique-sparkline", "etapes_excel": True,
        "etapes": [
            "Cliquez dans une cellule vide au bout de la ligne de nombres, par exemple F2 si vos ventes mensuelles sont en B2:E2.",
            "Dans l'onglet Insertion, repérez les graphiques sparkline et cliquez sur Courbe.",
            "Dans la boîte de dialogue Créer des graphiques sparkline, indiquez la plage de données : tapez B2:E2 ou sélectionnez ces cellules à la souris.",
            "Cliquez sur OK : une petite courbe se dessine dans la cellule F2.",
            "Faites glisser la poignée de recopie de F2 (le petit carré en bas à droite de la cellule) vers le bas : chaque ligne reçoit sa propre courbe.",
        ],
        "formules": [
            ("=SPARKLINE(B2:E2)", "Google Sheets uniquement : une courbe des valeurs de B2 à E2, dessinée dans la cellule."),
        ],
        "texte": "<p>Un tableau de ventes mois par mois dit tout, mais il faut lire chaque nombre pour savoir si un "
                 "produit monte ou descend. Un graphique sparkline résume la ligne en un trait : c'est un graphique "
                 "miniature qui tient dans une seule cellule, juste à côté des nombres qu'il représente.</p>"
                 "<p><strong>Trois types.</strong> D'après l'aide de Microsoft, Excel en propose trois : Courbe, "
                 "Histogramme et Positif/Négatif. La courbe montre une évolution, l'histogramme compare les valeurs "
                 "entre elles avec de petites barres verticales, et Positif/Négatif indique seulement si chaque "
                 "valeur est au-dessus ou au-dessous de zéro, ce qui convient bien à un résultat mensuel ou à un "
                 "écart par rapport au budget. Selon la version d'Excel, le premier bouton peut s'appeler Courbe ou "
                 "Courbes.</p>"
                 "<p><strong>Un sparkline par ligne.</strong> Une fois le premier créé, la "
                 "<a href=\"/astuces/recopier-formule-double-clic/\">poignée de recopie</a> le reproduit sur les "
                 "lignes suivantes, chacun lisant les nombres de sa propre ligne. Autre possibilité : sélectionner "
                 "dès le départ toutes les cellules de destination (F2:F5) et indiquer toute la plage de données "
                 "(B2:E5) dans la boîte de dialogue.</p>"
                 "<p><strong>Le mettre en forme.</strong> Quand une cellule à sparkline est sélectionnée, un onglet "
                 "Sparkline apparaît dans le ruban. On y change le type, le style et la couleur, et l'on peut y "
                 "faire ressortir certains points, par exemple le plus haut et le plus bas. Pour une courbe plus "
                 "lisible, élargissez la colonne ou augmentez la hauteur de la ligne : le dessin s'adapte à la "
                 "taille de la cellule.</p>"
                 "<p><strong>Le sparkline n'est pas le contenu de la cellule.</strong> Il est dessiné en fond : la "
                 "barre de formule reste vide, et rien n'empêche de taper un texte ou un nombre dans la même "
                 "cellule. C'est aussi pour cela que la touche <kbd>Suppr</kbd> ne l'enlève pas : pour le retirer, "
                 "passez par l'onglet Sparkline, bouton Effacer.</p>"
                 "<p><strong>Les cellules vides.</strong> S'il manque une valeur dans la ligne, la courbe est "
                 "interrompue. Sous l'onglet Sparkline, Modifier les données puis Cellules masquées et vides permet "
                 "de choisir : laisser un espace, compter la cellule vide comme un zéro ou relier les points voisins "
                 "par un trait.</p>"
                 "<p><strong>Quelles versions ?</strong> La page d'aide de Microsoft concerne Excel pour Microsoft "
                 "365, Excel 2024, 2021, 2019 et 2016. Pour un vrai graphique, avec axes et légende, voyez "
                 "<a href=\"/astuces/graphique-en-une-touche-alt-f1/\">Créer un graphique en une touche</a> ; pour "
                 "une simple barre proportionnelle dans la cellule même du nombre, voyez les "
                 "<a href=\"/astuces/barres-de-donnees/\">barres de données</a>.</p>",
        "sheets": "<p>Google Sheets n'a pas de bouton pour cela, mais une fonction : tapez =SPARKLINE(B2:E2) dans la "
                  "cellule F2 et recopiez la formule vers le bas. Sans autre précision, la fonction trace une courbe. "
                  "D'après l'aide de Google, un second argument facultatif, écrit entre accolades, règle les options : "
                  "le type de graphique (« charttype ») peut valoir \"line\" pour une courbe, \"column\" pour un "
                  "histogramme, \"bar\" pour une barre horizontale ou \"winloss\" pour un positif/négatif, et "
                  "« color » fixe la couleur. Les exemples de Google, écrits pour les États-Unis, séparent le nom et la "
                  "valeur d'une option par une virgule ; dans une feuille réglée sur la France, cette virgule se "
                  "remplace en principe par une barre oblique inverse, ce qui donne par exemple "
                  "=SPARKLINE(B2:E2;{\"charttype\"\\\"column\"}). Si la formule est refusée, vérifiez ce séparateur "
                  "en premier.</p>",
        "pieges": [
            "Chaque sparkline a par défaut sa propre échelle : une courbe qui grimpe de 100 à 110 peut sembler aussi spectaculaire qu'une autre qui passe de 100 à 1 000. Il montre l'allure, pas l'ampleur ; les options d'axe de l'onglet Sparkline permettent de régler l'échelle.",
            "La touche Suppr ne supprime pas un sparkline. Utilisez le bouton Effacer de l'onglet Sparkline.",
            "Dans une cellule étroite et basse, la courbe est presque plate et illisible. Élargissez la colonne ou augmentez la hauteur de la ligne.",
            "Une cellule vide dans les données coupe la courbe en deux. Réglez l'affichage dans Cellules masquées et vides, ou complétez la valeur manquante.",
            "Le sparkline lit les nombres dans l'ordre des cellules, de gauche à droite. Si vos mois ne sont pas rangés dans l'ordre, la tendance affichée n'a pas de sens.",
        ],
    },
    {
        "slug": "max-min-grande-valeur-petite-valeur",
        "titre": "Trouver la plus grande et la plus petite valeur dans Excel : MAX, MIN, GRANDE.VALEUR et PETITE.VALEUR",
        "court": "Trouver la plus grande et la plus petite valeur",
        "description": "=MAX(A2:A6) donne la plus grande valeur d'une plage et =MIN(A2:A6) la plus petite. Pour la "
                       "deuxième ou la troisième, utilisez =GRANDE.VALEUR(A2:A6;2) ou =PETITE.VALEUR(A2:A6;2). "
                       "Syntaxe, exemples, Google Sheets et pièges.",
        "bref": "Tapez =MAX(A2:A6) pour obtenir la plus grande valeur de la plage, et =MIN(A2:A6) pour la plus petite. "
                "Pour la deuxième plus grande, utilisez =GRANDE.VALEUR(A2:A6;2) ; pour la deuxième plus petite, "
                "=PETITE.VALEUR(A2:A6;2). Avec les nombres 10, 7, 9, 27 et 2, ces quatre formules renvoient 27, 2, 10 "
                "et 7.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-16",
        "etapes": [
            "Saisissez vos nombres dans une colonne, par exemple 10, 7, 9, 27 et 2 de A2 à A6.",
            "Dans une cellule vide, tapez =MAX(A2:A6) puis validez avec <kbd>Entrée</kbd> : Excel affiche 27.",
            "Dans une autre cellule, tapez =MIN(A2:A6) : Excel affiche 2.",
            "Pour la deuxième plus grande valeur, tapez =GRANDE.VALEUR(A2:A6;2) : Excel affiche 10.",
            "Pour la deuxième plus petite, tapez =PETITE.VALEUR(A2:A6;2) : Excel affiche 7.",
        ],
        "formules": [
            ("=MAX(A2:A6)", "La plus grande valeur de la plage A2:A6."),
            ("=MIN(A2:A6)", "La plus petite valeur de la plage."),
            ("=GRANDE.VALEUR(A2:A6;2)", "La deuxième plus grande valeur. Remplacez 2 par 3 pour la troisième, et ainsi de suite."),
            ("=PETITE.VALEUR(A2:A6;2)", "La deuxième plus petite valeur."),
            ("=MAX(A2:A6)-MIN(A2:A6)", "L'écart entre la plus grande et la plus petite valeur."),
            ("=MAX(A2:A6;30)", "La plus grande valeur entre celles de la plage et le nombre 30 : pratique pour imposer un minimum."),
            ("=GRANDE.VALEUR(A2:A6;1)+GRANDE.VALEUR(A2:A6;2)+GRANDE.VALEUR(A2:A6;3)", "Le total des trois meilleures valeurs."),
        ],
        "texte": "<p>Quelle est la meilleure vente du mois ? La note la plus basse ? Le deuxième meilleur temps ? "
                 "Quatre fonctions répondent à ces questions sans trier le tableau, et leur résultat se met à jour "
                 "dès qu'un nombre change.</p>"
                 "<p><strong>MAX et MIN.</strong> La syntaxe est MAX(nombre1;[nombre2];...) : on donne une plage, "
                 "plusieurs plages ou des nombres séparés par des points-virgules. MIN s'écrit de la même façon. "
                 "L'exemple de Microsoft : avec 10, 7, 9, 27 et 2 en A2:A6, =MAX(A2:A6) renvoie 27, et "
                 "=MAX(A2:A6;30) renvoie 30, puisque 30 dépasse toutes les valeurs de la plage.</p>"
                 "<p><strong>Ce qui est ignoré.</strong> D'après Microsoft, dans une plage, MAX ne retient que les "
                 "nombres : les cellules vides, le texte et les valeurs VRAI ou FAUX sont ignorés. Si la plage ne "
                 "contient aucun nombre, le résultat est 0. En revanche, une cellule en erreur (#N/A, #DIV/0!) dans "
                 "la plage fait échouer la formule : corrigez-la, ou voyez "
                 "<a href=\"/astuces/sierreur/\">SIERREUR</a>.</p>"
                 "<p><strong>GRANDE.VALEUR et PETITE.VALEUR.</strong> La syntaxe est GRANDE.VALEUR(matrice;k) : la "
                 "plage, puis le rang voulu en partant de la plus grande valeur. Avec k égal à 1, on retrouve le "
                 "maximum ; avec 2, la deuxième plus grande valeur. PETITE.VALEUR fait la même chose en partant de "
                 "la plus petite. Si k vaut zéro, est négatif ou dépasse le nombre de valeurs, Excel renvoie "
                 "l'erreur #NOMBRE!.</p>"
                 "<p><strong>Les ex æquo comptent chacun pour un rang.</strong> L'exemple de Microsoft le montre : "
                 "parmi les valeurs 3, 5, 3, 5, 4, 4, 2, 4, 6 et 7, la troisième plus grande est 5, car le 7 et le "
                 "6 occupent les deux premiers rangs et l'un des deux 5 le troisième. La quatrième plus grande est "
                 "donc encore 5.</p>"
                 "<p><strong>Et avec des dates ?</strong> Excel enregistre les dates sous forme de numéros : "
                 "=MAX(A2:A6) sur une colonne de dates renvoie donc la plus récente, et =MIN la plus ancienne. Si "
                 "le résultat s'affiche comme un nombre, appliquez un format de date avec "
                 "<a href=\"/astuces/format-de-cellule-ctrl-1/\">Ctrl + 1</a>.</p>"
                 "<p><strong>Plafonner ou garantir un minimum.</strong> MAX et MIN acceptent aussi des nombres "
                 "isolés : =MAX(B2;0) remplace un résultat négatif par 0, et =MIN(B2;100) empêche de dépasser "
                 "100.</p>"
                 "<p><strong>Le maximum selon un critère.</strong> Les versions récentes d'Excel proposent "
                 "MAX.SI.ENS et MIN.SI.ENS, qui fonctionnent comme "
                 "<a href=\"/astuces/somme-si-ens/\">SOMME.SI.ENS</a> : =MAX.SI.ENS(C2:C20;A2:A20;\"Lyon\") donne la "
                 "plus grande valeur de la colonne C parmi les lignes où la colonne A contient Lyon.</p>"
                 "<p><strong>Retrouver à qui appartient le maximum.</strong> MAX donne la valeur, pas le nom en "
                 "face. Combinez-la avec <a href=\"/astuces/index-equiv/\">INDEX et EQUIV</a> : "
                 "=INDEX(A2:A6;EQUIV(MAX(B2:B6);B2:B6;0)) renvoie le nom de la colonne A situé sur la ligne du "
                 "plus grand nombre de la colonne B.</p>",
        "sheets": "<p>Google Sheets propose les quatre fonctions sous les mêmes noms : MAX, MIN, GRANDE.VALEUR et "
                  "PETITE.VALEUR, avec le point-virgule comme séparateur dans une feuille réglée sur la France. "
                  "L'aide de Google précise que MAX ignore les cellules qui ne contiennent pas de nombre, et qu'un "
                  "texte tapé directement dans la formule provoque une erreur.</p>",
        "pieges": [
            "Un nombre stocké comme du texte (aligné à gauche, parfois signalé par un petit triangle vert) est ignoré par MAX et MIN : le résultat paraît faux alors que la formule est juste. Convertissez d'abord ces cellules en nombres.",
            "Si la plage ne contient aucun nombre, MAX et MIN renvoient 0, et non une erreur : un 0 inattendu doit faire vérifier la plage.",
            "Une seule cellule en erreur dans la plage fait échouer MAX, MIN, GRANDE.VALEUR et PETITE.VALEUR.",
            "GRANDE.VALEUR et PETITE.VALEUR renvoient #NOMBRE! si le rang demandé dépasse le nombre de valeurs : demander la 6e plus grande valeur d'une liste de 5 nombres n'a pas de réponse.",
            "Les ex æquo ne sont pas regroupés : avec deux fois 27 en tête, la « deuxième plus grande valeur » est encore 27.",
        ],
    },
    {
        "slug": "cases-a-cocher",
        "titre": "Insérer des cases à cocher dans les cellules Excel (et les compter)",
        "court": "Des cases à cocher dans les cellules",
        "description": "Sélectionnez les cellules puis, dans l'onglet Insertion, cliquez sur Case à cocher : chaque "
                       "cellule reçoit une case que l'on coche d'un clic ou avec la barre d'espace. Une case cochée "
                       "vaut VRAI, ce qui permet de les compter. Étapes, formules, Google Sheets et pièges.",
        "bref": "Sélectionnez les cellules qui doivent recevoir une case puis, dans l'onglet Insertion, cliquez sur "
                "Case à cocher. Cochez d'un clic, ou sélectionnez la cellule et appuyez sur la barre d'espace. Une "
                "case cochée vaut VRAI, une case vide vaut FAUX : =NB.SI(B2:B6;VRAI) compte donc les tâches faites. "
                "Cette commande existe dans Excel pour Microsoft 365 et dans Google Sheets.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-15",
        "video": "cases-a-cocher", "etapes_excel": True,
        "etapes": [
            "Sélectionnez les cellules qui doivent recevoir une case, par exemple B2:B6 en face de votre liste de tâches.",
            "Dans l'onglet Insertion, cliquez sur Case à cocher : une case vide apparaît dans chaque cellule.",
            "Cliquez sur une case pour la cocher, cliquez de nouveau pour la décocher.",
            "Au clavier : sélectionnez une ou plusieurs cellules à case et appuyez sur la <kbd>barre d'espace</kbd>.",
            "Pour compter les cases cochées, tapez dans une autre cellule =NB.SI(B2:B6;VRAI) puis validez avec <kbd>Entrée</kbd>.",
        ],
        "formules": [
            ("=NB.SI(B2:B6;VRAI)", "Nombre de cases cochées dans B2:B6."),
            ("=NB.SI(B2:B6;FAUX)", "Nombre de cases restées vides."),
            ("=NB.SI(B2:B6;VRAI)/NBVAL(A2:A6)", "Part des tâches faites, à afficher au format pourcentage."),
            ("=SI(B2;\"Fait\";\"À faire\")", "Un texte qui change selon que la case de B2 est cochée ou non."),
        ],
        "texte": "<p>Une liste de tâches, une liste d'invités, un suivi de relances : dès qu'il s'agit de répondre par "
                 "oui ou par non, une case à cocher est plus rapide à remplir et plus lisible qu'un « x » ou un "
                 "« oui » tapé à la main. Depuis quelques années, Excel sait placer ces cases directement dans les "
                 "cellules.</p>"
                 "<p><strong>Une case cochée vaut VRAI.</strong> D'après l'aide de Microsoft, une cellule dont la case "
                 "est cochée contient la valeur VRAI, et une cellule dont la case est vide contient FAUX. C'est ce "
                 "que montre la barre de formule quand vous sélectionnez la cellule. Tout l'intérêt est là : une "
                 "formule peut lire la case.</p>"
                 "<p><strong>Compter les cases cochées.</strong> Avec les cases en B2:B6, =NB.SI(B2:B6;VRAI) donne le "
                 "nombre de tâches faites, et le résultat se met à jour à chaque clic. La fonction est expliquée "
                 "dans <a href=\"/astuces/compter-cellules-nb-si/\">Compter des cellules avec NB.SI</a>. Divisez par "
                 "le nombre de tâches pour obtenir un avancement en pourcentage.</p>"
                 "<p><strong>Faire réagir une autre cellule.</strong> Microsoft donne l'exemple d'une formule "
                 "<a href=\"/astuces/fonction-si/\">SI</a> qui affiche un message différent selon l'état de la case : "
                 "=SI(B2;\"Fait\";\"À faire\"). Comme B2 vaut déjà VRAI ou FAUX, inutile d'écrire B2=VRAI.</p>"
                 "<p><strong>Cocher plusieurs cases d'un coup.</strong> Sélectionnez plusieurs cellules à case et "
                 "appuyez sur la barre d'espace : toutes changent d'état en même temps. Les cases se recopient aussi "
                 "comme n'importe quelle cellule, par copier-coller ou avec la poignée de recopie.</p>"
                 "<p><strong>Supprimer les cases.</strong> Sélectionnez les cellules et appuyez sur <kbd>Suppr</kbd>. "
                 "D'après Microsoft, si toutes les cases sont vides, elles disparaissent ; si certaines sont cochées, "
                 "le premier appui les décoche et il faut appuyer une seconde fois pour les retirer. Pour enlever "
                 "l'apparence de case tout en gardant les valeurs VRAI et FAUX, passez par Accueil, Effacer, Effacer "
                 "les formats.</p>"
                 "<p><strong>Quelles versions ?</strong> La page d'aide de Microsoft concerne Excel pour Microsoft "
                 "365, sur Windows et sur Mac. Si le bouton Case à cocher ne figure pas dans votre onglet Insertion, "
                 "votre version ne propose sans doute pas cette commande : Google Sheets, gratuit, offre la même "
                 "chose (voir plus bas).</p>",
        "sheets": "<p>Dans Google Sheets, le geste est le même : d'après l'aide de Google, sélectionnez les cellules, "
                  "puis ouvrez le menu Insertion et cliquez sur Case à cocher. Pour retirer les cases, "
                  "sélectionnez-les et appuyez sur <kbd>Suppr</kbd>. Google précise que les cases peuvent être "
                  "utilisées avec les graphiques, les filtres, les tableaux croisés dynamiques et les formules : "
                  "=NB.SI(B2:B6;VRAI) y compte les cases cochées de la même façon.</p>",
        "pieges": [
            "La commande n'existe pas dans toutes les versions d'Excel. Si un collègue ouvre le fichier avec une version plus ancienne, il risque de voir VRAI et FAUX à la place des cases : prévenez-le ou vérifiez avant de partager.",
            "Ne confondez pas avec l'ancienne case à cocher de l'onglet Développeur (contrôle de formulaire) : celle-là flotte au-dessus de la feuille et doit être liée à une cellule à la main.",
            "Insérer des cases dans des cellules qui contiennent déjà du texte ou des nombres peut donner un résultat inattendu. Partez de préférence de cellules vides.",
            "Appuyer une fois sur Suppr ne retire pas des cases cochées : elles sont d'abord décochées. Appuyez une seconde fois pour les supprimer.",
            "Un clic sur la case la coche aussitôt. Pour seulement sélectionner la cellule, cliquez à côté de la case ou déplacez-vous avec les flèches du clavier.",
        ],
    },
    {
        "slug": "serie-jour-ouvre",
        "titre": "Calculer une date d'échéance en jours ouvrés dans Excel : la fonction SERIE.JOUR.OUVRE",
        "court": "Trouver une date d'échéance en jours ouvrés",
        "description": "=SERIE.JOUR.OUVRE(A2;10) donne la date qui tombe 10 jours ouvrés après celle de A2, en sautant "
                       "les samedis et dimanches. Ajoutez une plage de jours fériés en troisième argument. Syntaxe, "
                       "exemples, SERIE.JOUR.OUVRE.INTL, Google Sheets et pièges.",
        "bref": "Avec la date de départ en A2, tapez =SERIE.JOUR.OUVRE(A2;10) : Excel renvoie la date située 10 jours "
                "ouvrés plus tard, sans compter les samedis ni les dimanches. À partir du mardi 15/12/2026, on obtient "
                "le mardi 29/12/2026. Pour sauter aussi les jours fériés, listez-les dans une plage et ajoutez-la : "
                "=SERIE.JOUR.OUVRE(A2;10;E2:E12) donne le 30/12/2026 si le 25 décembre figure dans la liste.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-15",
        "etapes": [
            "Saisissez la date de départ en A2, par exemple 15/12/2026.",
            "Dans une cellule vide, tapez =SERIE.JOUR.OUVRE(A2;10) puis validez avec <kbd>Entrée</kbd>.",
            "Si la cellule affiche un nombre comme 46385 au lieu d'une date, appliquez-lui le format Date courte (onglet Accueil, ou <kbd>Ctrl</kbd> + <kbd>1</kbd>) : elle affiche 29/12/2026.",
            "Pour tenir compte des jours fériés, saisissez-les dans une colonne à part, un par cellule, par exemple 25/12/2026 en E2 et 01/01/2027 en E3.",
            "Ajoutez cette plage en troisième argument : =SERIE.JOUR.OUVRE(A2;10;E2:E12). Le résultat passe au 30/12/2026.",
        ],
        "formules": [
            ("=SERIE.JOUR.OUVRE(A2;10)", "La date qui tombe 10 jours ouvrés (du lundi au vendredi) après celle de A2."),
            ("=SERIE.JOUR.OUVRE(A2;10;E2:E12)", "Le même calcul, en sautant aussi les jours fériés listés en E2:E12."),
            ("=SERIE.JOUR.OUVRE(A2;B2;$E$2:$E$12)", "Délai écrit en B2, formule prête à être recopiée vers le bas : la plage des jours fériés ne bouge pas."),
            ("=SERIE.JOUR.OUVRE(A2;-5)", "Un nombre négatif remonte le temps : la date située 5 jours ouvrés avant A2."),
            ("=SERIE.JOUR.OUVRE(AUJOURDHUI();30)", "L'échéance à 30 jours ouvrés à partir d'aujourd'hui."),
            ("=SERIE.JOUR.OUVRE.INTL(A2;10;11)", "Seul le dimanche est chômé : 10 jours du lundi au samedi après A2."),
        ],
        "texte": "<p>« Livraison sous 10 jours ouvrés », « réponse sous 5 jours ouvrés » : pour transformer un délai de "
                 "ce genre en date précise, ajouter 10 à la date de départ ne suffit pas, puisque les week-ends "
                 "comptent alors pour des jours travaillés. SERIE.JOUR.OUVRE fait le calcul en les sautant.</p>"
                 "<p><strong>La syntaxe.</strong> D'après Microsoft : "
                 "SERIE.JOUR.OUVRE(date_début;jours;[jours_fériés]). La date de départ et le nombre de jours sont "
                 "obligatoires. Un nombre positif donne une date future, un nombre négatif une date passée. Le "
                 "troisième argument, facultatif, est une plage de cellules (ou une liste) contenant les dates à "
                 "exclure du calendrier de travail.</p>"
                 "<p><strong>La date de départ n'est pas comptée.</strong> Le décompte commence le jour ouvré "
                 "suivant : =SERIE.JOUR.OUVRE(A2;1) avec le mardi 15/12/2026 en A2 renvoie le mercredi 16, et avec "
                 "le vendredi 18/12/2026, le lundi 21. C'est l'inverse de "
                 "<a href=\"/astuces/nb-jours-ouvres/\">NB.JOURS.OUVRES</a>, qui compte les deux bornes.</p>"
                 "<p><strong>Un nombre au lieu d'une date ?</strong> Excel enregistre les dates sous forme de "
                 "numéros : la fonction renvoie ce numéro, et c'est le format de la cellule qui l'affiche comme une "
                 "date. Si vous voyez 46385, appliquez un format de date depuis l'onglet Accueil ou avec "
                 "<a href=\"/astuces/format-de-cellule-ctrl-1/\">Ctrl + 1</a>.</p>"
                 "<p><strong>L'exemple de Microsoft.</strong> Avec le 01/10/2008 comme date de départ et 151 jours "
                 "ouvrés, =SERIE.JOUR.OUVRE(A2;A3) renvoie le 30/04/2009. En excluant trois jours fériés listés en "
                 "A4:A6, =SERIE.JOUR.OUVRE(A2;A3;A4:A6) renvoie le 05/05/2009.</p>"
                 "<p><strong>Les jours fériés ne sont pas connus d'Excel.</strong> Aucun calendrier n'est intégré : "
                 "c'est à vous de saisir la liste des dates à exclure (jours fériés, fermeture annuelle, ponts) et "
                 "de la tenir à jour chaque année. Pensez à y mettre les jours fériés de l'année suivante quand le "
                 "délai enjambe le 1er janvier.</p>"
                 "<p><strong>Le samedi travaillé, ou un autre week-end.</strong> SERIE.JOUR.OUVRE considère toujours "
                 "le samedi et le dimanche comme chômés. Sa variante "
                 "SERIE.JOUR.OUVRE.INTL(date_départ;nb_jours;[week-end];[jours_fériés]) permet de choisir : le "
                 "numéro 1 (ou rien) correspond à samedi et dimanche, 2 à dimanche et lundi, et ainsi de suite "
                 "jusqu'à 7 pour vendredi et samedi ; les numéros 11 à 17 désignent un seul jour chômé, de 11 pour "
                 "le dimanche à 17 pour le samedi. Avec =SERIE.JOUR.OUVRE.INTL(A2;10;11), dix jours du lundi au "
                 "samedi après le 15/12/2026 mènent au samedi 26/12/2026. Comme pour NB.JOURS.OUVRES.INTL, le "
                 "week-end peut aussi s'écrire en sept caractères entre guillemets, du lundi au dimanche : 1 pour "
                 "un jour chômé, 0 pour un jour travaillé.</p>"
                 "<p><strong>Et pour un délai en mois ?</strong> Pour une échéance « à un mois » ou « fin de mois », "
                 "voyez <a href=\"/astuces/fin-mois-mois-decaler/\">FIN.MOIS et MOIS.DECALER</a>.</p>",
        "sheets": "<p>Google Sheets propose la même fonction, avec les mêmes arguments : la date de départ, le nombre "
                  "de jours ouvrés, puis, si besoin, la plage des jours fériés. Dans une feuille réglée en français, "
                  "elle s'écrit SERIE.JOUR.OUVRE comme dans Excel ; l'aide de Google la présente sous son nom "
                  "anglais, WORKDAY, que Sheets accepte aussi. La variante SERIE.JOUR.OUVRE.INTL (WORKDAY.INTL) "
                  "permet de choisir les jours de week-end. Google rappelle qu'une date tapée directement dans la "
                  "formule, comme 10/10/2000, est lue comme une division : passez par une cellule ou par la "
                  "fonction DATE.</p>",
        "pieges": [
            "Le résultat s'affiche parfois comme un nombre (46385) : ce n'est pas une erreur, appliquez un format de date à la cellule.",
            "La date de départ ne compte pas : 1 jour ouvré après un vendredi donne le lundi suivant, pas le vendredi lui-même.",
            "Excel ne connaît aucun jour férié. Sans troisième argument, le 25 décembre ou le 1er mai sont traités comme des jours travaillés s'ils tombent en semaine.",
            "D'après Microsoft, une date qui n'est pas valide (saisie comme du texte, par exemple) provoque l'erreur #VALEUR!, et un nombre de jours à virgule est tronqué à sa partie entière.",
            "En recopiant la formule vers le bas, la plage des jours fériés se décale. Fixez-la avec des signes $ : $E$2:$E$12.",
            "Les jours « ouvrables » des textes juridiques incluent en général le samedi : utilisez alors SERIE.JOUR.OUVRE.INTL avec le numéro 11, et vérifiez la règle qui s'applique à votre cas.",
        ],
    },
    {
        "slug": "reperer-les-doublons",
        "titre": "Repérer les doublons en couleur dans Excel avec la mise en forme conditionnelle",
        "court": "Repérer les doublons en couleur",
        "description": "Sélectionnez la colonne, puis Accueil, Mise en forme conditionnelle, Règles de mise en "
                       "surbrillance des cellules, Valeurs en double et OK : chaque valeur présente plusieurs fois "
                       "se colore, sans rien supprimer. Étapes, formule NB.SI, Google Sheets et pièges.",
        "bref": "Sélectionnez la colonne à contrôler, puis, dans l'onglet Accueil, cliquez sur Mise en forme "
                "conditionnelle, Règles de mise en surbrillance des cellules, Valeurs en double. Gardez « en double » "
                "et le format proposé, puis validez par OK. Toutes les valeurs présentes plus d'une fois se "
                "colorent, et un nouveau doublon saisi plus tard est repéré aussitôt. Rien n'est supprimé.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-14",
        "video": "reperer-les-doublons", "etapes_excel": True,
        "etapes": [
            "Sélectionnez les cellules à contrôler, par exemple la colonne des noms (sans son titre).",
            "Dans l'onglet Accueil, cliquez sur Mise en forme conditionnelle.",
            "Pointez sur Règles de mise en surbrillance des cellules, puis cliquez sur Valeurs en double.",
            "Dans la boîte qui s'ouvre, laissez « en double » dans la première liste.",
            "Gardez le format proposé, « Remplissage rouge clair avec texte rouge foncé », ou choisissez-en un autre, puis cliquez sur OK.",
        ],
        "formules": [
            ("=NB.SI($A$2:$A$100;A2)>1", "Règle par formule : vraie quand la valeur de A2 figure plus d'une fois dans A2:A100."),
            ("=NB.SI($A$2:$A$100;A2)", "Dans une colonne voisine : le nombre de fois où chaque valeur apparaît."),
        ],
        "texte": "<p>Une adresse saisie deux fois dans un fichier clients, une facture enregistrée en double, un "
                 "numéro de commande répété : dans une longue liste, ces doublons ne se voient pas à l'œil nu. La "
                 "mise en forme conditionnelle les colore tous d'un coup, et continue de surveiller la colonne "
                 "ensuite.</p>"
                 "<p><strong>Repérer n'est pas supprimer.</strong> Cette règle ne touche pas aux données : elle "
                 "montre les doublons, à vous de décider quoi en faire. C'est souvent plus prudent que de les "
                 "effacer directement, car deux clients peuvent très bien porter le même nom. Pour retirer les "
                 "lignes répétées une fois le contrôle fait, voyez "
                 "<a href=\"/astuces/supprimer-les-doublons/\">Supprimer les doublons</a>.</p>"
                 "<p><strong>Toutes les occurrences sont colorées.</strong> Si « Martin » figure deux fois, les "
                 "deux cellules passent en rouge, pas seulement la seconde. La règle ne distingue pas les "
                 "majuscules des minuscules : « martin » et « MARTIN » sont vus comme la même valeur.</p>"
                 "<p><strong>Les valeurs uniques.</strong> Dans la boîte Valeurs en double, la première liste "
                 "propose aussi « uniques » : ce sont alors les valeurs présentes une seule fois qui se colorent. "
                 "Pratique pour repérer, par exemple, les références qui n'apparaissent que dans une liste sur "
                 "deux collées l'une sous l'autre.</p>"
                 "<p><strong>Plusieurs colonnes.</strong> La règle examine toutes les cellules sélectionnées "
                 "ensemble. Si vous sélectionnez deux colonnes, une valeur présente une fois dans chacune est "
                 "considérée comme un doublon. Pour contrôler chaque colonne séparément, créez une règle par "
                 "colonne.</p>"
                 "<p><strong>Avec une formule.</strong> L'aide de Microsoft cite une autre façon de faire, à "
                 "partir de <a href=\"/astuces/compter-cellules-nb-si/\">NB.SI</a> : dans Mise en forme "
                 "conditionnelle, Nouvelle règle, choisissez le type de règle « Utiliser une formule… » et tapez "
                 "=NB.SI($A$2:$A$100;A2)&gt;1 pour la plage A2:A100. La formule compte combien de fois la valeur "
                 "de la ligne apparaît ; au-dessus de 1, la cellule est colorée. Les signes $ fixent la plage, "
                 "comme expliqué dans <a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">Bloquer une cellule "
                 "avec $</a>.</p>"
                 "<p><strong>Retirer la règle.</strong> Dans le menu Mise en forme conditionnelle, Gérer les "
                 "règles affiche les règles de la feuille pour les modifier ou les supprimer, et Effacer les "
                 "règles les retire des cellules sélectionnées ou de toute la feuille. La même famille de "
                 "règles sert à <a href=\"/astuces/valeurs-negatives-en-rouge/\">colorer les montants "
                 "négatifs</a>.</p>",
        "sheets": "<p>Google Sheets n'a pas de commande « Valeurs en double » : il faut passer par une formule. "
                  "D'après l'aide de Google, sélectionnez la plage (par exemple A2:A100), ouvrez le menu Format, "
                  "Mise en forme conditionnelle, puis, sous « Mettre en forme les cellules si », choisissez « La "
                  "formule personnalisée est ». Tapez =NB.SI($A$2:$A$100;A2)&gt;1, choisissez la couleur sous "
                  "« Style de mise en forme » et cliquez sur OK. La cellule citée à la fin de la formule (ici A2) "
                  "doit être la première de la plage sélectionnée.</p>",
        "pieges": [
            "La règle compare le contenu exact des cellules : « Martin » et « Martin » suivi d'un espace ne sont pas vus comme des doublons. En cas de doute, nettoyez d'abord la colonne avec SUPPRESPACE.",
            "Ne sélectionnez pas le titre de la colonne ni la feuille entière : limitez la règle aux données à contrôler.",
            "Un doublon n'est pas forcément une erreur : deux personnes peuvent porter le même nom. Vérifiez une autre colonne (courriel, numéro de client) avant de supprimer quoi que ce soit.",
            "D'après Microsoft, cette règle ne peut pas être appliquée aux champs de la zone Valeurs d'un tableau croisé dynamique.",
            "Appliquer deux fois la commande crée deux règles. En cas de couleurs inattendues, ouvrez Gérer les règles et supprimez celles en trop.",
        ],
    },
    {
        "slug": "nb-jours-ouvres",
        "titre": "Compter les jours ouvrés entre deux dates dans Excel : la fonction NB.JOURS.OUVRES",
        "court": "Compter les jours ouvrés entre deux dates",
        "description": "=NB.JOURS.OUVRES(A2;B2) compte les jours du lundi au vendredi entre deux dates, bornes "
                       "comprises. Ajoutez une plage de jours fériés en troisième argument pour les retirer. "
                       "Syntaxe, exemples, NB.JOURS.OUVRES.INTL, Google Sheets et pièges.",
        "bref": "Avec la date de début en A2 et la date de fin en B2, tapez =NB.JOURS.OUVRES(A2;B2) : Excel compte "
                "les jours du lundi au vendredi, les deux dates comprises. Pour retirer les jours fériés, listez-les "
                "dans une plage et ajoutez-la : =NB.JOURS.OUVRES(A2;B2;E2:E12). Du 01/12/2026 au 31/12/2026, on "
                "obtient 23 jours, et 22 si le 25 décembre figure dans la liste.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-14",
        "etapes": [
            "Saisissez la date de début en A2 (par exemple 01/12/2026) et la date de fin en B2 (31/12/2026).",
            "Dans une cellule vide, tapez =NB.JOURS.OUVRES(A2;B2) puis validez avec <kbd>Entrée</kbd> : la cellule affiche 23.",
            "Pour tenir compte des jours fériés, saisissez-les dans une colonne à part, un par cellule, par exemple 25/12/2026 en E2.",
            "Ajoutez cette plage en troisième argument : =NB.JOURS.OUVRES(A2;B2;E2:E12). Le résultat passe à 22.",
            "Si le résultat s'affiche comme une date, remettez la cellule au format Standard.",
        ],
        "formules": [
            ("=NB.JOURS.OUVRES(A2;B2)", "Jours du lundi au vendredi entre A2 et B2, les deux dates comprises."),
            ("=NB.JOURS.OUVRES(A2;B2;E2:E12)", "Le même calcul, sans les jours fériés listés en E2:E12."),
            ("=NB.JOURS.OUVRES(A2;B2;$E$2:$E$12)", "La même formule, prête à être recopiée vers le bas : la plage des jours fériés ne bouge pas."),
            ("=NB.JOURS.OUVRES(AUJOURDHUI();B2)", "Jours ouvrés restants d'ici l'échéance écrite en B2, aujourd'hui compris."),
            ("=NB.JOURS.OUVRES.INTL(A2;B2;11)", "Seul le dimanche est chômé : compte les jours du lundi au samedi."),
            ("=NB.JOURS.OUVRES.INTL(A2;B2;\"0000011\")", "Week-end décrit par sept caractères, du lundi au dimanche : 1 pour un jour chômé, 0 pour un jour travaillé."),
        ],
        "texte": "<p>Combien de jours de travail d'ici la fin du mois ? Combien de jours un chantier a-t-il "
                 "réellement duré ? Une simple soustraction entre deux dates compte tous les jours, samedis et "
                 "dimanches compris. NB.JOURS.OUVRES ne garde que les jours travaillés.</p>"
                 "<p><strong>La syntaxe.</strong> D'après Microsoft : "
                 "NB.JOURS.OUVRES(date_début;date_fin;[jours_fériés]). Les deux dates sont obligatoires. Le "
                 "troisième argument est facultatif : c'est une plage de cellules (ou une liste) contenant les "
                 "dates à exclure. La fonction renvoie le nombre de jours ouvrés entiers compris entre les deux "
                 "dates, sans les week-ends ni les jours fériés indiqués.</p>"
                 "<p><strong>Les deux bornes sont comptées.</strong> Du lundi 14/12/2026 au vendredi 18/12/2026, "
                 "la fonction renvoie 5, alors que la soustraction B2-A2 donne 4. Pensez-y si vous comparez avec "
                 "<a href=\"/astuces/nombre-de-jours-entre-deux-dates/\">le nombre de jours entre deux "
                 "dates</a>.</p>"
                 "<p><strong>L'exemple de Microsoft.</strong> Pour un projet du 01/10/2012 au 01/03/2013, "
                 "=NB.JOURS.OUVRES(A2;A3) renvoie 110. Avec un jour férié en A4, =NB.JOURS.OUVRES(A2;A3;A4) "
                 "renvoie 109, et avec trois jours fériés en A4:A6, 107.</p>"
                 "<p><strong>Les jours fériés ne sont pas connus d'Excel.</strong> Aucun calendrier n'est intégré : "
                 "c'est à vous de saisir la liste des dates à exclure (jours fériés, fermeture annuelle, ponts) et "
                 "de la tenir à jour chaque année. Un jour férié qui tombe un samedi ou un dimanche ne change "
                 "rien au résultat, puisqu'il n'était déjà pas compté.</p>"
                 "<p><strong>Un autre week-end, ou le samedi travaillé.</strong> NB.JOURS.OUVRES considère "
                 "toujours le samedi et le dimanche comme chômés. Sa variante "
                 "NB.JOURS.OUVRES.INTL(date_début;date_fin;[week-end];[jours_fériés]) permet de choisir : le "
                 "numéro 1 (ou rien) correspond à samedi et dimanche, 2 à dimanche et lundi, et ainsi de suite "
                 "jusqu'à 7 pour vendredi et samedi ; les numéros 11 à 17 désignent un seul jour chômé, de 11 "
                 "pour le dimanche à 17 pour le samedi. Pour compter du lundi au samedi, ce que l'on appelle "
                 "couramment les jours ouvrables, écrivez donc =NB.JOURS.OUVRES.INTL(A2;B2;11) : pour décembre "
                 "2026, on obtient 27.</p>"
                 "<p><strong>Le week-end sur mesure.</strong> À la place du numéro, vous pouvez écrire sept "
                 "caractères entre guillemets, un par jour en commençant par le lundi : 1 pour un jour chômé, 0 "
                 "pour un jour travaillé. \"0000011\" correspond au samedi et au dimanche, \"0010011\" ajoute le "
                 "mercredi.</p>"
                 "<p><strong>À ne pas confondre.</strong> NB.JOURS.OUVRES compte des jours entre deux dates. Pour "
                 "faire l'inverse, c'est-à-dire trouver la date qui tombe un certain nombre de jours ouvrés après "
                 "une date de départ, la fonction s'appelle <a href=\"/astuces/serie-jour-ouvre/\">SERIE.JOUR.OUVRE</a>. Pour une échéance en mois, voyez "
                 "<a href=\"/astuces/fin-mois-mois-decaler/\">FIN.MOIS et MOIS.DECALER</a>.</p>",
        "sheets": "<p>Google Sheets en français propose la même fonction, avec la même écriture : "
                  "NB.JOURS.OUVRES(date_début; date_fin; [jours_fériés]), ainsi que NB.JOURS.OUVRES.INTL pour "
                  "choisir les jours de week-end. L'aide de Google précise que les dates doivent être de vraies "
                  "dates : écrire =NB.JOURS.OUVRES(10/10/2000;10/10/2001) ne fonctionne pas, car 10/10/2000 y est "
                  "lu comme une division. Passez par des cellules ou par la fonction DATE.</p>",
        "pieges": [
            "Les deux dates sont comptées : du lundi au vendredi d'une même semaine, le résultat est 5 et non 4. Retirez 1 si vous voulez un écart.",
            "Excel ne connaît aucun jour férié. Sans troisième argument, le 25 décembre ou le 1er mai sont comptés comme des jours travaillés s'ils tombent en semaine.",
            "Une date saisie comme du texte (alignée à gauche) provoque l'erreur #VALEUR!. Ressaisissez-la ou convertissez-la en vraie date.",
            "Si la date de début est postérieure à la date de fin, le résultat est négatif. Vérifiez l'ordre des deux cellules.",
            "En recopiant la formule vers le bas, la plage des jours fériés se décale. Fixez-la avec des signes $ : $E$2:$E$12.",
        ],
    },
    {
        "slug": "barres-de-donnees",
        "titre": "Afficher des barres de données dans les cellules Excel (mise en forme conditionnelle)",
        "court": "Une barre dans chaque cellule pour comparer des nombres",
        "description": "Sélectionnez les nombres, puis Accueil, Mise en forme conditionnelle, Barres de données et "
                       "une couleur : chaque cellule reçoit une barre proportionnelle à sa valeur, qui se met à "
                       "jour toute seule. Étapes, réglages, Google Sheets et pièges.",
        "bref": "Sélectionnez les nombres à comparer, puis, dans l'onglet Accueil, cliquez sur Mise en forme "
                "conditionnelle, Barres de données, et choisissez une couleur. Une barre se dessine dans chaque "
                "cellule : plus le nombre est grand, plus la barre est longue. Si un nombre change, sa barre "
                "s'ajuste toute seule.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-13",
        "video": "barres-de-donnees", "etapes_excel": True,
        "etapes": [
            "Sélectionnez les nombres à comparer, par exemple la colonne des ventes (sans son titre ni la ligne de total).",
            "Dans l'onglet Accueil, cliquez sur Mise en forme conditionnelle.",
            "Pointez sur Barres de données.",
            "Cliquez sur l'une des couleurs proposées, en dégradé ou en remplissage uni.",
            "Les barres apparaissent aussitôt dans les cellules. Modifiez un nombre pour vérifier : sa barre change de longueur.",
        ],
        "formules": [],
        "texte": "<p>Dans une colonne de vingt nombres, l'œil ne voit pas tout de suite lequel est le plus grand. "
                 "Les barres de données transforment la colonne en petit graphique, sans rien ajouter à la "
                 "feuille : le nombre reste dans la cellule, et une barre colorée se dessine derrière lui. "
                 "Meilleures ventes, plus grosses dépenses, avancement de plusieurs tâches : tout se compare d'un "
                 "coup d'œil.</p>"
                 "<p><strong>Où se trouve la commande.</strong> D'après l'aide de Microsoft, on sélectionne les "
                 "cellules puis, dans l'onglet Accueil, groupe Style, on clique sur Mise en forme conditionnelle, "
                 "on choisit Barres de données et on sélectionne une icône de barre. C'est la même famille d'outils "
                 "que <a href=\"/astuces/valeurs-negatives-en-rouge/\">la règle qui colore les montants "
                 "négatifs</a>.</p>"
                 "<p><strong>Comment la longueur est calculée.</strong> Par défaut, Excel compare les cellules "
                 "sélectionnées entre elles : la plus grande valeur reçoit la barre la plus longue, et les autres "
                 "une barre proportionnelle. Une barre ne dit donc rien dans l'absolu : elle situe un nombre par "
                 "rapport aux autres nombres de la sélection.</p>"
                 "<p><strong>Régler les barres.</strong> Dans le menu Mise en forme conditionnelle, Gérer les "
                 "règles permet de modifier la règle. Vous y choisissez le type de Minimum et de Maximum (valeur "
                 "inférieure ou supérieure, nombre, pourcentage, centile ou formule), la couleur de la barre, une "
                 "bordure, et un Remplissage uni ou un Remplissage dégradé. Pour des pourcentages d'avancement, "
                 "fixez par exemple le minimum au nombre 0 et le maximum au nombre 1 : une cellule à 50 % sera "
                 "alors remplie à moitié, quelles que soient les autres.</p>"
                 "<p><strong>Montrer la barre sans le nombre.</strong> Dans la même boîte, la case Afficher la "
                 "barre uniquement masque la valeur de la cellule. Pratique pour garder le nombre dans une colonne "
                 "et sa barre dans la colonne voisine : recopiez les nombres à côté avec une formule comme =B2, "
                 "puis appliquez les barres à cette copie.</p>"
                 "<p><strong>Valeurs négatives.</strong> Le bouton Valeur négative et axe règle la couleur des "
                 "barres négatives et la position de l'axe. La liste Orientation de la barre permet de dessiner "
                 "les barres de gauche à droite ou de droite à gauche.</p>"
                 "<p><strong>Retirer les barres.</strong> Sélectionnez les cellules, puis Mise en forme "
                 "conditionnelle, Effacer les règles, Effacer les règles des cellules sélectionnées.</p>",
        "sheets": "<p>Dans Google Sheets, le panneau Format, Mise en forme conditionnelle propose des règles de "
                  "couleur (une couleur unique ou un dégradé de couleurs) ; nous n'y avons pas trouvé de barres de "
                  "données. On obtient un résultat proche avec la fonction SPARKLINE, dans la cellule voisine. "
                  "Avec les paramètres régionaux France, tapez en C2 : "
                  "<code>=SPARKLINE(B2;{\"charttype\"\\\"bar\";\"max\"\\MAX($B$2:$B$5)})</code>, puis recopiez "
                  "vers le bas. L'option « max » fixe la valeur qui correspond à une barre pleine, et l'option "
                  "« color1 » sa couleur. Avec des paramètres régionaux États-Unis, la barre oblique inverse "
                  "devient une virgule, comme dans l'exemple de l'aide de Google : "
                  "<code>=SPARKLINE(A2:E2,{\"charttype\",\"bar\";\"max\",40})</code>.</p>",
        "pieges": [
            "N'incluez pas la ligne de total dans la sélection : elle recevrait la barre la plus longue et écraserait toutes les autres.",
            "Les barres comparent les cellules d'une même sélection. Deux colonnes mises en forme séparément n'ont pas la même échelle : ne comparez pas leurs barres entre elles.",
            "Dans une colonne étroite, le nombre et la barre se chevauchent et se lisent mal. Élargissez la colonne ou préférez un remplissage dégradé, plus clair du côté du nombre.",
            "Si une formule de la plage renvoie une erreur, Excel n'applique pas la mise en forme à cette cellule, selon l'aide de Microsoft. Traitez l'erreur avec SIERREUR.",
            "Appliquer la commande deux fois crée deux règles. En cas d'affichage étrange, ouvrez Gérer les règles et supprimez les doublons.",
        ],
    },
    {
        "slug": "fin-mois-mois-decaler",
        "titre": "FIN.MOIS et MOIS.DECALER dans Excel : dernier jour du mois et date décalée de plusieurs mois",
        "court": "Fin de mois et échéances : FIN.MOIS et MOIS.DECALER",
        "description": "=FIN.MOIS(A2;0) renvoie le dernier jour du mois de la date en A2 ; =MOIS.DECALER(A2;3) "
                       "renvoie la même date trois mois plus tard. Syntaxe, exemples d'échéances, Google Sheets "
                       "et pièges.",
        "bref": "Avec une date en A2 : =FIN.MOIS(A2;0) renvoie le dernier jour de son mois, =FIN.MOIS(A2;1) le "
                "dernier jour du mois suivant, et =MOIS.DECALER(A2;3) la même date trois mois plus tard. Pour le "
                "13/12/2026, on obtient le 31/12/2026, le 31/01/2027 et le 13/03/2027. Si un nombre comme 46387 "
                "s'affiche, mettez la cellule au format Date.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-13",
        "etapes": [
            "Vérifiez que la cellule A2 contient une vraie date, par exemple 13/12/2026.",
            "Dans une cellule vide, tapez =FIN.MOIS(A2;0) puis validez avec <kbd>Entrée</kbd>.",
            "Si la cellule affiche un nombre comme 46387, appliquez-lui le format Date : elle affiche alors 31/12/2026.",
            "Pour décaler une date d'un nombre de mois, tapez =MOIS.DECALER(A2;3) : le résultat est le 13/03/2027.",
            "Utilisez un nombre de mois négatif pour remonter dans le temps : =MOIS.DECALER(A2;-1) donne le 13/11/2026.",
        ],
        "formules": [
            ("=FIN.MOIS(A2;0)", "Le dernier jour du mois de la date écrite en A2."),
            ("=FIN.MOIS(A2;1)", "Le dernier jour du mois suivant."),
            ("=FIN.MOIS(A2;-1)+1", "Le premier jour du mois de la date écrite en A2."),
            ("=MOIS.DECALER(A2;1)", "La même date un mois plus tard."),
            ("=MOIS.DECALER(A2;12)", "La même date un an plus tard."),
            ("=FIN.MOIS(A2+30;0)", "La fin du mois atteinte 30 jours après la date en A2."),
            ("=FIN.MOIS(A2;0)-A2", "Le nombre de jours qui restent avant la fin du mois."),
            ("=JOUR(FIN.MOIS(A2;0))", "Le nombre de jours du mois : 28, 29, 30 ou 31."),
        ],
        "texte": "<p>Ajouter 30 jours à une date ne donne pas « un mois plus tard » : les mois n'ont pas tous la "
                 "même longueur. Ces deux fonctions raisonnent en mois entiers. Elles servent à calculer une "
                 "échéance, la fin d'une période d'essai, une date de renouvellement d'abonnement ou la fin d'un "
                 "trimestre.</p>"
                 "<p><strong>FIN.MOIS.</strong> D'après Microsoft, FIN.MOIS(date_départ;mois) renvoie le numéro de "
                 "série du dernier jour du mois situé avant ou après la date de départ, selon le nombre de mois "
                 "indiqué. Avec 0, on reste dans le mois de la date ; une valeur positive avance, une valeur "
                 "négative recule. Microsoft donne cet exemple : avec le 1er janvier 2011 en A2, =FIN.MOIS(A2;1) "
                 "renvoie le 28 février 2011 et =FIN.MOIS(A2;-3) le 31 octobre 2010.</p>"
                 "<p><strong>MOIS.DECALER.</strong> La syntaxe est la même : une date, puis un nombre de mois. Le "
                 "résultat tombe le même jour du mois. L'exemple de Microsoft : avec le 15 janvier 2011 en A2, "
                 "=MOIS.DECALER(A2;1) renvoie le 15 février 2011 et =MOIS.DECALER(A2;-1) le 15 décembre 2010. "
                 "Quand le jour n'existe pas dans le mois d'arrivée, la fonction s'arrête au dernier jour de ce "
                 "mois : un mois après le 31 janvier 2027, on obtient le 28 février 2027.</p>"
                 "<p><strong>Un nombre au lieu d'une date.</strong> Les deux fonctions renvoient un numéro de "
                 "série, c'est-à-dire la façon dont Excel range les dates : le 1er janvier 1900 vaut 1. Si la "
                 "cellule affiche 46387 au lieu de 31/12/2026, changez simplement son format dans "
                 "<a href=\"/astuces/format-de-cellule-ctrl-1/\">la boîte Format de cellule</a>, catégorie Date.</p>"
                 "<p><strong>Le premier jour du mois.</strong> Il n'existe pas de fonction « début de mois », mais "
                 "le premier jour d'un mois est le lendemain du dernier jour du mois précédent : "
                 "=FIN.MOIS(A2;-1)+1. On peut aussi l'obtenir avec "
                 "<a href=\"/astuces/joursem-mois-annee/\">ANNEE et MOIS</a> : =DATE(ANNEE(A2);MOIS(A2);1).</p>"
                 "<p><strong>Échéances « fin de mois ».</strong> Pour une échéance fixée à la fin du mois qui suit "
                 "un délai de 30 jours, ajoutez d'abord les jours, puis cherchez la fin du mois : "
                 "=FIN.MOIS(A2+30;0). Si le délai se compte dans l'autre sens (fin du mois, puis 30 jours), la "
                 "formule devient =FIN.MOIS(A2;0)+30. Les deux calculs ne donnent pas la même date : vérifiez "
                 "lequel s'applique dans votre cas.</p>"
                 "<p><strong>Avec la date du jour.</strong> =FIN.MOIS(AUJOURDHUI();0) renvoie le dernier jour du "
                 "mois en cours, à chaque ouverture du classeur : voyez "
                 "<a href=\"/astuces/aujourdhui-maintenant/\">AUJOURDHUI et MAINTENANT</a>. Pour compter les jours "
                 "entre deux dates, voyez <a href=\"/astuces/nombre-de-jours-entre-deux-dates/\">le nombre de "
                 "jours entre deux dates</a>.</p>",
        "sheets": "<p>Google Sheets en français propose les deux fonctions sous les mêmes noms : "
                  "FIN.MOIS(date_début; mois) et MOIS.DECALER(date_début; mois), avec un nombre de mois négatif "
                  "pour reculer et positif pour avancer. L'aide de Google précise que la date doit être une "
                  "cellule contenant une date, le résultat d'une fonction comme DATE, ou un numéro de série : "
                  "écrire directement 10/10/2000 dans la formule est lu comme une division. Comme dans Excel, "
                  "si un nombre s'affiche, passez par Format, Nombre, Date.</p>",
        "pieges": [
            "Un résultat comme 46387 n'est pas une erreur : c'est la date sous forme de numéro de série. Mettez la cellule au format Date.",
            "MOIS.DECALER ne « revient » pas au 31 : un mois après le 31 janvier donne le 28 février, et un mois plus tard encore le 28 mars. Pour viser toujours la fin du mois, utilisez FIN.MOIS.",
            "Une date saisie comme du texte (alignée à gauche) provoque l'erreur #VALEUR!. Ressaisissez-la ou convertissez-la en vraie date.",
            "Le nombre de mois est tronqué à sa partie entière : avec 1,9, la fonction calcule avec 1 mois, sans arrondir à 2.",
            "FIN.MOIS(A2;1) n'est pas « dans un mois » mais « le dernier jour du mois suivant ». Pour la même date un mois plus tard, c'est MOIS.DECALER qu'il faut.",
        ],
    },
    {
        "slug": "valeurs-negatives-en-rouge",
        "titre": "Mettre les valeurs négatives en rouge dans Excel avec la mise en forme conditionnelle",
        "court": "Colorer les montants négatifs en rouge",
        "description": "Sélectionnez les cellules, puis Accueil, Mise en forme conditionnelle, Règles de mise en "
                       "surbrillance des cellules, Inférieur à, tapez 0 et validez : les négatifs passent en rouge "
                       "et la couleur suit la valeur. Étapes, dates en retard, Google Sheets et pièges.",
        "bref": "Sélectionnez les montants, puis, dans l'onglet Accueil, cliquez sur Mise en forme conditionnelle, "
                "Règles de mise en surbrillance des cellules, Inférieur à. Tapez 0, gardez le format « Remplissage "
                "rouge clair avec texte rouge foncé » et validez par OK. Les valeurs négatives se colorent, et la "
                "couleur se met à jour toute seule quand un montant change.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-12",
        "video": "valeurs-negatives-en-rouge", "etapes_excel": True,
        "etapes": [
            "Sélectionnez les cellules à surveiller, par exemple la colonne des soldes (sans son titre).",
            "Dans l'onglet Accueil, cliquez sur Mise en forme conditionnelle.",
            "Pointez sur Règles de mise en surbrillance des cellules, puis cliquez sur Inférieur à.",
            "Dans la boîte qui s'ouvre, tapez 0.",
            "Gardez le format proposé, « Remplissage rouge clair avec texte rouge foncé », ou choisissez-en un autre dans la liste, puis cliquez sur OK.",
        ],
        "formules": [],
        "texte": "<p>Dans un budget, un relevé de compte ou un suivi de stock, ce sont les valeurs négatives qu'il "
                 "faut voir en premier. Les colorer à la main ne tient pas : dès qu'un montant change, la couleur "
                 "est fausse. La mise en forme conditionnelle, elle, applique la couleur selon une règle. Tant que "
                 "la règle est vraie, la cellule est colorée ; dès qu'elle ne l'est plus, la couleur disparaît.</p>"
                 "<p><strong>Où se trouve la commande.</strong> D'après l'aide de Microsoft, le bouton Mise en "
                 "forme conditionnelle se trouve dans l'onglet Accueil, groupe Styles. Son sous-menu Règles de mise "
                 "en surbrillance des cellules réunit les règles les plus simples : Supérieur à, Inférieur à, "
                 "Entre, Égal à, Texte qui contient, Une date se produisant, Valeurs en double.</p>"
                 "<p><strong>Un autre seuil que zéro.</strong> La même règle sert à repérer un stock sous son "
                 "minimum (Inférieur à 10, par exemple) ou une note sous la moyenne. À la place d'un nombre, vous "
                 "pouvez aussi cliquer sur une cellule qui contient le seuil : il suffira de changer cette cellule "
                 "pour déplacer la limite.</p>"
                 "<p><strong>Les dates en retard.</strong> Une date est un nombre pour Excel : une échéance dépassée "
                 "est donc une date « inférieure à » la date du jour. Sélectionnez la colonne des échéances, "
                 "choisissez Inférieur à et tapez =AUJOURDHUI() dans la boîte. Chaque matin, les retards se "
                 "mettent à jour. Voyez <a href=\"/astuces/aujourdhui-maintenant/\">AUJOURDHUI et MAINTENANT</a>.</p>"
                 "<p><strong>Modifier ou retirer la règle.</strong> Toujours dans le menu Mise en forme "
                 "conditionnelle, la commande Gérer les règles ouvre la liste des règles de la feuille, que vous "
                 "pouvez modifier ou supprimer. Effacer les règles propose de les retirer des cellules "
                 "sélectionnées ou de la feuille entière.</p>"
                 "<p><strong>Seulement le texte en rouge.</strong> Si vous ne voulez pas de fond coloré, la liste "
                 "des formats de la boîte propose d'autres présentations, dont un format personnalisé. Pour des "
                 "montants, <a href=\"/astuces/format-de-cellule-ctrl-1/\">la boîte Format de cellule</a> offre "
                 "aussi, dans les catégories Nombre et Monétaire, des modèles qui affichent les nombres négatifs en "
                 "rouge, sans aucune règle.</p>",
        "sheets": "<p>Dans Google Sheets, sélectionnez les cellules, puis ouvrez le menu Format, Mise en forme "
                  "conditionnelle : un panneau s'affiche à droite. Sous « Mettre en forme les cellules si », "
                  "choisissez « Inférieur(e) à » et tapez 0. Sous « Style de mise en forme », choisissez la couleur "
                  "du texte ou du fond, puis cliquez sur OK. Pour supprimer la règle, rouvrez le panneau, pointez "
                  "la règle et cliquez sur Supprimer.</p>",
        "pieges": [
            "Ne sélectionnez pas toute la feuille : limitez la règle aux cellules concernées, sinon elle s'appliquera aussi à des cellules sans rapport.",
            "Un nombre stocké comme texte (aligné à gauche, parfois avec un petit triangle vert) n'est pas vu comme un nombre : la règle risque de ne pas le colorer.",
            "Une couleur posée à la main reste en place quand la valeur change. Si une cellule reste rouge à tort, vérifiez qu'il ne s'agit pas d'un remplissage manuel.",
            "Appliquer deux fois la commande crée deux règles. En cas de couleurs inattendues, ouvrez Gérer les règles et supprimez les doublons.",
            "Zéro n'est pas « inférieur à 0 » : une cellule à 0 ne sera pas colorée. Pour l'inclure, utilisez un seuil comme 0,01 ou une autre règle.",
        ],
    },
    {
        "slug": "joursem-mois-annee",
        "titre": "Extraire le jour, le mois ou l'année d'une date dans Excel : JOUR, MOIS, ANNEE et JOURSEM",
        "court": "Extraire le jour, le mois, l'année d'une date",
        "description": "=JOUR(A2), =MOIS(A2) et =ANNEE(A2) renvoient le jour, le mois et l'année d'une date ; "
                       "=JOURSEM(A2;2) donne le jour de la semaine, de 1 pour lundi à 7 pour dimanche. Syntaxe, "
                       "exemples, Google Sheets et pièges.",
        "bref": "Avec une date en A2 : =JOUR(A2) renvoie le jour du mois, =MOIS(A2) le numéro du mois (1 à 12) et "
                "=ANNEE(A2) l'année. =JOURSEM(A2;2) renvoie le jour de la semaine sous forme de nombre, de 1 pour "
                "lundi à 7 pour dimanche. Pour le 12/12/2026, on obtient 12, 12, 2026 et 6 (un samedi).",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-12",
        "etapes": [
            "Vérifiez que la cellule A2 contient une vraie date, par exemple 12/12/2026.",
            "Dans une cellule vide, tapez =MOIS(A2) puis validez avec <kbd>Entrée</kbd> : la cellule affiche 12.",
            "Faites de même avec =ANNEE(A2) pour obtenir 2026 et =JOUR(A2) pour obtenir 12.",
            "Pour le jour de la semaine, tapez =JOURSEM(A2;2) : le résultat va de 1 (lundi) à 7 (dimanche). Ici, 6 : c'est un samedi.",
            "Recopiez les formules vers le bas pour traiter toute la colonne de dates.",
        ],
        "formules": [
            ("=JOUR(A2)", "Le jour du mois, de 1 à 31."),
            ("=MOIS(A2)", "Le numéro du mois, de 1 (janvier) à 12 (décembre)."),
            ("=ANNEE(A2)", "L'année, par exemple 2026."),
            ("=JOURSEM(A2;2)", "Le jour de la semaine : 1 pour lundi, 7 pour dimanche."),
            ("=SI(JOURSEM(A2;2)>5;\"Week-end\";\"Semaine\")", "Indique si la date tombe un samedi ou un dimanche."),
            ("=TEXTE(A2;\"jjjj\")", "Le nom du jour en toutes lettres : samedi."),
            ("=DATE(ANNEE(A2);MOIS(A2);1)", "Le premier jour du mois de la date écrite en A2."),
            ("=SOMMEPROD((MOIS(A2:A100)=12)*(B2:B100))", "Total de la colonne B pour les lignes dont la date est en décembre."),
        ],
        "texte": "<p>Ces quatre fonctions découpent une date en morceaux. Elles servent à regrouper des dépenses "
                 "par mois, à repérer les week-ends dans un planning ou à comparer deux années.</p>"
                 "<p><strong>La syntaxe.</strong> D'après Microsoft : MOIS(numéro_de_série) et "
                 "ANNEE(numéro_de_série), où le numéro de série est la date à examiner. JOUR s'écrit de la même "
                 "façon. ANNEE renvoie un nombre entier compris entre 1900 et 9999. Le résultat est un simple "
                 "nombre, quel que soit le format d'affichage de la date de départ.</p>"
                 "<p><strong>JOURSEM et son deuxième argument.</strong> La syntaxe est "
                 "JOURSEM(numéro_de_série;[type_retour]). Sans deuxième argument, ou avec 1, la semaine commence le "
                 "dimanche : 1 pour dimanche, 7 pour samedi. Avec 2, elle commence le lundi : 1 pour lundi, 7 pour "
                 "dimanche. C'est le réglage le plus pratique en France. Avec 3, le résultat va de 0 (lundi) à 6 "
                 "(dimanche). Microsoft cite cet exemple : pour le 14/02/2008, un jeudi, =JOURSEM(A2) renvoie 5 "
                 "et =JOURSEM(A2;2) renvoie 4.</p>"
                 "<p><strong>Obtenir le nom plutôt que le numéro.</strong> JOURSEM et MOIS renvoient des nombres. "
                 "Pour afficher « samedi » ou « décembre », passez par <a href=\"/astuces/fonction-texte-format/\">"
                 "la fonction TEXTE</a> : =TEXTE(A2;\"jjjj\") pour le jour, =TEXTE(A2;\"mmmm\") pour le mois. "
                 "Vous pouvez aussi garder la date telle quelle et changer seulement son affichage dans "
                 "<a href=\"/astuces/format-de-cellule-ctrl-1/\">la boîte Format de cellule</a>.</p>"
                 "<p><strong>Recomposer une date.</strong> La fonction DATE fait le chemin inverse : "
                 "DATE(année;mois;jour) fabrique une date à partir de trois nombres. "
                 "=DATE(ANNEE(A2);MOIS(A2);1) donne ainsi le premier jour du mois, utile pour regrouper des lignes "
                 "par mois.</p>"
                 "<p><strong>Avec la date du jour.</strong> =ANNEE(AUJOURDHUI()) renvoie l'année en cours et "
                 "=MOIS(AUJOURDHUI()) le mois en cours : voyez <a href=\"/astuces/aujourdhui-maintenant/\">"
                 "AUJOURDHUI et MAINTENANT</a>. Pour l'écart entre deux dates, voyez plutôt "
                 "<a href=\"/astuces/nombre-de-jours-entre-deux-dates/\">le nombre de jours entre deux dates</a>.</p>",
        "sheets": "<p>Google Sheets en français propose les mêmes fonctions : JOUR(date), MOIS(date), ANNEE(date) "
                  "et JOURSEM(date; [type]). Le type fonctionne comme dans Excel : 1 par défaut (la semaine commence "
                  "le dimanche), 2 pour une semaine qui commence le lundi, 3 pour un résultat de 0 à 6. L'aide de "
                  "Google précise que ces fonctions attendent une vraie date : écrire =ANNEE(10/10/2000) ne "
                  "fonctionne pas, car 10/10/2000 y est lu comme une division. Passez par une cellule ou par la "
                  "fonction DATE.</p>",
        "pieges": [
            "Sans le 2, JOURSEM compte à partir du dimanche : un lundi donne 2 et non 1. Écrivez toujours le deuxième argument.",
            "Si le résultat s'affiche comme une date étrange (06/01/1900, par exemple), la cellule est au format Date : remettez-la au format Standard ou Nombre.",
            "Une date saisie comme du texte (alignée à gauche) provoque l'erreur #VALEUR! ou un résultat faux. Ressaisissez-la ou convertissez-la en vraie date.",
            "Une cellule vide est lue comme le 0 janvier 1900 : MOIS renvoie alors 1 et ANNEE 1900. Dans un total par mois, des lignes vides peuvent donc gonfler janvier.",
            "MOIS seul ne distingue pas les années : décembre 2025 et décembre 2026 donnent tous deux 12. Ajoutez un test sur ANNEE si vos données couvrent plusieurs années.",
        ],
    },
    {
        "slug": "ajuster-toutes-les-colonnes",
        "titre": "Ajuster la largeur de toutes les colonnes Excel d'un coup",
        "court": "Ajuster toutes les colonnes d'un coup",
        "description": "Cliquez sur le bouton Sélectionner tout, dans le coin en haut à gauche de la grille, puis "
                       "double-cliquez sur le trait entre deux lettres de colonnes : chaque colonne prend la largeur "
                       "de son contenu. Étapes, ruban, Google Sheets et pièges.",
        "bref": "Cliquez sur le bouton Sélectionner tout, dans le coin en haut à gauche de la grille (au croisement "
                "des lettres et des numéros), puis double-cliquez sur le trait qui sépare deux lettres de colonnes : "
                "toutes les colonnes de la feuille s'ajustent à leur contenu en une fois. Les ##### et les textes "
                "coupés disparaissent.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-11",
        "video": "ajuster-toutes-les-colonnes", "etapes_excel": True,
        "etapes": [
            "Cliquez sur le bouton Sélectionner tout : le petit carré dans le coin en haut à gauche de la grille, au croisement des lettres de colonnes et des numéros de lignes. Toute la feuille est sélectionnée.",
            "Placez la souris sur le trait qui sépare deux lettres de colonnes, par exemple entre A et B. Le pointeur se transforme en double flèche.",
            "Double-cliquez. Chaque colonne prend la largeur de sa cellule la plus longue.",
            "Cliquez sur une cellule pour retirer la sélection.",
        ],
        "formules": [],
        "texte": "<p>Un fichier exporté d'un logiciel, une liste collée depuis un site, un tableau reçu par courriel : "
                 "bien souvent, toutes les colonnes ont la même largeur, les textes sont coupés et les montants "
                 "s'affichent sous forme de #####. Régler les colonnes une par une prend du temps. Le même "
                 "double-clic, précédé d'une sélection de toute la feuille, les règle toutes ensemble.</p>"
                 "<p><strong>Ce que dit Microsoft.</strong> Pour ajuster rapidement toutes les colonnes d'une "
                 "feuille, l'aide d'Excel indique de cliquer sur Sélectionner tout, puis de double-cliquer sur une "
                 "limite entre deux en-têtes de colonne. Le bouton Sélectionner tout se trouve à l'intersection des "
                 "en-têtes de lignes et de colonnes. Au clavier, <a href=\"/astuces/selectionner-tableau-ctrl-a/\">"
                 "<kbd>Ctrl</kbd> + <kbd>A</kbd></a> sélectionne aussi toute la feuille (appuyez une seconde fois si "
                 "seul le tableau est sélectionné).</p>"
                 "<p><strong>Par le ruban.</strong> Une fois la feuille sélectionnée, vous pouvez aussi passer par "
                 "l'onglet Accueil : bouton Format, puis, sous « Taille de la cellule », la commande Ajuster la "
                 "largeur de colonne.</p>"
                 "<p><strong>Seulement quelques colonnes.</strong> Sélectionnez-les en faisant glisser la souris sur "
                 "leurs lettres, puis double-cliquez sur l'un des traits entre deux lettres sélectionnées : seules "
                 "ces colonnes sont ajustées. Pour une seule colonne, voyez "
                 "<a href=\"/astuces/ajuster-largeur-colonne-double-clic/\">faire disparaître les ##### d'un "
                 "double-clic</a>.</p>"
                 "<p><strong>Les lignes aussi.</strong> Toujours d'après Microsoft, un double-clic sur une limite "
                 "entre deux en-têtes de ligne (les numéros, à gauche) ajuste de la même façon la hauteur de toutes "
                 "les lignes sélectionnées. C'est utile après "
                 "<a href=\"/astuces/retour-a-la-ligne-dans-une-cellule/\">un retour à la ligne dans une "
                 "cellule</a>.</p>"
                 "<p><strong>Une même largeur partout.</strong> Si vous préférez des colonnes toutes identiques, "
                 "sélectionnez-les puis faites glisser l'un des traits à la main, sans double-cliquer : toutes les "
                 "colonnes sélectionnées prennent la largeur choisie.</p>",
        "sheets": "<p>Dans Google Sheets, le geste est le même : cliquez sur le coin en haut à gauche de la grille "
                  "(ou appuyez sur <kbd>Ctrl</kbd> + <kbd>A</kbd>) pour tout sélectionner, puis double-cliquez sur "
                  "le bord droit de l'en-tête d'une colonne. Les colonnes sélectionnées s'ajustent à leur contenu. "
                  "Un clic droit sur un en-tête sélectionné donne aussi accès à une commande de redimensionnement "
                  "des colonnes, avec une option d'ajustement automatique au contenu.</p>",
        "pieges": [
            "Visez bien le trait entre deux lettres, tout en haut : un double-clic dans la grille ouvre simplement la modification d'une cellule.",
            "Chaque colonne se cale sur sa cellule la plus longue. Une longue phrase ou un long titre donne donc une colonne très large : réduisez celle-ci à la main ensuite, ou raccourcissez le texte.",
            "Les colonnes vides ne changent pas de largeur : c'est normal.",
            "L'ajustement n'est pas permanent : si vous saisissez plus tard une valeur plus longue, refaites le geste.",
            "Si des ##### restent malgré une colonne large, la cellule contient sans doute une date ou une heure négative.",
        ],
    },
    {
        "slug": "aujourdhui-maintenant",
        "titre": "Afficher la date du jour dans Excel avec AUJOURDHUI et MAINTENANT",
        "court": "La date du jour avec AUJOURDHUI et MAINTENANT",
        "description": "=AUJOURDHUI() affiche la date du jour et =MAINTENANT() la date et l'heure, mises à jour "
                       "à chaque recalcul. Syntaxe, exemples (échéance, jours restants, retard), Google Sheets "
                       "et pièges.",
        "bref": "=AUJOURDHUI() affiche la date du jour ; =MAINTENANT() affiche la date et l'heure. Les deux s'écrivent "
                "avec des parenthèses vides et se mettent à jour toutes seules quand la feuille est recalculée : "
                "demain, la cellule affichera la date de demain. Pour une date qui ne doit plus bouger, utilisez "
                "plutôt le raccourci Ctrl + ;.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-11",
        "etapes": [
            "Cliquez sur une cellule vide.",
            "Tapez =AUJOURDHUI() avec les deux parenthèses, sans rien entre elles, puis validez avec <kbd>Entrée</kbd>.",
            "La cellule affiche la date du jour, par exemple 11/12/2026.",
            "Pour obtenir aussi l'heure, tapez =MAINTENANT() à la place.",
            "Servez-vous ensuite de cette date dans un calcul, par exemple =B2-AUJOURDHUI() pour le nombre de jours restants avant l'échéance écrite en B2.",
        ],
        "formules": [
            ("=AUJOURDHUI()", "La date du jour."),
            ("=MAINTENANT()", "La date et l'heure du moment."),
            ("=AUJOURDHUI()+30", "La date dans 30 jours, pour une échéance de paiement par exemple."),
            ("=B2-AUJOURDHUI()", "Nombre de jours restants avant la date écrite en B2 (cellule à mettre au format Nombre)."),
            ("=SI(B2<AUJOURDHUI();\"En retard\";\"\")", "Affiche « En retard » quand la date de B2 est dépassée."),
            ("=ANNEE(AUJOURDHUI())", "L'année en cours."),
            ("=MAINTENANT()-AUJOURDHUI()", "L'heure seule, à afficher au format Heure."),
        ],
        "texte": "<p>Ces deux fonctions donnent à une feuille la notion du temps qui passe : un compte à rebours, "
                 "un nombre de jours de retard ou un âge restent justes sans que vous ayez à retaper la date.</p>"
                 "<p><strong>La syntaxe.</strong> D'après Microsoft : AUJOURDHUI() et MAINTENANT(). Aucune des deux "
                 "ne prend d'argument, mais les parenthèses sont obligatoires. AUJOURDHUI renvoie la date du jour ; "
                 "MAINTENANT renvoie la date et l'heure en cours. Si la cellule était au format Standard, Excel lui "
                 "applique de lui-même un format de date.</p>"
                 "<p><strong>Quand la valeur change-t-elle ?</strong> Microsoft précise que le résultat de "
                 "MAINTENANT n'est mis à jour que lorsque la feuille est calculée : à l'ouverture du classeur, ou "
                 "quand vous modifiez une cellule. L'heure affichée n'avance donc pas en continu comme une horloge. "
                 "Dans Excel pour Windows, la touche <kbd>F9</kbd> relance le calcul.</p>"
                 "<p><strong>Calculer avec la date du jour.</strong> Pour Excel, une date est un nombre de jours "
                 "(le 1er janvier 1900 vaut 1) et l'heure en est la partie décimale : 0,5 correspond à midi. Ajouter "
                 "30 à AUJOURDHUI() donne donc la date dans 30 jours, et soustraire deux dates donne un nombre de "
                 "jours. Voyez <a href=\"/astuces/nombre-de-jours-entre-deux-dates/\">le nombre de jours entre "
                 "deux dates</a> et <a href=\"/astuces/calculer-un-age/\">calculer un âge</a>.</p>"
                 "<p><strong>Date fixe ou date vivante ?</strong> Pour noter le jour d'un paiement, d'une réception "
                 "ou d'une relance, il ne faut pas de formule : la date changerait le lendemain. Utilisez "
                 "<a href=\"/astuces/date-du-jour-ctrl-point-virgule/\">le raccourci <kbd>Ctrl</kbd> + "
                 "<kbd>;</kbd></a> pour la date et <a href=\"/astuces/heure-actuelle-raccourci/\">celui de "
                 "l'heure</a>, qui inscrivent une valeur définitive.</p>"
                 "<p><strong>Choisir l'affichage.</strong> Pour afficher la date en toutes lettres ou l'heure "
                 "seule, changez le format dans <a href=\"/astuces/format-de-cellule-ctrl-1/\">la boîte Format de "
                 "cellule</a>. Pour l'insérer dans une phrase, passez par "
                 "<a href=\"/astuces/fonction-texte-format/\">la fonction TEXTE</a> : "
                 "=\"Édité le \"&TEXTE(AUJOURDHUI();\"jj/mm/aaaa\").</p>",
        "sheets": "<p>Google Sheets en français propose les mêmes fonctions, AUJOURDHUI() et MAINTENANT(), avec la "
                  "même écriture. L'aide de Google les range parmi les fonctions « volatiles », dont la valeur "
                  "change avec le temps, et renvoie pour leur recalcul au menu Fichier, Paramètres, onglet Calcul. "
                  "Les exemples de calcul ci-dessus fonctionnent à l'identique.</p>",
        "pieges": [
            "N'oubliez pas les parenthèses : sans elles, Excel affiche l'erreur #NOM?.",
            "Ce n'est pas un horodatage : la valeur aura changé demain. Pour garder la trace d'une date, utilisez Ctrl + ; ou tapez-la.",
            "Si la cellule affiche un nombre comme 46367, elle est au format Nombre : appliquez-lui un format Date.",
            "À l'inverse, si =B2-AUJOURDHUI() affiche une date étrange au lieu d'un nombre de jours, remettez la cellule au format Nombre ou Standard.",
            "MAINTENANT() contient l'heure : comparer une date à MAINTENANT() peut donner un résultat inattendu en cours de journée. Pour comparer des jours, préférez AUJOURDHUI().",
            "Si la date ne se met pas à jour, Microsoft conseille de vérifier que le calcul du classeur est réglé sur Automatique (onglet Formules, Options de calcul).",
        ],
    },
    {
        "slug": "reproduire-la-mise-en-forme-pinceau",
        "titre": "Copier la mise en forme d'une cellule Excel : le pinceau « Reproduire la mise en forme »",
        "court": "Copier une mise en forme avec le pinceau",
        "description": "Cliquez sur la cellule modèle, puis sur le pinceau « Reproduire la mise en forme » de l'onglet "
                       "Accueil, puis sur les cellules à habiller. Double-clic pour le garder actif, Échap pour "
                       "arrêter. Étapes, Google Sheets et pièges.",
        "bref": "Cliquez sur la cellule dont la présentation vous plaît, puis sur le pinceau « Reproduire la mise en "
                "forme » (onglet Accueil), puis sur la cellule ou la plage à habiller : couleurs, police, bordures et "
                "format des nombres sont recopiés, sans toucher au contenu. Un double-clic sur le pinceau le garde "
                "actif pour plusieurs zones ; la touche Échap l'arrête.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-10",
        "video": "reproduire-la-mise-en-forme-pinceau", "etapes_excel": True,
        "etapes": [
            "Cliquez sur la cellule qui porte déjà la bonne mise en forme, par exemple le titre A1.",
            "Dans l'onglet Accueil, groupe Presse-papiers, cliquez sur le pinceau « Reproduire la mise en forme ». Le pointeur de la souris s'accompagne alors d'un petit pinceau.",
            "Cliquez sur la cellule à habiller, ou faites glisser la souris sur toute une plage : la mise en forme s'applique et le pinceau se désactive.",
            "Pour habiller plusieurs zones à la suite, double-cliquez sur le pinceau à l'étape 2 : il reste actif après chaque application.",
            "Quand vous avez terminé, appuyez sur <kbd>Échap</kbd> pour retrouver le pointeur normal.",
        ],
        "formules": [],
        "texte": "<p>Vous avez soigné une cellule : fond de couleur, texte en gras, bordure, montant en euros. Refaire "
                 "les mêmes réglages un par un sur les autres cellules est long, et on en oublie toujours un. Le "
                 "pinceau recopie toute la présentation d'un coup, sans modifier ce que contiennent les cellules "
                 "d'arrivée.</p>"
                 "<p><strong>Où le trouver.</strong> D'après l'aide de Microsoft, le bouton « Reproduire la mise en "
                 "forme » se trouve sous l'onglet Accueil, dans le groupe Presse-papiers, à côté de Coller. Son "
                 "icône est un pinceau. La même aide précise que le pinceau « ne fonctionne qu'une fois » après un "
                 "simple clic : pour l'appliquer à plusieurs sélections, il faut double-cliquer sur le bouton, puis "
                 "appuyer sur <kbd>Échap</kbd> pour l'arrêter.</p>"
                 "<p><strong>Ce qui est recopié.</strong> La présentation visible : police, taille, gras, couleur du "
                 "texte et du fond, bordures, alignement, et le format du nombre (euros, pourcentage, date). Les "
                 "valeurs et les formules, elles, ne bougent pas.</p>"
                 "<p><strong>Une ligne ou une colonne entière.</strong> Le modèle peut être une plage : sélectionnez "
                 "toute une ligne de titres, cliquez sur le pinceau, puis cliquez sur la première cellule de la "
                 "ligne à habiller. Vous pouvez aussi peindre sur une autre feuille du classeur : cliquez sur son "
                 "onglet avant de cliquer sur les cellules.</p>"
                 "<p><strong>Sans le pinceau.</strong> Copiez la cellule modèle avec <kbd>Ctrl</kbd> + <kbd>C</kbd>, "
                 "sélectionnez les cellules d'arrivée, ouvrez la fenêtre Collage spécial avec <kbd>Ctrl</kbd> + "
                 "<kbd>Alt</kbd> + <kbd>V</kbd>, choisissez Formats, puis validez avec OK. C'est l'inverse exact de "
                 "<a href=\"/astuces/coller-les-valeurs-ctrl-maj-v/\">coller seulement les valeurs</a> : ici, seule "
                 "la présentation est collée.</p>"
                 "<p><strong>Pour aller plus loin.</strong> Pour régler la mise en forme de la cellule modèle, "
                 "ouvrez <a href=\"/astuces/format-de-cellule-ctrl-1/\">la boîte Format de cellule</a>. Et si vos "
                 "données forment une liste, <a href=\"/astuces/liste-en-tableau-ctrl-t/\">transformez-la en "
                 "tableau</a> : la présentation suit alors toute seule quand vous ajoutez des lignes.</p>",
        "sheets": "<p>Google Sheets propose le même outil : un bouton en forme de rouleau à peinture, dans la barre "
                  "d'outils, près des boutons Annuler et Imprimer (son nom s'affiche quand le pointeur passe "
                  "dessus). Cliquez sur la cellule modèle, sur le rouleau, puis sur les cellules à habiller. Pour "
                  "répéter l'opération sur plusieurs zones, vous pouvez aussi copier la cellule modèle avec "
                  "<kbd>Ctrl</kbd> + <kbd>C</kbd>, puis coller uniquement le format avec <kbd>Ctrl</kbd> + "
                  "<kbd>Alt</kbd> + <kbd>V</kbd> sur chaque zone ; la commande figure aussi dans le menu Édition, "
                  "« Collage spécial ».</p>",
        "pieges": [
            "Après un simple clic, le pinceau ne sert qu'une fois : pour plusieurs zones, double-cliquez dessus.",
            "Tant que le pinceau est actif, chaque clic sur une cellule lui applique la mise en forme : appuyez sur Échap avant de continuer à travailler.",
            "Le format des nombres est recopié lui aussi : peindre un format « euros » sur une date la transforme en montant. Annulez avec Ctrl + Z.",
            "Si la cellule modèle porte une mise en forme conditionnelle, la règle peut être recopiée avec le reste : vérifiez le résultat sur les cellules d'arrivée.",
            "Peindre des cellules ne change pas la largeur de leurs colonnes : ajustez-la à part si besoin.",
        ],
    },
    {
        "slug": "fonction-texte-format",
        "titre": "Afficher une date ou un nombre comme vous voulez dans Excel : la fonction TEXTE",
        "court": "Mettre en forme une date ou un nombre avec TEXTE",
        "description": "=TEXTE(A2;\"jjjj j mmmm aaaa\") transforme une date en « jeudi 10 décembre 2026 ». Syntaxe, "
                       "codes de format les plus utiles (dates, euros, pourcentages, zéros de début), Google Sheets "
                       "et pièges.",
        "bref": "=TEXTE(A2;\"jj/mm/aaaa\") convertit la valeur de A2 en texte, présentée selon le code de format "
                "placé entre guillemets. La fonction sert surtout à insérer une date ou un montant dans une phrase : "
                "=\"Facture du \"&TEXTE(A2;\"jj/mm/aaaa\"). Attention, le résultat est du texte : il ne se prête "
                "plus aux calculs.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-10",
        "etapes": [
            "Saisissez une date dans A2, par exemple 10/12/2026.",
            "Dans une autre cellule, tapez =TEXTE(A2;\"jjjj j mmmm aaaa\") puis validez avec <kbd>Entrée</kbd>.",
            "La cellule affiche « jeudi 10 décembre 2026 ». La date d'origine, en A2, reste intacte.",
            "Pour l'insérer dans une phrase, assemblez avec le signe & : =\"Rendez-vous le \"&TEXTE(A2;\"jjjj j mmmm\").",
        ],
        "formules": [
            ("=TEXTE(A2;\"jj/mm/aaaa\")", "La date sous la forme 10/12/2026."),
            ("=TEXTE(A2;\"jjjj j mmmm aaaa\")", "La date en toutes lettres : jeudi 10 décembre 2026."),
            ("=TEXTE(A2;\"mmmm aaaa\")", "Le mois et l'année : décembre 2026."),
            ("=TEXTE(B2;\"# ##0,00 €\")", "Un montant avec séparateur de milliers et deux décimales : 1 234,57 €."),
            ("=TEXTE(B2;\"0,0 %\")", "Un pourcentage avec une décimale : 0,285 devient 28,5 %."),
            ("=TEXTE(B2;\"00000\")", "Cinq chiffres, avec des zéros devant si besoin : 1000 devient 01000."),
            ("=\"Facture du \"&TEXTE(A2;\"jj/mm/aaaa\")", "Une date insérée proprement dans une phrase."),
        ],
        "texte": "<p>Essayez d'écrire =\"Facture du \"&A2 avec une date en A2 : Excel affiche « Facture du 46366 ». "
                 "Ce nombre est la façon dont Excel enregistre les dates, et l'assemblage avec & ignore le format "
                 "de la cellule. La fonction TEXTE règle le problème : elle convertit la valeur en texte, avec la "
                 "présentation de votre choix.</p>"
                 "<p><strong>La syntaxe.</strong> D'après Microsoft : TEXTE(valeur; format_texte). <em>valeur</em> "
                 "est le nombre ou la date à convertir, le plus souvent une cellule. <em>format_texte</em> est un "
                 "code de format, toujours écrit entre guillemets.</p>"
                 "<p><strong>Les codes de date.</strong> Dans un Excel en français, Microsoft indique : j et jj "
                 "pour le jour en chiffres (1 ou 01), jjj et jjjj pour le jour de la semaine (jeu ou jeudi), m et "
                 "mm pour le mois en chiffres, mmm et mmmm pour le mois en lettres (déc ou décembre), aa et aaaa "
                 "pour l'année (26 ou 2026). Vous les combinez librement, avec les espaces et les barres que vous "
                 "voulez.</p>"
                 "<p><strong>Les codes de nombre.</strong> Un 0 impose l'affichage d'un chiffre, même nul ; un # "
                 "affiche le chiffre seulement s'il existe. « # ##0,00 € » donne ainsi 1 234,57 €, « 0,0 % » donne "
                 "28,5 % et « 00000 » complète avec des zéros, pratique pour un code postal ou une référence.</p>"
                 "<p><strong>Trouver le bon code.</strong> Microsoft conseille d'ouvrir "
                 "<a href=\"/astuces/format-de-cellule-ctrl-1/\">la boîte Format de cellule</a>, de choisir le "
                 "format voulu, puis de cliquer sur la catégorie Personnalisée : le code s'y affiche, il ne reste "
                 "qu'à le copier entre les guillemets de votre formule.</p>"
                 "<p><strong>Quand ne pas s'en servir.</strong> Microsoft le rappelle : TEXTE convertit les nombres "
                 "en texte, ce qui complique les calculs ensuite. Pour changer seulement l'affichage d'une cellule, "
                 "changez plutôt son format. Gardez TEXTE pour les phrases et les libellés, en conservant la valeur "
                 "d'origine dans sa cellule. Pour l'assemblage lui-même, voyez "
                 "<a href=\"/astuces/reunir-deux-cellules-concatener/\">réunir le contenu de deux "
                 "cellules</a>.</p>",
        "sheets": "<p>Google Sheets en français propose la même fonction, TEXTE(nombre; format), et les codes de "
                  "nombre (0 et #) s'y emploient de la même manière. Pour les dates, l'aide de Google décrit les "
                  "codes avec les lettres anglaises d, m et y : si « jj/mm/aaaa » ne donne pas le résultat attendu, "
                  "écrivez « dd/mm/yyyy », et « dddd d mmmm yyyy » pour la date en toutes lettres. Google précise "
                  "aussi que le format ne peut pas contenir d'astérisque et que le code « ? » n'est pas accepté.</p>",
        "pieges": [
            "Le résultat est du texte : il s'aligne à gauche et ne peut plus être additionné ni comparé comme un nombre. Faites vos calculs sur la cellule d'origine.",
            "Le code de format doit être entre guillemets, sinon Excel refuse la formule.",
            "Les codes de date dépendent de la langue d'Excel : j, m, a en français, mais d, m, y dans un Excel en anglais. Un classeur ouvert dans une autre langue peut donc afficher un résultat inattendu.",
            "Le séparateur de milliers dépend lui aussi des paramètres régionaux, précise Microsoft.",
            "« mm » désigne les mois dans une date, mais les minutes quand il suit des heures (« hh:mm »).",
        ],
    },
    {
        "slug": "coller-les-valeurs-ctrl-maj-v",
        "titre": "Coller seulement les valeurs dans Excel, sans les formules : Ctrl + Maj + V",
        "court": "Coller seulement les valeurs avec Ctrl + Maj + V",
        "description": "Copiez avec Ctrl + C, puis collez avec Ctrl + Maj + V : Excel pour Microsoft 365 ne colle que "
                       "les valeurs, sans les formules ni la mise en forme. Étapes, solutions pour les autres "
                       "versions, Google Sheets et pièges.",
        "bref": "Copiez les cellules avec Ctrl + C, cliquez à l'endroit voulu, puis collez avec Ctrl + Maj + V : dans "
                "les versions récentes d'Excel pour Microsoft 365, seul le résultat est collé, sans la formule ni la "
                "mise en forme. Dans les autres versions, faites un clic droit puis cliquez sur le bouton Valeurs, "
                "sous « Options de collage ».",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-09",
        "video": "coller-les-valeurs-ctrl-maj-v", "etapes_excel": True,
        "etapes": [
            "Sélectionnez les cellules qui contiennent des formules, par exemple C2:C4.",
            "Copiez-les avec <kbd>Ctrl</kbd> + <kbd>C</kbd>.",
            "Cliquez sur la cellule d'arrivée. Pour remplacer les formules par leur résultat, restez simplement sur la même sélection.",
            "Collez avec <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>V</kbd>.",
            "Cliquez sur une cellule collée et regardez la barre de formule : elle affiche un nombre, plus une formule.",
        ],
        "formules": [],
        "texte": "<p>Un collage ordinaire, avec <kbd>Ctrl</kbd> + <kbd>V</kbd>, emporte tout : la formule, les "
                 "couleurs, les bordures. C'est souvent gênant. La formule collée ailleurs pointe vers d'autres "
                 "cellules et affiche un résultat faux ou une erreur, et la mise en forme de départ abîme celle du "
                 "tableau d'arrivée. Coller les valeurs règle les deux problèmes : seul le résultat visible est "
                 "collé, comme si vous l'aviez tapé à la main.</p>"
                 "<p><strong>Le raccourci.</strong> <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>V</kbd> est un ajout "
                 "récent : Microsoft l'a annoncé pour Excel pour Microsoft 365, d'abord sous Windows. S'il ne se "
                 "passe rien chez vous, votre version ne le propose sans doute pas : utilisez l'une des méthodes "
                 "ci-dessous, qui existent depuis longtemps.</p>"
                 "<p><strong>Avec la souris.</strong> Après avoir copié, faites un clic droit sur la cellule "
                 "d'arrivée. Sous « Options de collage », cliquez sur le bouton Valeurs (une icône avec « 123 » ; "
                 "son nom s'affiche quand le pointeur passe dessus). La même commande se trouve dans l'onglet "
                 "Accueil, sous la flèche du bouton Coller. D'après l'aide de Microsoft, Valeurs colle « les "
                 "résultats des formules, sans mise en forme ni commentaires ».</p>"
                 "<p><strong>Avec la fenêtre Collage spécial.</strong> <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + "
                 "<kbd>V</kbd> ouvre la fenêtre Collage spécial : choisissez Valeurs, puis validez avec OK. Vous y "
                 "trouverez aussi « Valeurs et formats des nombres », utile pour garder l'affichage en euros ou en "
                 "pourcentage sans reprendre les couleurs ni les bordures.</p>"
                 "<p><strong>Figer des formules sur place.</strong> Copiez la plage, puis collez les valeurs au "
                 "même endroit : les formules sont remplacées par leur résultat. C'est l'étape qui permet ensuite "
                 "de supprimer sans risque la colonne qui servait au calcul, par exemple après un "
                 "<a href=\"/astuces/substitue-remplacer-texte/\">SUBSTITUE</a> ou un "
                 "<a href=\"/astuces/supprespace-enlever-espaces/\">SUPPRESPACE</a>. Attention, Microsoft prévient "
                 "qu'Excel supprime alors définitivement les formules : annulez tout de suite avec "
                 "<kbd>Ctrl</kbd> + <kbd>Z</kbd> en cas d'erreur, ou travaillez sur une copie du classeur.</p>"
                 "<p><strong>Dans l'autre sens.</strong> Pour changer la disposition d'un tableau au moment du "
                 "collage, voyez <a href=\"/astuces/transposer-lignes-colonnes/\">Transposer</a>, qui se trouve "
                 "dans les mêmes options de collage.</p>",
        "sheets": "<p>Dans Google Sheets, le raccourci est le même : la liste officielle des raccourcis indique "
                  "<kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>V</kbd> pour « Coller uniquement les valeurs » "
                  "(<kbd>⌘</kbd> + <kbd>Maj</kbd> + <kbd>V</kbd> sur Mac). La commande figure aussi dans le menu "
                  "Édition, « Collage spécial », et dans le menu du clic droit.</p>",
        "pieges": [
            "Le raccourci Ctrl + Maj + V n'existe pas dans toutes les versions d'Excel : s'il ne fait rien, passez par le clic droit et le bouton Valeurs.",
            "Coller des valeurs sur des formules les efface pour de bon : le résultat ne se mettra plus à jour si les données changent.",
            "La mise en forme ne suit pas : un prix peut perdre son symbole €, une date peut s'afficher comme un nombre (46000 et quelques). Remettez le format, ou choisissez « Valeurs et formats des nombres » dans Collage spécial.",
            "Les largeurs de colonnes ne sont pas copiées non plus : ajustez-les après le collage.",
            "Vérifiez toujours dans la barre de formule : si elle affiche encore un signe =, c'est la formule qui a été collée.",
        ],
    },
    {
        "slug": "nbcar-compter-les-caracteres",
        "titre": "Compter le nombre de caractères d'une cellule Excel : la fonction NBCAR",
        "court": "Compter les caractères avec NBCAR",
        "description": "=NBCAR(A2) renvoie le nombre de caractères du texte de A2, espaces compris. Syntaxe, exemples "
                       "(limite de longueur, total d'une plage, caractères sans les espaces) et pièges.",
        "bref": "=NBCAR(A2) renvoie le nombre de caractères contenus dans la cellule A2. Tout est compté : lettres, "
                "chiffres, ponctuation et espaces. La fonction n'a qu'un seul argument, le texte ou la cellule à "
                "mesurer.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-09",
        "etapes": [
            "Placez vos textes dans une colonne, par exemple des titres en colonne A à partir de A2.",
            "Dans une colonne vide voisine, tapez =NBCAR(A2) puis validez avec <kbd>Entrée</kbd>.",
            "Recopiez la formule vers le bas : chaque ligne affiche la longueur de son texte.",
            "Pour repérer les textes trop longs, ajoutez une condition, par exemple =SI(NBCAR(A2)>60;\"Trop long\";\"OK\").",
        ],
        "formules": [
            ("=NBCAR(A2)", "Nombre de caractères de A2, espaces compris."),
            ("=SI(NBCAR(A2)>60;\"Trop long\";\"OK\")", "Signale les textes de plus de 60 caractères."),
            ("=NBCAR(SUPPRESPACE(A2))", "Longueur du texte sans les espaces en trop au début, à la fin et entre les mots."),
            ("=NBCAR(SUBSTITUE(A2;\" \";\"\"))", "Nombre de caractères sans aucun espace."),
            ("=SOMMEPROD(NBCAR(A2:A20))", "Total des caractères de toute la plage A2:A20."),
            ("=NBCAR(A2)-NBCAR(SUBSTITUE(A2;\",\";\"\"))", "Compte les virgules de A2, en comparant la longueur avec et sans elles."),
        ],
        "texte": "<p>Un titre limité à 60 caractères, un SMS à 160, une référence qui doit toujours en compter 8, un "
                 "code postal auquel il manque un chiffre : dès qu'une longueur compte, NBCAR la mesure pour vous, "
                 "sur toute une colonne.</p>"
                 "<p><strong>La syntaxe.</strong> D'après Microsoft : NBCAR(texte), où <em>texte</em> est le texte "
                 "dont vous voulez connaître la longueur. C'est le plus souvent une cellule, mais vous pouvez aussi "
                 "écrire le texte entre guillemets : =NBCAR(\"Bonjour\") renvoie 7. Une cellule vide renvoie 0.</p>"
                 "<p><strong>Les espaces comptent.</strong> Microsoft le précise : les espaces sont comptés comme "
                 "des caractères. « Jean Dupont » fait donc 11 caractères, et un espace oublié à la fin d'une "
                 "cellule, invisible à l'écran, ajoute 1 au résultat. C'est d'ailleurs un bon moyen de le "
                 "détecter : si NBCAR renvoie un caractère de plus que ce que vous voyez, pensez à "
                 "<a href=\"/astuces/supprespace-enlever-espaces/\">SUPPRESPACE</a>.</p>"
                 "<p><strong>Contrôler une longueur.</strong> Associez NBCAR à "
                 "<a href=\"/astuces/fonction-si/\">la fonction SI</a> pour afficher un message, comme dans "
                 "l'exemple ci-dessus. Pour vérifier qu'un code compte exactement 8 caractères, écrivez "
                 "=NBCAR(A2)=8 : la formule renvoie VRAI ou FAUX.</p>"
                 "<p><strong>Compter un caractère précis.</strong> NBCAR ne sait compter que le total. Pour "
                 "savoir combien de virgules contient une cellule, comparez la longueur du texte avec celle du même "
                 "texte une fois les virgules retirées par "
                 "<a href=\"/astuces/substitue-remplacer-texte/\">SUBSTITUE</a> : la différence est le nombre "
                 "cherché.</p>"
                 "<p><strong>Extraire la fin d'un texte.</strong> NBCAR sert souvent avec "
                 "<a href=\"/astuces/extraire-texte-gauche-droite-stxt/\">GAUCHE, DROITE et STXT</a>. "
                 "=GAUCHE(A2;NBCAR(A2)-3) renvoie par exemple le texte de A2 sans ses trois derniers "
                 "caractères.</p>",
        "sheets": "<p>Google Sheets en français utilise le même nom, NBCAR, et la même syntaxe : NBCAR(texte). "
                  "L'aide de Google précise que la fonction compte tous les caractères, y compris les espaces et les "
                  "caractères non imprimables, et conseille de vérifier leur présence quand le résultat surprend. "
                  "Les formules de cette page s'y emploient telles quelles.</p>",
        "pieges": [
            "Les espaces sont comptés, y compris ceux, invisibles, placés avant ou après le texte.",
            "Sur un nombre ou une date, NBCAR mesure la valeur enregistrée, pas ce qui est affiché : le symbole € ou les barres d'une date ne comptent pas, et une date renvoie en général 5, la longueur de son numéro de série.",
            "=NBCAR(A2:A20) ne donne pas le total de la plage : utilisez =SOMMEPROD(NBCAR(A2:A20)).",
            "Un retour à la ligne dans la cellule compte pour un caractère.",
            "NBCAR compte les caractères, pas les mots.",
        ],
    },
    {
        "slug": "transposer-lignes-colonnes",
        "titre": "Inverser les lignes et les colonnes dans Excel : copier, puis Transposer",
        "court": "Inverser lignes et colonnes avec Transposer",
        "description": "Copiez le tableau, faites un clic droit sur une cellule vide, puis choisissez Transposer dans "
                       "les options de collage : les lignes deviennent des colonnes. Étapes, variante au clavier, "
                       "fonction TRANSPOSE et pièges.",
        "bref": "Sélectionnez le tableau et copiez-le avec Ctrl + C. Faites un clic droit sur une cellule vide, puis, "
                "sous « Options de collage », cliquez sur le bouton Transposer : les lignes deviennent des colonnes "
                "et inversement. Le tableau d'origine reste en place, vous pouvez ensuite le supprimer.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-08",
        "video": "transposer-lignes-colonnes", "etapes_excel": True,
        "etapes": [
            "Sélectionnez le tableau à retourner, titres compris, par exemple A1:D2.",
            "Copiez-le avec <kbd>Ctrl</kbd> + <kbd>C</kbd>. Il faut bien copier : avec Couper, la transposition n'est pas proposée.",
            "Faites un clic droit sur une cellule vide, à un endroit où le nouveau tableau aura la place de s'étendre : elle en sera le coin supérieur gauche.",
            "Sous « Options de collage », cliquez sur le bouton Transposer (son nom s'affiche quand le pointeur passe dessus).",
            "Vérifiez le résultat, puis supprimez l'ancien tableau s'il ne sert plus.",
        ],
        "formules": [
            ("=TRANSPOSE(A1:D2)", "Affiche le tableau A1:D2 retourné, et suit les modifications des cellules d'origine."),
        ],
        "texte": "<p>Les mois sont en colonnes alors qu'il les faudrait en lignes, ou une liste reçue à l'horizontale "
                 "doit devenir une colonne pour être triée et filtrée. Inutile de tout retaper : le collage "
                 "« Transposer » retourne le tableau en une fois. La première ligne devient la première colonne, "
                 "la deuxième ligne la deuxième colonne, et ainsi de suite.</p>"
                 "<p><strong>Où trouver la commande.</strong> Après avoir copié, trois chemins mènent au même "
                 "résultat : le clic droit, puis le bouton Transposer sous « Options de collage » ; l'onglet "
                 "Accueil, la flèche sous le bouton Coller, puis Transposer ; ou la fenêtre Collage spécial.</p>"
                 "<p><strong>Au clavier.</strong> D'après l'aide de Microsoft, <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + "
                 "<kbd>V</kbd> ouvre la fenêtre Collage spécial. Cochez-y la case Transposer (libellée "
                 "« Transposé » dans certaines versions), puis validez avec OK.</p>"
                 "<p><strong>Ce qui est collé.</strong> Le collage transposé est une copie : si vous modifiez "
                 "ensuite le tableau d'origine, la copie ne change pas. Microsoft précise aussi que les données "
                 "collées remplacent entièrement ce qui se trouvait déjà à cet endroit, contenu comme mise en "
                 "forme : choisissez une zone vraiment vide.</p>"
                 "<p><strong>Si le tableau contient des formules.</strong> Excel les adapte à leur nouvelle "
                 "position. Microsoft recommande de vérifier qu'elles utilisent des références absolues avant de "
                 "transposer ; voyez <a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">comment bloquer une "
                 "cellule avec le signe $</a>. En cas de doute, contrôlez quelques résultats après le collage.</p>"
                 "<p><strong>Garder un lien avec l'original : la fonction TRANSPOSE.</strong> Pour que le tableau "
                 "retourné suive les modifications de l'original, utilisez la formule =TRANSPOSE(A1:D2). Dans "
                 "Excel pour Microsoft 365, tapez-la dans la cellule du coin supérieur gauche et validez avec "
                 "<kbd>Entrée</kbd> : le résultat s'étend tout seul. Dans les versions plus anciennes, d'après "
                 "Microsoft, il faut d'abord sélectionner toute la zone d'arrivée (autant de lignes que l'original "
                 "a de colonnes, et inversement), taper la formule, puis valider avec <kbd>Ctrl</kbd> + "
                 "<kbd>Maj</kbd> + <kbd>Entrée</kbd>.</p>",
        "sheets": "<p>Dans Google Sheets, copiez la plage avec <kbd>Ctrl</kbd> + <kbd>C</kbd>, cliquez sur une "
                  "cellule vide, puis ouvrez le menu Édition, « Collage spécial », et choisissez l'option de "
                  "transposition (« Transposé » ; le libellé a varié selon les versions). La même commande se "
                  "trouve dans le menu du clic droit. La fonction porte le même nom que dans Excel : "
                  "=TRANSPOSE(A1:D2).</p>",
        "pieges": [
            "Copiez, ne coupez pas : d'après Microsoft, la transposition ne fonctionne pas après Couper ou Ctrl + X.",
            "Le collage remplace tout ce qui se trouve dans la zone d'arrivée : collez dans un espace vide, assez grand pour le tableau retourné.",
            "La zone d'arrivée ne doit pas chevaucher le tableau copié : collez à côté ou en dessous, puis supprimez l'original.",
            "Dans un tableau Excel (créé avec Ctrl + T), Microsoft indique que Transposer n'est pas disponible : convertissez-le d'abord en plage, ou utilisez la fonction TRANSPOSE.",
            "Le résultat collé n'est pas lié à l'original : une correction faite d'un côté n'apparaît pas de l'autre. Pour garder le lien, préférez =TRANSPOSE.",
            "Les largeurs de colonnes ne suivent pas : ajustez-les après le collage.",
        ],
    },
    {
        "slug": "substitue-remplacer-texte",
        "titre": "Remplacer un caractère dans toute une colonne Excel : la fonction SUBSTITUE",
        "court": "Remplacer un caractère avec SUBSTITUE",
        "description": "=SUBSTITUE(A2;\"-\";\" \") remplace chaque tiret de A2 par un espace. Syntaxe, exemples "
                       "(point en virgule, espaces, parenthèses), différence avec REMPLACER et pièges.",
        "bref": "=SUBSTITUE(A2;\"-\";\" \") renvoie le texte de A2 où chaque tiret est remplacé par un espace. "
                "La fonction prend trois arguments : le texte, ce qu'il faut remplacer, et par quoi. Un quatrième, "
                "facultatif, indique quelle occurrence remplacer ; sans lui, elles le sont toutes.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-08",
        "etapes": [
            "Repérez la colonne à corriger, par exemple des références en colonne A écrites « AB-2026-01 ».",
            "Dans une colonne vide voisine, tapez =SUBSTITUE(A2;\"-\";\" \") puis validez avec <kbd>Entrée</kbd>.",
            "Recopiez la formule vers le bas pour traiter toute la colonne.",
            "Pour garder seulement le résultat, copiez-le, puis collez-le en « Valeurs » sur la colonne d'origine.",
            "Supprimez ensuite la colonne de formules.",
        ],
        "formules": [
            ("=SUBSTITUE(A2;\"-\";\" \")", "Remplace tous les tirets de A2 par un espace."),
            ("=SUBSTITUE(A2;\" \";\"\")", "Supprime tous les espaces : on remplace par « rien », deux guillemets collés."),
            ("=SUBSTITUE(A2;\"-\";\"/\";1)", "Ne remplace que le premier tiret, grâce au quatrième argument."),
            ("=CNUM(SUBSTITUE(A2;\".\";\",\"))", "Transforme « 12.5 » en nombre 12,5 : le point devient une virgule, puis CNUM convertit le texte en nombre."),
            ("=SUBSTITUE(SUBSTITUE(A2;\"(\";\"\");\")\";\"\")", "Deux remplacements à la suite : enlève les parenthèses ouvrantes et fermantes."),
            ("=NBCAR(A2)-NBCAR(SUBSTITUE(A2;\",\";\"\"))", "Compte les virgules de A2, en comparant la longueur du texte avec et sans elles."),
        ],
        "texte": "<p>Des références écrites avec des tirets au lieu d'espaces, des prix exportés avec un point à la "
                 "place de la virgule, des numéros de téléphone pleins de points : quand le même caractère est à "
                 "corriger dans des centaines de cellules, SUBSTITUE le fait par formule, sans toucher aux données "
                 "d'origine.</p>"
                 "<p><strong>La syntaxe.</strong> D'après Microsoft : SUBSTITUE(texte; ancien_texte; nouveau_texte; "
                 "[no_position]). <em>texte</em> est la cellule à traiter, <em>ancien_texte</em> ce qu'il faut "
                 "remplacer, <em>nouveau_texte</em> ce qu'on met à la place. Les textes tapés dans la formule "
                 "s'écrivent entre guillemets.</p>"
                 "<p><strong>Toutes les occurrences, ou une seule.</strong> Sans quatrième argument, chaque "
                 "occurrence est remplacée. Si vous indiquez un numéro, seule l'occurrence correspondante l'est : "
                 "Microsoft donne l'exemple =SUBSTITUE(A4;\"1\";\"2\";3), qui change uniquement le troisième « 1 » "
                 "du texte.</p>"
                 "<p><strong>Supprimer un caractère.</strong> Pour enlever au lieu de remplacer, donnez un texte "
                 "vide comme troisième argument : deux guillemets sans rien entre eux. =SUBSTITUE(A2;\".\";\"\") "
                 "retire tous les points d'un numéro de téléphone.</p>"
                 "<p><strong>Plusieurs remplacements.</strong> Une formule SUBSTITUE ne remplace qu'un texte à la "
                 "fois. Pour en traiter deux, placez une fonction dans l'autre : le résultat de la première sert "
                 "de texte de départ à la seconde, comme dans l'exemple des parenthèses ci-dessus.</p>"
                 "<p><strong>SUBSTITUE ou REMPLACER ?</strong> Microsoft distingue les deux : SUBSTITUE remplace "
                 "un texte précis, où qu'il se trouve ; REMPLACER remplace ce qui se trouve à un emplacement "
                 "précis (par exemple les trois premiers caractères), quel que soit le texte.</p>"
                 "<p><strong>Sans formule.</strong> Pour corriger directement les cellules, "
                 "<a href=\"/astuces/rechercher-remplacer-ctrl-h/\">Rechercher et remplacer (Ctrl + H)</a> fait le "
                 "même travail. La formule garde l'avantage quand les données d'origine doivent rester intactes, "
                 "ou quand de nouvelles lignes arrivent régulièrement. Pour les espaces en trop, voyez aussi "
                 "<a href=\"/astuces/supprespace-enlever-espaces/\">SUPPRESPACE</a>.</p>",
        "sheets": "<p>Google Sheets en français propose la même fonction, SUBSTITUE, avec les mêmes arguments dans "
                  "le même ordre ; l'aide de Google les nomme texte_à_rechercher, rechercher, remplacer_par et "
                  "numéro_occurrence. Les formules de cette page s'y emploient telles quelles, avec le "
                  "point-virgule. Google précise que la fonction renvoie du texte et conseille CNUM pour obtenir "
                  "un nombre.</p>",
        "pieges": [
            "Le résultat est toujours un texte, même s'il ressemble à un nombre : entourez la formule de CNUM pour pouvoir l'additionner.",
            "La fonction tient compte des majuscules et des minuscules : « ventes » ne remplace pas « Ventes ». Si rien ne change, vérifiez d'abord la casse.",
            "Elle remplace aussi à l'intérieur des mots : remplacer « an » modifie aussi « banane ». Testez sur quelques lignes avant de recopier.",
            "Un espace qui résiste est souvent un espace insécable, copié d'une page web : remplacez-le avec SUBSTITUE(A2;CAR(160);\" \").",
            "La formule ne modifie pas la cellule d'origine : collez le résultat en valeurs avant de supprimer la colonne de départ, sinon vous obtiendrez #REF!.",
            "N'oubliez pas les guillemets autour des textes tapés dans la formule, et le point-virgule entre les arguments.",
        ],
    },
    {
        "slug": "deplacer-colonne-maj-glisser",
        "titre": "Déplacer une colonne dans Excel sans rien écraser : Maj + glisser",
        "court": "Déplacer une colonne avec Maj + glisser",
        "description": "Sélectionnez la colonne, maintenez Maj, attrapez le bord de la sélection et faites-la glisser : "
                       "Excel l'insère à l'endroit du trait vert, sans remplacer les colonnes voisines. Étapes, "
                       "variante au clavier et pièges.",
        "bref": "Cliquez sur la lettre de la colonne pour la sélectionner. Maintenez la touche Maj, placez le pointeur "
                "sur le bord de la sélection, puis faites glisser jusqu'à l'endroit voulu : un trait indique où la "
                "colonne va s'insérer. Relâchez la souris, puis Maj. Les autres colonnes se décalent, rien n'est écrasé.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-07",
        "video": "deplacer-colonne-maj-glisser", "etapes_excel": True,
        "etapes": [
            "Cliquez sur la lettre de la colonne à déplacer, par exemple C : toute la colonne est sélectionnée.",
            "Maintenez la touche <kbd>Maj</kbd> enfoncée.",
            "Placez le pointeur sur le bord de la sélection, jusqu'à ce qu'il prenne la forme d'une flèche à quatre pointes (le pointeur de déplacement).",
            "Cliquez et faites glisser vers la gauche ou vers la droite, sans lâcher Maj : un trait épais montre entre quelles colonnes la vôtre va se placer.",
            "Relâchez d'abord le bouton de la souris, ensuite la touche Maj : la colonne s'insère à cet endroit et les autres se décalent.",
        ],
        "formules": [],
        "texte": "<p>Le prénom se retrouve trois colonnes après le nom, ou le total n'est pas à la fin du tableau : "
                 "il faut changer l'ordre des colonnes. Le couper-coller fonctionne, mais il oblige à insérer d'abord "
                 "une colonne vide, puis à supprimer l'ancienne. Avec la touche Maj, un seul geste suffit.</p>"
                 "<p><strong>Ce que fait la touche Maj.</strong> L'aide de Microsoft distingue deux gestes. Faire "
                 "glisser une colonne sans aucune touche la dépose <em>à la place</em> de la colonne d'arrivée, dont "
                 "le contenu est remplacé. La faire glisser en maintenant Maj la <em>coupe et l'insère</em> entre "
                 "deux colonnes : tout le reste se décale d'un cran.</p>"
                 "<p><strong>Où attraper la colonne.</strong> Pas sur sa lettre, mais sur le bord de la sélection : "
                 "approchez le pointeur du contour de la colonne sélectionnée jusqu'à voir la flèche à quatre "
                 "pointes. Si le pointeur reste une croix blanche, vous êtes encore à l'intérieur des cellules.</p>"
                 "<p><strong>L'ordre des gestes compte.</strong> Relâchez la souris avant la touche. Microsoft "
                 "précise que si l'on relâche la touche avant le bouton de la souris, c'est l'autre opération qui "
                 "s'applique : ici, un déplacement simple, qui remplace la colonne d'arrivée.</p>"
                 "<p><strong>Copier au lieu de déplacer.</strong> Toujours d'après Microsoft, maintenir "
                 "<kbd>Ctrl</kbd> pendant le glissement copie la colonne en remplaçant celle d'arrivée, et "
                 "<kbd>Maj</kbd> + <kbd>Ctrl</kbd> la copie en l'insérant entre deux colonnes.</p>"
                 "<p><strong>La même chose sans glisser.</strong> Sélectionnez la colonne, coupez-la avec "
                 "<kbd>Ctrl</kbd> + <kbd>X</kbd>, faites un clic droit sur la lettre de la colonne devant laquelle "
                 "elle doit arriver, puis choisissez « Insérer les cellules coupées ». Le résultat est identique, "
                 "et c'est plus sûr sur un pavé tactile ou dans un très grand tableau.</p>"
                 "<p><strong>Pour les lignes aussi.</strong> Le geste est le même avec une ligne : sélectionnez-la "
                 "en cliquant sur son numéro (ou avec "
                 "<a href=\"/astuces/selectionner-colonne-ctrl-espace/\">Maj + Espace</a>), puis Maj et glisser "
                 "vers le haut ou vers le bas.</p>"
                 "<p><strong>Et les formules ?</strong> Quand une colonne est déplacée, Excel ajuste en principe "
                 "les formules qui s'y réfèrent. Jetez tout de même un œil à vos totaux après l'opération ; en cas "
                 "de doute, <kbd>Ctrl</kbd> + <kbd>Z</kbd> annule le déplacement.</p>",
        "sheets": "<p>Dans Google Sheets, la touche Maj n'est pas nécessaire. Cliquez sur la lettre de la colonne "
                  "pour la sélectionner, puis cliquez de nouveau sur cette lettre et faites-la glisser : la colonne "
                  "s'insère à l'endroit où vous la relâchez, et les autres se décalent. Le menu Édition contient "
                  "aussi une commande Déplacer, qui décale la colonne sélectionnée d'un cran vers la gauche ou vers "
                  "la droite.</p>",
        "pieges": [
            "Sans Maj, la colonne déposée remplace celle d'arrivée. Excel affiche alors un avertissement : répondez Annuler si ce n'est pas ce que vous vouliez.",
            "Relâchez la souris avant la touche Maj, sinon le déplacement redevient un remplacement.",
            "Attrapez le bord de la sélection, pas la lettre de la colonne : cliquer de nouveau sur les lettres ne fait que changer la sélection.",
            "D'après Microsoft, on ne peut pas déplacer à la souris des colonnes qui ne se touchent pas : sélectionnez des colonnes voisines, ou déplacez-les une par une.",
            "Si le tableau contient des cellules fusionnées, Excel peut refuser le déplacement : annulez la fusion avant de recommencer.",
            "Une erreur de geste ? Ctrl + Z remet tout en place.",
        ],
    },
    {
        "slug": "supprespace-enlever-espaces",
        "titre": "Enlever les espaces en trop dans Excel : la fonction SUPPRESPACE",
        "court": "Enlever les espaces en trop avec SUPPRESPACE",
        "description": "=SUPPRESPACE(A2) supprime les espaces au début et à la fin d'un texte et ne laisse qu'un seul "
                       "espace entre les mots. Exemples, cas de l'espace insécable copié d'une page web, et pièges.",
        "bref": "=SUPPRESPACE(A2) renvoie le texte de A2 sans espace au début ni à la fin, et avec un seul espace "
                "entre les mots. « ··Camille···Martin· » devient « Camille Martin ». Si des espaces résistent, ce "
                "sont souvent des espaces insécables : utilisez =SUPPRESPACE(SUBSTITUE(A2;CAR(160);\" \")).",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-07",
        "etapes": [
            "Repérez la colonne à nettoyer, par exemple des noms en colonne A, copiés depuis un autre logiciel.",
            "Dans une colonne vide voisine, tapez =SUPPRESPACE(A2) puis validez avec <kbd>Entrée</kbd>.",
            "Recopiez la formule vers le bas pour traiter toute la colonne.",
            "Sélectionnez les résultats, copiez-les (<kbd>Ctrl</kbd> + <kbd>C</kbd>), puis collez-les sur la colonne d'origine avec un collage spécial « Valeurs » : le texte propre remplace l'ancien.",
            "Supprimez la colonne de formules, devenue inutile.",
        ],
        "formules": [
            ("=SUPPRESPACE(A2)", "Le texte de A2 sans espace au début ni à la fin, et un seul espace entre les mots."),
            ("=SUPPRESPACE(SUBSTITUE(A2;CAR(160);\" \"))", "Remplace d'abord les espaces insécables (code 160) par des espaces ordinaires, puis nettoie."),
            ("=SUPPRESPACE(EPURAGE(A2))", "Retire aussi les caractères non imprimables, par exemple après une importation."),
            ("=NBCAR(A2)-NBCAR(SUPPRESPACE(A2))", "Nombre d'espaces en trop dans A2 : 0 si la cellule est propre."),
            ("=RECHERCHEV(SUPPRESPACE(E2);A2:B50;2;FAUX)", "Recherche qui ignore les espaces en trop dans la valeur cherchée."),
            ("=SUBSTITUE(A2;\" \";\"\")", "Supprime tous les espaces, y compris entre les mots (utile pour un numéro de téléphone ou un IBAN)."),
        ],
        "texte": "<p>Deux cellules affichent « Martin », et pourtant Excel refuse de les considérer comme "
                 "identiques : la recherche renvoie #N/A, le doublon n'est pas détecté, le tri range mal la ligne. "
                 "Le coupable est très souvent un espace invisible, placé avant ou après le texte. Il arrive avec "
                 "les copier-coller depuis un site web, un courriel ou un logiciel de gestion.</p>"
                 "<p><strong>Ce que fait SUPPRESPACE.</strong> D'après Microsoft, la fonction supprime tous les "
                 "espaces d'un texte, à l'exception des espaces simples entre les mots. Sa syntaxe tient en un "
                 "argument : SUPPRESPACE(texte), où texte est une cellule ou un texte entre guillemets. Les espaces "
                 "du début et de la fin disparaissent, et les doubles ou triples espaces au milieu sont ramenés à "
                 "un seul.</p>"
                 "<p><strong>Vérifier qu'il y a bien un espace.</strong> Comparez les longueurs : "
                 "=NBCAR(A2)-NBCAR(SUPPRESPACE(A2)) renvoie le nombre d'espaces en trop. Si le résultat est 0 alors "
                 "que le problème persiste, il s'agit d'un autre caractère invisible.</p>"
                 "<p><strong>L'espace insécable, le piège classique.</strong> Microsoft précise que SUPPRESPACE ne "
                 "retire que l'espace ordinaire (code 32). Les textes venus de pages web contiennent souvent un "
                 "autre caractère, l'espace insécable (code 160), que la fonction laisse en place. La parade "
                 "consiste à le remplacer d'abord par un espace ordinaire avec SUBSTITUE : "
                 "=SUPPRESPACE(SUBSTITUE(A2;CAR(160);\" \")).</p>"
                 "<p><strong>Les caractères non imprimables.</strong> Après une importation, des caractères de "
                 "contrôle peuvent aussi se glisser dans les cellules. La fonction EPURAGE les retire ; Microsoft "
                 "recommande de combiner les deux : =SUPPRESPACE(EPURAGE(A2)).</p>"
                 "<p><strong>Dans une recherche.</strong> Si c'est la valeur cherchée qui contient l'espace, "
                 "nettoyez-la directement dans la formule : =RECHERCHEV(SUPPRESPACE(E2);A2:B50;2;FAUX). Si ce sont "
                 "les données du tableau, mieux vaut les nettoyer une fois pour toutes, comme dans les étapes "
                 "ci-dessus. Voyez aussi "
                 "<a href=\"/astuces/recherchev/\">pourquoi RECHERCHEV renvoie #N/A</a>.</p>"
                 "<p><strong>Sans formule.</strong> Pour supprimer tous les espaces d'une colonne, y compris entre "
                 "les mots, <a href=\"/astuces/rechercher-remplacer-ctrl-h/\">Rechercher et remplacer (Ctrl + H)</a> "
                 "suffit : tapez un espace dans « Rechercher », ne mettez rien dans « Remplacer par ». À réserver "
                 "aux numéros et aux codes, car les prénoms composés et les adresses y perdraient leurs espaces "
                 "utiles.</p>",
        "sheets": "<p>Google Sheets en français propose la même fonction, SUPPRESPACE, avec la même écriture : "
                  "=SUPPRESPACE(A2). Les formules de cette page s'y emploient telles quelles, avec le "
                  "point-virgule. Sheets dispose aussi d'une commande sans formule : sélectionnez la plage, puis "
                  "ouvrez le menu Données, « Nettoyage des données », « Supprimer les espaces ». Selon votre "
                  "version, le libellé peut différer légèrement ; la fonction, elle, marche dans tous les cas.</p>",
        "pieges": [
            "SUPPRESPACE ne retire pas l'espace insécable (code 160), fréquent dans les textes copiés du web : ajoutez SUBSTITUE(A2;CAR(160);\" \").",
            "Le résultat est toujours un texte. Sur un nombre, il ne s'additionne plus : entourez la formule de CNUM pour retrouver un nombre.",
            "La fonction garde un espace entre les mots : pour les supprimer tous, utilisez SUBSTITUE(A2;\" \";\"\").",
            "La formule ne modifie pas la cellule d'origine : collez le résultat en valeurs par-dessus avant de supprimer la colonne de formules, sinon vous obtiendrez #REF!.",
            "En français, les milliers s'écrivent avec une espace (1 250) : un nombre importé sous cette forme peut être un texte. =CNUM(SUBSTITUE(SUBSTITUE(A2;CAR(160);\"\");\" \";\"\")) le convertit.",
            "Après nettoyage, relancez la suppression des doublons : des lignes qui semblaient différentes peuvent devenir identiques.",
        ],
    },
    {
        "slug": "jours-ouvres-poignee-recopie",
        "titre": "Remplir une colonne de dates sans les week-ends, ou mois par mois, avec la poignée de recopie",
        "court": "Des dates sans week-end avec la poignée de recopie",
        "description": "Tapez une date, tirez la poignée de recopie, puis cliquez sur le petit bouton d'options : "
                       "« Incrémenter les jours ouvrés » saute les samedis et dimanches, « Incrémenter les mois » "
                       "donne la même date chaque mois.",
        "bref": "Tapez une date, tirez la poignée de recopie vers le bas, puis cliquez sur le petit bouton qui "
                "apparaît sous la dernière cellule. Choisissez « Incrémenter les jours ouvrés » pour sauter les "
                "samedis et dimanches, ou « Incrémenter les mois » pour obtenir la même date chaque mois. Selon la "
                "version d'Excel, ces commandes s'appellent « Remplir les jours de la semaine » et « Remplir les mois ».",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-06",
        "video": "jours-ouvres-poignee-recopie", "etapes_excel": True,
        "etapes": [
            "Tapez la première date dans une cellule, par exemple 04/12/2026, puis validez avec <kbd>Entrée</kbd>.",
            "Cliquez de nouveau sur cette cellule, placez le pointeur sur le petit carré de son angle inférieur droit (la poignée de recopie) : il devient une fine croix noire.",
            "Maintenez le clic et tirez vers le bas jusqu'à la dernière cellule à remplir, puis relâchez. Excel écrit une date par jour, samedis et dimanches compris.",
            "Un petit bouton apparaît juste sous la dernière cellule remplie : cliquez dessus.",
            "Choisissez « Incrémenter les jours ouvrés » (ou « Remplir les jours de la semaine », selon la version) : les samedis et dimanches disparaissent de la liste.",
            "Dans le même menu, « Incrémenter les mois » donne la même date chaque mois (04/12, 04/01, 04/02…) et « Incrémenter les années » la même date chaque année.",
        ],
        "formules": [],
        "texte": "<p>Un planning de permanences, un suivi de chantier, une liste d'échéances : on a souvent besoin "
                 "d'une colonne de dates qui ne contient que les jours travaillés, ou une seule date par mois. "
                 "Inutile de les taper une à une, ni de supprimer les week-ends à la main : la "
                 "<a href=\"/astuces/suite-jours-poignee-recopie/\">poignée de recopie</a> sait le faire, à condition "
                 "de cliquer sur le petit bouton qu'elle affiche à la fin.</p>"
                 "<p><strong>Le bouton d'options.</strong> Dès que vous relâchez la souris, Excel affiche un petit "
                 "bouton carré à côté de la dernière cellule remplie. Il est souvent appelé « Options de recopie "
                 "incrémentée ». Son menu propose plusieurs façons de remplir les cellules que vous venez de "
                 "parcourir : vous pouvez changer d'avis autant de fois que vous voulez tant que le bouton est "
                 "visible.</p>"
                 "<p><strong>Deux jeux de libellés.</strong> Les versions françaises d'Excel affichent "
                 "habituellement « Incrémenter les jours ouvrés », « Incrémenter les mois » et « Incrémenter les "
                 "années ». L'aide en ligne actuelle de Microsoft nomme les mêmes commandes « Remplir les jours de "
                 "la semaine », « Remplir les mois » et « Remplir les années ». Les deux désignent la même chose : "
                 "fiez-vous à ce que votre écran affiche.</p>"
                 "<p><strong>Jours ouvrés : du lundi au vendredi.</strong> D'après Microsoft, cette option écrit "
                 "les jours suivants en omettant le samedi et le dimanche. Elle ne connaît pas les jours fériés : "
                 "le 25 décembre ou le 1er mai resteront dans la liste s'ils tombent en semaine.</p>"
                 "<p><strong>Mois et années.</strong> « Incrémenter les mois » garde le même numéro de jour et "
                 "avance d'un mois à chaque ligne : pratique pour des loyers, des abonnements ou des échéances de "
                 "prêt. « Incrémenter les années » fait de même d'année en année.</p>"
                 "<p><strong>Voir le jour de la semaine.</strong> Pour vérifier d'un coup d'œil que les week-ends "
                 "ont bien disparu, affichez le jour devant la date : ouvrez "
                 "<a href=\"/astuces/format-de-cellule-ctrl-1/\">Format de cellule</a>, catégorie Personnalisée, et "
                 "saisissez le type jjj jj/mm. Le 04/12/2026 s'affiche alors « ven. 04/12 », sans que la date "
                 "contenue dans la cellule change.</p>"
                 "<p><strong>Autre chemin.</strong> Dans l'onglet Accueil, le bouton Remplissage (groupe Édition) "
                 "puis Série ouvre une boîte où l'on choisit une unité de temps, dont le jour ouvré et le mois. "
                 "Utile pour une longue série dont on connaît la date de fin.</p>",
        "sheets": "<p>Google Sheets n'affiche pas ce bouton d'options après la recopie. Pour une date par mois, "
                  "tapez les deux premières dates (04/12/2026 et 04/01/2027) dans deux cellules voisines, "
                  "sélectionnez-les, puis tirez le petit carré bleu : Sheets prolonge en principe la série, mais "
                  "vérifiez les premières lignes. La formule =MOIS.DECALER(A2;1), recopiée vers le bas, donne le "
                  "même résultat à coup sûr. Pour sauter les week-ends, utilisez la fonction des jours ouvrés, "
                  "nommée SERIE.JOUR.OUVRE dans Excel en français : en A3, =SERIE.JOUR.OUVRE(A2;1) renvoie le jour "
                  "ouvré qui suit la date de A2. Si Sheets ne reconnaît pas ce nom, saisissez son nom anglais, "
                  "=WORKDAY(A2;1). Pensez à mettre les cellules au format Date.</p>",
        "pieges": [
            "Le bouton d'options disparaît dès que vous saisissez autre chose : si vous l'avez manqué, tirez de nouveau la poignée.",
            "Si le bouton n'apparaît jamais, il est peut-être désactivé : regardez dans les options d'Excel (Fichier, Options, Options avancées), ou passez par l'onglet Accueil, Remplissage, Série.",
            "Les jours fériés ne sont pas retirés : seuls les samedis et dimanches le sont.",
            "Si la même date est recopiée partout, ou si le menu ne propose pas les options de date, Excel considère votre saisie comme du texte (elle est souvent alignée à gauche) : retapez-la sous la forme 04/12/2026.",
            "En partant d'un 31, « Incrémenter les mois » ne peut pas écrire de 31 dans les mois plus courts : contrôlez les dates obtenues.",
            "Tirer la poignée écrase le contenu des cellules d'arrivée : vérifiez qu'elles sont vides avant de relâcher.",
        ],
    },
    {
        "slug": "extraire-texte-gauche-droite-stxt",
        "titre": "Extraire une partie d'un texte dans Excel : GAUCHE, DROITE et STXT",
        "court": "Extraire une partie d'un texte : GAUCHE, DROITE, STXT",
        "description": "=GAUCHE(A2;2) renvoie les 2 premiers caractères d'une cellule, =DROITE(A2;4) les 4 derniers "
                       "et =STXT(A2;4;4) quatre caractères à partir du quatrième. Syntaxe, exemples et pièges.",
        "bref": "=GAUCHE(A2;2) renvoie les deux premiers caractères de A2, =DROITE(A2;4) les quatre derniers, et "
                "=STXT(A2;4;4) quatre caractères en partant du quatrième. Avec FR-2026-0417 en A2, vous obtenez "
                "FR, 0417 et 2026.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-06",
        "etapes": [
            "Repérez la colonne qui contient les textes à découper, par exemple des références du type FR-2026-0417 en colonne A.",
            "Pour le début du texte, tapez dans une colonne voisine =GAUCHE(A2;2) : le 2 est le nombre de caractères à garder. Résultat : FR.",
            "Pour la fin du texte, tapez =DROITE(A2;4). Résultat : 0417.",
            "Pour le milieu, tapez =STXT(A2;4;4) : le premier 4 est la position du premier caractère à prendre, le second le nombre de caractères. Résultat : 2026.",
            "Validez avec <kbd>Entrée</kbd>, puis recopiez les formules vers le bas pour traiter toute la colonne.",
        ],
        "formules": [
            ("=GAUCHE(A2;2)", "Les 2 premiers caractères de A2."),
            ("=DROITE(A2;4)", "Les 4 derniers caractères de A2."),
            ("=STXT(A2;4;4)", "4 caractères de A2, à partir du 4e."),
            ("=GAUCHE(A2;CHERCHE(\" \";A2)-1)", "Tout ce qui précède le premier espace : le prénom dans « Camille Martin »."),
            ("=DROITE(A2;NBCAR(A2)-CHERCHE(\" \";A2))", "Tout ce qui suit le premier espace : le nom dans « Camille Martin »."),
            ("=CNUM(DROITE(A2;4))", "Les 4 derniers caractères, convertis en nombre (417 au lieu du texte 0417)."),
        ],
        "texte": "<p>Une référence produit, un numéro de dossier, un code postal dont on ne veut que le "
                 "département : il arrive souvent qu'une seule partie d'une cellule soit utile. Trois fonctions "
                 "découpent un texte selon l'endroit où se trouve le morceau voulu : au début, à la fin ou au "
                 "milieu.</p>"
                 "<p><strong>GAUCHE : le début.</strong> Syntaxe donnée par Microsoft : GAUCHE(texte; [no_car]). "
                 "Le second argument est le nombre de caractères à extraire. Il est facultatif : sans lui, GAUCHE "
                 "renvoie un seul caractère. S'il dépasse la longueur du texte, la fonction renvoie le texte "
                 "entier, sans erreur.</p>"
                 "<p><strong>DROITE : la fin.</strong> Même écriture, DROITE(texte; [no_car]), mais les caractères "
                 "sont comptés à partir de la fin. =DROITE(A2;4) renvoie les quatre derniers.</p>"
                 "<p><strong>STXT : le milieu.</strong> Syntaxe : STXT(texte; no_départ; no_car). no_départ est la "
                 "position du premier caractère à extraire (1 pour le tout premier), no_car le nombre de "
                 "caractères voulus. Dans FR-2026-0417, l'année commence au 4e caractère, car le tiret compte "
                 "pour un : =STXT(A2;4;4) renvoie 2026. Si no_départ dépasse la longueur du texte, STXT renvoie "
                 "un texte vide ; s'il est inférieur à 1, l'erreur #VALEUR!.</p>"
                 "<p><strong>Quand la longueur varie.</strong> Un prénom n'a pas toujours le même nombre de "
                 "lettres. On demande alors à CHERCHE de trouver la position de l'espace : "
                 "=GAUCHE(A2;CHERCHE(\" \";A2)-1) garde tout ce qui précède. Pour le nom, NBCAR donne la longueur "
                 "totale, dont on retire la position de l'espace : =DROITE(A2;NBCAR(A2)-CHERCHE(\" \";A2)). "
                 "Microsoft décrit cette méthode dans sa page sur le fractionnement d'un texte avec des "
                 "fonctions.</p>"
                 "<p><strong>Le résultat est du texte.</strong> Même s'il ne contient que des chiffres, le morceau "
                 "extrait est un texte : il s'aligne à gauche et une somme l'ignore. Pour en faire un nombre, "
                 "entourez la formule de CNUM, ou multipliez-la par 1.</p>"
                 "<p><strong>Plus rapide dans certains cas.</strong> Si le découpage suit un modèle simple, le "
                 "<a href=\"/astuces/remplissage-instantane-ctrl-e/\">remplissage instantané (Ctrl + E)</a> le "
                 "fait sans formule. L'avantage des fonctions : le résultat se met à jour si le texte d'origine "
                 "change. Pour l'opération inverse, voyez "
                 "<a href=\"/astuces/reunir-deux-cellules-concatener/\">réunir deux cellules</a>.</p>",
        "sheets": "<p>Google Sheets en français propose les trois mêmes fonctions, GAUCHE, DROITE et STXT, avec le "
                  "point-virgule comme séparateur. L'aide de Google écrit GAUCHE(chaîne; [nombre_de_caractères]) "
                  "et précise que le nombre de caractères vaut 1 par défaut. Les formules de cette page s'y "
                  "emploient telles quelles. Sheets dispose aussi de SPLIT, qui coupe un texte à chaque "
                  "séparateur : =SPLIT(A2;\"-\") répartit FR, 2026 et 0417 dans trois cellules.</p>",
        "pieges": [
            "Les espaces et les tirets comptent comme des caractères : comptez-les pour trouver la bonne position.",
            "Le résultat est un texte, même s'il ressemble à un nombre : 0417 garde son zéro, mais ne s'additionne pas. Utilisez CNUM pour le convertir.",
            "Sur une date, ces fonctions travaillent sur le numéro interne de la date et non sur ce qui est affiché : pour extraire le jour, le mois ou l'année, utilisez JOUR, MOIS et ANNEE.",
            "Un espace invisible au début de la cellule décale tout : nettoyez d'abord le texte avec SUPPRESPACE.",
            "CHERCHE renvoie #VALEUR! si le caractère cherché est absent (un nom sans espace, par exemple) : entourez la formule de SIERREUR pour afficher autre chose.",
            "Si vous supprimez la colonne d'origine, les formules affichent #REF! : copiez d'abord les résultats, puis collez-les en valeurs.",
        ],
    },
    {
        "slug": "format-de-cellule-ctrl-1",
        "titre": "Ouvrir la boîte Format de cellule au clavier : Ctrl + 1 (Ctrl + Maj + 1 sur un clavier français)",
        "court": "Ouvrir Format de cellule avec Ctrl + Maj + 1",
        "description": "Sélectionnez des cellules et appuyez sur Ctrl + Maj + 1 (le 1 du haut d'un clavier français) : "
                       "la boîte Format de cellule s'ouvre, avec tous les formats de nombre, de date, de police et "
                       "de bordure. Exemple, autres accès et pièges.",
        "bref": "Sélectionnez les cellules, puis appuyez sur Ctrl + 1, le 1 de la rangée du haut. Sur un clavier "
                "français, ce chiffre s'obtient avec Maj : le raccourci devient Ctrl + Maj + 1. La boîte « Format de "
                "cellule » s'ouvre : choisissez par exemple la catégorie Date et un modèle en toutes lettres, puis OK.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-05",
        "video": "format-de-cellule-ctrl-1", "etapes_excel": True,
        "etapes": [
            "Sélectionnez les cellules à présenter autrement, par exemple une colonne de dates saisies sous la forme 05/12/2026.",
            "Appuyez sur <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>1</kbd> : maintenez Ctrl et Maj, puis appuyez sur la touche <kbd>&amp;</kbd> / <kbd>1</kbd> de la rangée du haut (pas le 1 du pavé numérique).",
            "La boîte « Format de cellule » s'ouvre sur l'onglet Nombre. À gauche, choisissez une catégorie : Nombre, Monétaire, Date, Heure, Pourcentage, Texte, etc.",
            "À droite, choisissez le modèle voulu. Pour une date, le modèle « mercredi 14 mars 2012 » l'écrit en toutes lettres. La zone Exemple montre le résultat avec votre propre cellule.",
            "Cliquez sur OK (ou appuyez sur <kbd>Entrée</kbd>) : 05/12/2026 s'affiche samedi 5 décembre 2026.",
        ],
        "formules": [],
        "texte": "<p>Les boutons de l'onglet Accueil couvrent les formats les plus courants, mais pas tous. Tous les "
                 "réglages d'apparence d'une cellule sont réunis dans une seule boîte de dialogue, « Format de "
                 "cellule », et un raccourci l'ouvre directement. L'aide de Microsoft l'indique sous la forme "
                 "<kbd>Ctrl</kbd> + <kbd>1</kbd>.</p>"
                 "<p><strong>Sur un clavier français : avec Maj.</strong> L'aide de Microsoft est rédigée pour le "
                 "clavier américain et prévient que les touches des autres dispositions peuvent ne pas correspondre "
                 "exactement. Sur un clavier français (AZERTY), les chiffres de la rangée du haut s'obtiennent avec "
                 "Maj : les aide-mémoire français indiquent donc <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>1</kbd>. "
                 "Le 1 du pavé numérique, lui, n'ouvre pas la boîte.</p>"
                 "<p><strong>Ce que contient la boîte.</strong> Six onglets : Nombre (formats de nombre, de date, "
                 "d'heure, de pourcentage), Alignement (dont le "
                 "<a href=\"/astuces/retour-a-la-ligne-dans-une-cellule/\">renvoi à la ligne automatique</a>), "
                 "Police, Bordure, Remplissage (la couleur de fond) et Protection.</p>"
                 "<p><strong>Le format ne change pas la valeur.</strong> Après le passage au modèle en toutes "
                 "lettres, la cellule contient toujours la même date : la barre de formule affiche encore "
                 "05/12/2026. Vos calculs (un "
                 "<a href=\"/astuces/nombre-de-jours-entre-deux-dates/\">nombre de jours entre deux dates</a>, par "
                 "exemple) continuent donc de fonctionner.</p>"
                 "<p><strong>Si le raccourci ne répond pas.</strong> Faites un clic droit sur la sélection, puis "
                 "« Format de cellule ». Autre accès : dans l'onglet Accueil, la petite flèche placée dans le coin "
                 "inférieur droit du groupe Nombre. Microsoft indique aussi <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + "
                 "<kbd>F</kbd>, qui ouvre la même boîte pour mettre en forme la police.</p>"
                 "<p><strong>Pour aller plus vite sur les formats courants.</strong> Le pourcentage et l'euro ont "
                 "leur propre raccourci : voyez "
                 "<a href=\"/astuces/format-pourcentage-raccourci/\">mettre en pourcentage avec Ctrl + Maj + %</a>.</p>"
                 "<p><strong>Sur Mac.</strong> L'aide de Microsoft indique <kbd>⌘</kbd> + <kbd>1</kbd> ; selon le "
                 "clavier, le plus sûr reste le clic droit, puis « Format de cellule ».</p>",
        "sheets": "<p>Google Sheets n'a pas de boîte unique équivalente. Les formats de nombre et de date se "
                  "trouvent dans le menu Format, Nombre : vous y choisissez Nombre, Pourcentage, Devise, Date, etc. "
                  "Tout en bas du même menu, « Date et heure personnalisées » permet de composer une date en toutes "
                  "lettres (jour de la semaine, jour, mois en entier, année). La police, les bordures et la couleur "
                  "de fond se règlent avec les boutons de la barre d'outils.</p>",
        "pieges": [
            "Le 1 du pavé numérique n'ouvre pas la boîte : utilisez la touche 1 de la rangée du haut, celle qui porte aussi le signe &.",
            "Sur un clavier français, n'oubliez pas Maj. Si rien ne se passe, passez par le clic droit, puis « Format de cellule ».",
            "Si la cellule est en cours de modification (le curseur clignote dedans), la boîte ne propose que l'onglet Police : validez d'abord avec Entrée, puis sélectionnez la cellule.",
            "Une colonne qui affiche #### après le changement de format est simplement trop étroite pour la date en toutes lettres : élargissez-la d'un double-clic sur le bord droit de son en-tête.",
            "Si la « date » ne change pas d'aspect, c'est qu'Excel la considère comme du texte (elle est souvent alignée à gauche) : le format ne s'applique qu'aux vraies dates.",
            "Le format change l'affichage, pas le contenu : pour obtenir réellement le texte « samedi 5 décembre 2026 » dans une cellule, il faut une formule comme =TEXTE(B2;\"jjjj j mmmm aaaa\").",
        ],
    },
    {
        "slug": "index-equiv",
        "titre": "INDEX et EQUIV dans Excel : retrouver une valeur dans un tableau, même à gauche",
        "court": "Rechercher avec INDEX et EQUIV",
        "description": "=INDEX(A2:A6;EQUIV(E2;B2:B6;0)) retrouve une valeur dans un tableau, y compris à gauche de "
                       "la colonne de recherche, ce que RECHERCHEV ne sait pas faire. Syntaxe, exemples et pièges.",
        "bref": "EQUIV trouve la position d'une valeur dans une colonne, INDEX renvoie la cellule située à cette "
                "position dans une autre colonne. Ensemble : =INDEX(A2:A6;EQUIV(E2;B2:B6;0)) cherche le contenu de "
                "E2 dans B2:B6 et renvoie la valeur de la même ligne dans A2:A6. Le 0 final demande une "
                "correspondance exacte.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-12-05",
        "etapes": [
            "Repérez deux colonnes : celle où chercher (par exemple les noms de produits, en B2:B6) et celle qui contient la réponse (par exemple les références, en A2:A6).",
            "Dans une cellule libre, tapez la valeur à chercher, par exemple le nom d'un produit en E2.",
            "Dans la cellule du résultat, commencez par la colonne de la réponse : =INDEX(A2:A6;",
            "Ajoutez la recherche de la position : EQUIV(E2;B2:B6;0) puis fermez la parenthèse d'INDEX. La formule complète est =INDEX(A2:A6;EQUIV(E2;B2:B6;0)).",
            "Validez avec <kbd>Entrée</kbd>. Changez le nom en E2 : la référence affichée suit.",
        ],
        "formules": [
            ("=EQUIV(E2;B2:B6;0)", "Position de la valeur de E2 dans B2:B6 : 3 si elle se trouve sur la 3e ligne de la plage."),
            ("=INDEX(A2:A6;3)", "Contenu de la 3e cellule de A2:A6, c'est-à-dire A4."),
            ("=INDEX(A2:A6;EQUIV(E2;B2:B6;0))", "Les deux réunies : la valeur de la colonne A située sur la ligne où B contient E2."),
            ("=INDEX(B2:D6;EQUIV(G1;A2:A6;0);EQUIV(G2;B1:D1;0))", "Recherche croisée : la ligne trouvée dans A2:A6 et la colonne trouvée dans B1:D1."),
            ("=SIERREUR(INDEX(A2:A6;EQUIV(E2;B2:B6;0));\"Introuvable\")", "Affiche « Introuvable » au lieu de #N/A si la valeur n'existe pas."),
        ],
        "texte": "<p><a href=\"/astuces/recherchev/\">RECHERCHEV</a> a une limite connue : elle cherche dans la "
                 "première colonne d'un tableau et ne renvoie que ce qui se trouve à sa droite. Si la réponse est "
                 "à gauche, elle ne peut rien. Le duo INDEX et EQUIV n'a pas cette contrainte : la colonne où l'on "
                 "cherche et celle qui contient la réponse sont indiquées séparément, dans n'importe quel "
                 "ordre.</p>"
                 "<p><strong>EQUIV donne une position.</strong> Sa syntaxe, d'après l'aide de Microsoft : "
                 "EQUIV(valeur_cherchée; matrice_recherche; [type]). Elle ne renvoie pas la valeur trouvée, mais "
                 "son rang dans la plage : 1 pour la première cellule, 2 pour la deuxième, etc. Le troisième "
                 "argument compte beaucoup : 0 demande une correspondance exacte, dans une liste qui peut être "
                 "dans n'importe quel ordre.</p>"
                 "<p><strong>INDEX donne le contenu d'une position.</strong> Sa syntaxe : INDEX(matrice; no_lig; "
                 "[no_col]). =INDEX(A2:A6;3) renvoie la troisième cellule de A2:A6. Sur une plage de plusieurs "
                 "colonnes, on ajoute le numéro de colonne : =INDEX(A2:C6;3;2) renvoie la cellule de la 3e ligne "
                 "et de la 2e colonne de la plage, soit B4.</p>"
                 "<p><strong>Ensemble.</strong> On place EQUIV à l'endroit où INDEX attend un numéro de ligne. "
                 "EQUIV trouve la ligne, INDEX va y lire la réponse. Les deux plages doivent commencer et finir "
                 "sur les mêmes lignes (A2:A6 et B2:B6), sinon le résultat est décalé.</p>"
                 "<p><strong>Autre avantage : la formule résiste aux colonnes insérées.</strong> RECHERCHEV désigne "
                 "la colonne du résultat par un numéro écrit en dur (2, 3, 4), qui devient faux si l'on insère une "
                 "colonne dans le tableau. INDEX désigne une plage, qu'Excel ajuste tout seul.</p>"
                 "<p><strong>Et RECHERCHEX ?</strong> Dans Excel 2021, Microsoft 365 et Google Sheets, "
                 "<a href=\"/astuces/recherchex-remplacer-recherchev/\">RECHERCHEX</a> fait la même chose en une "
                 "seule fonction, plus simple à lire. INDEX et EQUIV restent utiles dans les versions plus "
                 "anciennes d'Excel, pour comprendre un classeur qui les utilise déjà, et pour la recherche "
                 "croisée ligne et colonne.</p>"
                 "<p><strong>Si la formule renvoie #N/A.</strong> EQUIV n'a pas trouvé la valeur. Les causes "
                 "citées par Microsoft : des espaces ou des caractères invisibles dans les cellules, un nombre "
                 "stocké comme texte d'un côté et pas de l'autre, ou un type de recherche qui ne correspond pas au "
                 "tri des données. Voyez aussi "
                 "<a href=\"/astuces/comprendre-les-erreurs-excel/\">comprendre les erreurs d'Excel</a> et "
                 "<a href=\"/astuces/sierreur/\">SIERREUR</a>.</p>",
        "sheets": "<p>Dans Google Sheets en français, les deux fonctions portent les mêmes noms, INDEX et EQUIV, et "
                  "s'emploient de la même façon : =INDEX(A2:A6;EQUIV(E2;B2:B6;0)). RECHERCHEX y est également "
                  "disponible.</p>",
        "pieges": [
            "N'oubliez pas le 0 à la fin d'EQUIV. Sans lui, EQUIV fait une recherche approchée qui suppose une liste triée par ordre croissant, et peut renvoyer une mauvaise ligne sans afficher d'erreur.",
            "Les deux plages doivent avoir la même hauteur et commencer sur la même ligne : A2:A6 avec B2:B6, pas A1:A6 avec B2:B6.",
            "Si les données s'allongent, la plage A2:A6 ne suit pas : prévoyez une plage plus longue, des colonnes entières (A:A et B:B), ou mettez la liste sous forme de tableau.",
            "EQUIV ne distingue pas les majuscules des minuscules : « lampe » et « LAMPE » sont la même valeur.",
            "Si la valeur existe plusieurs fois, EQUIV s'arrête à la première trouvée.",
            "#REF! signifie que le numéro de ligne ou de colonne donné à INDEX sort de la plage : vérifiez que les plages d'INDEX et d'EQUIV se correspondent.",
        ],
    },
    {
        "slug": "format-pourcentage-raccourci",
        "titre": "Mettre des nombres en pourcentage avec Ctrl + Maj + % (et en euros avec Ctrl + M)",
        "court": "Mettre en pourcentage avec Ctrl + Maj + %",
        "description": "Sélectionnez les cellules et appuyez sur Ctrl + Maj + % : 0,2 s'affiche 20 %. Dans Excel sur "
                       "un clavier français, Ctrl + M donne le format monétaire. Équivalents Google Sheets et pièges.",
        "bref": "Sélectionnez les cellules, puis appuyez sur Ctrl + Maj + % : 0,2 s'affiche 20 %, sans rien retaper. "
                "Pour afficher des montants en euros dans Excel sur un clavier français, le raccourci est Ctrl + M. "
                "Dans Google Sheets, l'aide de Google indique Ctrl + Maj + 5 pour le pourcentage et Ctrl + Maj + 4 "
                "pour la devise.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-04",
        "video": "format-pourcentage-raccourci", "etapes_excel": True,
        "etapes": [
            "Sélectionnez les cellules qui contiennent les nombres à présenter en pourcentage, par exemple des remises saisies sous la forme 0,2 ou 0,15.",
            "Appuyez sur <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>%</kbd> (la touche <kbd>ù</kbd> du clavier français, qui porte aussi le signe %).",
            "Les nombres s'affichent en pourcentage, sans décimale : 0,2 devient 20 %, 0,15 devient 15 %. La valeur de la cellule ne change pas, seule sa présentation change.",
            "Pour des montants, sélectionnez les cellules et appuyez sur <kbd>Ctrl</kbd> + <kbd>M</kbd> : 80 s'affiche 80,00 €.",
            "Besoin d'une décimale de plus ou de moins ? Dans l'onglet Accueil, groupe Nombre, utilisez les boutons « Ajouter une décimale » et « Réduire les décimales ».",
        ],
        "formules": [],
        "texte": "<p>Un taux ou une remise se saisit souvent sous forme décimale : 0,2 pour 20 %. Le calcul est "
                 "juste, mais le tableau est difficile à lire. Inutile de retaper les valeurs ou de chercher le "
                 "bon bouton : le raccourci <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>%</kbd> applique le format "
                 "Pourcentage à toutes les cellules sélectionnées. C'est l'équivalent au clavier du bouton "
                 "« Style de pourcentage » (%) de l'onglet Accueil, groupe Nombre.</p>"
                 "<p><strong>Le format ne change pas la valeur.</strong> La cellule contient toujours 0,2 ; Excel "
                 "l'affiche simplement multipliée par 100 et suivie du signe %. Vos formules continuent donc de "
                 "fonctionner : =B2*C2 calcule bien 20 % du prix. Pour les calculs eux-mêmes, voyez "
                 "<a href=\"/astuces/calculer-un-pourcentage/\">calculer un pourcentage</a> et "
                 "<a href=\"/astuces/pourcentage-augmentation-baisse/\">calculer une augmentation ou une baisse</a>.</p>"
                 "<p><strong>Attention aux nombres déjà saisis en « 20 ».</strong> Comme l'explique l'aide de "
                 "Microsoft, Excel multiplie par 100 les nombres déjà présents pour les convertir en pourcentages : "
                 "un 20 tapé tel quel s'affichera 2000 %. Deux solutions : saisir les taux sous forme décimale "
                 "(0,2), ou appliquer le format aux cellules vides avant de taper. Dans une cellule déjà au format "
                 "Pourcentage, taper 20 donne bien 20 %.</p>"
                 "<p><strong>Pour les euros : Ctrl + M.</strong> Dans Excel pour Windows en français, "
                 "<kbd>Ctrl</kbd> + <kbd>M</kbd> applique le format monétaire : deux décimales, séparateur de "
                 "milliers et symbole de la monnaie réglée dans Windows (80 devient 80,00 €, 1234,5 devient "
                 "1 234,50 €). L'aide de Microsoft, rédigée pour le clavier américain, indique Ctrl + Maj + $ ; "
                 "sur un clavier français, c'est Ctrl + M qui est habituellement indiqué.</p>"
                 "<p><strong>Sans raccourci.</strong> Tous ces formats se trouvent dans l'onglet Accueil, groupe "
                 "Nombre : la liste déroulante propose Standard, Nombre, Monétaire, Comptabilité, Pourcentage, "
                 "etc. Pour tous les réglages (nombre de décimales, affichage des nombres négatifs), "
                 "<kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>1</kbd> (le 1 du haut du clavier, pas celui du pavé "
                 "numérique) ouvre <a href=\"/astuces/format-de-cellule-ctrl-1/\">la boîte « Format de "
                 "cellule »</a>.</p>"
                 "<p><strong>Sur Mac.</strong> Les raccourcis diffèrent selon les versions et les claviers : le "
                 "plus sûr est de passer par les boutons de l'onglet Accueil, qui sont les mêmes.</p>",
        "sheets": "<p>Dans Google Sheets, l'aide de Google indique <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>5</kbd> "
                  "pour le format pourcentage et <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>4</kbd> pour le format "
                  "devise (les chiffres du haut du clavier). Si le raccourci ne répond pas sur votre clavier, "
                  "cliquez sur le bouton % de la barre d'outils, ou passez par le menu Format, Nombre, "
                  "Pourcentage. Sheets affiche en général deux décimales (20,00 %) : les boutons de la barre "
                  "d'outils placés à côté du % permettent d'en retirer ou d'en ajouter.</p>",
        "pieges": [
            "Un nombre saisi sous la forme 20 devient 2000 % : le format multiplie l'affichage par 100. Saisissez 0,2, ou appliquez le format avant de taper.",
            "Le raccourci du pourcentage n'affiche aucune décimale : 0,155 s'affiche 16 %, alors que la cellule contient toujours 0,155. Ajoutez une décimale pour voir 15,5 %.",
            "Le format change l'affichage, pas le nombre. Pour arrondir réellement une valeur, utilisez la fonction ARRONDI.",
            "Sur un clavier français, le signe % s'obtient avec Maj + ù : le raccourci revient donc à tenir Ctrl et Maj, puis à appuyer sur la touche ù.",
            "Ctrl + M est le raccourci d'Excel en français sous Windows. Dans Google Sheets, sur Mac ou avec un Excel dans une autre langue, il peut faire autre chose ou ne rien faire : utilisez alors le bouton du format monétaire.",
            "Si une cellule affiche #### après le changement de format, la colonne est simplement trop étroite pour le nombre : élargissez-la d'un double-clic sur le bord droit de son en-tête.",
        ],
    },
    {
        "slug": "comprendre-les-erreurs-excel",
        "titre": "Comprendre les erreurs d'Excel : #VALEUR!, #REF!, #NOM?, #DIV/0!, #N/A et les autres",
        "court": "Comprendre les erreurs #VALEUR!, #REF!, #NOM?, #DIV/0!, #N/A",
        "description": "Ce que veut dire chaque erreur d'Excel (#VALEUR!, #REF!, #NOM?, #DIV/0!, #N/A, #NOMBRE!, "
                       "#NUL!, ####), sa cause la plus fréquente et la façon de la corriger, avec des exemples.",
        "bref": "Chaque code d'erreur désigne un problème précis : #DIV/0! une division par zéro ou par une cellule "
                "vide, #N/A une valeur introuvable, #NOM? un nom de fonction mal écrit, #REF! une cellule "
                "supprimée, #VALEUR! du texte là où il faut un nombre. Quant à ####, ce n'est pas une erreur de "
                "calcul : la colonne est trop étroite.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-04",
        "etapes": [
            "Lisez le code affiché dans la cellule : il indique la famille du problème (voir la liste plus bas).",
            "Cliquez sur la cellule et regardez la formule dans la barre de formule, ou ouvrez-la avec <kbd>F2</kbd> : Excel colore chaque cellule utilisée par la formule.",
            "Cliquez sur le petit losange jaune à point d'exclamation qui apparaît à côté de la cellule : Excel y résume la cause et propose de l'aide.",
            "Si la formule est longue, ouvrez l'onglet Formules, groupe Audit de formules, puis « Évaluer la formule » : le calcul se déroule pas à pas et vous voyez à quel moment l'erreur apparaît.",
            "Corrigez la cause (une cellule vide, un texte à la place d'un nombre, un nom mal tapé). Ne masquez l'erreur qu'ensuite, et seulement si elle est normale.",
        ],
        "formules": [
            ("=A2/B2", "#DIV/0! si B2 est vide ou vaut 0."),
            ("=RECHERCHEV(E2;A:B;2;FAUX)", "#N/A si la valeur de E2 n'existe pas dans la colonne A."),
            ("=SOMM(A1:A5)", "#NOM? : le nom de la fonction est mal écrit (SOMME)."),
            ("=A2+B2", "#VALEUR! si l'une des deux cellules contient du texte, même un simple espace."),
            ("=SOMME(A1:A5 C1:C5)", "#NUL! : il manque le point-virgule entre les deux plages."),
            ("=10^400", "#NOMBRE! : le résultat est trop grand pour Excel."),
        ],
        "texte": "<p>Une erreur n'est pas une panne : c'est un message. Excel remplace le résultat par un code "
                 "commençant par # pour dire quel genre de problème il a rencontré. Voici ce que signifie chacun, "
                 "d'après l'aide de Microsoft, et comment réagir.</p>"
                 "<p><strong>#DIV/0! : division par zéro.</strong> La formule divise par 0 ou par une cellule "
                 "vide. C'est fréquent dans un tableau pas encore rempli. Complétez le diviseur ou prévoyez le cas "
                 "avec <a href=\"/astuces/fonction-si/\">SI</a> : =SI(B2=0;\"\";A2/B2).</p>"
                 "<p><strong>#N/A : valeur non disponible.</strong> Une fonction de recherche "
                 "(<a href=\"/astuces/recherchev/\">RECHERCHEV</a>, "
                 "<a href=\"/astuces/recherchex-remplacer-recherchev/\">RECHERCHEX</a>, EQUIV) n'a pas trouvé ce "
                 "qu'elle cherchait. Vérifiez l'orthographe, les espaces en trop et le format : un nombre stocké "
                 "comme texte n'est pas reconnu comme le même nombre.</p>"
                 "<p><strong>#NOM? : texte non reconnu.</strong> Excel ne reconnaît pas un mot de la formule. Le "
                 "plus souvent, le nom de la fonction est mal tapé (SOMM au lieu de SOMME) ou écrit en anglais "
                 "dans un Excel en français. Autres causes citées par Microsoft : un texte sans guillemets, ou "
                 "les deux-points oubliés dans une plage (A1A5 au lieu de A1:A5). Pour l'éviter, choisissez la "
                 "fonction dans la liste qu'Excel propose pendant la saisie.</p>"
                 "<p><strong>#REF! : référence non valide.</strong> La formule visait une cellule qui n'existe "
                 "plus, en général parce qu'une ligne, une colonne ou une feuille a été supprimée. Si cela vient "
                 "d'arriver, annulez avec <kbd>Ctrl</kbd> + <kbd>Z</kbd>. Sinon, il faut réécrire la référence "
                 "dans la formule.</p>"
                 "<p><strong>#VALEUR! : mauvais type de donnée.</strong> La formule attend un nombre et reçoit "
                 "du texte : =A2+B2 échoue si B2 contient « dix », un espace ou un nombre saisi comme texte. "
                 "Corrigez la cellule fautive, ou utilisez une fonction qui ignore le texte, comme SOMME "
                 "à la place d'une suite de +.</p>"
                 "<p><strong>#NOMBRE! : nombre impossible.</strong> Le résultat est trop grand ou trop petit pour "
                 "Excel, ou une fonction de calcul financier comme TRI ou TAUX ne trouve pas de résultat.</p>"
                 "<p><strong>#NUL! : plages qui ne se croisent pas.</strong> Rare. Un espace s'est glissé entre "
                 "deux plages à la place du point-virgule ou des deux-points.</p>"
                 "<p><strong>#### : colonne trop étroite.</strong> Le nombre ou la date ne tient pas dans la "
                 "colonne. <a href=\"/astuces/ajuster-largeur-colonne-double-clic/\">Élargissez-la d'un "
                 "double-clic</a>. Si les # restent, la cellule contient une date ou une heure négative.</p>"
                 "<p><strong>Faut-il masquer les erreurs ?</strong> Seulement celles qui sont normales, comme une "
                 "division en attente de données. <a href=\"/astuces/sierreur/\">SIERREUR</a> les remplace par un "
                 "texte ou une cellule vide, mais elle cache aussi les vraies fautes : corrigez d'abord, masquez "
                 "ensuite.</p>",
        "sheets": "<p>Google Sheets signale les mêmes familles de problèmes avec des codes très proches "
                  "(#DIV/0!, #N/A, #REF!, etc.). Le plus pratique : placez le pointeur de la souris sur la cellule "
                  "en erreur, repérée par un petit triangle rouge dans son coin. Une bulle explique la cause en "
                  "toutes lettres. SIERREUR y fonctionne de la même façon.</p>",
        "pieges": [
            "Une seule cellule en erreur suffit à faire échouer la somme ou la moyenne de toute la colonne : cherchez la première erreur, pas la dernière.",
            "Une cellule qui semble vide peut contenir un espace : c'est du texte, et elle provoque #VALEUR! dans une addition.",
            "#REF! ne se répare pas en recréant la colonne supprimée : la formule a perdu sa référence, il faut la réécrire (ou annuler tout de suite avec Ctrl + Z).",
            "Dans un Excel en français, les fonctions s'écrivent en français et les arguments se séparent par un point-virgule : =SUM(A1,A5) renvoie #NOM? ou un message d'erreur.",
            "#### n'est pas une erreur de formule : n'y touchez pas, élargissez la colonne.",
            "N'entourez pas toutes vos formules de SIERREUR par précaution : vous ne verriez plus les erreurs le jour où une donnée manque vraiment.",
        ],
    },
    {
        "slug": "rechercher-remplacer-ctrl-h",
        "titre": "Rechercher et remplacer un mot partout avec Ctrl + H",
        "court": "Rechercher et remplacer avec Ctrl + H",
        "description": "Ctrl + H ouvre la boîte Rechercher et remplacer : tapez l'ancien texte, le nouveau, puis "
                       "cliquez sur Remplacer tout. Fonctionne dans Excel et Google Sheets.",
        "bref": "Appuyez sur Ctrl + H, tapez dans « Rechercher » le texte à changer et, dans « Remplacer par », le "
                "nouveau texte, puis cliquez sur « Remplacer tout » : toutes les cellules concernées sont "
                "modifiées d'un coup. Dans Google Sheets, le raccourci est aussi Ctrl + H sous Windows.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-03",
        "video": "rechercher-remplacer-ctrl-h",
        "etapes": [
            "Cliquez dans votre tableau. Pour limiter le changement à certaines cellules, sélectionnez-les d'abord.",
            "Appuyez sur <kbd>Ctrl</kbd> + <kbd>H</kbd> : la boîte « Rechercher et remplacer » s'ouvre, sur l'onglet « Remplacer » dans Excel.",
            "Dans « Rechercher », tapez le texte à changer, par exemple <kbd>2025</kbd>.",
            "Dans « Remplacer par », tapez le nouveau texte, par exemple <kbd>2026</kbd>.",
            "Pour vérifier avant de tout changer, cliquez sur « Suivant » dans Excel : la première cellule trouvée est sélectionnée. Puis « Remplacer » change une cellule à la fois.",
            "Quand vous êtes sûr(e), cliquez sur « Remplacer tout » : toutes les cellules concernées sont modifiées d'un coup.",
        ],
        "formules": [],
        "texte": "<p>Une année à mettre à jour, un nom de client qui change, une abréviation à écrire en toutes "
                 "lettres : corriger cellule après cellule est long et on en oublie toujours une. La boîte "
                 "« Rechercher et remplacer » fait le travail en une seule opération sur toute la feuille.</p>"
                 "<p><strong>Où chercher ?</strong> Dans Excel, cliquez sur « Options » pour afficher les réglages. "
                 "La liste « Dans » permet de choisir « Feuille » ou « Classeur » (tous les onglets). Si vous avez "
                 "sélectionné des cellules avant d'ouvrir la boîte, seules ces cellules sont concernées.</p>"
                 "<p><strong>Majuscules et cellule entière.</strong> Dans les options d'Excel, la case "
                 "« Respecter la casse » distingue « Paris » de « paris ». La case « Correspondre à l'intégralité "
                 "du contenu de la cellule » ne change que les cellules qui contiennent exactement le texte "
                 "cherché, et pas celles où il n'est qu'un morceau.</p>"
                 "<p><strong>Rechercher sans remplacer.</strong> <kbd>Ctrl</kbd> + <kbd>F</kbd> ouvre la même boîte "
                 "sur l'onglet « Rechercher ». Pratique pour retrouver une cellule dans un grand tableau.</p>"
                 "<p><strong>Sur Mac.</strong> Dans Excel pour Mac, le raccourci indiqué par Microsoft est aussi "
                 "<kbd>Ctrl</kbd> + <kbd>H</kbd>. Dans Google Sheets sur Mac, c'est <kbd>Cmd</kbd> + "
                 "<kbd>Maj</kbd> + <kbd>H</kbd>.</p>",
        "sheets": "<p>Dans Google Sheets, <kbd>Ctrl</kbd> + <kbd>H</kbd> (sous Windows et ChromeOS) ouvre aussi la "
                  "boîte « Rechercher et remplacer », avec les boutons « Remplacer » et « Tout remplacer ». Sur "
                  "Mac, le raccourci est <kbd>Cmd</kbd> + <kbd>Maj</kbd> + <kbd>H</kbd>. La boîte propose "
                  "notamment « Respecter la casse » ; les autres options et la liste qui choisit la zone "
                  "(feuille, toutes les feuilles ou plage) sont à repérer directement dans la boîte, leur libellé "
                  "pouvant varier.</p>",
        "pieges": [
            "« Remplacer tout » ne demande pas de confirmation. Si le résultat ne vous convient pas, annulez tout de suite avec Ctrl + Z.",
            "Un texte court est souvent contenu dans d'autres mots : remplacer « art » changera aussi « départ » et « Martin ». Cochez « Correspondre à l'intégralité du contenu de la cellule » ou vérifiez avec « Suivant » d'abord.",
            "Excel garde en mémoire les réglages de la dernière recherche : ouvrez « Options » pour contrôler que rien n'est coché par erreur.",
            "Le remplacement agit sur toute la feuille si une seule cellule est sélectionnée. Sélectionnez la zone voulue avant d'ouvrir la boîte pour ne pas toucher au reste.",
        ],
    },
    {
        "slug": "heure-actuelle-raccourci",
        "titre": "Insérer l'heure actuelle dans une cellule avec Ctrl + Maj + ;",
        "court": "Insérer l'heure actuelle avec Ctrl + Maj + ;",
        "description": "Le raccourci Ctrl + Maj + ; inscrit l'heure actuelle dans une cellule Excel ou Google Sheets, "
                       "sans formule. Une heure fixe, qui ne change plus, contrairement à =MAINTENANT().",
        "bref": "Cliquez dans la cellule, puis appuyez sur Ctrl + Maj + ; (les touches Ctrl, Maj et point-virgule "
                "ensemble) : l'heure actuelle s'inscrit. Validez avec Entrée. Cette heure reste fixe : elle ne "
                "changera plus.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-03",
        "video": "heure-actuelle-raccourci",
        "etapes": [
            "Cliquez dans la cellule où l'heure doit apparaître.",
            "Maintenez <kbd>Ctrl</kbd> et <kbd>Maj</kbd> enfoncées, puis appuyez sur la touche <kbd>;</kbd> (point-virgule). L'heure actuelle s'inscrit dans la cellule.",
            "Validez avec <kbd>Entrée</kbd>.",
        ],
        "formules": [("=MAINTENANT()", "L'autre méthode : cette formule donne la date et l'heure du moment. Elle est recalculée de temps en temps, donc l'heure affichée ne reste pas fixe.")],
        "texte": "<p>Le raccourci inscrit l'heure du moment comme si vous l'aviez tapée à la main. C'est ce qu'il "
                 "faut pour noter l'heure d'un appel, d'une livraison, d'un passage ou d'une intervention : "
                 "l'heure ne doit plus bouger ensuite.</p>"
                 "<p>La formule =MAINTENANT() fait autre chose : elle affiche la date et l'heure de l'horloge de "
                 "l'ordinateur et se met à jour quand la feuille est recalculée ou rouverte. Microsoft précise "
                 "que ces cellules ne sont pas mises à jour en continu. Elle sert pour un calcul qui dépend du "
                 "moment présent, pas pour garder la trace d'un événement.</p>"
                 "<p><strong>La date, c'est le même principe.</strong> Pour la date du jour, le raccourci est "
                 "<kbd>Ctrl</kbd> + <kbd>;</kbd> : voyez "
                 "<a href=\"/astuces/date-du-jour-ctrl-point-virgule/\">insérer la date du jour</a>. Pour avoir la "
                 "date et l'heure dans la même cellule, Microsoft indique de saisir la date, de taper une espace, "
                 "puis d'insérer l'heure.</p>"
                 "<p><strong>Et pour calculer ensuite ?</strong> Une heure saisie ainsi est une vraie heure, "
                 "avec laquelle on peut compter. Pour additionner des heures, voyez "
                 "<a href=\"/astuces/additionner-des-heures/\">additionner des heures dans Excel</a>.</p>"
                 "<p><strong>Sur Mac.</strong> Le raccourci peut différer selon la version d'Excel. Si "
                 "Ctrl + Maj + ; ne répond pas, essayez avec la touche Contrôle ou la touche Commande ; à défaut, "
                 "la formule =MAINTENANT() fonctionne partout.</p>",
        "sheets": "<p>Dans Google Sheets, sur Windows et Chrome OS, l'aide de Google indique "
                  "<kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>;</kbd> pour insérer l'heure, <kbd>Ctrl</kbd> + "
                  "<kbd>;</kbd> pour la date et <kbd>Ctrl</kbd> + <kbd>Alt</kbd> + <kbd>Maj</kbd> + <kbd>;</kbd> "
                  "pour la date et l'heure en une seule fois. La formule =MAINTENANT() existe aussi.</p>",
        "pieges": [
            "Ne confondez pas avec =MAINTENANT() : une heure saisie avec cette formule peut avoir changé à la prochaine ouverture du fichier. Pour noter l'heure d'un événement, utilisez le raccourci.",
            "Si la cellule affiche un nombre décimal comme 0,6 au lieu d'une heure, elle est au format Nombre. Faites un clic droit, choisissez Format de cellule, puis la catégorie Heure.",
            "Le raccourci utilise l'horloge de votre ordinateur : si elle est à une mauvaise heure, la cellule le sera aussi.",
            "La touche ; est celle du point-virgule. Si Maj la transforme en autre caractère sur votre clavier, c'est bien la touche qui compte : appuyez sur celle qui porte le point-virgule, avec Ctrl et Maj.",
            "Le raccourci agit sur la cellule sélectionnée ou en cours de saisie. Si rien ne se passe, vérifiez que vous n'êtes pas dans une autre fenêtre ou dans une zone de recherche.",
        ],
    },
    {
        "slug": "suite-jours-poignee-recopie",
        "titre": "Créer une suite de jours ou de nombres en tirant la poignée de recopie",
        "court": "Créer une suite avec la poignée de recopie",
        "description": "Tapez « Lundi » dans une cellule, tirez le petit carré vert vers le bas : Excel écrit mardi, "
                       "mercredi, jeudi… tout seul. Même principe pour les mois et pour 1, 2, 3.",
        "bref": "Tapez « Lundi » dans une cellule, puis tirez vers le bas le petit carré situé en bas à droite de la "
                "cellule : Excel écrit mardi, mercredi, jeudi, et ainsi de suite. Pour une suite de nombres (1, 2, 3), "
                "tapez les deux premiers, sélectionnez-les, puis tirez la poignée.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-03",
        "video": "suite-jours-poignee-recopie",
        "etapes": [
            "Tapez le premier élément dans une cellule, par exemple « Lundi » ou « Janvier », puis validez avec <kbd>Entrée</kbd>.",
            "Cliquez de nouveau sur cette cellule : un petit carré apparaît dans son angle inférieur droit. C'est la poignée de recopie.",
            "Placez le pointeur sur ce carré : il devient une fine croix noire.",
            "Maintenez le clic et tirez vers le bas (ou vers la droite) jusqu'à la dernière cellule à remplir, puis relâchez : la suite s'écrit toute seule.",
            "Pour une suite de nombres, tapez les deux premiers (par exemple 1 et 2) dans deux cellules voisines, sélectionnez-les ensemble, puis tirez la poignée : Excel reprend l'écart entre les deux valeurs.",
        ],
        "formules": [],
        "texte": "<p>Écrire à la main les sept jours de la semaine, les douze mois de l'année ou une numérotation de "
                 "1 à 50 est long, et on finit toujours par faire une faute. Le petit carré situé dans l'angle d'une "
                 "cellule sélectionnée, la poignée de recopie, sait continuer une série à votre place.</p>"
                 "<p><strong>Jours et mois.</strong> Dans Excel, une seule cellule de départ suffit : tapez « Lundi », "
                 "tirez la poignée, et vous obtenez mardi, mercredi, jeudi… Une fois arrivé à dimanche, la série "
                 "recommence à lundi. Il en va de même pour les mois. Pour sauter un jour sur deux, Microsoft "
                 "indique de taper deux jours de départ, par exemple lundi et mercredi, avant de tirer.</p>"
                 "<p><strong>Nombres.</strong> Pour obtenir 2, 4, 6, 8…, tapez 2 et 4 dans deux cellules voisines, "
                 "sélectionnez-les, puis tirez la poignée. L'écart entre les deux premières valeurs devient le pas de "
                 "la série. Le même procédé fonctionne pour 1, 2, 3, 4…</p>"
                 "<p><strong>Dates.</strong> Avec une date de départ, Excel affiche un petit bouton d'options à la "
                 "fin de la recopie. Selon les versions, il propose notamment « Remplir les jours », « Remplir les "
                 "jours de la semaine » (les samedis et dimanches sont alors sautés), « Remplir les mois » et "
                 "« Remplir les années », ainsi que « Copier les cellules » si vous préférez recopier la même valeur "
                 "partout.</p>"
                 "<p><strong>Une seule colonne ou une seule ligne à la fois.</strong> On ne peut tirer la poignée que "
                 "dans une direction : vers le bas ou le haut, ou bien vers la droite ou la gauche.</p>"
                 "<p><strong>Et pour les formules ?</strong> La même poignée recopie aussi les formules, en "
                 "adaptant les références. Voyez "
                 "<a href=\"/astuces/recopier-formule-double-clic/\">le double-clic sur la poignée</a> pour remplir "
                 "toute une colonne d'un coup, ou "
                 "<a href=\"/astuces/recopier-vers-le-bas-ctrl-d/\">Ctrl + D</a> pour recopier vers le bas au "
                 "clavier.</p>",
        "sheets": "<p>Google Sheets propose la même poignée : un petit carré bleu dans l'angle de la cellule "
                  "sélectionnée. L'aide de Google recommande de saisir au moins deux valeurs consécutives dans deux "
                  "cellules voisines, de les sélectionner, puis de tirer le carré : si les valeurs forment une suite "
                  "de nombres ou de dates, Sheets la prolonge, sinon il répète les valeurs. Pour les jours de la "
                  "semaine, tapez donc « Lundi » et « Mardi » avant de tirer. Les noms de jours en français n'étant pas "
                  "mentionnés dans l'aide, faites un essai sur quelques cellules avant de vous y fier.</p>",
        "pieges": [
            "Si la même valeur est recopiée partout au lieu de former une suite, tapez deux valeurs de départ (1 et 2, par exemple), sélectionnez-les ensemble, puis tirez de nouveau.",
            "Si la poignée n'apparaît pas, vérifiez dans les options d'Excel (Fichier, Options, Options avancées) que la poignée de recopie et le glisser-déplacer des cellules sont activés.",
            "Tirer la poignée écrase le contenu des cellules d'arrivée : vérifiez qu'elles sont vides avant de relâcher.",
            "Un texte qui n'est pas dans une liste connue d'Excel (« Dossier A », par exemple) est simplement recopié tel quel. Un texte suivi d'un nombre (« Projet 1 ») est en général prolongé en « Projet 2 », « Projet 3 ».",
            "Si la suite ne continue pas comme prévu, utilisez le bouton d'options qui apparaît à côté des cellules recopiées pour choisir entre copier les cellules et remplir la série.",
        ],
    },
    {
        "slug": "modifier-cellule-f2",
        "titre": "Modifier une cellule sans tout retaper avec la touche F2",
        "court": "Modifier une cellule avec F2",
        "description": "Sélectionnez la cellule et appuyez sur F2 : le curseur se place à la fin du contenu, vous "
                       "corrigez seulement ce qui est faux, puis Entrée. Fonctionne dans Excel et Google Sheets.",
        "bref": "Cliquez sur la cellule à corriger, puis appuyez sur F2 : le curseur se place à la fin du contenu, "
                "sans rien effacer. Corrigez seulement ce qui est faux et validez avec Entrée. Pour abandonner la "
                "correction, appuyez sur Échap.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-02",
        "video": "modifier-cellule-f2",
        "etapes": [
            "Cliquez une fois sur la cellule à corriger (ou rejoignez-la avec les flèches du clavier).",
            "Appuyez sur <kbd>F2</kbd> : le curseur clignote à la fin du contenu de la cellule, et rien n'est effacé.",
            "Déplacez le curseur avec les flèches <kbd>←</kbd> et <kbd>→</kbd> si l'erreur n'est pas à la fin, puis corrigez : <kbd>Retour arrière</kbd> efface le caractère situé avant le curseur, <kbd>Suppr</kbd> celui situé après.",
            "Validez avec <kbd>Entrée</kbd>.",
            "Vous avez changé d'avis en cours de route ? Appuyez sur <kbd>Échap</kbd> : la cellule retrouve son contenu d'avant.",
        ],
        "formules": [],
        "texte": "<p>Quand on clique sur une cellule et qu'on commence à taper, le nouveau texte remplace tout "
                 "l'ancien. Pour changer un seul chiffre dans « Budget 2025 » ou une référence dans une longue "
                 "formule, c'est dommage de tout recommencer. La touche <kbd>F2</kbd> ouvre la cellule telle "
                 "qu'elle est : le contenu reste en place et le curseur se met à la fin, prêt pour la correction.</p>"
                 "<p><strong>Trois façons d'ouvrir une cellule.</strong> <kbd>F2</kbd> au clavier, un double-clic "
                 "sur la cellule, ou un clic dans la barre de formule, au-dessus de la grille. Le résultat est le "
                 "même ; F2 évite simplement de lâcher le clavier pendant une saisie.</p>"
                 "<p><strong>Très utile pour les formules.</strong> Sur une cellule qui contient une formule, "
                 "F2 affiche la formule à la place du résultat et, comme l'indique l'aide de Microsoft pour la "
                 "modification d'une formule, Excel met en surbrillance chaque cellule ou plage utilisée, avec une "
                 "couleur différente pour chacune. On voit tout de suite si la formule vise les bonnes cellules, "
                 "par exemple après l'avoir "
                 "<a href=\"/astuces/recopier-vers-le-bas-ctrl-d/\">recopiée vers le bas</a>. Pour voir toutes les "
                 "formules de la feuille d'un coup, voyez "
                 "<a href=\"/astuces/afficher-les-formules-ctrl-guillemet/\">Ctrl + \"</a>.</p>"
                 "<p><strong>Se déplacer dans la cellule.</strong> Une fois la cellule ouverte, les flèches gauche "
                 "et droite déplacent le curseur dans le texte, <kbd>Origine</kbd> (la touche marquée ↖ sur "
                 "beaucoup de claviers français) l'envoie au début et <kbd>Fin</kbd> à la fin.</p>"
                 "<p><strong>Sur un ordinateur portable.</strong> Sur de nombreux portables, les touches F1 à F12 "
                 "règlent d'abord le son ou la luminosité. Si F2 ne fait rien dans votre tableur, essayez "
                 "<kbd>Fn</kbd> + <kbd>F2</kbd>.</p>"
                 "<p><strong>Sur Mac.</strong> Dans Excel pour Mac, le raccourci habituellement indiqué est "
                 "<kbd>Contrôle</kbd> + <kbd>U</kbd>. Selon la version et le réglage des touches de fonction, "
                 "F2 ou Fn + F2 peut aussi fonctionner ; le double-clic marche dans tous les cas.</p>",
        "sheets": "<p>Dans Google Sheets, F2 ouvre aussi la cellule sélectionnée pour la modifier. La touche "
                  "<kbd>Entrée</kbd> fait la même chose : appuyée sur une cellule déjà remplie, elle l'ouvre avec le "
                  "curseur à la fin, alors que dans Excel elle descend simplement à la cellule du dessous. Validez "
                  "ensuite avec Entrée, ou annulez avec Échap.</p>",
        "pieges": [
            "Sans F2, la première lettre tapée remplace tout le contenu de la cellule. Si cela vous arrive, appuyez sur Échap avant de valider, ou sur Ctrl + Z juste après.",
            "Tant que la cellule est ouverte, la plupart des boutons du ruban sont grisés et les raccourcis habituels ne répondent pas. Validez avec Entrée ou annulez avec Échap pour retrouver la main.",
            "Dans une formule ouverte avec F2, les flèches déplacent le curseur dans le texte. Si elles se mettent à insérer des références de cellules, appuyez de nouveau sur F2 pour changer de mode.",
            "Échap annule toute la correction en cours, pas seulement le dernier caractère tapé.",
            "Si F2 ouvre la barre de formule au lieu de la cellule, ou si le double-clic ne fait rien, la modification directe dans les cellules a sans doute été désactivée dans les options d'Excel. La correction dans la barre de formule fonctionne de la même façon.",
        ],
    },
    {
        "slug": "calculer-mensualite-pret-vpm",
        "titre": "Calculer une mensualité de prêt dans Excel avec la fonction VPM",
        "court": "Calculer une mensualité de prêt (VPM)",
        "description": "La formule =VPM(taux/12;nombre de mois;-montant) calcule la mensualité d'un prêt dans Excel "
                       "et Google Sheets. Exemple chiffré, coût total des intérêts et erreurs à éviter.",
        "bref": "Tapez =VPM(B2/12;B3;-B1), avec le montant emprunté en B1, le taux annuel en B2 et la durée en mois "
                "en B3. Pour 10 000 € sur 48 mois à 4 %, la formule donne 225,79 € par mois, hors assurance.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-02",
        "etapes": [
            "Tapez le montant emprunté en B1 (10000), le taux annuel en B2 (4%) et la durée en mois en B3 (48).",
            "Dans une cellule vide, tapez =VPM(B2/12;B3;-B1) et validez avec <kbd>Entrée</kbd>.",
            "La mensualité s'affiche : 225,79 €. Si Excel n'a pas mis le format monétaire, donnez-le à la cellule depuis l'onglet Accueil.",
            "Pour connaître le total remboursé, multipliez la mensualité par le nombre de mois ; retirez le montant emprunté pour obtenir le coût des intérêts.",
            "Changez le taux ou la durée en B2 et B3 : la mensualité se recalcule aussitôt, ce qui permet de comparer plusieurs offres.",
        ],
        "formules": [
            ("=VPM(B2/12;B3;-B1)", "Mensualité d'un prêt : taux annuel en B2, durée en mois en B3, montant en B1."),
            ("=VPM(4%/12;48;-10000)", "La même chose avec les nombres écrits dans la formule : 225,79 €."),
            ("=VPM(B2/12;B3*12;-B1)", "Si la durée en B3 est exprimée en années."),
            ("=VPM(B2/12;B3;-B1)*B3", "Total remboursé sur toute la durée du prêt."),
            ("=VPM(B2/12;B3;-B1)*B3-B1", "Coût total des intérêts."),
            ("=ARRONDI(VPM(B2/12;B3;-B1);2)", "Mensualité arrondie au centime, pour la réutiliser dans d'autres calculs."),
        ],
        "texte": "<p>VPM calcule le versement régulier d'un prêt à taux fixe remboursé "
                 "par mensualités constantes. Sa syntaxe est VPM(taux; npm; va; [vc]; [type]). Les trois premiers "
                 "arguments suffisent presque toujours : le taux par période, le nombre de paiements et le montant "
                 "emprunté.</p>"
                 "<p><strong>Le taux se divise par 12.</strong> C'est l'erreur la plus fréquente. Le taux d'un "
                 "prêt est annoncé par an, alors que vous remboursez par mois : le taux et le nombre de paiements "
                 "doivent être exprimés dans la même unité. Pour des mensualités, écrivez donc B2/12 pour le taux, "
                 "et la durée en mois (48, ou 4*12 pour quatre ans).</p>"
                 "<p><strong>Pourquoi un signe moins.</strong> Pour Excel, l'argent que vous recevez et celui que "
                 "vous versez sont de signes opposés. Sans le signe moins devant B1, la formule renvoie −225,79 €, "
                 "souvent affiché en rouge : le calcul est juste, mais présenté comme une sortie d'argent. Le "
                 "signe moins devant le montant donne une mensualité positive, plus lisible.</p>"
                 "<p><strong>Un exemple complet.</strong> Pour 10 000 € empruntés sur 48 mois à 4 %, la mensualité "
                 "est de 225,79 €. Le total remboursé atteint environ 10 838 €, soit près de 838 € d'intérêts. "
                 "Sur 60 mois au même taux, la mensualité descend à 184,17 €, mais les intérêts montent à environ "
                 "1 050 € : étaler un prêt allège chaque échéance et alourdit le coût total.</p>"
                 "<p><strong>Ce que la formule ne compte pas.</strong> VPM ne connaît que le capital et les "
                 "intérêts. L'assurance emprunteur, les frais de dossier ou de garantie n'y figurent pas, et la "
                 "banque peut arrondir ou calculer la première échéance différemment. Considérez le résultat comme "
                 "une estimation pour comparer des scénarios ; le montant qui vous engage est celui de l'offre de "
                 "prêt.</p>"
                 "<p>Les deux arguments facultatifs servent rarement : vc est la somme qui doit rester à la fin "
                 "(0 par défaut, le prêt est entièrement remboursé), et type vaut 0 pour des versements en fin de "
                 "période (cas par défaut) ou 1 pour des versements en début de période.</p>",
        "sheets": "<p>Dans Google Sheets, la fonction porte le même nom et s'écrit de la même façon : "
                  "=VPM(B2/12;B3;-B1). Le résultat est identique.</p>",
        "pieges": [
            "N'utilisez pas le taux annuel tel quel avec une durée en mois : la mensualité obtenue serait énorme et fausse. Divisez toujours le taux par 12.",
            "Tapez le taux avec le signe % (4%) ou sous forme décimale (0,04). Si vous tapez 4 tout court, Excel comprend 400 %.",
            "Durée en années et durée en mois ne se mélangent pas : 20 ans s'écrivent 240, ou 20*12.",
            "Un résultat négatif n'est pas une erreur : ajoutez le signe moins devant le montant emprunté.",
            "La formule vaut pour un prêt à taux fixe et à mensualités constantes. Elle ne convient pas à un prêt à taux variable ni à un prêt avec différé.",
            "La mensualité affichée est arrondie à l'écran, pas dans le calcul. Si vous la multipliez ensuite, utilisez ARRONDI pour retrouver les mêmes centimes que sur le papier.",
        ],
    },
    {
        "slug": "somme-si",
        "titre": "Additionner selon un critère dans Excel avec SOMME.SI",
        "court": "Additionner selon un critère (SOMME.SI)",
        "description": "La formule =SOMME.SI(A2:A20;\"Paris\";C2:C20) additionne seulement les lignes qui répondent à "
                       "un critère. Syntaxe, critères avec > et <, texte partiel, erreurs à éviter, Google Sheets.",
        "bref": "Tapez =SOMME.SI(A2:A20;\"Paris\";C2:C20) : Excel regarde la colonne A, retient les lignes où il est "
                "écrit Paris et additionne les montants correspondants de la colonne C. Le critère se met entre "
                "guillemets, sauf s'il s'agit d'une référence de cellule.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-12-01",
        "etapes": [
            "Repérez la colonne qui contient le critère (par exemple les villes, en A) et celle qui contient les nombres à additionner (les montants, en C).",
            "Dans une cellule vide, tapez =SOMME.SI(",
            "Sélectionnez la plage du critère, A2:A20, puis tapez un point-virgule.",
            "Tapez le critère entre guillemets, \"Paris\", puis un point-virgule.",
            "Sélectionnez la plage à additionner, C2:C20, fermez la parenthèse et validez avec <kbd>Entrée</kbd>.",
        ],
        "formules": [
            ("=SOMME.SI(A2:A20;\"Paris\";C2:C20)", "Total des montants de la colonne C pour les lignes où A contient Paris."),
            ("=SOMME.SI(A2:A20;E1;C2:C20)", "Le critère est lu dans la cellule E1 : changez E1, le total suit."),
            ("=SOMME.SI(C2:C20;\">100\")", "Total des montants supérieurs à 100 (la même plage sert de critère et de somme)."),
            ("=SOMME.SI(C2:C20;\">\"&E1)", "Total des montants supérieurs à la valeur écrite en E1."),
            ("=SOMME.SI(A2:A20;\"<>Paris\";C2:C20)", "Total de toutes les lignes sauf Paris."),
            ("=SOMME.SI(A2:A20;\"*bois*\";C2:C20)", "Total des lignes dont le texte contient « bois »."),
        ],
        "texte": "<p>SOMME.SI répond à une question très courante : « combien pour Paris ? », « combien pour ce "
                 "client ? », « combien au-dessus de 100 € ? ». Sa syntaxe est SOMME.SI(plage; critère; "
                 "[somme_plage]) : la plage où chercher, le critère, puis la plage à additionner.</p>"
                 "<p><strong>Le troisième argument est facultatif.</strong> S'il manque, Excel additionne les "
                 "cellules de la première plage. C'est ce qui se passe dans =SOMME.SI(C2:C20;\">100\") : la "
                 "colonne C sert à la fois de critère et de somme.</p>"
                 "<p><strong>Écrire le critère.</strong> Un texte ou une comparaison se met entre guillemets : "
                 "\"Paris\", \">100\", \"<>0\". Un nombre seul et une référence de cellule s'écrivent sans "
                 "guillemets : 100, E1. Pour comparer avec une cellule, collez l'opérateur et la référence avec "
                 "le signe & : \">\"&E1. Si vous écrivez \">E1\", Excel cherche le texte E1 et ne trouve rien.</p>"
                 "<p><strong>Texte partiel.</strong> L'astérisque remplace n'importe quelle suite de caractères "
                 "et le point d'interrogation un seul caractère : \"*bois*\" retient « Table en bois » comme "
                 "« Boiserie ». Majuscules et minuscules ne comptent pas : \"paris\" et \"Paris\" donnent le même "
                 "total.</p>"
                 "<p><strong>Plusieurs critères ?</strong> SOMME.SI n'en accepte qu'un. Pour « Paris et le mois "
                 "de mars », passez à <a href=\"/astuces/somme-si-ens/\">SOMME.SI.ENS</a>, où la plage à "
                 "additionner se place en premier. Pour compter les lignes au lieu d'additionner, c'est "
                 "<a href=\"/astuces/compter-cellules-nb-si/\">NB.SI</a>.</p>",
        "sheets": "<p>Dans Google Sheets, SOMME.SI porte le même nom et prend les mêmes arguments dans le même "
                  "ordre. Les guillemets, les opérateurs et les caractères * et ? fonctionnent de la même façon.</p>",
        "pieges": [
            "Les deux plages doivent avoir la même taille et commencer à la même ligne : A2:A20 avec C2:C20, pas avec C3:C21. Sinon le total correspond aux mauvaises lignes, sans message d'erreur.",
            "Un total à 0 vient souvent d'une espace en trop dans les données (« Paris » suivi d'une espace) ou de nombres enregistrés comme du texte, alignés à gauche dans leur cellule.",
            "N'oubliez pas les guillemets autour d'une comparaison : \">100\" et non >100.",
            "Avec une cellule, l'opérateur reste entre guillemets et la référence en dehors : \">\"&E1.",
            "Pour chercher un vrai astérisque ou un vrai point d'interrogation, faites-le précéder d'un tilde : \"~*\".",
            "Attention à l'ordre des arguments si vous passez à SOMME.SI.ENS : la plage à additionner y vient en premier, alors qu'elle est en dernier dans SOMME.SI.",
        ],
    },
    {
        "slug": "nb-si-ens",
        "titre": "Compter selon plusieurs critères dans Excel avec NB.SI.ENS",
        "court": "Compter selon plusieurs critères (NB.SI.ENS)",
        "description": "La formule =NB.SI.ENS(A2:A50;\"Paris\";C2:C50;\">100\") compte les lignes qui remplissent "
                       "plusieurs conditions à la fois. Syntaxe, exemples entre deux dates, pièges, Google Sheets.",
        "bref": "Tapez =NB.SI.ENS(A2:A50;\"Paris\";C2:C50;\">100\") : Excel compte les lignes où la colonne A "
                "contient Paris et où la colonne C dépasse 100. Chaque condition s'écrit en deux morceaux, la "
                "plage puis le critère, et toutes doivent être vraies pour que la ligne soit comptée.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-30",
        "etapes": [
            "Dans une cellule vide, tapez =NB.SI.ENS(",
            "Sélectionnez la première plage, A2:A50, tapez un point-virgule, puis le premier critère entre guillemets : \"Paris\".",
            "Tapez un point-virgule, sélectionnez la deuxième plage, C2:C50, puis un point-virgule et le deuxième critère : \">100\".",
            "Ajoutez d'autres paires plage et critère si nécessaire, toujours séparées par des points-virgules.",
            "Fermez la parenthèse et validez avec <kbd>Entrée</kbd>.",
        ],
        "formules": [
            ("=NB.SI.ENS(A2:A50;\"Paris\";C2:C50;\">100\")", "Nombre de lignes où A contient Paris et où C dépasse 100."),
            ("=NB.SI.ENS(A2:A50;E1;B2:B50;E2)", "Les deux critères sont lus dans les cellules E1 et E2."),
            ("=NB.SI.ENS(C2:C50;\">=100\";C2:C50;\"<=500\")", "Nombre de montants compris entre 100 et 500 (deux conditions sur la même colonne)."),
            ("=NB.SI.ENS(D2:D50;\">=\"&E1;D2:D50;\"<=\"&E2)", "Nombre de dates comprises entre la date écrite en E1 et celle écrite en E2."),
            ("=NB.SI.ENS(A2:A50;\"Paris\";B2:B50;\"<>Payé\")", "Nombre de lignes de Paris dont le statut n'est pas Payé."),
            ("=NB.SI(A2:A50;\"Paris\")+NB.SI(A2:A50;\"Lyon\")", "Paris OU Lyon : on additionne deux NB.SI."),
        ],
        "texte": "<p><a href=\"/astuces/compter-cellules-nb-si/\">NB.SI</a> compte avec une seule condition. Dès "
                 "qu'il en faut deux (« les commandes de Paris de plus de 100 € », « les factures de mars non "
                 "payées »), on passe à NB.SI.ENS. Sa syntaxe est NB.SI.ENS(plage_critères1; critères1; "
                 "[plage_critères2; critères2]…). L'aide de Microsoft précise que la fonction accepte jusqu'à "
                 "127 paires plage et critère.</p>"
                 "<p><strong>Toutes les conditions à la fois.</strong> Une ligne n'est comptée que si elle "
                 "remplit chacune des conditions : c'est un ET. Pour un OU sur une même colonne (Paris ou Lyon), "
                 "additionnez deux NB.SI, comme dans le dernier exemple ci-dessus.</p>"
                 "<p><strong>Entre deux valeurs.</strong> Rien n'interdit de citer deux fois la même plage : "
                 "\">=100\" d'un côté, \"<=500\" de l'autre, et vous comptez les montants de la tranche. C'est "
                 "aussi la façon de compter entre deux dates. Le plus sûr est d'écrire les dates dans deux "
                 "cellules et de les coller au critère avec le signe & : \">=\"&E1.</p>"
                 "<p><strong>Les critères s'écrivent comme dans NB.SI.</strong> Guillemets autour d'un texte ou "
                 "d'une comparaison, pas de guillemets autour d'un nombre seul ou d'une référence. L'astérisque "
                 "remplace une suite de caractères, le point d'interrogation un seul caractère, et un tilde placé "
                 "devant permet de chercher l'un de ces deux signes pour de bon.</p>"
                 "<p>Pour additionner des montants avec plusieurs conditions, au lieu de compter des lignes, "
                 "utilisez <a href=\"/astuces/somme-si-ens/\">SOMME.SI.ENS</a>, construite sur le même "
                 "principe.</p>",
        "sheets": "<p>Dans Google Sheets, NB.SI.ENS porte le même nom et s'écrit de la même façon, avec des "
                  "points-virgules entre les arguments.</p>",
        "pieges": [
            "Toutes les plages doivent avoir le même nombre de lignes et de colonnes. Avec A2:A50 et C2:C49, Excel renvoie l'erreur #VALEUR!.",
            "Les plages doivent aussi commencer à la même ligne, sinon les conditions ne portent pas sur les mêmes lignes et le résultat est faux sans aucun message.",
            "Chaque condition compte deux arguments. Si vous oubliez un critère ou une plage, Excel refuse la formule.",
            "D'après l'aide de Microsoft, si le critère est une référence à une cellule vide, la fonction la traite comme la valeur 0.",
            "Pour une comparaison avec une cellule, écrivez \">=\"&E1 et non \">=E1\".",
            "Un résultat plus petit que prévu vient souvent d'espaces en trop dans les données ou de nombres enregistrés comme du texte.",
        ],
    },
    {
        "slug": "compter-cellules-remplies-nbval",
        "titre": "Compter les cellules remplies ou vides dans Excel : NBVAL, NB et NB.VIDE",
        "court": "Compter les cellules remplies ou vides (NBVAL)",
        "description": "=NBVAL(A2:A100) compte les cellules remplies, =NB(A2:A100) seulement celles qui contiennent "
                       "un nombre, =NB.VIDE(A2:A100) les cellules vides. Différences, exemples et pièges.",
        "bref": "Pour compter les cellules remplies d'une colonne, tapez =NBVAL(A2:A100). Pour ne compter que "
                "celles qui contiennent un nombre, tapez =NB(A2:A100). Pour compter les cellules vides, tapez "
                "=NB.VIDE(A2:A100).",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-29",
        "etapes": [
            "Cliquez dans une cellule vide, en dehors de la plage à compter.",
            "Tapez =NBVAL( puis sélectionnez la plage à la souris, par exemple A2:A100.",
            "Fermez la parenthèse et validez avec <kbd>Entrée</kbd> : le nombre de cellules remplies s'affiche.",
            "Remplacez NBVAL par NB pour ne compter que les nombres, ou par NB.VIDE pour compter les cellules vides.",
        ],
        "formules": [
            ("=NBVAL(A2:A100)", "Nombre de cellules remplies, quel que soit leur contenu : texte, nombre, date, erreur."),
            ("=NB(B2:B100)", "Nombre de cellules qui contiennent un nombre (les dates en font partie)."),
            ("=NB.VIDE(C2:C100)", "Nombre de cellules vides."),
            ("=NBVAL(A2:A100)-NB(A2:A100)", "Nombre de cellules remplies qui ne sont pas des nombres."),
            ("=NBVAL(C2:C100)/NBVAL(A2:A100)", "Part des lignes renseignées en C par rapport à la liste en A (à afficher en pourcentage)."),
            ("=NBVAL(A:A)-1", "Nombre de lignes d'une liste placée en colonne A, sans compter la ligne de titre."),
        ],
        "texte": "<p>Trois fonctions voisines, trois questions différentes. <strong>NBVAL</strong> répond à "
                 "« combien de cellules sont remplies ? » : combien d'inscrits, combien de réponses reçues. "
                 "<strong>NB</strong> répond à « combien de nombres ? » : combien de notes saisies, combien de "
                 "montants. <strong>NB.VIDE</strong> répond à « combien de cases restent à remplir ? ».</p>"
                 "<p><strong>NBVAL compte tout ce qui n'est pas vide.</strong> D'après l'aide de Microsoft, elle "
                 "compte les cellules contenant tout type d'information, y compris les valeurs d'erreur et le "
                 "texte vide. Une cellule qui affiche #N/A est donc comptée, tout comme une cellule qui ne "
                 "contient qu'une espace, invisible à l'œil.</p>"
                 "<p><strong>NB ne compte que les nombres.</strong> Les dates et les heures sont des nombres pour "
                 "Excel et sont comptées. Les textes, les cellules vides et les erreurs sont ignorés. Un nombre "
                 "enregistré comme du texte, aligné à gauche dans sa cellule, n'est pas compté non plus : c'est "
                 "d'ailleurs un bon moyen de repérer ce problème dans une colonne de montants.</p>"
                 "<p><strong>NB.VIDE compte les cellules vides.</strong> L'aide de Microsoft précise deux points : "
                 "les cellules dont la formule renvoie un texte vide (\"\") sont comptées comme vides, et les "
                 "cellules qui contiennent un zéro ne le sont pas.</p>"
                 "<p><strong>Suivre un avancement.</strong> Avec la liste des tâches en A et la date de fin en C, "
                 "=NBVAL(C2:C100)/NBVAL(A2:A100) donne la part des tâches terminées. Pour compter seulement les "
                 "cellules qui répondent à une condition (« Payé », « supérieur à 100 »), utilisez "
                 "<a href=\"/astuces/compter-cellules-nb-si/\">NB.SI</a>, ou "
                 "<a href=\"/astuces/nb-si-ens/\">NB.SI.ENS</a> avec plusieurs conditions.</p>"
                 "<p>Pour un simple coup d'œil, sans formule, sélectionnez la plage et regardez "
                 "<a href=\"/astuces/somme-sans-formule-barre-etat/\">la barre d'état</a> en bas de la fenêtre : "
                 "elle indique le nombre de cellules remplies de la sélection.</p>",
        "sheets": "<p>Les trois fonctions existent sous les mêmes noms dans Google Sheets : NBVAL, NB et NB.VIDE, "
                  "avec la même écriture.</p>",
        "pieges": [
            "Une cellule qui semble vide mais contient une espace est comptée par NBVAL. Si le total est trop élevé, cherchez ces espaces oubliées.",
            "Une formule qui renvoie \"\" (par exemple un SI qui n'affiche rien) est comptée par NBVAL comme une cellule remplie, et par NB.VIDE comme une cellule vide : les deux totaux peuvent donc se recouper.",
            "NB ignore les nombres enregistrés comme du texte. Si NB renvoie moins que prévu, vérifiez l'alignement des nombres dans la colonne.",
            "Ne placez pas la formule dans la plage qu'elle compte (par exemple =NBVAL(A:A) écrite en colonne A) : Excel signale une référence circulaire.",
            "=NBVAL(A:A) compte aussi la ligne de titre. Retirez 1 si vous voulez le nombre de lignes de données.",
        ],
    },
    {
        "slug": "afficher-les-formules-ctrl-guillemet", "etapes_excel": True,
        "titre": "Afficher toutes les formules d'une feuille Excel avec Ctrl + \"",
        "court": "Afficher toutes les formules avec Ctrl + \"",
        "description": "Appuyez sur Ctrl + \" (la touche du 3) : Excel affiche toutes les formules de la feuille à la "
                       "place des résultats. Le même raccourci revient à l'affichage normal. Bouton du ruban et "
                       "équivalent Google Sheets.",
        "bref": "Sur un clavier français, appuyez sur Ctrl + \" (la touche du 3, en haut du clavier) : chaque cellule "
                "montre sa formule au lieu de son résultat. Appuyez une seconde fois pour revenir aux résultats. "
                "Le bouton Afficher les formules de l'onglet Formules fait la même chose.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-28",
        "video": "afficher-les-formules-ctrl-guillemet",
        "etapes": [
            "Ouvrez la feuille dont vous voulez voir les formules.",
            "Maintenez <kbd>Ctrl</kbd> et appuyez sur la touche <kbd>\"</kbd>, celle du chiffre 3 dans la rangée du haut (sans la touche Maj).",
            "Toutes les cellules qui contiennent une formule affichent cette formule ; les colonnes s'élargissent pour laisser la place.",
            "Repérez ce qui cloche : une cellule qui montre un nombre au milieu d'une colonne de formules a été tapée à la main.",
            "Appuyez de nouveau sur <kbd>Ctrl</kbd> + <kbd>\"</kbd> pour revenir aux résultats.",
            "Si le raccourci ne répond pas, ouvrez l'onglet Formules et cliquez sur le bouton Afficher les formules ; cliquez dessus une seconde fois pour revenir.",
        ],
        "formules": [
            ("=FORMULETEXTE(B2)", "Écrit dans une autre cellule, en texte, la formule contenue en B2 (Excel 2013 et versions suivantes)."),
        ],
        "texte": "<p>D'habitude, une cellule montre le résultat, et la formule n'apparaît que dans la barre de formule, "
                 "une cellule à la fois. Pour comprendre un fichier reçu d'un collègue, ou vérifier le vôtre, il "
                 "faudrait cliquer sur chaque cellule. L'affichage des formules les montre toutes en même temps, "
                 "directement dans la grille.</p>"
                 "<p><strong>Quelle touche, exactement ?</strong> L'aide de Microsoft indique le raccourci "
                 "<kbd>Ctrl</kbd> + <kbd>`</kbd> (l'accent grave), qui correspond aux claviers américains. Sur un "
                 "clavier français, c'est <kbd>Ctrl</kbd> + <kbd>\"</kbd> : la touche qui porte le 3 et les "
                 "guillemets, dans la rangée du haut. Si rien ne se passe sur votre clavier, passez par le ruban : "
                 "onglet Formules, bouton Afficher les formules. Il se trouve dans le groupe qui s'appelle, selon "
                 "les versions, « Audit de formules » ou « Vérification des formules ».</p>"
                 "<p><strong>À quoi ça sert ?</strong> À repérer d'un coup d'œil la cellule où quelqu'un a tapé un "
                 "nombre par-dessus une formule, à vérifier qu'une formule a bien été "
                 "<a href=\"/astuces/recopier-formule-double-clic/\">recopiée jusqu'en bas</a>, ou à voir quelles "
                 "cellules sont des calculs avant de modifier un tableau que vous ne connaissez pas.</p>"
                 "<p><strong>Les colonnes s'élargissent, c'est normal.</strong> L'aide de Microsoft le précise : "
                 "les colonnes s'élargissent automatiquement pour afficher les formules, et elles reprennent leur "
                 "taille quand vous revenez à l'affichage normal. Pendant ce temps, les nombres et les dates "
                 "perdent aussi leur mise en forme à l'écran ; rien n'est modifié dans le fichier.</p>"
                 "<p><strong>Une feuille à la fois.</strong> Le réglage ne concerne que la feuille affichée. Pour "
                 "un autre onglet, refaites le raccourci dans cet onglet.</p>"
                 "<p><strong>Garder une formule visible à côté de son résultat.</strong> Pour montrer une seule "
                 "formule, dans un mode d'emploi par exemple, la fonction FORMULETEXTE écrit dans une cellule la "
                 "formule d'une autre : =FORMULETEXTE(B2).</p>",
        "sheets": "<p>Dans Google Sheets, ouvrez le menu Affichage, puis Afficher, puis Formules ; refaites le même "
                  "chemin pour revenir aux résultats. La liste officielle des raccourcis de Google mentionne bien "
                  "« Afficher toutes les formules » (Ctrl + ~), mais prévient que certains raccourcis ne "
                  "fonctionnent pas avec tous les claviers : sur un clavier français, le menu est le plus sûr.</p>",
        "pieges": [
            "Si vous imprimez pendant que les formules sont affichées, ce sont les formules qui sortent sur le papier. Revenez aux résultats avant d'imprimer.",
            "Vous avez appuyé sur Ctrl + \" par mégarde et toute la feuille montre des formules ? Rien n'est cassé : refaites le raccourci, ou cliquez sur Afficher les formules dans l'onglet Formules.",
            "Si une seule cellule montre sa formule au lieu du résultat, ce n'est pas ce réglage : la cellule est sans doute au format Texte. Donnez-lui le format Standard, puis appuyez sur F2 et sur Entrée.",
            "Sur un ordinateur portable ou un clavier d'une autre langue, la touche peut être différente. Le bouton du ruban fonctionne dans tous les cas.",
            "Sur Mac, plusieurs guides indiquent Contrôle + ` (accent grave). Si le raccourci ne répond pas, utilisez le bouton Afficher les formules de l'onglet Formules.",
        ],
    },
    {
        "slug": "additionner-des-heures",
        "titre": "Additionner des heures dans Excel et dépasser 24 h",
        "court": "Additionner des heures (plus de 24 h)",
        "description": "Pour additionner des heures dans Excel, utilisez =SOMME(B2:B8) puis donnez au total le format "
                       "personnalisé [h]:mm : il affiche 37:30 au lieu de 13:30. Explications, heures en nombre "
                       "décimal et équivalent Google Sheets.",
        "bref": "Tapez vos durées avec deux-points (7:30), additionnez-les avec =SOMME(B2:B8), puis donnez à la "
                "cellule du total le format personnalisé [h]:mm. Sans ces crochets, Excel repart de zéro toutes "
                "les 24 heures et affiche 13:30 au lieu de 37:30.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-28",
        "etapes": [
            "Tapez chaque durée avec deux-points entre les heures et les minutes : 7:30 pour 7 heures 30.",
            "Sous la liste, tapez =SOMME(B2:B8) et validez avec <kbd>Entrée</kbd>.",
            "Si le total dépasse 24 heures, il paraît faux. Sélectionnez la cellule du total, puis ouvrez Format de cellule : onglet Accueil, bouton Format, Format de cellule (ou <kbd>Ctrl</kbd> + <kbd>1</kbd>).",
            "Dans l'onglet Nombre, choisissez la catégorie Personnalisée.",
            "Dans la zone Type, effacez ce qui s'y trouve, tapez [h]:mm et validez avec OK : le vrai total s'affiche.",
        ],
        "formules": [
            ("=SOMME(B2:B8)", "Total des durées de B2 à B8 (à afficher au format [h]:mm)."),
            ("=B2+B3", "Addition de deux durées."),
            ("=C2-B2", "Durée entre une heure d'arrivée (B2) et une heure de départ (C2)."),
            ("=MOD(C2-B2;1)", "La même durée quand le départ a lieu après minuit (travail de nuit)."),
            ("=B9*24", "Convertit un total d'heures en nombre décimal : 37:30 devient 37,5 (cellule au format Standard)."),
            ("=B9*24*C1", "Montant à payer : total d'heures en B9 multiplié par le taux horaire en C1."),
            ("=TEXTE(B9;\"[h]:mm\")", "Le total écrit en texte, pour l'insérer dans une phrase."),
        ],
        "texte": "<p>L'aide de Microsoft donne cet exemple : 12:45 plus 15:30. Excel affiche 4:15, alors que le total "
                 "est de 28 heures et 15 minutes. Le calcul est juste, c'est l'affichage qui trompe : avec le "
                 "format d'heure habituel, Excel montre une heure d'horloge, qui revient à zéro après 23:59. Les "
                 "24 premières heures ont disparu de l'écran, pas du calcul.</p>"
                 "<p><strong>Les crochets changent tout.</strong> Dans un format personnalisé, [h] demande à "
                 "Excel d'afficher le nombre total d'heures écoulées, sans s'arrêter à 24. Avec [h]:mm, le total "
                 "de l'exemple s'affiche 28:15. De la même façon, [mm]:ss affiche un total de minutes qui dépasse "
                 "60.</p>"
                 "<p><strong>Pourquoi 7:30 n'est pas 7,5.</strong> Pour Excel, une heure est une fraction de "
                 "journée : 24 heures valent 1, 12:00 vaut 0,5 et 7:30 vaut 0,3125. C'est ce qui explique les "
                 "résultats étranges quand on multiplie une durée par un taux horaire. Pour obtenir un nombre "
                 "d'heures ordinaire, multipliez la durée par 24 et donnez à la cellule le format Standard : "
                 "7:30 devient 7,5, et 37:30 devient 37,5. C'est ce nombre-là qu'il faut multiplier par un tarif.</p>"
                 "<p><strong>Calculer une durée de travail.</strong> Avec l'heure d'arrivée en B2 et l'heure de "
                 "départ en C2, la durée est =C2-B2. Pour retirer une pause notée en D2, écrivez =C2-B2-D2. Si "
                 "le départ a lieu le lendemain (arrivée 22:00, départ 6:00), la soustraction donne une durée "
                 "négative, qu'Excel affiche sous la forme d'une suite de #### ; la formule =MOD(C2-B2;1) donne "
                 "alors les 8 heures attendues.</p>"
                 "<p>Pour compter des jours plutôt que des heures, voyez "
                 "<a href=\"/astuces/nombre-de-jours-entre-deux-dates/\">calculer le nombre de jours entre deux "
                 "dates</a>.</p>",
        "sheets": "<p>Dans Google Sheets, la formule =SOMME(B2:B8) est la même. Pour le total, sélectionnez la "
                  "cellule, ouvrez le menu Format, puis Nombre, et choisissez Durée : le total s'affiche alors "
                  "au-delà de 24 heures (37:30:00). La multiplication par 24 pour obtenir un nombre décimal "
                  "fonctionne de la même façon.</p>",
        "pieges": [
            "Tapez 7:30 et non 7,30 ou 7h30 : sans les deux-points, Excel ne reconnaît pas une durée. Une durée reconnue s'aligne à droite dans la cellule.",
            "7,5 heures et 7:30 sont la même durée, mais pas le même contenu de cellule. Ne mélangez pas les deux écritures dans une même colonne.",
            "N'oubliez pas les crochets : le format h:mm, sans crochets, repart de zéro toutes les 24 heures.",
            "Le format [h]:mm se met sur la cellule du total. Les durées de la liste peuvent rester au format d'heure habituel.",
            "Pour une durée de plus de 24 heures à saisir directement, tapez-la telle quelle (30:00) dans une cellule au format [h]:mm.",
            "Une cellule remplie de #### alors que la colonne est assez large signale le plus souvent une durée négative : vérifiez l'ordre de la soustraction.",
            "Pour calculer une paie, multipliez d'abord le total par 24. Sinon, vous multipliez le tarif par une fraction de journée et le montant est 24 fois trop petit.",
        ],
    },
    {
        "slug": "sierreur",
        "titre": "Remplacer #N/A ou #DIV/0! par un texte propre dans Excel avec SIERREUR",
        "court": "Remplacer une erreur par un texte (SIERREUR)",
        "description": "=SIERREUR(A2/B2;\"\") affiche le résultat du calcul, ou une cellule vide si le calcul "
                       "renvoie une erreur comme #DIV/0! ou #N/A. Syntaxe, exemples avec RECHERCHEV et pièges.",
        "bref": "Entourez votre formule avec SIERREUR et indiquez quoi afficher en cas d'erreur : "
                "=SIERREUR(A2/B2;\"\") affiche le résultat de la division, ou une cellule vide si B2 vaut zéro. "
                "Vous pouvez aussi afficher un texte (\"Introuvable\") ou un nombre (0).",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-27",
        "etapes": [
            "Cliquez sur la cellule qui affiche l'erreur et ouvrez-la avec <kbd>F2</kbd>.",
            "Juste après le signe =, tapez SIERREUR(",
            "Allez à la fin de la formule, tapez un point-virgule, puis ce qu'il faut afficher en cas d'erreur : \"\" pour une cellule vide, 0, ou un texte entre guillemets.",
            "Fermez la parenthèse et validez avec <kbd>Entrée</kbd>. La formule =A2/B2 est devenue =SIERREUR(A2/B2;\"\").",
            "Recopiez la formule vers le bas : les lignes sans erreur affichent leur résultat comme avant.",
        ],
        "formules": [
            ("=SIERREUR(A2/B2;\"\")", "Le résultat de la division, ou une cellule vide si le calcul échoue."),
            ("=SIERREUR(A2/B2;0)", "Le résultat de la division, ou 0 en cas d'erreur."),
            ("=SIERREUR(RECHERCHEV(E2;A:B;2;FAUX);\"Introuvable\")", "Le résultat de la recherche, ou le mot Introuvable si la valeur n'existe pas."),
            ("=SI.NON.DISP(RECHERCHEV(E2;A:B;2;FAUX);\"Introuvable\")", "Ne remplace que l'erreur #N/A et laisse voir les autres (Excel 2013 et versions suivantes)."),
            ("=SI(B2=0;\"\";A2/B2)", "Autre approche pour la division : on vérifie le diviseur avant de calculer."),
        ],
        "texte": "<p>Un tableau rempli de #DIV/0! ou de #N/A est pénible à lire, et une seule erreur dans une "
                 "colonne suffit à faire échouer le total placé en dessous. SIERREUR règle les deux problèmes. Sa "
                 "syntaxe est SIERREUR(valeur; valeur_si_erreur) : la formule à surveiller, puis ce qu'il faut "
                 "afficher si elle échoue. Si tout va bien, vous obtenez le résultat habituel.</p>"
                 "<p><strong>Quelles erreurs ?</strong> Toutes. L'aide de Microsoft donne la liste : #N/A, "
                 "#VALEUR!, #REF!, #DIV/0!, #NOMBRE!, #NOM? et #NUL!.</p>"
                 "<p><strong>Les deux cas les plus courants.</strong> Une division dont le diviseur est encore "
                 "vide ou égal à zéro (un taux, une moyenne, un prix au kilo), et une "
                 "<a href=\"/astuces/recherchev/\">RECHERCHEV</a> qui ne trouve pas la valeur cherchée et renvoie "
                 "#N/A. Dans le premier cas, on affiche le plus souvent une cellule vide ; dans le second, un "
                 "mot comme « Introuvable ».</p>"
                 "<p><strong>Vide, zéro ou texte ?</strong> Si la colonne sert ensuite à des calculs, préférez "
                 "\"\" ou 0 à un texte. Attention toutefois : un 0 est compté dans une "
                 "<a href=\"/astuces/calculer-une-moyenne/\">moyenne</a> et la fait baisser, alors qu'une cellule "
                 "affichant \"\" est ignorée.</p>"
                 "<p><strong>Ne masquez pas tout.</strong> C'est le revers de la fonction : elle cache aussi les "
                 "erreurs qui signalent un vrai problème, par exemple un nom de fonction mal tapé (#NOM?) ou une "
                 "colonne supprimée (#REF!). Vérifiez d'abord que la formule fonctionne sur quelques lignes, puis "
                 "ajoutez SIERREUR. Avec une recherche, SI.NON.DISP est plus prudent : elle ne remplace que "
                 "#N/A et laisse apparaître les autres erreurs.</p>",
        "sheets": "<p>Dans Google Sheets, SIERREUR porte le même nom et s'écrit de la même façon. Une différence : "
                  "le second argument y est facultatif. =SIERREUR(A2/B2) affiche simplement une cellule vide en "
                  "cas d'erreur.</p>",
        "pieges": [
            "SIERREUR masque toutes les erreurs, y compris celles qui révèlent une faute dans la formule. Testez la formule seule avant de l'entourer.",
            "Remplacer une erreur par 0 peut fausser une moyenne ou un minimum calculé sur la colonne. Une cellule vide (\"\") est souvent préférable.",
            "\"\" n'est pas une vraie cellule vide : c'est un texte de longueur nulle. Une addition directe comme =C2+1 sur cette cellule renvoie #VALEUR!, alors que SOMME l'ignore sans problème.",
            "Le texte de remplacement se met entre guillemets, un nombre s'écrit sans guillemets.",
            "N'entourez pas tout un tableau « par précaution » : vous ne verriez plus les erreurs le jour où une donnée manque vraiment.",
        ],
    },
    {
        "slug": "selectionner-colonne-ctrl-espace",
        "titre": "Sélectionner une colonne entière avec Ctrl + Espace",
        "court": "Sélectionner une colonne avec Ctrl + Espace",
        "description": "Cliquez dans la colonne puis appuyez sur Ctrl + Espace : toute la colonne est sélectionnée. "
                       "Maj + Espace fait la même chose pour la ligne. Raccourcis valables dans Excel et Google Sheets.",
        "bref": "Cliquez sur une cellule de la colonne, puis appuyez sur Ctrl + Espace : la colonne entière est "
                "sélectionnée, de la première à la dernière ligne de la feuille. Pour sélectionner la ligne entière, "
                "appuyez sur Maj + Espace.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-26",
        "video": "selectionner-colonne-ctrl-espace",
        "etapes": [
            "Cliquez sur n'importe quelle cellule de la colonne à sélectionner.",
            "Maintenez <kbd>Ctrl</kbd> et appuyez sur la barre d'<kbd>Espace</kbd> : toute la colonne est sélectionnée, sa lettre change de couleur en haut.",
            "Pour sélectionner la ligne entière, cliquez sur une de ses cellules et appuyez sur <kbd>Maj</kbd> + <kbd>Espace</kbd> : son numéro change de couleur à gauche.",
            "Pour étendre la sélection aux colonnes voisines, gardez <kbd>Maj</kbd> enfoncée et appuyez sur la flèche droite ou gauche (flèche haut ou bas pour des lignes).",
            "Appliquez ensuite ce que vous voulez à toute la colonne ou à toute la ligne : mise en forme, largeur, insertion, suppression.",
        ],
        "formules": [],
        "texte": "<p>Pour mettre une colonne en gras, changer son format, l'élargir ou la supprimer, il faut d'abord "
                 "la sélectionner en entier. Avec la souris, on clique sur la lettre en haut de la colonne, ou sur "
                 "le numéro à gauche de la ligne. L'aide de Microsoft donne aussi la version au clavier : cliquez "
                 "sur une cellule de la colonne puis appuyez sur <kbd>Ctrl</kbd> + <kbd>Espace</kbd>, ou sur une "
                 "cellule de la ligne puis sur <kbd>Maj</kbd> + <kbd>Espace</kbd>.</p>"
                 "<p><strong>Un moyen de s'en souvenir.</strong> <kbd>Ctrl</kbd> comme « colonne » : les deux mots "
                 "commencent par la même lettre. L'autre raccourci, avec <kbd>Maj</kbd>, est donc celui de la "
                 "ligne.</p>"
                 "<p><strong>Plusieurs colonnes ou plusieurs lignes.</strong> Si vous avez d'abord sélectionné des "
                 "cellules dans trois colonnes, <kbd>Ctrl</kbd> + <kbd>Espace</kbd> sélectionne les trois colonnes "
                 "entières. Vous pouvez aussi sélectionner une colonne, puis garder <kbd>Maj</kbd> enfoncée et "
                 "appuyer sur la flèche droite pour ajouter les suivantes. Avec la souris, l'aide de Microsoft "
                 "indique de cliquer sur la première lettre, puis sur les autres en maintenant <kbd>Ctrl</kbd> "
                 "pour des colonnes qui ne se touchent pas.</p>"
                 "<p><strong>Toute la colonne, pas seulement vos données.</strong> La sélection va jusqu'à la "
                 "dernière ligne de la feuille, bien au-delà de votre liste. Pour ne sélectionner que les cellules "
                 "remplies, utilisez plutôt <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + flèche du bas, expliqué dans "
                 "<a href=\"/astuces/aller-en-bas-liste-ctrl-fleche/\">aller tout en bas d'une longue liste</a>, "
                 "ou <a href=\"/astuces/selectionner-tableau-ctrl-a/\">Ctrl + A pour tout le tableau</a>.</p>"
                 "<p><strong>Et ensuite ?</strong> Une fois la colonne ou la ligne sélectionnée, tout s'enchaîne "
                 "au clavier : <a href=\"/astuces/inserer-ligne-ctrl-plus/\">Ctrl et la touche + pour insérer, "
                 "Ctrl et la touche - pour supprimer</a>. Et si la colonne contient des nombres, leur total "
                 "s'affiche tout de suite en bas de l'écran, comme le montre "
                 "<a href=\"/astuces/somme-sans-formule-barre-etat/\">la somme sans formule dans la barre "
                 "d'état</a>.</p>",
        "sheets": "<p>Les deux raccourcis sont les mêmes dans Google Sheets : d'après la liste officielle de Google, "
                  "Ctrl + Espace sélectionne la colonne et Maj + Espace sélectionne la ligne. Vous pouvez aussi "
                  "cliquer sur la lettre de la colonne ou sur le numéro de la ligne.</p>",
        "pieges": [
            "Si vous êtes en train de modifier une cellule (le curseur clignote dedans), Maj + Espace tape simplement un espace. Validez d'abord avec Entrée.",
            "La sélection couvre toute la colonne, y compris les lignes situées plus bas, hors de l'écran. Avant d'appuyer sur Suppr ou de supprimer la colonne, vérifiez qu'il n'y a rien d'autre en dessous de votre liste. En cas d'erreur, annulez avec Ctrl + Z.",
            "Si la colonne traverse des cellules fusionnées, Excel étend la sélection à toutes les colonnes concernées par la fusion.",
            "Dans une liste transformée en tableau (Ctrl + T), le premier appui sur Ctrl + Espace peut ne sélectionner que les données de la colonne à l'intérieur du tableau, et non la colonne entière de la feuille.",
            "Sur Mac, le raccourci de la colonne se fait avec la touche Contrôle (et non ⌘). Si macOS utilise déjà Contrôle + Espace pour autre chose, par exemple pour changer de langue de clavier, il peut ne pas répondre dans Excel : cliquez alors sur la lettre de la colonne.",
        ],
    },
    {
        "slug": "calculer-un-age",
        "titre": "Calculer un âge dans Excel à partir d'une date de naissance",
        "court": "Calculer un âge (DATEDIF)",
        "description": "La formule Excel et Google Sheets pour calculer un âge à partir d'une date de naissance : "
                       "=DATEDIF(A2;AUJOURDHUI();\"y\"). Âge en années et en mois, âge à une date donnée, erreurs courantes.",
        "bref": "Avec la date de naissance en A2, tapez =DATEDIF(A2;AUJOURDHUI();\"y\") : la formule renvoie l'âge "
                "en années révolues, et il se met à jour tout seul à chaque ouverture du fichier.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-26",
        "etapes": [
            "Tapez la date de naissance dans une cellule, par exemple 14/03/1988 en A2.",
            "Dans la cellule voisine, tapez =DATEDIF(A2;AUJOURDHUI();\"y\") en entier : Excel ne propose pas cette fonction dans sa liste pendant la saisie, c'est normal.",
            "Validez avec <kbd>Entrée</kbd> : l'âge en années s'affiche.",
            "Si une date s'affiche à la place d'un nombre, donnez à la cellule le format Standard (onglet Accueil, liste des formats de nombre).",
            "Recopiez la formule vers le bas pour calculer l'âge de toute la liste.",
        ],
        "formules": [
            ("=DATEDIF(A2;AUJOURDHUI();\"y\")", "Âge aujourd'hui, en années révolues, à partir de la date de naissance en A2."),
            ("=DATEDIF(A2;B2;\"y\")", "Âge à la date écrite en B2 (par exemple le jour d'une inscription)."),
            ("=DATEDIF(A2;AUJOURDHUI();\"ym\")", "Nombre de mois écoulés depuis le dernier anniversaire."),
            ("=DATEDIF(A2;AUJOURDHUI();\"m\")", "Âge en mois, utile pour un bébé."),
            ("=DATEDIF(A2;AUJOURDHUI();\"y\")&\" ans et \"&DATEDIF(A2;AUJOURDHUI();\"ym\")&\" mois\"", "Âge écrit en toutes lettres : 38 ans et 8 mois."),
            ("=DATEDIF(A2;AUJOURDHUI();\"y\")>=18", "VRAI si la personne est majeure, FAUX sinon."),
        ],
        "texte": "<p>La fonction DATEDIF compte le temps écoulé entre deux dates. Elle prend trois éléments, séparés "
                 "par des points-virgules : la date de début (la date de naissance), la date de fin, et une lettre "
                 "entre guillemets qui dit dans quelle unité compter. Avec \"y\" (comme <em>year</em>, année en "
                 "anglais), elle renvoie le nombre d'années complètes : l'âge ne change donc que le jour de "
                 "l'anniversaire, comme dans la vie.</p>"
                 "<p><strong>Les lettres restent en anglais.</strong> Même dans Excel en français, l'unité s'écrit "
                 "\"y\" pour les années, \"m\" pour les mois et \"d\" pour les jours. \"ym\" donne les mois qui "
                 "restent une fois les années complètes retirées.</p>"
                 "<p><strong>AUJOURDHUI() pour un âge toujours à jour.</strong> La fonction AUJOURDHUI() renvoie "
                 "la date du jour, et se recalcule à chaque ouverture du fichier : l'âge reste donc juste sans "
                 "rien retoucher. Pour connaître l'âge à une date précise (le jour d'un événement, la date d'une "
                 "inscription), remplacez AUJOURDHUI() par la cellule qui contient cette date.</p>"
                 "<p><strong>Une fonction un peu cachée.</strong> DATEDIF fonctionne dans Excel, mais elle "
                 "n'apparaît pas dans la liste des fonctions proposées quand on commence à taper. Il faut l'écrire "
                 "en entier, sans faute. L'aide de Microsoft prévient par ailleurs que, dans certains cas, elle "
                 "peut donner des résultats incorrects, et déconseille l'unité \"md\" (les jours restants une fois "
                 "les mois retirés). Pour un âge en années et en mois, les unités \"y\" et \"ym\" suffisent.</p>"
                 "<p><strong>Pourquoi ne pas diviser par 365 ?</strong> On voit souvent "
                 "=(AUJOURDHUI()-A2)/365. Cette formule donne un nombre à virgule, et elle se décale à cause des "
                 "années bissextiles : autour de la date d'anniversaire, elle peut annoncer un an de trop ou de "
                 "moins. DATEDIF compare les dates elles-mêmes et ne se trompe pas de jour.</p>"
                 "<p>Pour compter des jours plutôt que des années, voyez "
                 "<a href=\"/astuces/nombre-de-jours-entre-deux-dates/\">calculer le nombre de jours entre deux "
                 "dates</a>.</p>",
        "sheets": "<p>Dans Google Sheets, la formule est identique : =DATEDIF(A2;AUJOURDHUI();\"y\"), avec les mêmes "
                  "unités \"Y\", \"M\", \"D\" et \"YM\" (majuscules ou minuscules). L'aide de Google précise que si "
                  "le résultat s'affiche comme une date, il faut remettre la cellule au format Nombre.</p>",
        "pieges": [
            "La date de naissance doit venir en premier. Si la date de début est postérieure à la date de fin, Excel affiche l'erreur #NOMBRE!.",
            "N'oubliez pas les guillemets autour de la lettre : \"y\". Sans eux, Excel ne comprend pas la formule.",
            "Si la date de naissance est alignée à gauche dans la cellule, Excel l'a prise pour du texte et la formule renvoie #VALEUR!. Retapez-la sous la forme 14/03/1988.",
            "Excel ne reconnaît pas les dates antérieures au 1er janvier 1900 : la formule ne fonctionne pas pour une généalogie ancienne.",
            "Une année tapée sur deux chiffres (14/03/30) peut être comprise comme 1930 ou comme 2030 selon les cas. Tapez toujours l'année sur quatre chiffres.",
            "L'âge calculé avec AUJOURDHUI() change avec le temps. Pour garder l'âge à une date donnée, utilisez une date fixe à la place.",
        ],
    },
    {
        "slug": "inserer-ligne-ctrl-plus", "etapes_excel": True,
        "titre": "Insérer une ligne sans la souris avec Ctrl + « + »",
        "court": "Insérer une ligne avec Ctrl + « + »",
        "description": "Sélectionnez la ligne avec Maj + Espace, puis appuyez sur Ctrl et la touche + : Excel insère "
                       "une ligne vide juste au-dessus. Ctrl et la touche - la supprime. Équivalent dans Google Sheets.",
        "bref": "Cliquez dans la ligne au-dessus de laquelle vous voulez ajouter une ligne, appuyez sur Maj + Espace "
                "pour la sélectionner en entier, puis sur Ctrl et la touche + : une ligne vide est insérée juste "
                "au-dessus. Pour supprimer la ligne sélectionnée, appuyez sur Ctrl et la touche - (moins).",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-25",
        "video": "inserer-ligne-ctrl-plus",
        "etapes": [
            "Cliquez sur une cellule de la ligne qui doit descendre : la nouvelle ligne viendra se placer juste au-dessus.",
            "Appuyez sur <kbd>Maj</kbd> + <kbd>Espace</kbd> : la ligne entière est sélectionnée, son numéro change de couleur à gauche.",
            "Maintenez <kbd>Ctrl</kbd> et appuyez sur la touche <kbd>+</kbd> : une ligne vide apparaît, et les lignes suivantes descendent d'un cran.",
            "Tapez vos données dans la nouvelle ligne.",
            "Pour supprimer une ligne, sélectionnez-la de la même façon avec <kbd>Maj</kbd> + <kbd>Espace</kbd>, puis appuyez sur <kbd>Ctrl</kbd> et la touche <kbd>-</kbd> (moins).",
        ],
        "formules": [],
        "texte": "<p>Quand on a oublié un client, une dépense ou une date au milieu d'une liste, il faut ouvrir une "
                 "ligne au bon endroit. Le chemin habituel passe par la souris : clic droit sur le numéro de la "
                 "ligne, puis « Insérer ». Avec deux raccourcis, les mains ne quittent pas le clavier : "
                 "<kbd>Maj</kbd> + <kbd>Espace</kbd> sélectionne la ligne entière (l'aide de Microsoft l'indique : "
                 "cliquez sur une cellule de la ligne, puis appuyez sur Maj+Espace), et <kbd>Ctrl</kbd> + "
                 "<kbd>+</kbd> insère.</p>"
                 "<p><strong>La nouvelle ligne se place au-dessus.</strong> Excel ajoute toujours les lignes "
                 "au-dessus de la sélection. Pour ajouter une ligne entre la ligne 3 et la ligne 4, placez-vous donc "
                 "sur la ligne 4.</p>"
                 "<p><strong>Plusieurs lignes d'un coup.</strong> Excel insère autant de lignes que vous en avez "
                 "sélectionné. Après <kbd>Maj</kbd> + <kbd>Espace</kbd>, gardez <kbd>Maj</kbd> enfoncée et appuyez "
                 "deux fois sur la flèche du bas : trois lignes sont sélectionnées, et <kbd>Ctrl</kbd> + "
                 "<kbd>+</kbd> en insère trois.</p>"
                 "<p><strong>Sans sélectionner la ligne.</strong> Si une seule cellule est sélectionnée, "
                 "<kbd>Ctrl</kbd> + <kbd>+</kbd> ouvre une petite fenêtre qui demande quoi insérer. Choisissez "
                 "« Ligne entière » puis validez avec <kbd>Entrée</kbd>. Il en va de même pour la suppression "
                 "avec <kbd>Ctrl</kbd> + <kbd>-</kbd>.</p>"
                 "<p><strong>Et pour une colonne ?</strong> Le principe est le même : <kbd>Ctrl</kbd> + "
                 "<kbd>Espace</kbd> sélectionne la colonne entière, puis <kbd>Ctrl</kbd> + <kbd>+</kbd> insère une "
                 "colonne vide à sa gauche, et <kbd>Ctrl</kbd> + <kbd>-</kbd> supprime la colonne sélectionnée.</p>"
                 "<p><strong>La mise en forme suit.</strong> D'après l'aide de Microsoft, la mise en forme de la "
                 "ligne sélectionnée (couleur, bordures) est transférée à la ligne insérée. Si vous n'en voulez pas, "
                 "cliquez sur le bouton « Options d'insertion » qui apparaît juste après l'insertion.</p>"
                 "<p>Pour insérer plusieurs lignes à des endroits différents, insérez la première, déplacez-vous, "
                 "puis <a href=\"/astuces/repeter-derniere-action-f4/\">répétez l'action avec F4</a>. Et si votre "
                 "liste est un vrai tableau, créé avec "
                 "<a href=\"/astuces/liste-en-tableau-ctrl-t/\">Ctrl + T</a>, il suffit d'écrire sous la dernière "
                 "ligne pour qu'il s'agrandisse tout seul.</p>",
        "sheets": "<p>Dans Google Sheets, la sélection se fait de la même façon : Maj + Espace pour la ligne, "
                  "Ctrl + Espace pour la colonne. Les raccourcis d'insertion sont différents : d'après la liste "
                  "officielle de Google, une fois la ligne sélectionnée, Ctrl + Alt + = insère une ligne au-dessus "
                  "et Ctrl + Alt + - supprime la ligne (sur Mac, ⌘ + Option + = et ⌘ + Option + -). Si le raccourci "
                  "ne répond pas avec votre clavier, faites un clic droit sur le numéro de la ligne : le menu "
                  "propose d'insérer une ligne au-dessus ou en dessous, ou de supprimer la ligne.</p>",
        "pieges": [
            "Sur un clavier sans pavé numérique, le signe + s'obtient avec la touche Maj : le raccourci devient alors Ctrl + Maj + +, sur la touche qui porte les signes = et +.",
            "Si rien ne se passe, vérifiez que vous n'êtes pas en train de modifier une cellule (le curseur clignote dedans) : validez d'abord avec Entrée.",
            "Supprimer une ligne efface tout son contenu, y compris dans les colonnes situées plus à droite, hors de l'écran. En cas d'erreur, annulez tout de suite avec Ctrl + Z.",
            "Ne confondez pas avec la touche Suppr : elle vide les cellules mais laisse la ligne en place. Ctrl + - retire la ligne, et les suivantes remontent.",
            "Une formule comme =SOMME(C2:C7) s'adapte quand la ligne est insérée à l'intérieur de la plage. Une ligne ajoutée juste sous la dernière cellule de la plage n'est pas comptée : vérifiez vos totaux.",
            "Sur une feuille protégée, l'insertion et la suppression de lignes peuvent être bloquées.",
        ],
    },
    {
        "slug": "calculer-tva-ht-ttc",
        "titre": "Calculer la TVA dans Excel : passer du HT au TTC et du TTC au HT",
        "court": "Calculer la TVA : HT, TTC",
        "description": "Les formules Excel et Google Sheets pour calculer la TVA : passer d'un prix HT au prix TTC, "
                       "retrouver le HT à partir du TTC et isoler le montant de TVA. Formules prêtes à copier.",
        "bref": "Avec un prix HT en A2 et le taux de TVA en B2 (par exemple 20 %), le prix TTC s'obtient avec "
                "=A2*(1+B2). Dans l'autre sens, un prix TTC en A2 donne le prix HT avec =A2/(1+B2).",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-25",
        "etapes": [
            "Tapez le prix HT dans une cellule (par exemple A2) et le taux de TVA dans la cellule voisine (B2), avec son signe : 20 %.",
            "Pour le montant de la TVA, tapez =A2*B2 en C2 et validez avec <kbd>Entrée</kbd>.",
            "Pour le prix TTC, tapez =A2*(1+B2) en D2. Les parenthèses sont indispensables.",
            "Dans l'autre sens, si A2 contient un prix TTC, tapez =A2/(1+B2) pour retrouver le prix HT.",
            "Recopiez les formules vers le bas pour calculer les lignes suivantes.",
        ],
        "formules": [
            ("=A2*(1+B2)", "Prix TTC à partir du prix HT (A2) et du taux de TVA (B2)."),
            ("=A2*B2", "Montant de la TVA à partir du prix HT."),
            ("=A2*1,2", "Prix TTC à 20 %, sans cellule à part pour le taux."),
            ("=A2/(1+B2)", "Prix HT à partir du prix TTC (A2) et du taux (B2)."),
            ("=A2/1,2", "Prix HT à partir d'un prix TTC à 20 %."),
            ("=A2-A2/(1+B2)", "Montant de la TVA comprise dans un prix TTC (A2)."),
            ("=ARRONDI(A2*(1+B2);2)", "Prix TTC arrondi au centime."),
            ("=A2*(1+$F$1)", "Prix TTC quand le taux est écrit une seule fois, en F1, pour toute la colonne."),
        ],
        "texte": "<p>Le prix HT (hors taxes) est le prix avant la TVA ; le prix TTC (toutes taxes comprises) est "
                 "celui que paie le client. La TVA se calcule sur le prix HT : on multiplie le prix HT par le taux. "
                 "Pour un article à 100 € HT avec une TVA à 20 %, la TVA vaut 100 × 20 %, soit 20 €, et le prix "
                 "TTC 120 €. La formule =A2*(1+B2) fait les deux opérations en une fois : elle multiplie le prix "
                 "par 1,2.</p>"
                 "<p><strong>Du TTC au HT : on divise.</strong> C'est l'erreur la plus courante : pour retrouver le "
                 "prix HT, on ne retire pas 20 % du prix TTC. 120 € moins 20 % donnent 96 €, et non 100 €, parce "
                 "que les 20 % ont été calculés sur le prix HT. Il faut diviser le prix TTC par 1 plus le taux : "
                 "120/1,2 = 100. Le même raisonnement est détaillé dans "
                 "<a href=\"/astuces/pourcentage-augmentation-baisse/\">calculer une augmentation ou une baisse en "
                 "pourcentage</a>.</p>"
                 "<p><strong>La TVA comprise dans un prix TTC.</strong> Une fois le prix HT retrouvé, la TVA est la "
                 "différence entre les deux : =A2-A2/(1+B2). Dans un prix de 120 € TTC à 20 %, il y a 20 € de TVA.</p>"
                 "<p><strong>Un seul taux pour toute la colonne.</strong> Écrivez le taux une fois, par exemple en "
                 "F1, et fixez cette cellule avec des signes $ dans la formule : =A2*(1+$F$1). En recopiant vers le "
                 "bas, A2 devient A3, A4, mais $F$1 ne bouge pas. Si le taux change, vous ne modifiez qu'une "
                 "cellule. Voyez <a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">bloquer une cellule avec "
                 "le signe $</a>.</p>"
                 "<p><strong>Quel taux utiliser ?</strong> En France métropolitaine, les taux les plus courants "
                 "sont 20 % (taux normal, qui s'applique à la plupart des biens et des services), 10 %, 5,5 % et "
                 "2,1 %. Le taux dépend du produit ou du service vendu, et les règles peuvent changer : vérifiez "
                 "celui qui s'applique à votre cas sur le site officiel impots.gouv.fr ou auprès de votre "
                 "comptable. Cette page explique le calcul, pas la règle fiscale.</p>"
                 "<p><strong>Arrondir au centime.</strong> Avec un taux de 5,5 %, le résultat a souvent plus de "
                 "deux décimales. Le format monétaire ne change que l'affichage : pour que le nombre lui-même "
                 "soit arrondi, entourez le calcul avec ARRONDI, comme dans =ARRONDI(A2*(1+B2);2). Voyez "
                 "<a href=\"/astuces/arrondir-un-nombre/\">arrondir un nombre</a>.</p>",
        "sheets": "<p>Toutes ces formules s'écrivent de la même façon dans Google Sheets, ARRONDI comprise, avec le "
                  "point-virgule entre les arguments. Pour afficher le taux en pourcentage, sélectionnez la cellule "
                  "puis cliquez sur le bouton % de la barre d'outils.</p>",
        "pieges": [
            "Pour passer du TTC au HT, on divise par 1 plus le taux (1,2 pour 20 %). Retirer 20 % du prix TTC donne un résultat faux.",
            "Tapez le taux avec son signe (20 %) dans la cellule. Si vous tapez 20 tout court, =A2*(1+B2) multiplie le prix par 21.",
            "N'oubliez pas les parenthèses : =A2*1+B2 calcule d'abord A2*1, puis ajoute le taux, ce qui n'a aucun sens.",
            "Écrivez les décimales avec une virgule : 1,2 et 5,5 %. Avec un point, Excel en français ne reconnaît pas le nombre.",
            "Sur une facture, la somme des TTC arrondis ligne par ligne peut différer d'un centime du total HT multiplié par le taux. Choisissez une méthode et gardez-la sur tout le document.",
            "Si vous ne facturez pas la TVA (franchise en base, par exemple), il n'y a pas de TTC à calculer : le prix HT est le prix à payer.",
        ],
    },
    {
        "slug": "recopier-vers-le-bas-ctrl-d",
        "titre": "Recopier une formule vers le bas en deux touches avec Ctrl + D",
        "court": "Recopier vers le bas avec Ctrl + D",
        "description": "Sélectionnez la cellule à recopier et celles du dessous, puis appuyez sur Ctrl + D : la "
                       "formule est recopiée jusqu'en bas. Ctrl + R fait la même chose vers la droite.",
        "bref": "Sélectionnez la cellule qui contient la formule ainsi que les cellules situées en dessous, puis "
                "appuyez sur Ctrl + D : la formule est recopiée dans toute la sélection. Pour recopier vers la "
                "droite, sur une ligne, utilisez Ctrl + R.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-24",
        "video": "recopier-vers-le-bas-ctrl-d",
        "etapes": [
            "Écrivez la formule dans la première cellule, par exemple =B2*1,2 en C2, et validez avec <kbd>Entrée</kbd>.",
            "Cliquez sur cette cellule, puis faites glisser la souris vers le bas jusqu'à la dernière ligne à remplir (ici de C2 à C7).",
            "Maintenez <kbd>Ctrl</kbd> et appuyez sur <kbd>D</kbd> : la formule est recopiée dans toutes les cellules sélectionnées.",
            "Cliquez sur une des cellules remplies pour vérifier : la formule s'est adaptée à sa ligne (=B3*1,2, =B4*1,2, etc.).",
            "Pour recopier vers la droite, sélectionnez la cellule de départ et celles situées à sa droite, puis appuyez sur <kbd>Ctrl</kbd> + <kbd>R</kbd>.",
        ],
        "formules": [],
        "texte": "<p>Quand une formule doit servir sur toutes les lignes d'une liste, inutile de la retaper ni de "
                 "faire un copier-coller. L'aide de Microsoft l'indique : après avoir sélectionné la cellule "
                 "contenant la formule et les cellules voisines à remplir, Ctrl + D recopie la formule dans la "
                 "colonne, et Ctrl + R la recopie à droite dans la ligne. Pour s'en souvenir : R comme "
                 "« right », droite en anglais, et D comme « down », bas.</p>"
                 "<p>Comme avec un copier-coller, la formule s'adapte à chaque ligne : =B2*1,2 devient =B3*1,2 "
                 "sur la ligne suivante, puis =B4*1,2. Si une cellule de la formule doit rester la même partout, "
                 "un taux écrit en E1 par exemple, fixez-la avec des signes $ avant de recopier : voyez "
                 "<a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">bloquer une cellule avec le signe $</a>.</p>"
                 "<p><strong>Sans sélection.</strong> Dans Excel, si vous cliquez sur une seule cellule et appuyez "
                 "sur <kbd>Ctrl</kbd> + <kbd>D</kbd>, elle reçoit le contenu de la cellule située juste au-dessus. "
                 "C'est pratique pendant une saisie, quand une ligne reprend la même ville ou la même date que la "
                 "précédente. De la même façon, <kbd>Ctrl</kbd> + <kbd>R</kbd> reprend la cellule de gauche.</p>"
                 "<p>Le raccourci ne sert pas qu'aux formules : un texte, un nombre ou une date se recopient de la "
                 "même manière, avec leur mise en forme (couleur, bordures, format de nombre).</p>"
                 "<p>Deux autres façons d'arriver au même résultat : "
                 "<a href=\"/astuces/recopier-formule-double-clic/\">le double-clic sur la poignée de recopie</a>, "
                 "idéal quand la colonne voisine est déjà remplie, et "
                 "<a href=\"/astuces/remplir-plusieurs-cellules-ctrl-entree/\">Ctrl + Entrée</a>, qui écrit la même "
                 "chose dans plusieurs cellules au moment de la saisie. Pour sélectionner rapidement une longue "
                 "colonne sans la souris, aidez-vous de "
                 "<a href=\"/astuces/aller-en-bas-liste-ctrl-fleche/\">Ctrl + Maj + ↓</a>.</p>",
        "sheets": "<p>Les deux raccourcis existent aussi dans Google Sheets : la liste officielle de Google les "
                  "nomme « Remplir vers le bas » (Ctrl + D) et « Remplir vers la droite » (Ctrl + R) ; sur Mac, "
                  "remplacez Ctrl par ⌘. Sélectionnez d'abord la cellule de départ et les cellules à remplir, "
                  "comme dans Excel.</p>",
        "pieges": [
            "La cellule à recopier doit être la première de la sélection, tout en haut pour Ctrl + D, tout à gauche pour Ctrl + R. C'est toujours elle qui est recopiée dans les autres.",
            "Les cellules de la sélection qui contenaient déjà quelque chose sont remplacées sans avertissement. En cas d'erreur, annulez tout de suite avec Ctrl + Z.",
            "La mise en forme est recopiée avec le contenu : une couleur de fond ou une bordure de la première cellule se retrouve sur toutes les autres.",
            "Ctrl + D ne crée pas de suite : 1 reste 1 sur toutes les lignes, lundi reste lundi. Pour obtenir 1, 2, 3 ou lundi, mardi, mercredi, faites glisser la poignée de recopie.",
            "Si une cellule est en cours de modification (le curseur clignote dedans), le raccourci ne recopie rien. Validez d'abord avec Entrée.",
        ],
    },
    {
        "slug": "pourcentage-augmentation-baisse",
        "titre": "Calculer une augmentation ou une baisse en pourcentage dans Excel",
        "court": "Augmentation ou baisse en pourcentage",
        "description": "Comment calculer un pourcentage d'augmentation ou de baisse entre deux valeurs dans Excel et "
                       "Google Sheets, et comment appliquer une hausse ou une remise à un prix. Formules prêtes à copier.",
        "bref": "Pour connaître l'évolution entre une ancienne valeur (A2) et une nouvelle (B2), tapez =(B2-A2)/A2, "
                "puis mettez la cellule au format pourcentage. Un résultat positif est une augmentation, un "
                "résultat négatif une baisse.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-24",
        "etapes": [
            "Placez l'ancienne valeur dans une cellule (par exemple A2) et la nouvelle dans la cellule voisine (B2).",
            "Dans une troisième cellule, tapez =(B2-A2)/A2 et validez avec <kbd>Entrée</kbd>. Les parenthèses sont indispensables.",
            "Le résultat s'affiche sous forme décimale, par exemple 0,25. Sélectionnez la cellule puis, dans l'onglet Accueil, cliquez sur le bouton « Style de pourcentage » (%) : elle affiche 25 %.",
            "Pour afficher une ou deux décimales (25,4 %), utilisez le bouton « Augmenter les décimales » situé à côté.",
            "Recopiez la formule vers le bas pour calculer l'évolution des lignes suivantes.",
        ],
        "formules": [
            ("=(B2-A2)/A2", "Évolution entre l'ancienne valeur (A2) et la nouvelle (B2). À afficher au format pourcentage."),
            ("=B2/A2-1", "Le même calcul, écrit autrement : le résultat est identique."),
            ("=A2*(1+B2)", "Augmente A2 du pourcentage écrit en B2 (par exemple 5 %)."),
            ("=A2*(1-B2)", "Diminue A2 du pourcentage écrit en B2 : une remise, par exemple."),
            ("=A2*1,05", "Augmente A2 de 5 %, sans cellule à part pour le taux."),
            ("=A2/(1+B2)", "Retrouve la valeur de départ quand A2 a déjà été augmenté du pourcentage B2."),
            ("=SIERREUR((B2-A2)/A2;\"\")", "Laisse la cellule vide au lieu d'afficher une erreur quand l'ancienne valeur est absente ou égale à zéro."),
        ],
        "texte": "<p>Le calcul tient en une phrase : on prend la différence entre la nouvelle valeur et l'ancienne, "
                 "et on la divise par l'ancienne. Un loyer qui passe de 600 € à 630 € a augmenté de "
                 "(630-600)/600, soit 0,05, c'est-à-dire 5 %. Une facture qui passe de 80 € à 68 € a baissé de "
                 "(68-80)/80, soit -0,15 : le signe moins indique une baisse de 15 %. L'aide de Microsoft donne le "
                 "même modèle avec des nombres, par exemple =(2500-2342)/2342.</p>"
                 "<p><strong>Pourquoi les parenthèses ?</strong> Sans elles, =B2-A2/A2 calcule d'abord la division "
                 "A2/A2, qui vaut 1, et vous obtenez la nouvelle valeur moins 1. Le résultat n'a alors plus aucun "
                 "sens. Le rappel sur l'ordre des calculs se trouve dans "
                 "<a href=\"/astuces/soustraction-multiplication-division/\">soustraire, multiplier, diviser</a>.</p>"
                 "<p><strong>Appliquer une hausse ou une baisse.</strong> C'est la question inverse : vous "
                 "connaissez le pourcentage et vous cherchez le nouveau montant. Multipliez la valeur par 1 plus le "
                 "pourcentage pour une hausse, par 1 moins le pourcentage pour une baisse. Avec un prix de 80 € en "
                 "A2 et 15 % en B2, =A2*(1-B2) donne 68 €. Si le taux est le même pour toute une colonne, "
                 "écrivez-le dans une seule cellule et fixez-la avec des signes $ : =A2*(1+$E$1). Voyez "
                 "<a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">bloquer une cellule avec le signe $</a>.</p>"
                 "<p><strong>Retrouver la valeur de départ.</strong> Après une hausse de 20 %, on ne revient pas au "
                 "montant initial en retirant 20 % : il faut diviser par 1,2. Un prix de 120 € obtenu après une "
                 "hausse de 20 % valait 120/1,2, soit 100 €, alors que 120 € moins 20 % donne 96 €.</p>"
                 "<p>Pour les autres calculs de pourcentage, comme la part d'un total, consultez "
                 "<a href=\"/astuces/calculer-un-pourcentage/\">calculer un pourcentage</a>. Et pour appliquer la "
                 "formule à toute une colonne, <a href=\"/astuces/recopier-vers-le-bas-ctrl-d/\">recopiez-la vers "
                 "le bas avec Ctrl + D</a>.</p>",
        "sheets": "<p>Les formules sont exactement les mêmes dans Google Sheets, SIERREUR comprise. Pour "
                  "l'affichage, sélectionnez la cellule puis cliquez sur le bouton % de la barre d'outils, ou "
                  "passez par le menu Format, Nombre, Pourcentage.</p>",
        "pieges": [
            "On divise toujours par l'ancienne valeur, celle de départ. En divisant par la nouvelle, le pourcentage obtenu est faux.",
            "Si l'ancienne valeur est vide ou égale à zéro, la formule affiche #DIV/0! : une évolution à partir de zéro ne se calcule pas. Utilisez la version avec SIERREUR pour laisser la cellule vide.",
            "Tapez le pourcentage avec son signe (5 %) dans la cellule du taux. Si vous tapez 5 tout court, =A2*(1+B2) multiplie le montant par 6.",
            "Appliquer le format pourcentage à une cellule qui contient déjà un nombre le multiplie par 100 à l'affichage : 25 devient 2500 %. Faites le calcul d'abord, le format ensuite.",
            "Une hausse de 10 % suivie d'une baisse de 10 % ne ramène pas au point de départ : 100 € deviennent 110 €, puis 99 €.",
            "Deux évolutions successives ne s'additionnent pas : +10 % puis +10 % font +21 %, et non +20 %.",
        ],
    },
    {
        "slug": "selectionner-tableau-ctrl-a",
        "titre": "Sélectionner tout un tableau en deux touches avec Ctrl + A",
        "court": "Sélectionner tout un tableau avec Ctrl + A",
        "description": "Cliquez dans votre liste puis appuyez sur Ctrl + A : Excel sélectionne tout le tableau d'un "
                       "coup, sans faire glisser la souris. Une deuxième pression sélectionne toute la feuille.",
        "bref": "Cliquez sur n'importe quelle cellule de votre liste, puis appuyez sur Ctrl + A : Excel sélectionne "
                "tout le bloc de données autour de cette cellule. Appuyez une deuxième fois sur Ctrl + A pour "
                "sélectionner la feuille entière.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-23",
        "video": "selectionner-tableau-ctrl-a",
        "etapes": [
            "Cliquez sur une cellule remplie de votre liste, n'importe laquelle.",
            "Maintenez <kbd>Ctrl</kbd> et appuyez sur <kbd>A</kbd> : toute la liste est sélectionnée, titres compris.",
            "Faites ce que vous aviez prévu : copier avec <kbd>Ctrl</kbd> + <kbd>C</kbd>, changer la police, ajouter des bordures, etc.",
            "Pour sélectionner toute la feuille, appuyez une deuxième fois sur <kbd>Ctrl</kbd> + <kbd>A</kbd>.",
            "Pour annuler la sélection, cliquez simplement sur une cellule.",
        ],
        "formules": [],
        "texte": "<p>Sélectionner une longue liste à la souris oblige à faire défiler la feuille en maintenant le "
                 "bouton enfoncé, et l'on dépasse souvent la dernière ligne. Avec <kbd>Ctrl</kbd> + <kbd>A</kbd>, "
                 "la sélection est immédiate et s'arrête exactement au bord des données, que la liste compte dix "
                 "lignes ou dix mille.</p>"
                 "<p>L'aide de Microsoft le résume ainsi : si la feuille contient des données, Ctrl + A sélectionne "
                 "la zone active, et une deuxième pression sélectionne toute la feuille. La « zone active », c'est "
                 "le bloc de cellules remplies qui entoure la cellule où vous avez cliqué : il s'arrête à la "
                 "première ligne vide et à la première colonne vide rencontrées.</p>"
                 "<p>Pour sélectionner toute la feuille à la souris, vous pouvez aussi cliquer sur le bouton "
                 "« Sélectionner tout », le petit triangle situé dans le coin supérieur gauche de la grille, entre "
                 "la lettre A et le chiffre 1.</p>"
                 "<p>Besoin d'une seule colonne de données plutôt que de tout le tableau ? Cliquez sur sa première "
                 "cellule, puis utilisez <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>↓</kbd>, présenté dans "
                 "<a href=\"/astuces/aller-en-bas-liste-ctrl-fleche/\">aller en bas d'une liste avec Ctrl + ↓</a>. "
                 "Et une fois la liste sélectionnée, <a href=\"/astuces/liste-en-tableau-ctrl-t/\">Ctrl + T la "
                 "transforme en tableau</a> ou <a href=\"/astuces/graphique-en-une-touche-alt-f1/\">Alt + F1 en "
                 "fait un graphique</a>.</p>",
        "sheets": "<p>Dans Google Sheets, Ctrl + A est aussi le raccourci pour tout sélectionner (⌘ + A sur Mac) ; "
                  "la liste officielle des raccourcis de Google indique également Ctrl + Maj + Espace. Regardez "
                  "bien la zone colorée après avoir appuyé : si elle dépasse votre liste et couvre toute la "
                  "feuille, sélectionnez plutôt la liste en cliquant sur sa première cellule, puis en cliquant sur "
                  "la dernière avec la touche Maj enfoncée.</p>",
        "pieges": [
            "Une ligne ou une colonne entièrement vide au milieu de la liste coupe la sélection : seules les données qui touchent la cellule de départ sont prises. Supprimez les lignes vides, ou appuyez une deuxième fois et vérifiez la sélection.",
            "Si la cellule de départ est vide et isolée, il n'y a pas de bloc de données autour d'elle : c'est toute la feuille qui est sélectionnée.",
            "Si une cellule est en cours de modification (le curseur clignote dedans), Ctrl + A ne sélectionne pas le tableau. Validez d'abord avec Entrée, ou annulez avec Échap.",
            "Quand tout est sélectionné, ne tapez rien : le premier caractère saisi remplacerait le contenu de la cellule active. En cas d'erreur, annulez avec Ctrl + Z.",
            "Un titre écrit juste au-dessus de la liste, sans ligne vide entre les deux, fait partie du bloc et sera sélectionné lui aussi.",
        ],
    },
    {
        "slug": "soustraction-multiplication-division",
        "titre": "Faire une soustraction, une multiplication ou une division dans Excel",
        "court": "Soustraire, multiplier, diviser",
        "description": "Comment soustraire, multiplier et diviser dans Excel et Google Sheets : les signes -, * et /, "
                       "des formules prêtes à copier, la fonction PRODUIT et l'erreur #DIV/0! expliquée.",
        "bref": "Commencez par le signe =, puis utilisez - pour soustraire, * (astérisque) pour multiplier et / "
                "(barre oblique) pour diviser : =A2-B2, =A2*B2, =A2/B2. Validez avec Entrée.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-23",
        "etapes": [
            "Cliquez dans la cellule où le résultat doit apparaître.",
            "Tapez le signe = : c'est lui qui annonce un calcul.",
            "Cliquez sur la première cellule (par exemple A2), tapez le signe de l'opération (-, * ou /), puis cliquez sur la deuxième cellule (par exemple B2).",
            "Validez avec <kbd>Entrée</kbd> : la cellule affiche le résultat, et la formule reste visible dans la barre de formule.",
            "Pour faire le même calcul sur les lignes suivantes, recopiez la formule vers le bas.",
        ],
        "formules": [
            ("=A2-B2", "Soustraction : le contenu de A2 moins celui de B2."),
            ("=A2*B2", "Multiplication : A2 multiplié par B2, par exemple une quantité par un prix."),
            ("=A2/B2", "Division : A2 divisé par B2."),
            ("=A2*$E$1", "Multiplie A2 par la cellule E1, qui reste fixe quand on recopie la formule vers le bas."),
            ("=(A2-B2)/B2", "Les parenthèses forcent la soustraction à se faire avant la division."),
            ("=PRODUIT(A2:A5)", "Multiplie entre eux tous les nombres de A2 à A5."),
            ("=SOMME(A2:A10)-B2", "Additionne A2 à A10, puis retire B2."),
            ("=SIERREUR(A2/B2;0)", "Affiche 0 au lieu d'une erreur quand la division est impossible."),
        ],
        "texte": "<p>Dans un tableur, les quatre opérations s'écrivent avec quatre signes : + pour l'addition, - "
                 "pour la soustraction, * (l'astérisque) pour la multiplication et / (la barre oblique) pour la "
                 "division. Sur un clavier avec pavé numérique, ces quatre touches sont regroupées autour des "
                 "chiffres. Vous pouvez calculer avec des nombres tapés directement (=10-5, =5*10, =10/5) ou, "
                 "mieux, avec des cellules : si un nombre change, le résultat se met à jour tout seul.</p>"
                 "<p>Il n'existe pas de fonction SOUSTRAIRE dans Excel, l'aide de Microsoft le précise : on "
                 "utilise simplement le signe moins. Il n'y a pas non plus de fonction DIVISER : on utilise la barre "
                 "oblique (la fonction QUOTIENT, elle, ne garde que la partie entière du résultat). Pour la "
                 "multiplication, la fonction PRODUIT existe et rend service quand il y a beaucoup de cellules à "
                 "multiplier entre elles : =PRODUIT(A2:A5) est plus court que =A2*A3*A4*A5.</p>"
                 "<p><strong>L'ordre des calculs.</strong> Comme en mathématiques, les multiplications et les "
                 "divisions sont faites avant les additions et les soustractions : =2+3*4 donne 14, et non 20. "
                 "Pour imposer un autre ordre, ajoutez des parenthèses : =(2+3)*4 donne 20.</p>"
                 "<p><strong>Multiplier ou diviser toute une colonne par le même nombre.</strong> Écrivez ce "
                 "nombre dans une cellule à part, par exemple E1, puis utilisez =A2*$E$1. Les signes $ empêchent "
                 "la référence de se décaler quand vous recopiez la formule : voyez "
                 "<a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">bloquer une cellule avec le signe $</a> "
                 "et <a href=\"/astuces/recopier-formule-double-clic/\">recopier une formule d'un double-clic</a>.</p>"
                 "<p><strong>L'erreur #DIV/0!.</strong> Elle apparaît quand un nombre est divisé par zéro, ou par "
                 "une cellule vide. Ce n'est pas une panne : il manque simplement une valeur. Remplissez la cellule "
                 "qui sert de diviseur, ou entourez le calcul de SIERREUR pour afficher autre chose en attendant "
                 "(dernière formule ci-dessus). Attention, SIERREUR masque toutes les erreurs, pas seulement "
                 "celle-ci.</p>"
                 "<p>Pour aller plus loin : <a href=\"/astuces/calculer-un-pourcentage/\">calculer un "
                 "pourcentage</a>, <a href=\"/astuces/somme-automatique-alt-egal/\">additionner une colonne en "
                 "deux touches</a> et <a href=\"/astuces/arrondir-un-nombre/\">arrondir un résultat</a>.</p>",
        "sheets": "<p>Tout fonctionne de la même façon dans Google Sheets : mêmes signes -, * et /, mêmes "
                  "parenthèses, même erreur #DIV/0! en cas de division par zéro. La fonction PRODUIT y porte le "
                  "même nom en français, tout comme SOMME et SIERREUR.</p>",
        "pieges": [
            "Sans le signe = au début, rien n'est calculé : Excel affiche le texte tel quel, ou le transforme en date. Tapez 7/30 sans le signe =, et vous obtenez une date au lieu d'une division.",
            "Le signe de la multiplication est l'astérisque *, pas la lettre x. Celui de la division est la barre oblique /, pas les deux-points.",
            "Une cellule qui contient du texte, par exemple « 12 kg » ou un nombre suivi d'une espace, provoque l'erreur #VALEUR! dans le calcul. Gardez les nombres seuls dans leurs cellules.",
            "Une division par une cellule vide donne #DIV/0!, exactement comme une division par zéro.",
            "Dans une soustraction, l'ordre compte : =A2-B2 et =B2-A2 donnent des résultats opposés.",
            "Un résultat avec beaucoup de décimales n'est pas faux : réduisez l'affichage avec le bouton « Réduire les décimales » de l'onglet Accueil, ou utilisez la fonction ARRONDI.",
        ],
    },
    {
        "slug": "graphique-en-une-touche-alt-f1", "etapes_excel": True,
        "titre": "Créer un graphique en une touche avec Alt + F1",
        "court": "Créer un graphique avec Alt + F1",
        "description": "Sélectionnez vos données puis appuyez sur Alt + F1 : Excel crée aussitôt un graphique à côté "
                       "du tableau. F11 le place sur une feuille à part. Équivalent dans Google Sheets.",
        "bref": "Sélectionnez vos données, titres compris, puis appuyez sur Alt + F1 : Excel crée aussitôt un "
                "graphique sur la feuille, sans passer par un menu. Avec F11, le graphique est créé sur une feuille "
                "à part.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-22",
        "video": "graphique-en-une-touche-alt-f1",
        "etapes": [
            "Sélectionnez les cellules à représenter, en incluant la ligne de titres : par exemple de A1 à B5 pour une colonne de mois et une colonne de ventes.",
            "Maintenez <kbd>Alt</kbd> et appuyez sur <kbd>F1</kbd>. Le graphique apparaît immédiatement sur la feuille, à côté de vos données.",
            "Déplacez-le en le faisant glisser par son bord, et changez sa taille en tirant sur l'un de ses coins.",
            "Pour obtenir le graphique seul sur une feuille à part, sélectionnez les mêmes données et appuyez sur <kbd>F11</kbd> à la place.",
            "Si le graphique proposé ne convient pas, supprimez-le (cliquez sur son bord, puis touche <kbd>Suppr</kbd>) et passez par l'onglet Insertion, bouton « Graphiques recommandés », pour choisir un autre modèle.",
        ],
        "formules": [],
        "texte": "<p>Ce raccourci crée le graphique par défaut d'Excel : en général un graphique en colonnes "
                 "(Excel parle d'histogramme), avec une colonne par ligne de votre liste. Microsoft le rappelle "
                 "dans son aide : Alt + F1 crée un graphique immédiatement, mais ce n'est pas forcément le "
                 "meilleur graphique pour vos données. C'est donc surtout un moyen très rapide de voir à quoi "
                 "ressemblent des chiffres.</p>"
                 "<p>Le graphique reste lié aux cellules : si vous corrigez un montant dans la liste, la colonne "
                 "correspondante change de hauteur toute seule.</p>"
                 "<p>Quand le graphique est sélectionné, des onglets qui lui sont consacrés apparaissent dans le "
                 "ruban (« Création de graphique » et « Format » ; leurs noms varient un peu selon la version). "
                 "C'est là que l'on change les couleurs, le style ou le titre.</p>"
                 "<p>Pour choisir vous-même le type de graphique dès le départ, sélectionnez vos données, ouvrez "
                 "l'onglet Insertion, puis cliquez sur « Graphiques recommandés » : Excel montre un aperçu de "
                 "plusieurs graphiques adaptés, et l'onglet « Tous les graphiques » donne accès aux autres.</p>"
                 "<p>Vos données forment une longue liste ? <a href=\"/astuces/liste-en-tableau-ctrl-t/\">"
                 "Transformez-la d'abord en tableau avec Ctrl + T</a> : elle sera plus simple à trier et à "
                 "filtrer avant d'en tirer un graphique.</p>",
        "sheets": "<p>Dans Google Sheets, sélectionnez vos données, ouvrez le menu Insertion, puis choisissez "
                  "Graphique. Google Sheets propose un graphique et ouvre un panneau à droite pour changer son "
                  "type et son apparence. La liste officielle des raccourcis de Google Sheets n'indique pas de "
                  "raccourci équivalent à Alt + F1 : le menu reste le chemin le plus sûr.</p>",
        "pieges": [
            "Sur de nombreux ordinateurs portables, les touches F1 à F12 servent d'abord à régler le son ou la luminosité : il faut alors ajouter la touche Fn (Alt + Fn + F1, ou Fn + F11).",
            "N'incluez pas la ligne de total dans la sélection : elle apparaîtrait comme une colonne géante qui écrase toutes les autres.",
            "Incluez en revanche la ligne de titres et la colonne des libellés (les mois, les produits) : Excel s'en sert pour nommer les colonnes du graphique.",
            "F11 ajoute une nouvelle feuille au classeur, qui ne contient que le graphique. Si vous l'avez créée par erreur, annulez avec Ctrl + Z ou supprimez cet onglet.",
        ],
    },
    {
        "slug": "recherchev",
        "titre": "Utiliser RECHERCHEV dans Excel (et comprendre l'erreur #N/A)",
        "court": "Utiliser RECHERCHEV (et éviter #N/A)",
        "description": "Comment utiliser RECHERCHEV dans Excel et Google Sheets : la formule expliquée argument par "
                       "argument, l'importance de FAUX à la fin, et les raisons pour lesquelles elle renvoie #N/A.",
        "bref": "Tapez =RECHERCHEV(E2;A2:C7;3;FAUX) : Excel cherche la valeur de E2 dans la première colonne de la "
                "plage A2:C7 et renvoie ce qui se trouve sur la même ligne, dans la 3e colonne. Le FAUX final "
                "demande une correspondance exacte.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-22",
        "etapes": [
            "Repérez votre liste de référence, par exemple les références en colonne A, les noms de produits en colonne B et les prix en colonne C, de la ligne 2 à la ligne 7. La valeur que vous cherchez doit se trouver dans la première colonne de cette plage.",
            "Tapez la valeur à chercher dans une cellule libre, par exemple une référence en E2.",
            "Dans la cellule où vous voulez le résultat, tapez =RECHERCHEV(E2;A2:C7;3;FAUX).",
            "Validez avec <kbd>Entrée</kbd> : le prix du produit dont la référence est en E2 s'affiche.",
            "Si vous comptez recopier la formule vers le bas, bloquez la plage avec des dollars : =RECHERCHEV(E2;$A$2:$C$7;3;FAUX).",
        ],
        "formules": [
            ("=RECHERCHEV(E2;A2:C7;3;FAUX)", "Cherche E2 dans la colonne A et renvoie la valeur de la 3e colonne de la plage (la colonne C)."),
            ("=RECHERCHEV(E2;A2:C7;2;FAUX)", "Même recherche, mais renvoie la 2e colonne (la colonne B)."),
            ("=RECHERCHEV(E2;$A$2:$C$7;3;FAUX)", "La plage est bloquée : la formule peut être recopiée vers le bas."),
            ('=SIERREUR(RECHERCHEV(E2;A2:C7;3;FAUX);"Introuvable")', "Affiche « Introuvable » au lieu de #N/A quand la valeur n'existe pas dans la liste."),
        ],
        "texte": "<p>RECHERCHEV (le V signifie « verticale ») attend quatre informations, séparées par des "
                 "points-virgules. Microsoft les nomme ainsi : "
                 "=RECHERCHEV(valeur_cherchée;table_matrice;no_index_col;[valeur_proche]).</p>"
                 "<ul><li>La valeur cherchée : ce que vous connaissez déjà (ici la référence en E2).</li>"
                 "<li>La plage : la liste dans laquelle chercher. La valeur cherchée doit toujours se trouver "
                 "dans sa première colonne.</li>"
                 "<li>Le numéro de colonne : la position, dans cette plage, de la colonne à renvoyer. On compte "
                 "à partir de la première colonne de la plage, pas à partir de la colonne A de la feuille.</li>"
                 "<li>FAUX ou VRAI : FAUX demande une correspondance exacte, VRAI une correspondance "
                 "approximative, qui suppose que la première colonne est triée.</li></ul>"
                 "<p>Ce dernier argument est facultatif, mais ne l'oubliez pas : si vous ne mettez rien, Excel "
                 "applique la correspondance approximative et peut renvoyer le résultat d'une autre ligne sans "
                 "aucun message d'erreur. Dans la plupart des cas (une référence, un nom, un numéro de client), "
                 "c'est FAUX qu'il vous faut.</p>"
                 "<p><strong>Pourquoi #N/A ?</strong> Cette erreur signifie que la valeur n'a pas été trouvée "
                 "dans la première colonne. D'après l'aide de Microsoft, les causes les plus courantes sont :</p>"
                 "<ul><li>la valeur n'existe réellement pas dans la liste (ou elle est écrite différemment) ;</li>"
                 "<li>les types ne correspondent pas : vous cherchez un nombre, mais la liste contient ce nombre "
                 "enregistré comme du texte, ou l'inverse ;</li>"
                 "<li>des espaces en trop se cachent avant ou après le texte, dans la liste ou dans la valeur "
                 "cherchée. La fonction SUPPRESPACE permet de les enlever ;</li>"
                 "<li>le dernier argument ne convient pas : pour une correspondance exacte, il doit être "
                 "FAUX.</li></ul>"
                 "<p>Quand il est normal que certaines valeurs soient absentes, entourez la formule de SIERREUR "
                 "pour afficher un texte propre à la place de l'erreur (voir la dernière formule ci-dessus).</p>"
                 "<p>Si votre version d'Excel le permet (Microsoft 365, Excel 2021 ou plus récent), "
                 "<a href=\"/astuces/recherchex-remplacer-recherchev/\">RECHERCHEX</a> fait le même travail avec "
                 "moins de pièges : elle cherche dans n'importe quelle colonne et demande la correspondance "
                 "exacte par défaut.</p>",
        "sheets": "<p>Dans Google Sheets en français, la fonction s'appelle aussi RECHERCHEV et s'écrit de la même "
                  "façon : =RECHERCHEV(E2;A2:C7;3;FAUX). Google nomme le dernier argument « est_trié » et "
                  "recommande de le régler sur FAUX pour une correspondance exacte ; sans lui, c'est la "
                  "correspondance proche qui s'applique, comme dans Excel. Si aucune valeur n'est trouvée, la "
                  "fonction renvoie également #N/A.</p>",
        "pieges": [
            "Sans FAUX à la fin, RECHERCHEV peut renvoyer une valeur fausse sans afficher d'erreur. Écrivez toujours le quatrième argument.",
            "RECHERCHEV ne regarde que vers la droite : la colonne à renvoyer doit se trouver après la colonne de recherche. Sinon, réorganisez la liste ou utilisez RECHERCHEX.",
            "Si vous insérez une colonne au milieu de la plage, le numéro de colonne écrit dans la formule ne suit pas : la formule renvoie alors la mauvaise colonne.",
            "En recopiant la formule sans les dollars, la plage se décale d'une ligne à chaque fois et des valeurs finissent par ne plus être trouvées. Voir « Bloquer une cellule dans une formule ».",
            "S'il y a des doublons dans la première colonne, seule la première ligne trouvée est renvoyée.",
        ],
    },
    {
        "slug": "liste-en-tableau-ctrl-t", "etapes_excel": True,
        "titre": "Transformer une liste en tableau avec Ctrl + T",
        "court": "Transformer une liste en tableau avec Ctrl + T",
        "description": "Cliquez dans votre liste, appuyez sur Ctrl + T puis sur Entrée : Excel la transforme en "
                       "tableau, avec boutons de filtre, lignes colorées et agrandissement automatique. "
                       "Équivalent dans Google Sheets.",
        "bref": "Cliquez dans n'importe quelle cellule de votre liste, appuyez sur Ctrl + T, puis validez avec "
                "Entrée : la liste devient un tableau, avec des boutons de filtre sur les titres et une ligne "
                "sur deux colorée.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-21",
        "video": "liste-en-tableau-ctrl-t",
        "etapes": [
            "Cliquez dans n'importe quelle cellule de votre liste. Inutile de tout sélectionner.",
            "Maintenez <kbd>Ctrl</kbd> et appuyez sur <kbd>T</kbd>. La boîte « Créer un tableau » s'ouvre et propose la plage qu'Excel a repérée, par exemple =$A$1:$C$7.",
            "Vérifiez que la plage couvre bien toute votre liste. Si la première ligne contient vos titres de colonnes, laissez cochée la case « Mon tableau comporte des en-têtes ».",
            "Validez avec <kbd>Entrée</kbd> ou cliquez sur OK : les titres reçoivent un bouton de filtre et les lignes alternent deux couleurs.",
            "Sans le clavier, le même résultat s'obtient par l'onglet Insertion, bouton Tableau, ou par l'onglet Accueil, bouton « Mettre sous forme de tableau », qui laisse choisir les couleurs.",
        ],
        "formules": [],
        "texte": "<p>Une liste et un tableau se ressemblent, mais Excel ne les traite pas de la même façon. Une "
                 "fois la liste transformée en tableau, plusieurs choses se font toutes seules :</p>"
                 "<ul><li>chaque titre de colonne porte un bouton pour trier et filtrer ;</li>"
                 "<li>une ligne sur deux est colorée (les « lignes à bandes »), ce qui facilite la lecture ;</li>"
                 "<li>le tableau s'agrandit de lui-même quand vous tapez une nouvelle ligne juste en dessous, "
                 "et celle-ci prend la même mise en forme ;</li>"
                 "<li>une formule tapée dans une colonne se recopie sur toutes les lignes (les « colonnes "
                 "calculées ») ;</li>"
                 "<li>une ligne des totaux peut être affichée en bas du tableau, depuis l'onglet « Création de "
                 "tableau ».</li></ul>"
                 "<p>Cet onglet « Création de tableau » apparaît dans le ruban dès que vous cliquez dans le "
                 "tableau (il peut s'appeler simplement « Tableau » selon la version). C'est là que l'on change "
                 "les couleurs et que l'on active ou non les lignes à bandes.</p>"
                 "<p>Pour revenir en arrière, cliquez dans le tableau, puis sur « Convertir en plage » dans ce "
                 "même onglet : les données restent en place, mais redeviennent une liste ordinaire.</p>"
                 "<p>Si vous cherchez seulement les boutons de filtre, sans changer l'apparence de la liste, "
                 "<a href=\"/astuces/filtrer-liste-ctrl-maj-l/\">Ctrl + Maj + L</a> suffit.</p>",
        "sheets": "<p>Google Sheets propose aussi des tableaux, depuis 2024. Cliquez dans votre liste, ouvrez le "
                  "menu Format, puis choisissez « Convertir en tableau ». Le raccourci clavier indiqué pour "
                  "Windows est Ctrl + Alt + T. Comme dans Excel, les titres reçoivent un menu de filtre et les "
                  "lignes alternent deux couleurs.</p>",
        "pieges": [
            "Une ligne entièrement vide au milieu de la liste arrête la détection : Excel ne propose alors que la partie située au-dessus ou au-dessous. Regardez toujours la plage affichée dans la boîte « Créer un tableau » avant de valider.",
            "Si votre liste n'a pas de ligne de titres, décochez « Mon tableau comporte des en-têtes » : Excel ajoute alors des titres provisoires (Colonne1, Colonne2, etc.) que vous pouvez renommer.",
            "Dans Excel, Ctrl + T crée un tableau ; dans Google Sheets, le raccourci est différent (Ctrl + Alt + T).",
            "Les couleurs ne vous plaisent pas ? Inutile de tout refaire : choisissez un autre style dans l'onglet « Création de tableau ».",
        ],
    },
    {
        "slug": "majuscules-minuscules",
        "titre": "Mettre un texte en majuscules ou en minuscules dans Excel",
        "court": "Mettre un texte en majuscules ou minuscules",
        "description": "Comment passer un texte en majuscules, en minuscules ou avec une majuscule à chaque mot "
                       "dans Excel et Google Sheets : fonctions MAJUSCULE, MINUSCULE et NOMPROPRE, puis collage "
                       "des valeurs.",
        "bref": "Tapez =MAJUSCULE(A2) dans une colonne voisine pour obtenir le texte de A2 en majuscules. "
                "=MINUSCULE(A2) le met en minuscules, et =NOMPROPRE(A2) met une majuscule au début de chaque mot.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-21",
        "etapes": [
            "Insérez une colonne vide à côté de celle qui contient le texte à corriger, par exemple la colonne B si vos textes sont en colonne A.",
            "Dans B2, tapez =MAJUSCULE(A2) pour tout mettre en majuscules. Remplacez MAJUSCULE par MINUSCULE ou par NOMPROPRE selon le résultat voulu.",
            "Validez avec <kbd>Entrée</kbd>, puis recopiez la formule vers le bas pour traiter toute la colonne.",
            "Pour garder seulement le résultat : sélectionnez les cellules de la colonne B, copiez-les avec <kbd>Ctrl</kbd> + <kbd>C</kbd>, faites un clic droit sur la cellule A2, puis choisissez Coller, option Valeurs.",
            "Supprimez la colonne B, devenue inutile.",
        ],
        "formules": [
            ("=MAJUSCULE(A2)", "« marie dupont » devient « MARIE DUPONT »."),
            ("=MINUSCULE(A2)", "« MARIE DUPONT » devient « marie dupont »."),
            ("=NOMPROPRE(A2)", "« marie DUPONT » devient « Marie Dupont » : une majuscule au début de chaque mot, le reste en minuscules."),
            ('=NOMPROPRE(A2)&" "&MAJUSCULE(B2)', "Prénom en A2, nom en B2 : affiche « Marie DUPONT »."),
        ],
        "texte": "<p>Microsoft le précise dans son aide : contrairement à Word, Excel n'a pas de bouton pour "
                 "modifier la casse d'un texte, c'est-à-dire pour passer des majuscules aux minuscules. Il faut "
                 "passer par l'une de ces trois fonctions, dans une colonne provisoire :</p>"
                 "<ul><li>MAJUSCULE convertit le texte en majuscules ;</li>"
                 "<li>MINUSCULE convertit le texte en minuscules ;</li>"
                 "<li>NOMPROPRE met en majuscule la première lettre de chaque mot.</li></ul>"
                 "<p>Ces fonctions ne modifient pas le texte d'origine : elles en affichent une copie corrigée. "
                 "C'est pourquoi on termine en collant les valeurs à la place de l'ancien texte. Tant que cette "
                 "étape n'est pas faite, ne supprimez pas la colonne de départ : les formules n'auraient plus "
                 "rien à lire.</p>"
                 "<p>Les chiffres et la ponctuation ne sont pas modifiés. NOMPROPRE est pratique pour remettre "
                 "en ordre une liste de noms saisis n'importe comment, mais relisez le résultat : d'après "
                 "Microsoft, la fonction met aussi en majuscule toute lettre qui suit un caractère autre qu'une "
                 "lettre, et elle passe tout le reste en minuscules, y compris les sigles (« SNCF » devient "
                 "« Sncf »).</p>"
                 "<p>Dans Excel, le <a href=\"/astuces/remplissage-instantane-ctrl-e/\">remplissage instantané "
                 "avec Ctrl + E</a> peut aussi faire ce travail sans formule : tapez le premier texte tel que "
                 "vous le voulez dans la colonne voisine, puis appuyez sur Ctrl + E. Vérifiez bien les lignes "
                 "proposées.</p>",
        "sheets": "<p>Dans Google Sheets en français, les trois fonctions portent les mêmes noms : MAJUSCULE, "
                  "MINUSCULE et NOMPROPRE. Pour ne garder que le résultat, copiez les cellules, puis utilisez "
                  "le menu Édition, Collage spécial, « Valeurs uniquement ».</p>",
        "pieges": [
            "Si vous supprimez la colonne d'origine avant d'avoir collé les valeurs, les formules affichent l'erreur #REF!. Annulez aussitôt avec Ctrl + Z.",
            "Un simple copier-coller recopie la formule, pas son résultat. Choisissez bien l'option Valeurs au moment de coller.",
            "NOMPROPRE passe en minuscules tout ce qui n'est pas une première lettre : un sigle ou un nom comme « McDonald » en ressort modifié (« Mcdonald »).",
            "La mise en forme (police, gras) ne change rien à la casse : un texte saisi en minuscules reste en minuscules tant qu'une de ces fonctions n'est pas utilisée.",
        ],
    },
    {
        "slug": "remplir-plusieurs-cellules-ctrl-entree",
        "titre": "Remplir plusieurs cellules d'un coup avec Ctrl + Entrée",
        "court": "Remplir plusieurs cellules avec Ctrl + Entrée",
        "description": "Sélectionnez plusieurs cellules, tapez une seule fois, validez avec Ctrl + Entrée : le même "
                       "texte, le même nombre ou la même formule remplit toute la sélection. Excel et Google Sheets.",
        "bref": "Sélectionnez toutes les cellules à remplir, tapez le texte ou le nombre une seule fois, puis validez "
                "avec Ctrl + Entrée au lieu d'Entrée : toute la sélection reçoit la même saisie.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-20",
        "video": "remplir-plusieurs-cellules-ctrl-entree",
        "etapes": [
            "Sélectionnez toutes les cellules à remplir, par exemple C2 à C7, en faisant glisser la souris.",
            "Sans cliquer ailleurs, tapez le texte ou le nombre voulu, par exemple « À relancer ». Il s'écrit dans une seule cellule, celle qui est restée blanche dans la sélection : c'est normal.",
            "Maintenez <kbd>Ctrl</kbd> et appuyez sur <kbd>Entrée</kbd> : la saisie est inscrite dans toutes les cellules sélectionnées.",
            "Pour des cellules qui ne se touchent pas, cliquez sur la première, puis maintenez <kbd>Ctrl</kbd> pendant que vous cliquez sur les autres. Tapez ensuite votre texte et validez de la même façon avec <kbd>Ctrl</kbd> + <kbd>Entrée</kbd>.",
        ],
        "formules": [],
        "texte": "<p>Quand la même mention revient sur plusieurs lignes (« À relancer », « Payé », « 20 % », un nom de "
                 "service), on a le réflexe de la taper une fois, puis de la copier et de la coller. "
                 "<kbd>Ctrl</kbd> + <kbd>Entrée</kbd> fait la même chose en un seul geste, et fonctionne aussi "
                 "quand les cellules sont éparpillées dans la feuille : l'aide de Microsoft précise que les "
                 "cellules sélectionnées n'ont pas besoin d'être voisines.</p>"
                 "<p>Le raccourci fonctionne aussi avec une formule. Sélectionnez par exemple D2 à D7, tapez "
                 "=B2*1,2 puis validez avec <kbd>Ctrl</kbd> + <kbd>Entrée</kbd> : Excel adapte la formule à "
                 "chaque ligne (B3, B4, etc.), exactement comme lors d'une recopie vers le bas. Si une référence "
                 "doit rester fixe, pensez à la "
                 "<a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">bloquer avec le signe $</a>.</p>"
                 "<p>Autre usage pratique : sur une seule cellule, <kbd>Ctrl</kbd> + <kbd>Entrée</kbd> valide la "
                 "saisie sans descendre à la ligne suivante. La cellule reste sélectionnée, prête à être mise en "
                 "forme ou recopiée.</p>"
                 "<p>Pour prolonger une formule tout le long d'une colonne déjà remplie à côté, le "
                 "<a href=\"/astuces/recopier-formule-double-clic/\">double-clic sur la poignée de recopie</a> "
                 "reste le plus rapide.</p>",
        "sheets": "<p>Le raccourci est le même dans Google Sheets : l'aide de Google l'indique sous le nom "
                  "« Remplir une plage », avec Ctrl + Entrée sur PC et ⌘ + Entrée sur Mac. Sélectionnez les "
                  "cellules, tapez, puis validez avec ce raccourci. Google Sheets propose aussi Ctrl + D pour "
                  "remplir vers le bas et Ctrl + R pour remplir vers la droite à partir de la première cellule de "
                  "la sélection.</p>",
        "pieges": [
            "Si vous validez avec Entrée seule, par habitude, une seule cellule est remplie. Si la sélection est toujours visible, retapez simplement le texte et validez cette fois avec Ctrl + Entrée.",
            "Tout ce qui se trouvait dans les cellules sélectionnées est remplacé, sans message d'avertissement. En cas d'erreur, annulez tout de suite avec Ctrl + Z.",
            "Ne cliquez pas dans la feuille entre la sélection et la saisie : un clic annule la sélection, et il faut la refaire.",
            "Ne confondez pas avec Alt + Entrée, qui sert à aller à la ligne à l'intérieur d'une cellule.",
        ],
    },
    {
        "slug": "fonction-si",
        "titre": "Utiliser la fonction SI dans Excel",
        "court": "Utiliser la fonction SI",
        "description": "Comment utiliser la fonction SI dans Excel ou Google Sheets pour afficher un résultat selon "
                       "une condition : syntaxe, exemples avec texte, calcul, ET, OU, et erreurs courantes.",
        "bref": "Tapez =SI(B2>=10;\"Admis\";\"Refusé\") : la cellule affiche Admis si B2 vaut 10 ou plus, et Refusé "
                "dans le cas contraire. La fonction attend trois éléments séparés par des points-virgules : la "
                "condition, le résultat si elle est vraie, le résultat si elle est fausse.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-20",
        "etapes": [
            "Cliquez dans la cellule où le résultat doit s'afficher, par exemple C2.",
            "Tapez =SI( puis la condition à vérifier, par exemple B2>=10.",
            "Tapez un point-virgule, puis ce qu'il faut afficher quand la condition est vraie. Un texte se met entre guillemets : \"Admis\".",
            "Tapez un nouveau point-virgule, puis ce qu'il faut afficher quand la condition est fausse : \"Refusé\". Fermez la parenthèse.",
            "Validez avec <kbd>Entrée</kbd>, puis recopiez la formule vers le bas pour traiter les autres lignes.",
        ],
        "formules": [
            ('=SI(B2>=10;"Admis";"Refusé")', "Affiche Admis si la note en B2 est supérieure ou égale à 10, Refusé sinon."),
            ('=SI(C2="Oui";"Payé";"À relancer")', "La condition peut porter sur un texte, écrit entre guillemets."),
            ("=SI(B2>1000;B2*0,05;0)", "Le résultat peut être un calcul : ici une remise de 5 % au-delà de 1 000, et 0 sinon."),
            ('=SI(A2="";"";B2*C2)', "Laisse la cellule vide tant que A2 n'est pas remplie, au lieu d'afficher un 0."),
            ('=SI(ET(B2>=10;C2="Oui");"Validé";"À revoir")', "Avec ET, toutes les conditions doivent être vraies. Remplacez ET par OU pour qu'une seule suffise."),
        ],
        "texte": "<p>La fonction SI permet à une cellule de choisir entre deux résultats. Elle se lit comme une "
                 "phrase : « si la condition est vraie, affiche ceci ; sinon, affiche cela ». Microsoft la décrit "
                 "ainsi : SI(test_logique; valeur_si_vrai; valeur_si_faux).</p>"
                 "<p>La condition compare en général deux éléments à l'aide d'un de ces signes : = (égal), "
                 "&gt; (supérieur), &lt; (inférieur), &gt;= (supérieur ou égal), &lt;= (inférieur ou égal) et "
                 "&lt;&gt; (différent). Les deux résultats peuvent être un texte entre guillemets, un nombre, "
                 "une cellule ou un calcul.</p>"
                 "<p>Pour trois cas ou plus, on peut placer une seconde fonction SI à la place du dernier "
                 "élément : =SI(B2>=16;\"Très bien\";SI(B2>=10;\"Admis\";\"Refusé\")). Excel examine les "
                 "conditions dans l'ordre et s'arrête à la première qui est vraie : commencez donc par le seuil "
                 "le plus élevé. Excel accepte jusqu'à 64 fonctions SI imbriquées, mais Microsoft le déconseille "
                 "vivement : au-delà de deux ou trois, la formule devient difficile à relire et à corriger. Les "
                 "versions récentes d'Excel proposent la fonction SI.CONDITIONS pour enchaîner plusieurs "
                 "conditions, et un petit tableau de correspondance lu par "
                 "<a href=\"/astuces/recherchex-remplacer-recherchev/\">RECHERCHEX</a> est souvent plus "
                 "simple encore.</p>"
                 "<p>Pour compter ou additionner selon une condition, inutile de passer par SI : voyez "
                 "<a href=\"/astuces/compter-cellules-nb-si/\">NB.SI</a> et "
                 "<a href=\"/astuces/somme-si-ens/\">SOMME.SI.ENS</a>.</p>",
        "sheets": "<p>Dans Google Sheets en français, la fonction s'appelle également SI et s'écrit de la même "
                  "façon, avec le point-virgule entre les trois éléments. Les fonctions ET et OU s'y combinent de "
                  "la même manière.</p>",
        "pieges": [
            "Un texte s'écrit toujours entre guillemets droits : \"Admis\". Sans guillemets, Excel croit lire un nom qu'il ne connaît pas et affiche #NOM?.",
            "Un nombre, à l'inverse, s'écrit sans guillemets : B2>=10 et non B2>=\"10\", qui comparerait la cellule à un texte.",
            "L'erreur #NOM? apparaît aussi quand le nom de la fonction est mal orthographié.",
            "Si vous omettez le troisième élément, la cellule affiche FAUX quand la condition n'est pas remplie. Indiquez toujours quoi afficher dans ce cas, ne serait-ce que \"\" pour une cellule vide.",
            "Dans Excel et Google Sheets en français, les éléments se séparent par un point-virgule. Une formule copiée d'un site en anglais, avec des virgules, est refusée.",
            "Avec plusieurs SI imbriqués, l'ordre compte : si vous testez d'abord B2>=10, une note de 17 s'arrête à « Admis » et n'atteint jamais « Très bien ».",
        ],
    },
    {
        "slug": "repeter-derniere-action-f4",
        "titre": "Répéter la dernière action d'une seule touche avec F4",
        "court": "Répéter la dernière action avec F4",
        "description": "La touche F4 refait votre dernière action dans Excel : couleur, gras, bordure, ligne insérée ou "
                       "supprimée. Étapes, équivalent Ctrl + Y, Google Sheets et pièges à connaître.",
        "bref": "Faites l'action une première fois, par exemple colorier une ligne en jaune. Sélectionnez ensuite "
                "une autre ligne et appuyez sur F4 : Excel refait la même chose, sans repasser par les menus. "
                "Ctrl + Y a le même effet.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-19",
        "video": "repeter-derniere-action-f4",
        "etapes": [
            "Faites l'action une première fois, normalement : par exemple, sélectionnez une ligne de votre tableau et coloriez-la avec le bouton Couleur de remplissage (le pot de peinture) de l'onglet Accueil.",
            "Sélectionnez la cellule ou la ligne suivante à traiter.",
            "Appuyez sur <kbd>F4</kbd> : la même couleur est appliquée à la nouvelle sélection.",
            "Recommencez autant de fois que nécessaire : une sélection, puis <kbd>F4</kbd>.",
            "Sur un ordinateur portable, si rien ne se passe, maintenez la touche <kbd>Fn</kbd> et appuyez sur <kbd>F4</kbd>, ou utilisez <kbd>Ctrl</kbd> + <kbd>Y</kbd>.",
        ],
        "formules": [],
        "texte": "<p>Colorier dix lignes éparpillées, insérer une ligne vide à cinq endroits, mettre en gras "
                 "plusieurs titres : à chaque fois, il faut retourner chercher le même bouton. La touche "
                 "<kbd>F4</kbd> évite ces allers-retours, car elle rejoue la dernière commande sur la sélection en "
                 "cours.</p>"
                 "<p>Elle fonctionne avec la plupart des actions de mise en forme (couleur de remplissage, couleur "
                 "du texte, gras, bordures, format de nombre), mais aussi avec l'insertion ou la suppression d'une "
                 "ligne ou d'une colonne. Vous pouvez sélectionner plusieurs cellules avant d'appuyer : l'action "
                 "s'applique à toute la sélection.</p>"
                 "<p>Seule la toute dernière action est mémorisée. Si vous mettez une cellule en jaune puis en gras, "
                 "<kbd>F4</kbd> ne répète que le gras. Pour appliquer plusieurs réglages d'un coup, passez par la "
                 "fenêtre Format de cellule (<kbd>Ctrl</kbd> + <kbd>1</kbd>) : tout ce que vous y validez compte "
                 "pour une seule action. Autre solution pour copier toute une mise en forme : le pinceau "
                 "Reproduire la mise en forme, dans l'onglet Accueil.</p>"
                 "<p>La touche <kbd>F4</kbd> a un second rôle, sans rapport : pendant que vous écrivez une formule, "
                 "elle ajoute les signes $ qui servent à "
                 "<a href=\"/astuces/bloquer-cellule-formule-dollar-f4/\">bloquer une cellule</a>.</p>",
        "sheets": "<p>Dans Google Sheets, l'aide de Google indique F4, Ctrl + Y et Ctrl + Maj + Z comme raccourcis "
                  "de la commande Rétablir. En pratique, juste après une mise en forme simple (une couleur, du "
                  "gras), ces touches l'appliquent aussi à la nouvelle sélection. Si F4 ne réagit pas, essayez "
                  "Ctrl + Y. Sur Mac, utilisez ⌘ + Y, dans Google Sheets comme dans Excel.</p>",
        "pieges": [
            "F4 ne répète que la dernière action. Si vous avez fait autre chose entre-temps (une saisie, un collage), c'est cette autre action qui compte, ou rien du tout.",
            "Tout ne se répète pas : la saisie d'un texte ou d'une formule, par exemple, n'est en général pas rejouée. Si F4 reste sans effet, l'action n'est pas répétable.",
            "Juste après une annulation (Ctrl + Z), F4 et Ctrl + Y rétablissent ce que vous venez d'annuler au lieu de répéter.",
            "Sur beaucoup d'ordinateurs portables, la touche F4 règle d'abord le son ou la luminosité : il faut alors appuyer sur Fn + F4.",
            "Pendant la saisie d'une formule, F4 ne répète rien : elle ajoute des $ à la référence. Validez d'abord avec Entrée.",
            "Alt + F4 n'a rien à voir : ce raccourci ferme Excel.",
        ],
    },
    {
        "slug": "nombre-de-jours-entre-deux-dates",
        "titre": "Calculer le nombre de jours entre deux dates dans Excel",
        "court": "Compter les jours entre deux dates",
        "description": "Comment calculer le nombre de jours entre deux dates dans Excel ou Google Sheets : simple "
                       "soustraction, fonctions JOURS et DATEDIF, jours ouvrés, et pièges à éviter.",
        "bref": "Soustrayez simplement la date de début de la date de fin : =B2-A2. Avec le 01/11/2026 en A2 et le "
                "25/12/2026 en B2, vous obtenez 54. Si le résultat ressemble à une date, passez la cellule au "
                "format Standard.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-19",
        "etapes": [
            "Saisissez la date de début dans une cellule, par exemple A2, et la date de fin dans une autre, par exemple B2.",
            "Cliquez dans une cellule vide, tapez =B2-A2 (la date de fin d'abord), puis validez avec <kbd>Entrée</kbd>.",
            "La cellule affiche le nombre de jours qui séparent les deux dates.",
            "Si elle affiche une date au lieu d'un nombre, sélectionnez-la puis, dans l'onglet Accueil, choisissez Standard dans la liste des formats de nombre.",
        ],
        "formules": [
            ("=B2-A2", "Nombre de jours entre la date de début (A2) et la date de fin (B2)."),
            ("=JOURS(B2;A2)", "Le même résultat avec une fonction, à partir d'Excel 2013. Attention à l'ordre : la date de fin d'abord."),
            ("=AUJOURDHUI()-A2", "Nombre de jours écoulés depuis la date en A2. Le résultat change chaque jour."),
            ('=DATEDIF(A2;B2;"m")', "Nombre de mois entiers entre les deux dates. Remplacez \"m\" par \"y\" pour les années entières, ou par \"d\" pour les jours."),
            ("=NB.JOURS.OUVRES(A2;B2)", "Nombre de jours du lundi au vendredi, les deux dates comprises."),
        ],
        "texte": "<p>Pour un tableur, une date est un nombre : chaque jour vaut 1 de plus que la veille. C'est "
                 "pourquoi une simple soustraction suffit pour connaître l'écart entre deux dates, sans aucune "
                 "fonction. La fonction JOURS donne exactement le même résultat ; elle est seulement plus lisible "
                 "dans une longue formule.</p>"
                 "<p>La soustraction compte les jours qui séparent les deux dates : du lundi au vendredi de la même "
                 "semaine, elle renvoie 4. Pour compter aussi le premier jour, par exemple pour la durée d'une "
                 "location ou d'un congé, ajoutez 1 : =B2-A2+1.</p>"
                 "<p>Pour un écart en mois ou en années entières (un âge, une ancienneté), utilisez DATEDIF. "
                 "Cette fonction est un peu à part : Excel ne la propose pas dans la liste qui s'affiche pendant la "
                 "frappe, il faut donc l'écrire en entier. Elle attend la date de début d'abord, puis la date de "
                 "fin, puis une lettre entre guillemets : \"d\" pour les jours, \"m\" pour les mois, \"y\" pour les "
                 "années. Ces lettres restent en anglais, même dans Excel en français.</p>"
                 "<p>Pour un délai en jours travaillés, NB.JOURS.OUVRES laisse de côté les samedis et les "
                 "dimanches. Vous pouvez lui indiquer en troisième position une plage contenant les jours fériés à "
                 "retirer : =NB.JOURS.OUVRES(A2;B2;F2:F12).</p>"
                 "<p>Pour inscrire rapidement la date du jour dans une cellule, voyez "
                 "<a href=\"/astuces/date-du-jour-ctrl-point-virgule/\">le raccourci Ctrl + ;</a>.</p>",
        "sheets": "<p>Dans Google Sheets, la soustraction =B2-A2 fonctionne de la même façon, et les fonctions JOURS "
                  "et DATEDIF s'écrivent à l'identique, avec le point-virgule. Si le résultat s'affiche comme une "
                  "date, ouvrez le menu Format, puis Nombre, et choisissez Nombre. Pour les jours ouvrés, la "
                  "fonction existe aussi ; l'aide de Google la présente sous son nom anglais, NETWORKDAYS.</p>",
        "pieges": [
            "Si le résultat s'affiche sous la forme d'une date (par exemple 23/02/1900), le calcul est juste : c'est le format de la cellule qu'il faut remettre sur Standard.",
            "L'erreur #VALEUR! signale qu'une des deux dates est en réalité du texte (souvent alignée à gauche dans la cellule). Ressaisissez-la sous la forme 25/12/2026.",
            "Avec JOURS, la date de fin s'écrit en premier ; avec DATEDIF, c'est la date de début. Dans le mauvais ordre, JOURS renvoie un nombre négatif et DATEDIF une erreur (#NOMBRE! dans Excel).",
            "La soustraction ne compte pas le premier jour, alors que NB.JOURS.OUVRES compte les deux dates. Ajoutez 1 à la soustraction si vous voulez les deux jours.",
            "Si vos cellules contiennent aussi une heure, le résultat comporte des décimales. Gardez la partie entière avec =ENT(B2-A2).",
            "Microsoft déconseille l'unité \"md\" de DATEDIF, qui peut donner des résultats inexacts.",
        ],
    },
    {
        "slug": "aller-en-bas-liste-ctrl-fleche",
        "titre": "Aller tout en bas d'une longue liste avec Ctrl + ↓",
        "court": "Aller en bas d'une liste avec Ctrl + ↓",
        "description": "Le raccourci Ctrl + flèche bas envoie directement à la dernière ligne remplie d'une colonne "
                       "dans Excel et Google Sheets, sans faire défiler. Avec Maj pour sélectionner, et les pièges.",
        "bref": "Cliquez sur une cellule de la colonne, maintenez Ctrl et appuyez sur la flèche vers le bas : vous "
                "arrivez d'un coup sur la dernière cellule remplie, même 500 lignes plus bas. Ctrl + flèche vers le "
                "haut vous ramène au début.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-18",
        "video": "aller-en-bas-liste-ctrl-fleche",
        "etapes": [
            "Cliquez sur une cellule remplie de votre liste, par exemple le titre de la première colonne.",
            "Maintenez <kbd>Ctrl</kbd> enfoncée, puis appuyez sur la flèche <kbd>↓</kbd> : la cellule active saute à la dernière cellule remplie de la colonne.",
            "Pour revenir en haut, appuyez sur <kbd>Ctrl</kbd> + <kbd>↑</kbd>.",
            "Les flèches <kbd>→</kbd> et <kbd>←</kbd> fonctionnent de la même façon, pour atteindre la dernière ou la première colonne remplie de la ligne.",
            "Pour sélectionner les cellules au lieu de simplement vous déplacer, ajoutez <kbd>Maj</kbd> : <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>↓</kbd> sélectionne tout, de la cellule active jusqu'à la dernière cellule remplie.",
        ],
        "formules": [],
        "texte": "<p>Faire tourner la molette de la souris pendant de longues secondes pour atteindre la fin d'une "
                 "liste n'est plus nécessaire : avec <kbd>Ctrl</kbd> et une flèche, le tableur saute directement au "
                 "bord des données, dans la direction de la flèche. C'est pratique pour ajouter une ligne à la suite "
                 "d'une liste, vérifier le dernier enregistrement ou savoir combien de lignes contient un fichier.</p>"
                 "<p>En ajoutant <kbd>Maj</kbd>, le même saut devient une sélection. <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + "
                 "<kbd>↓</kbd> sélectionne toute une colonne de données sans la faire défiler ; enchaînez avec "
                 "<kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>→</kbd> pour étendre la sélection à tout le tableau. Une "
                 "fois les nombres sélectionnés, leur total s'affiche en bas de la fenêtre : voyez "
                 "<a href=\"/astuces/somme-sans-formule-barre-etat/\">la somme sans formule</a>.</p>"
                 "<p>Deux autres raccourcis complètent celui-ci : <kbd>Ctrl</kbd> + <kbd>Origine</kbd> (la touche "
                 "marquée d'une flèche en diagonale ↖ sur beaucoup de claviers français) ramène à la cellule A1, et "
                 "<kbd>Ctrl</kbd> + <kbd>Fin</kbd> conduit à la dernière cellule utilisée de la feuille.</p>"
                 "<p>Si vos titres disparaissent de l'écran une fois en bas de la liste, pensez à "
                 "<a href=\"/astuces/figer-premiere-ligne/\">figer la première ligne</a>.</p>",
        "sheets": "<p>Le raccourci est le même dans Google Sheets : Ctrl + ↓ pour atteindre la dernière cellule "
                  "remplie, Ctrl + ↑ pour remonter, et Ctrl + Maj + flèche pour sélectionner. Sur Mac, remplacez "
                  "Ctrl par la touche ⌘, dans Google Sheets comme dans Excel.</p>",
        "pieges": [
            "Le saut s'arrête à la première cellule vide rencontrée : si une case est vide au milieu de la colonne, vous vous arrêtez juste au-dessus. Appuyez de nouveau sur le raccourci pour passer au bloc suivant, ou partez d'une colonne entièrement remplie.",
            "Si vous utilisez le raccourci depuis la dernière cellule remplie, ou dans une colonne vide, vous vous retrouvez tout en bas de la feuille (ligne 1 048 576 dans Excel). Pas de panique : Ctrl + ↑ vous ramène aux données.",
            "Si une cellule est en cours de modification (le curseur clignote dedans), le raccourci déplace le curseur dans le texte au lieu de changer de cellule. Validez d'abord avec Entrée, ou annulez avec Échap.",
            "Dans une liste filtrée, le saut ne tient compte que des lignes visibles.",
            "Si, dans Excel, les flèches font défiler la feuille sans changer de cellule, la touche Arrêt défil est sans doute activée : appuyez dessus pour la désactiver.",
        ],
    },
    {
        "slug": "calculer-une-moyenne",
        "titre": "Calculer une moyenne dans Excel",
        "court": "Calculer une moyenne",
        "description": "Comment calculer une moyenne dans Excel ou Google Sheets avec la fonction MOYENNE : étapes, "
                       "cellules vides et zéros, moyenne avec condition grâce à MOYENNE.SI, et pièges à éviter.",
        "bref": "Tapez =MOYENNE(B2:B10) pour obtenir la moyenne des nombres de B2 à B10. La fonction additionne les "
                "nombres et divise par leur quantité. Les cellules vides et le texte sont laissés de côté, mais "
                "un 0 compte.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-18",
        "etapes": [
            "Cliquez dans une cellule vide, là où la moyenne doit s'afficher.",
            "Tapez =MOYENNE( puis sélectionnez à la souris les nombres concernés, par exemple B2:B10.",
            "Fermez la parenthèse et validez avec <kbd>Entrée</kbd> : la cellule affiche la moyenne.",
            "Si le résultat a trop de décimales, réduisez-en le nombre avec le bouton Réduire les décimales de l'onglet Accueil.",
        ],
        "formules": [
            ("=MOYENNE(B2:B10)", "Moyenne des nombres de B2 à B10."),
            ("=MOYENNE(B2:B10;D2:D10)", "Moyenne de deux plages à la fois, séparées par un point-virgule."),
            ('=MOYENNE.SI(A2:A100;"Lyon";C2:C100)', "Moyenne des montants de la colonne C, uniquement pour les lignes où la colonne A contient Lyon."),
            ('=MOYENNE.SI(B2:B10;">0")', "Moyenne des nombres supérieurs à 0 : les zéros ne sont plus comptés."),
            ("=ARRONDI(MOYENNE(B2:B10);1)", "La moyenne, arrondie à une décimale."),
        ],
        "texte": "<p>La fonction MOYENNE fait le calcul appris à l'école : elle additionne les nombres, puis divise "
                 "le total par le nombre de valeurs. Avec les notes 12, 15 et 9, elle renvoie 12.</p>"
                 "<p>Une règle à connaître : une cellule vide est laissée de côté, alors qu'une cellule qui contient "
                 "0 est prise en compte et fait baisser la moyenne. Pour un élève absent à un contrôle, laissez "
                 "donc la case vide plutôt que d'y écrire 0, sauf si le zéro est voulu. Le texte présent dans la "
                 "plage (« absent », « n.c. ») est ignoré lui aussi.</p>"
                 "<p>Pour une moyenne limitée à certaines lignes, MOYENNE.SI fonctionne comme "
                 "<a href=\"/astuces/compter-cellules-nb-si/\">NB.SI</a> : la plage à examiner, le critère entre "
                 "guillemets, puis la plage des nombres. Avec plusieurs conditions, utilisez MOYENNE.SI.ENS.</p>"
                 "<p>Besoin de la moyenne juste pour information, sans l'écrire dans la feuille ? Sélectionnez les "
                 "nombres : Excel l'affiche en bas de la fenêtre, comme expliqué dans "
                 "<a href=\"/astuces/somme-sans-formule-barre-etat/\">la somme sans formule</a>. Et pour maîtriser "
                 "les décimales du résultat, voyez <a href=\"/astuces/arrondir-un-nombre/\">comment arrondir un "
                 "nombre</a>.</p>",
        "sheets": "<p>La fonction porte le même nom dans Google Sheets en français : =MOYENNE(B2:B10), avec le "
                  "point-virgule pour séparer plusieurs plages. Le texte y est ignoré de la même façon, et "
                  "MOYENNE.SI existe aussi. Pour la valeur du milieu plutôt que la moyenne, la fonction s'appelle "
                  "MEDIANE.</p>",
        "pieges": [
            "Un 0 n'est pas une cellule vide : il compte dans la moyenne. Videz la cellule, ou utilisez =MOYENNE.SI(B2:B10;\">0\").",
            "Si la plage ne contient aucun nombre, la formule affiche l'erreur #DIV/0!.",
            "Une seule cellule en erreur (#N/A, #VALEUR!) dans la plage suffit à mettre toute la moyenne en erreur.",
            "Des nombres enregistrés comme du texte (souvent alignés à gauche) sont ignorés sans aucun avertissement : la moyenne est alors calculée sur les autres valeurs seulement.",
            "La moyenne de plusieurs moyennes n'est juste que si les groupes ont la même taille. En cas de doute, calculez la moyenne directement sur toutes les valeurs.",
            "MOYENNE donne le même poids à chaque valeur. Pour des notes avec coefficients, il faut une moyenne pondérée : =SOMMEPROD(B2:B10;C2:C10)/SOMME(C2:C10), avec les notes en B et les coefficients en C.",
        ],
    },
    {
        "slug": "filtrer-liste-ctrl-maj-l",
        "titre": "Filtrer une liste en trois touches avec Ctrl + Maj + L",
        "court": "Filtrer une liste avec Ctrl + Maj + L",
        "description": "Le raccourci Ctrl + Maj + L ajoute des flèches de filtre aux titres d'un tableau Excel ou Google "
                       "Sheets : vous n'affichez que les lignes voulues, sans rien supprimer. Étapes et pièges.",
        "bref": "Cliquez dans votre liste, puis appuyez sur Ctrl + Maj + L : une petite flèche apparaît à côté de "
                "chaque titre de colonne. Cliquez sur une flèche, cochez ce que vous voulez voir, validez. Les autres "
                "lignes sont masquées, pas supprimées.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-17",
        "video": "filtrer-liste-ctrl-maj-l",
        "etapes": [
            "Cliquez sur n'importe quelle cellule de votre liste. La première ligne doit contenir les titres des colonnes.",
            "Maintenez <kbd>Ctrl</kbd> et <kbd>Maj</kbd> enfoncées, puis appuyez sur <kbd>L</kbd> : une flèche apparaît dans chaque cellule de titre.",
            "Cliquez sur la flèche de la colonne à filtrer, par exemple Ville.",
            "Décochez (Sélectionner tout), cochez la ou les valeurs à garder, par exemple Lyon, puis cliquez sur OK.",
            "Pour tout réafficher, appuyez de nouveau sur <kbd>Ctrl</kbd> + <kbd>Maj</kbd> + <kbd>L</kbd> : les flèches disparaissent et toutes les lignes reviennent.",
        ],
        "formules": [("=SOUS.TOTAL(9;C2:C100)", "Additionne uniquement les lignes encore visibles après un filtre. Une formule SOMME, elle, continue de compter les lignes masquées.")],
        "texte": "<p>Un filtre ne supprime rien : il masque provisoirement les lignes qui ne vous intéressent pas. "
                 "C'est le moyen le plus simple de retrouver les clients d'une ville, les factures d'un mois ou les "
                 "lignes encore vides dans une longue liste.</p>"
                 "<p>Le raccourci fait la même chose que le bouton Filtrer de l'onglet Données. Dans Excel, vous "
                 "reconnaissez une liste filtrée à deux détails : les numéros des lignes passent en bleu, et la "
                 "flèche de la colonne concernée est remplacée par un petit entonnoir.</p>"
                 "<p>Vous pouvez filtrer plusieurs colonnes à la suite, par exemple la ville puis le mois : seules "
                 "les lignes qui respectent toutes les conditions restent affichées. Sur une colonne de nombres, le "
                 "menu de la flèche propose aussi des filtres numériques, pour ne garder que les montants supérieurs "
                 "à une valeur. Pour retirer le filtre d'une seule colonne sans toucher aux autres, cliquez sur son "
                 "entonnoir, puis sur la commande Effacer le filtre.</p>"
                 "<p>Le petit total affiché en bas de la fenêtre suit le filtre : voyez "
                 "<a href=\"/astuces/somme-sans-formule-barre-etat/\">la somme sans formule</a>.</p>",
        "sheets": "<p>Dans Google Sheets, cliquez dans la liste, ouvrez le menu Données, puis choisissez Créer un "
                  "filtre. Sur PC, le raccourci Ctrl + Maj + L fait la même chose. Une icône de filtre apparaît dans "
                  "chaque titre : cliquez dessus, décochez les valeurs à masquer, puis validez avec OK. La fonction "
                  "SOUS.TOTAL existe aussi, avec la même écriture.</p>",
        "pieges": [
            "Une ligne entièrement vide au milieu de la liste arrête le filtre : les lignes situées en dessous ne sont pas prises en compte. Supprimez la ligne vide, ou sélectionnez toute la liste avant d'utiliser le raccourci.",
            "Sans ligne de titres, c'est votre première ligne de données qui reçoit les flèches et qui n'est plus filtrée. Ajoutez toujours une ligne de titres.",
            "Les lignes masquées existent toujours : une formule SOMME continue de les additionner. Pour un total qui suit le filtre, utilisez SOUS.TOTAL.",
            "Le raccourci fonctionne comme un interrupteur : si les flèches sont déjà là, il les retire et annule vos filtres en cours.",
            "Sur Mac, le raccourci d'Excel peut différer selon la version : essayez ⌘ + Maj + F, ou passez par l'onglet Données, bouton Filtrer.",
        ],
    },
    {
        "slug": "reunir-deux-cellules-concatener",
        "titre": "Réunir le contenu de deux cellules en une seule",
        "court": "Réunir deux cellules en une seule",
        "description": "Comment assembler le prénom et le nom, ou tout autre texte, de deux cellules dans une seule "
                       "avec le signe & dans Excel et Google Sheets. Avec CONCAT et JOINDRE.TEXTE, et les pièges.",
        "bref": "Tapez =A2&\" \"&B2 : le signe & colle le contenu de A2 et celui de B2, et les guillemets contenant "
                "une espace ajoutent une espace entre les deux. Avec Camille en A2 et Martin en B2, vous obtenez "
                "Camille Martin.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-17",
        "etapes": [
            "Cliquez dans une cellule vide, à droite de vos données, par exemple C2.",
            "Tapez = puis cliquez sur la première cellule à assembler, par exemple A2.",
            "Tapez &\" \"& (le signe &, une espace entre guillemets, puis de nouveau &), et cliquez sur la seconde cellule, B2.",
            "Validez avec <kbd>Entrée</kbd> : la cellule affiche les deux contenus réunis, séparés par une espace.",
            "Recopiez la formule vers le bas pour traiter toute la liste.",
        ],
        "formules": [
            ('=A2&" "&B2', "Réunit A2 et B2 avec une espace entre les deux : Camille Martin."),
            ('=A2&B2', "Colle les deux contenus sans rien entre eux : CamilleMartin."),
            ('=B2&", "&A2', "Tout texte placé entre guillemets est ajouté tel quel : Martin, Camille."),
            ('=CONCAT(A2;" ";B2)', "La même chose avec une fonction, dans Excel 2019 et les versions suivantes. Dans les versions plus anciennes, la fonction s'appelle CONCATENER."),
            ('=JOINDRE.TEXTE(" ";VRAI;A2:D2)', "Dans Excel 2019 et les versions suivantes : réunit toute une plage en plaçant une espace entre chaque valeur. VRAI demande d'ignorer les cellules vides."),
        ],
        "texte": "<p>Le signe & (l'esperluette, sur la touche 1 d'un clavier français) est le moyen le plus court "
                 "d'assembler des textes : il fonctionne dans toutes les versions d'Excel et dans Google Sheets, "
                 "sans fonction à retenir. Tout ce que vous écrivez entre guillemets est ajouté tel quel : une "
                 "espace, une virgule, un tiret ou un mot entier.</p>"
                 "<p>Les fonctions CONCAT et CONCATENER font exactement la même chose, en séparant les éléments par "
                 "des points-virgules. Microsoft indique que CONCAT remplace CONCATENER, qui reste disponible pour "
                 "les anciens fichiers.</p>"
                 "<p>JOINDRE.TEXTE devient intéressante dès qu'il y a plus de trois ou quatre cellules à réunir : "
                 "vous indiquez le séparateur une seule fois, puis la plage entière. C'est pratique pour assembler "
                 "une adresse répartie sur plusieurs colonnes.</p>"
                 "<p>Le résultat est une formule : il change si vous modifiez A2 ou B2. Pour le figer, copiez les "
                 "cellules, puis collez-les au même endroit avec l'option de collage Valeurs. Et pour faire le "
                 "chemin inverse, c'est-à-dire séparer un prénom et un nom, voyez "
                 "<a href=\"/astuces/remplissage-instantane-ctrl-e/\">le remplissage instantané avec Ctrl + E</a>.</p>",
        "sheets": "<p>Le signe & fonctionne à l'identique dans Google Sheets : =A2&\" \"&B2. La fonction CONCATENER "
                  "y existe aussi et accepte autant d'éléments que nécessaire. Attention à CONCAT, qui n'y réunit "
                  "que deux valeurs à la fois. Pour réunir une plage avec un séparateur, l'aide de Google présente "
                  "la fonction sous son nom anglais : =TEXTJOIN(\" \";VRAI;A2:D2).</p>",
        "pieges": [
            "Sans l'espace entre guillemets, les deux mots sont collés : CamilleMartin. Vérifiez qu'il y a bien une espace entre les deux guillemets.",
            "Une date ou un montant réunis à un texte perdent leur mise en forme : la date devient un nombre comme 46343. Dans Excel, utilisez la fonction TEXTE, par exemple =A2&\" le \"&TEXTE(B2;\"jj/mm/aaaa\").",
            "Le résultat est toujours du texte, même s'il ne contient que des chiffres : il ne pourra pas être additionné tel quel.",
            "Ne supprimez pas les colonnes d'origine tant que la formule en dépend : collez d'abord le résultat en valeurs.",
            "Réunir le contenu de deux cellules n'est pas fusionner les cellules : le bouton de fusion d'Excel ne conserve que le contenu de la cellule en haut à gauche.",
        ],
    },
    {
        "slug": "somme-sans-formule-barre-etat",
        "titre": "Obtenir une somme sans formule : sélectionnez, regardez en bas",
        "court": "Obtenir une somme sans taper de formule",
        "description": "Pour connaître le total de quelques cellules dans Excel ou Google Sheets, inutile d'écrire une "
                       "formule : sélectionnez-les, la somme et la moyenne s'affichent en bas de la fenêtre.",
        "bref": "Sélectionnez les nombres à la souris, puis regardez tout en bas de la fenêtre : le tableur y affiche "
                "leur somme, sans rien écrire dans la feuille. Excel y ajoute la moyenne et le nombre de cellules "
                "remplies.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-16",
        "video": "somme-sans-formule-barre-etat",
        "etapes": [
            "Cliquez sur le premier nombre et, sans relâcher le bouton de la souris, descendez jusqu'au dernier.",
            "Relâchez, puis regardez la barre d'état, la bande située tout en bas de la fenêtre d'Excel, à droite.",
            "Lisez la somme. Juste à côté, Excel affiche aussi la moyenne et le nombre de cellules remplies.",
        ],
        "formules": [],
        "texte": "<p>C'est le moyen le plus rapide de vérifier un total, de contrôler une addition faite ailleurs ou "
                 "de répondre à une question au téléphone : rien n'est écrit dans la feuille, et le résultat "
                 "disparaît dès que vous cliquez ailleurs.</p>"
                 "<p>Les cellules n'ont pas besoin de se toucher. Cliquez sur la première, maintenez la touche "
                 "<kbd>Ctrl</kbd> enfoncée, puis cliquez sur les autres : la somme tient compte de toutes les "
                 "cellules sélectionnées. Vous pouvez aussi cliquer sur la lettre d'une colonne pour obtenir le "
                 "total de la colonne entière.</p>"
                 "<p>Dans Excel, un clic droit sur la barre d'état ouvre la liste des calculs disponibles : vous "
                 "pouvez y cocher le minimum et le maximum, ou décocher ceux qui ne vous servent pas. Dans les "
                 "versions récentes d'Excel pour Microsoft 365, un clic sur une valeur de la barre d'état la copie, "
                 "pour la coller ensuite où vous voulez.</p>"
                 "<p>Si le total doit rester dans le tableau, il faut cette fois une vraie formule : voyez "
                 "<a href=\"/astuces/somme-automatique-alt-egal/\">la somme automatique avec Alt + =</a>.</p>",
        "sheets": "<p>Google Sheets fait la même chose : sélectionnez plusieurs nombres, leur somme apparaît en bas à "
                  "droite de la fenêtre. Cliquez sur ce résultat pour choisir un autre calcul, comme la moyenne, le "
                  "minimum, le maximum ou le nombre de valeurs.</p>",
        "pieges": [
            "Il faut sélectionner au moins deux cellules contenant des nombres : avec une seule cellule, la barre d'état n'affiche aucun calcul.",
            "Si seul le nombre de cellules apparaît, sans somme, vos nombres sont sans doute enregistrés comme du texte (ils sont alors souvent alignés à gauche).",
            "Dans une liste filtrée, le calcul ne porte que sur les lignes visibles, pas sur les lignes masquées par le filtre.",
            "Ce résultat n'est écrit nulle part : il disparaît quand vous cliquez ailleurs. Pour le conserver, utilisez une formule SOMME.",
        ],
    },
    {
        "slug": "compter-cellules-nb-si",
        "titre": "Compter les cellules qui contiennent un mot avec NB.SI",
        "court": "Compter les cellules qui contiennent un mot",
        "description": "Comment compter dans Excel ou Google Sheets le nombre de cellules qui contiennent un mot, une "
                       "valeur ou un nombre supérieur à un seuil avec la fonction NB.SI. Syntaxe, exemples et pièges.",
        "bref": "Tapez =NB.SI(A2:A100;\"Payé\") pour compter combien de cellules de la plage A2:A100 contiennent "
                "exactement le mot Payé. Le premier élément est la plage à examiner, le second le critère, entre "
                "guillemets.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-16",
        "etapes": [
            "Cliquez dans une cellule vide, là où le résultat doit s'afficher.",
            "Tapez =NB.SI( puis sélectionnez à la souris la plage à examiner, par exemple A2:A100.",
            "Tapez un point-virgule, puis le mot recherché entre guillemets, et fermez la parenthèse : =NB.SI(A2:A100;\"Payé\").",
            "Validez avec <kbd>Entrée</kbd> : la cellule affiche le nombre de cellules correspondantes.",
        ],
        "formules": [
            ('=NB.SI(A2:A100;"Payé")', "Compte les cellules qui contiennent exactement Payé."),
            ('=NB.SI(A2:A100;D1)', "Le critère peut venir d'une cellule, ici D1 : pas de guillemets dans ce cas."),
            ('=NB.SI(B2:B100;">50")', "Compte les nombres supérieurs à 50. La comparaison s'écrit entre guillemets."),
            ('=NB.SI(A2:A100;"*facture*")', "L'astérisque remplace n'importe quelle suite de caractères : compte les cellules dont le texte contient le mot facture."),
            ('=NB.SI(B2:B100;">"&D1)', "Pour comparer à une cellule, collez l'opérateur et la cellule avec le signe &."),
        ],
        "texte": "<p>NB.SI répond à toutes les questions du type « combien de fois » : combien de factures payées, "
                 "combien de clients à Lyon, combien de notes au-dessus de 10. La fonction ne tient pas compte des "
                 "majuscules et des minuscules : « payé » et « PAYÉ » sont comptés ensemble.</p>"
                 "<p>Deux caractères spéciaux rendent le critère plus souple : l'astérisque (*) remplace une suite "
                 "de caractères quelconque, et le point d'interrogation (?) un seul caractère. Ainsi, \"Dup*\" "
                 "compte Dupont, Dupond et Dupuis.</p>"
                 "<p>NB.SI n'accepte qu'un seul critère. Pour en combiner plusieurs, par exemple les factures "
                 "payées du mois de janvier, utilisez NB.SI.ENS, qui suit la même logique que "
                 "<a href=\"/astuces/somme-si-ens/\">SOMME.SI.ENS</a> : "
                 "=NB.SI.ENS(A2:A100;\"Payé\";B2:B100;\"Janvier\").</p>",
        "sheets": "<p>La fonction porte le même nom dans Google Sheets en français : NB.SI, avec le point-virgule "
                  "entre la plage et le critère. Les caractères * et ? y fonctionnent de la même façon, et NB.SI.ENS "
                  "existe aussi.</p>",
        "pieges": [
            "Le critère texte et les comparaisons s'écrivent entre guillemets droits : \">50\" et non >50. Sans guillemets, la formule est refusée ou renvoie 0.",
            "Un espace en trop à la fin d'une cellule (« Payé » suivi d'un espace) suffit à ne pas la compter. En cas de résultat trop faible, vérifiez les espaces ou utilisez \"Payé*\".",
            "Sans astérisque, NB.SI cherche le contenu exact de la cellule : \"facture\" ne compte pas une cellule qui contient « facture mars ».",
            "Pour chercher un vrai astérisque ou un vrai point d'interrogation, faites-le précéder d'un tilde : \"~?\".",
        ],
    },
    {
        "slug": "ajuster-largeur-colonne-double-clic",
        "titre": "Des ##### dans une cellule ? Élargir la colonne d'un double-clic",
        "court": "Faire disparaître les ##### d'un double-clic",
        "description": "Une cellule Excel remplie de ##### n'a rien perdu : la colonne est trop étroite. Un "
                       "double-clic sur le bord droit de l'en-tête de colonne l'ajuste au contenu, dans Excel "
                       "comme dans Google Sheets.",
        "bref": "Les ##### signifient que la colonne est trop étroite pour afficher le nombre ou la date. Placez "
                "la souris sur le trait à droite de la lettre de la colonne, tout en haut, puis double-cliquez : "
                "la colonne prend exactement la largeur de son contenu.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-15",
        "video": "ajuster-largeur-colonne-double-clic",
        "etapes": [
            "Repérez la lettre de la colonne concernée, tout en haut de la feuille (par exemple B).",
            "Placez la souris sur le trait qui sépare cette lettre de la suivante (entre B et C). Le pointeur se transforme en double flèche.",
            "Double-cliquez. La colonne s'élargit juste assez pour afficher la cellule la plus longue.",
        ],
        "formules": [],
        "texte": "<p>Rien n'est perdu quand une cellule affiche des dièses : cliquez dessus et regardez la barre de "
                 "formule, la valeur est toujours là. Excel préfère afficher ##### plutôt qu'un nombre coupé, qui "
                 "pourrait être lu de travers.</p>"
                 "<p>Pour ajuster plusieurs colonnes d'un coup, sélectionnez-les en faisant glisser la souris sur "
                 "leurs lettres, puis double-cliquez sur l'un des traits entre deux lettres sélectionnées. Pour "
                 "toute la feuille, cliquez d'abord sur le bouton Sélectionner tout, dans le coin en haut à gauche "
                 "de la grille.</p>"
                 "<p>La même commande existe dans le ruban d'Excel : onglet Accueil, bouton Format, puis Ajuster "
                 "la largeur de colonne. Vous pouvez aussi faire glisser le trait à la main pour choisir une autre "
                 "largeur. Et le double-clic fonctionne de la même façon sur les lignes, pour ajuster leur "
                 "hauteur.</p>",
        "sheets": "<p>Le geste est le même dans Google Sheets : un double-clic sur le bord droit de l'en-tête de "
                  "colonne ajuste la largeur au contenu, et il agit sur toutes les colonnes sélectionnées. Un clic "
                  "droit sur l'en-tête donne aussi accès à une commande de redimensionnement, avec une option "
                  "d'ajustement automatique.</p>",
        "pieges": [
            "Visez bien l'en-tête, c'est-à-dire le trait entre les lettres tout en haut, et non une bordure de cellule dans le tableau : un double-clic dans une cellule ouvre simplement sa modification.",
            "La largeur se cale sur la cellule la plus longue de toute la colonne. Un long titre ou une longue phrase plus bas peut donc donner une colonne très large : raccourcissez ce texte ou réglez la largeur à la main.",
            "Si les ##### restent quelle que soit la largeur, la cellule contient sans doute une date ou une heure négative, par exemple le résultat d'une soustraction entre deux dates faite dans le mauvais sens.",
            "L'ajustement n'est pas permanent : si vous saisissez ensuite une valeur plus longue, refaites un double-clic.",
        ],
    },
    {
        "slug": "arrondir-un-nombre",
        "titre": "Arrondir un nombre dans Excel",
        "court": "Arrondir un nombre",
        "description": "Comment arrondir un nombre dans Excel ou Google Sheets avec ARRONDI, ARRONDI.SUP et "
                       "ARRONDI.INF, et la différence entre arrondir une valeur et masquer ses décimales.",
        "bref": "Tapez =ARRONDI(A2;2) pour arrondir le nombre de la cellule A2 à deux décimales : 1234,567 devient "
                "1234,57. Remplacez le 2 par 0 pour obtenir un nombre entier.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-15",
        "etapes": [
            "Cliquez dans une cellule vide, à côté du nombre à arrondir.",
            "Tapez =ARRONDI(A2;2) : A2 est la cellule qui contient le nombre, et 2 le nombre de décimales à garder.",
            "Validez avec <kbd>Entrée</kbd>. Si A2 contient 1234,567, la cellule affiche 1234,57.",
        ],
        "formules": [
            ("=ARRONDI(A2;2)", "Arrondit à deux décimales, au plus proche : 1234,567 devient 1234,57."),
            ("=ARRONDI(A2;0)", "Arrondit à l'entier le plus proche : 1234,567 devient 1235."),
            ("=ARRONDI.SUP(A2;0)", "Arrondit toujours vers le haut : 12,1 devient 13. Pratique pour compter des cartons ou des trajets."),
            ("=ARRONDI.INF(A2;0)", "Arrondit toujours vers le bas : 12,9 devient 12."),
            ("=ARRONDI(A2;-2)", "Un nombre de décimales négatif arrondit à gauche de la virgule, ici à la centaine : 1234,567 devient 1200."),
        ],
        "texte": "<p>Il y a deux façons très différentes de faire disparaître des décimales. Les boutons de "
                 "décimales de l'onglet Accueil (ajouter ou réduire) changent seulement l'affichage : la cellule "
                 "montre 1234,57, mais Excel continue de calculer avec 1234,567. La fonction ARRONDI, elle, "
                 "change réellement la valeur.</p>"
                 "<p>C'est ce qui explique les totaux qui semblent faux de quelques centimes : les lignes "
                 "affichées sont arrondies à l'écran, mais l'addition porte sur les valeurs complètes. Pour qu'un "
                 "total corresponde à ce qui est affiché, par exemple sur une facture, arrondissez chaque ligne "
                 "avec ARRONDI avant d'additionner.</p>"
                 "<p>Vous pouvez arrondir directement le résultat d'un calcul en le plaçant dans la fonction : "
                 "=ARRONDI(B2*C2;2) arrondit le produit de B2 par C2 à deux décimales.</p>",
        "sheets": "<p>Les fonctions portent les mêmes noms dans Google Sheets en français : ARRONDI, ARRONDI.SUP et "
                  "ARRONDI.INF, avec le point-virgule entre les deux éléments. La distinction est la même : les "
                  "boutons de décimales de la barre d'outils ne changent que l'affichage.</p>",
        "pieges": [
            "Réduire les décimales affichées n'arrondit pas la valeur : les calculs suivants utilisent toujours le nombre complet.",
            "Séparez les deux éléments par un point-virgule, et écrivez les décimales avec une virgule : =ARRONDI(12,345;2).",
            "ARRONDI.SUP éloigne de zéro et ARRONDI.INF rapproche de zéro : avec un nombre négatif, =ARRONDI.SUP(-3,2;0) donne -4.",
            "N'arrondissez pas trop tôt dans une suite de calculs : gardez les valeurs complètes dans les étapes intermédiaires et arrondissez le résultat final, sauf quand chaque ligne doit correspondre à un montant réellement facturé.",
        ],
    },
    {
        "slug": "date-du-jour-ctrl-point-virgule",
        "titre": "Insérer la date du jour en deux touches avec Ctrl + ;",
        "court": "Insérer la date du jour avec Ctrl + ;",
        "description": "Le raccourci Ctrl + ; inscrit la date du jour dans une cellule Excel ou Google Sheets, sans "
                       "formule. Une date fixe, qui ne change plus, contrairement à =AUJOURDHUI().",
        "bref": "Cliquez dans la cellule, puis appuyez sur Ctrl + ; (la touche Ctrl et le point-virgule) : la date du "
                "jour s'inscrit. Validez avec Entrée. Cette date reste fixe : elle ne changera pas demain.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-14",
        "video": "date-du-jour-ctrl-point-virgule",
        "etapes": [
            "Cliquez dans la cellule où la date doit apparaître.",
            "Maintenez la touche <kbd>Ctrl</kbd> enfoncée et appuyez sur la touche <kbd>;</kbd> (point-virgule). La date du jour s'inscrit dans la cellule.",
            "Validez avec <kbd>Entrée</kbd>.",
        ],
        "formules": [("=AUJOURDHUI()", "L'autre méthode : cette formule affiche aussi la date du jour, mais elle se met à jour toute seule. Demain, elle affichera la date de demain.")],
        "texte": "<p>Le raccourci inscrit une date fixe, exactement comme si vous l'aviez tapée à la main. C'est ce "
                 "qu'il faut pour noter le jour d'une réception, d'un paiement, d'un appel ou d'une relance : la "
                 "date ne doit plus bouger ensuite.</p>"
                 "<p>La formule =AUJOURDHUI() fait l'inverse : elle est recalculée à chaque ouverture du fichier et "
                 "affiche toujours la date du moment. Elle est utile pour calculer un nombre de jours restants ou un "
                 "retard, mais pas pour garder la trace d'un événement.</p>"
                 "<p>Pour l'heure, le raccourci indiqué par Microsoft est Ctrl + Maj + ; (point-virgule). Sur un "
                 "clavier français, essayez aussi Ctrl + : (deux-points). Pour obtenir la date et l'heure dans la "
                 "même cellule, insérez la date, tapez une espace, puis insérez l'heure.</p>",
        "sheets": "<p>Le raccourci est le même dans Google Sheets : Ctrl + ; pour la date du jour (⌘ + ; sur Mac) et "
                  "Ctrl + Maj + ; pour l'heure. La formule =AUJOURDHUI() existe aussi, avec le même comportement : "
                  "elle change chaque jour.</p>",
        "pieges": [
            "Ne confondez pas avec =AUJOURDHUI() : une date saisie avec cette formule aura changé demain. Pour dater un événement, utilisez le raccourci.",
            "Si la cellule affiche un nombre comme 46340 au lieu d'une date, elle est au format Nombre. Dans Excel, faites un clic droit, choisissez Format de cellule, puis la catégorie Date.",
            "Le raccourci agit sur la cellule sélectionnée ou en cours de saisie. Si rien ne se passe, vérifiez que vous n'êtes pas dans une autre fenêtre ou dans une zone de recherche.",
            "Sur Mac, le raccourci d'Excel peut différer selon la version : essayez Contrôle + ; (point-virgule).",
        ],
    },
    {
        "slug": "calculer-un-pourcentage",
        "titre": "Calculer un pourcentage dans Excel",
        "court": "Calculer un pourcentage",
        "description": "Comment calculer un pourcentage dans Excel ou Google Sheets : la part d'un total, une "
                       "augmentation ou une baisse en pourcentage, et le bouton Style de pourcentage pour l'affichage.",
        "bref": "Divisez la partie par le total, par exemple =B2/C2, puis cliquez sur le bouton % (Style de "
                "pourcentage) de l'onglet Accueil. Ne multipliez pas par 100 : c'est le format qui s'en charge.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-14",
        "etapes_excel": True,
        "etapes": [
            "Dans une cellule vide, tapez la division de la partie par le total. Exemple : 42 bonnes réponses en B2 sur 50 questions en C2, tapez =B2/C2.",
            "Validez avec <kbd>Entrée</kbd>. Excel affiche 0,84.",
            "Cliquez de nouveau sur la cellule du résultat.",
            "Dans l'onglet Accueil, groupe Nombre, cliquez sur le bouton <kbd>%</kbd> (Style de pourcentage). La cellule affiche 84 %.",
        ],
        "formules": [
            ("=B2/C2", "La part d'un total : la partie divisée par le total, à afficher ensuite au format pourcentage."),
            ("=(C2-B2)/B2", "Une évolution en pourcentage : la nouvelle valeur moins l'ancienne, le tout divisé par l'ancienne. De 2 342 à 2 500, le résultat est 6,75 %."),
            ("=B2*20%", "Le montant d'un pourcentage : 20 % de la valeur en B2."),
            ("=B2*(1+20%)", "Augmenter une valeur de 20 %. Pour la diminuer de 20 %, écrivez =B2*(1-20%)."),
        ],
        "texte": "<p>Pour Excel, un pourcentage est un nombre ordinaire : 84 % et 0,84 sont la même valeur, seul "
                 "l'affichage change. C'est pour cela qu'il ne faut pas multiplier par 100 dans la formule. Le "
                 "bouton Style de pourcentage s'occupe de l'affichage.</p>"
                 "<p>Pour afficher des décimales (84,5 % au lieu de 85 %), utilisez les deux boutons de décimales "
                 "(ajouter ou réduire), juste à côté du bouton %. Le raccourci clavier du format pourcentage "
                 "est Ctrl + Maj + %.</p>"
                 "<p>Une évolution négative correspond à une baisse : de 2 500 à 2 425, la formule donne -3 %.</p>",
        "sheets": "<p>Les formules sont exactement les mêmes dans Google Sheets. Pour l'affichage, sélectionnez la "
                  "cellule puis cliquez sur le bouton % de la barre d'outils, ou ouvrez le menu Format, puis Nombre, "
                  "puis Pourcentage.</p>",
        "pieges": [
            "N'ajoutez pas *100 à la formule si vous appliquez ensuite le format pourcentage : vous obtiendriez 8400 % au lieu de 84 %.",
            "Appliquer le format % à un nombre déjà saisi le multiplie par 100 à l'affichage : 10 devient 1000 %. Saisissez 0,1 ou tapez directement 10 %.",
            "Pour une évolution, divisez toujours par la valeur de départ (l'ancienne), pas par la nouvelle.",
            "Si le total est vide ou égal à zéro, Excel affiche l'erreur #DIV/0!. Renseignez le total, ou attendez d'avoir la valeur.",
        ],
    },
    {
        "slug": "recopier-formule-double-clic",
        "titre": "Recopier une formule jusqu'en bas d'un double-clic",
        "court": "Recopier une formule d'un double-clic",
        "description": "Inutile de tirer une formule sur des centaines de lignes : un double-clic sur la poignée de recopie, "
                       "le petit carré en bas à droite de la cellule, la recopie jusqu'en bas dans Excel et Google Sheets.",
        "bref": "Sélectionnez la cellule qui contient la formule, puis double-cliquez sur le petit carré situé dans son "
                "coin inférieur droit : la formule est recopiée jusqu'à la dernière ligne de votre tableau.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-13",
        "video": "recopier-formule-double-clic",
        "etapes": [
            "Écrivez la formule une seule fois, dans la première ligne de votre tableau, par exemple =B2*1,2 en C2 pour passer un prix hors taxes en prix TTC à 20 %. Validez avec <kbd>Entrée</kbd>.",
            "Cliquez de nouveau sur la cellule de la formule, ici C2.",
            "Placez le pointeur sur le petit carré vert, dans le coin inférieur droit de la cellule : il se transforme en croix noire fine. Ce carré s'appelle la poignée de recopie.",
            "Double-cliquez. La formule descend toute seule jusqu'à la dernière ligne remplie de la colonne voisine.",
        ],
        "formules": [("=B2*1,2", "La formule saisie en C2. Une fois recopiée, elle devient =B3*1,2 en C3, =B4*1,2 en C4, et ainsi de suite.")],
        "texte": "<p>Le double-clic fait exactement la même chose que tirer la poignée vers le bas avec la souris, mais "
                 "il s'arrête tout seul au bon endroit. Sur un tableau de plusieurs centaines de lignes, c'est beaucoup "
                 "plus rapide et plus sûr.</p>"
                 "<p>Pour savoir où s'arrêter, le tableur regarde la colonne d'à côté : la recopie descend tant que "
                 "cette colonne est remplie. La poignée sert aussi à recopier un texte, un nombre ou à prolonger une "
                 "série (lundi, mardi, mercredi).</p>",
        "sheets": "<p>Le geste est le même dans Google Sheets : le petit carré est bleu, et un double-clic recopie la "
                  "formule jusqu'à la dernière ligne remplie de la colonne voisine. Il arrive aussi que Sheets propose "
                  "de lui-même de remplir le reste de la colonne : il suffit alors d'accepter la suggestion.</p>",
        "pieges": [
            "La recopie s'arrête à la première cellule vide de la colonne voisine. Si votre tableau a des trous, vérifiez que la formule est bien allée jusqu'en bas.",
            "Le double-clic recopie seulement vers le bas. Pour recopier vers la droite, tirez la poignée avec la souris.",
            "Si la formule utilise une cellule qui ne doit pas bouger (un taux saisi une seule fois, par exemple), bloquez-la avec le signe $ avant de recopier.",
            "Le petit carré n'apparaît pas dans Excel ? Ouvrez Fichier, Options, puis la rubrique des options avancées, et vérifiez que la case concernant la poignée de recopie et le glisser-déplacer des cellules est cochée.",
        ],
    },
    {
        "slug": "retour-a-la-ligne-dans-une-cellule",
        "titre": "Aller à la ligne dans une cellule",
        "court": "Aller à la ligne dans une cellule",
        "description": "Comment faire un retour à la ligne dans une cellule Excel ou Google Sheets : le raccourci "
                       "Alt + Entrée, le bouton Renvoyer à la ligne automatiquement et les pièges à éviter.",
        "bref": "Pendant que vous écrivez dans la cellule, appuyez sur Alt + Entrée à l'endroit où le texte doit passer "
                "à la ligne. Dans Google Sheets, le raccourci est Ctrl + Entrée.",
        "outils": "Excel, Google Sheets", "niveau": "Débutant", "date": "2026-11-13",
        "video": "retour-ligne-alt-entree",
        "etapes_excel": True,
        "etapes": [
            "Double-cliquez dans la cellule (ou sélectionnez-la et appuyez sur <kbd>F2</kbd>) pour modifier son contenu.",
            "Placez le curseur à l'endroit exact où le texte doit être coupé.",
            "Appuyez sur <kbd>Alt</kbd> + <kbd>Entrée</kbd> : la suite du texte passe à la ligne, dans la même cellule.",
            "Validez avec <kbd>Entrée</kbd>. La hauteur de la ligne s'adapte pour afficher tout le texte.",
        ],
        "formules": [],
        "texte": "<p>Si vous voulez seulement qu'un texte trop long reste dans sa colonne, sans choisir vous-même où il "
                 "est coupé, sélectionnez les cellules et cliquez sur le bouton Renvoyer à la ligne automatiquement, "
                 "dans l'onglet Accueil, groupe Alignement. Le texte se replie alors selon la largeur de la colonne, "
                 "et s'ajuste si vous l'élargissez.</p>"
                 "<p>Les deux méthodes se complètent : Alt + Entrée impose une coupure à un endroit précis (une "
                 "adresse sur deux lignes, par exemple), le renvoi automatique s'occupe du reste.</p>",
        "sheets": "<p>Dans Google Sheets, appuyez sur Ctrl + Entrée pendant la saisie (⌘ + Entrée sur Mac). Sous "
                  "Windows, Alt + Entrée fonctionne aussi. Pour le renvoi automatique, sélectionnez les cellules puis "
                  "ouvrez le menu Format et choisissez l'option de retour à la ligne automatique qui renvoie le texte "
                  "à la ligne.</p>",
        "pieges": [
            "Appuyer sur Entrée seule ne crée pas de nouvelle ligne : cela valide la cellule et passe à la suivante.",
            "Si une partie du texte reste cachée, la hauteur de la ligne a sans doute été fixée à la main. Dans Excel, onglet Accueil, bouton Format, choisissez Ajuster la hauteur de ligne.",
            "Alt + Entrée est le raccourci d'Excel pour Windows. Sur Mac, la combinaison dépend de la version : essayez Option + Retour, ou Contrôle + Option + Retour.",
        ],
    },
    {
        "slug": "somme-automatique-alt-egal",
        "titre": "Additionner une colonne en deux touches avec Alt + =",
        "court": "Additionner une colonne avec Alt + =",
        "description": "Le raccourci Alt + = d'Excel écrit la formule SOMME à votre place : cliquez sous une colonne de "
                       "nombres, appuyez, validez. Plusieurs totaux d'un coup, et l'équivalent Google Sheets.",
        "bref": "Cliquez dans la cellule située juste sous vos nombres, appuyez sur Alt + =, puis validez avec Entrée : "
                "Excel écrit la formule SOMME et choisit lui-même la plage à additionner.",
        "outils": "Excel", "niveau": "Débutant", "date": "2026-11-12",
        "video": "somme-automatique-alt-egal",
        "etapes": [
            "Cliquez dans la cellule vide située juste sous la colonne de nombres à additionner, par exemple B7 si vos montants vont de B2 à B6.",
            "Appuyez sur <kbd>Alt</kbd> + <kbd>=</kbd>. Excel écrit la formule SOMME et entoure la plage qu'il propose d'additionner.",
            "Vérifiez que la plage proposée est la bonne, puis validez avec <kbd>Entrée</kbd>.",
            "Pour plusieurs totaux d'un coup, sélectionnez d'abord toutes les cellules de total (par exemple B7 à D7), puis appuyez sur <kbd>Alt</kbd> + <kbd>=</kbd> : chaque colonne reçoit sa somme, sans passer par Entrée.",
        ],
        "formules": [("=SOMME(B2:B6)", "La formule qu'Excel écrit à votre place en B7.")],
        "texte": "<p>Ce raccourci déclenche le bouton Somme automatique, que l'on trouve aussi dans l'onglet Accueil et "
                 "dans l'onglet Formules. Il fonctionne également pour une ligne : placez-vous dans la cellule située "
                 "à droite des nombres.</p>"
                 "<p>Le total reste une formule ordinaire : si vous modifiez un montant, il se recalcule tout seul.</p>",
        "sheets": "<p>Dans Google Sheets, le plus sûr est de taper la formule ci-dessous dans la cellule du total. "
                  "Vous pouvez aussi sélectionner vos nombres, cliquer sur le bouton Fonctions (Σ) de la barre "
                  "d'outils et choisir SOMME.</p>",
        "sheets_formule": "=SOMME(B2:B6)",
        "pieges": [
            "Excel s'arrête à la première cellule vide : si votre colonne contient un trou, la plage proposée est incomplète. Corrigez-la avant de valider.",
            "Un nombre saisi comme du texte (souvent aligné à gauche dans la cellule) n'est pas compté dans la somme.",
            "Le raccourci Alt + = est celui d'Excel pour Windows. Sur Mac, le plus simple est de cliquer sur le bouton Somme automatique de l'onglet Accueil.",
        ],
    },
    {
        "slug": "remplissage-instantane-ctrl-e",
        "titre": "Séparer prénom et nom sans formule avec Ctrl + E",
        "court": "Séparer prénom et nom avec Ctrl + E",
        "description": "Le remplissage instantané d'Excel (Ctrl + E) sépare prénom et nom, extrait un code postal ou "
                       "reformate une liste entière à partir d'un seul exemple. Équivalent Google Sheets inclus.",
        "bref": "Tapez le résultat attendu pour la première ligne, validez, puis appuyez sur Ctrl + E : Excel "
                "comprend le modèle et remplit toute la colonne.",
        "outils": "Excel", "niveau": "Débutant", "date": "2026-11-11",
        "video": "remplissage-instantane-ctrl-e",
        "etapes": [
            "Placez-vous dans la colonne juste à droite de vos données. Si vos noms complets sont en colonne A, travaillez en colonne B.",
            "En B2, tapez à la main le résultat voulu pour la première ligne, par exemple le prénom « Camille », puis validez avec Entrée.",
            "Appuyez sur <kbd>Ctrl</kbd> + <kbd>E</kbd>. Excel remplit toutes les lignes en suivant votre exemple.",
            "Recommencez en colonne C avec le nom de famille.",
        ],
        "formules": [],
        "texte": "<p>Le remplissage instantané ne sert pas qu'aux prénoms. Il fonctionne dès qu'un modèle se répète : "
                 "extraire le code postal d'une adresse, mettre des numéros de téléphone au même format, assembler "
                 "prénom et nom dans une seule cellule, passer une colonne en majuscules.</p>"
                 "<p>Le raccourci se retrouve aussi dans le menu Données, bouton Remplissage instantané. "
                 "Il existe depuis Excel 2013.</p>",
        "sheets": "<p>Google Sheets n'a pas de raccourci Ctrl + E. Pour séparer un prénom et un nom, utilisez la "
                  "fonction SPLIT, qui coupe le texte à chaque espace et range les morceaux dans les cellules voisines.</p>",
        "sheets_formule": '=SPLIT(A2;" ")',
        "pieges": [
            "Le résultat est figé : si vous corrigez un nom en colonne A, la colonne B ne suit pas. Refaites Ctrl + E, ou passez par une formule.",
            "Si Excel se trompe sur une ligne (prénom composé, particule), corrigez deux ou trois exemples à la main et relancez Ctrl + E.",
            "Aucune colonne vide ne doit séparer vos données de la colonne à remplir.",
        ],
    },
    {
        "slug": "recherchex-remplacer-recherchev",
        "titre": "RECHERCHEX : la formule qui remplace RECHERCHEV",
        "court": "Remplacer RECHERCHEV par RECHERCHEX",
        "description": "RECHERCHEX retrouve une valeur dans un tableau sans compter les colonnes, cherche aussi vers la "
                       "gauche et affiche le message de votre choix quand rien n'est trouvé. Syntaxe et exemple.",
        "bref": "RECHERCHEX demande trois choses : la valeur cherchée, la colonne où la chercher, la colonne à "
                "renvoyer. Plus de numéro de colonne à compter, plus de FAUX à ajouter à la fin.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-11-11",
        "etapes": [
            "Repérez la valeur que vous connaissez, par exemple une référence produit saisie en E2.",
            "Repérez la colonne où cette référence se trouve dans votre tableau, par exemple A2:A100.",
            "Repérez la colonne qui contient l'information voulue, par exemple le prix en C2:C100.",
            "Écrivez la formule ci-dessous. Le quatrième élément, facultatif, est le texte affiché quand la référence n'existe pas.",
        ],
        "formules": [('=RECHERCHEX(E2;A2:A100;C2:C100;"Introuvable")',
                      "Cherche E2 dans la colonne A et renvoie le prix de la même ligne en colonne C.")],
        "texte": "<p>Avec RECHERCHEV, la colonne de recherche devait être la première du tableau et il fallait compter "
                 "le rang de la colonne à renvoyer. Insérer une colonne suffisait à fausser le résultat. RECHERCHEX "
                 "désigne directement les deux colonnes, dans n'importe quel ordre : la colonne renvoyée peut se "
                 "trouver à gauche de la colonne de recherche.</p>"
                 "<p>La correspondance est exacte par défaut, ce qui évite les résultats approximatifs quand on "
                 "oublie le dernier argument de RECHERCHEV.</p>",
        "sheets": "<p>Google Sheets propose la même fonction, avec les mêmes arguments. Selon la langue des fonctions "
                  "de votre fichier, elle s'écrit RECHERCHEX ou XLOOKUP.</p>",
        "pieges": [
            "RECHERCHEX n'existe pas dans Excel 2019 et les versions plus anciennes : la cellule affiche #NOM?. Dans ce cas, gardez RECHERCHEV ou INDEX et EQUIV.",
            "Les deux colonnes doivent avoir la même hauteur (A2:A100 et C2:C100), sinon la formule renvoie #VALEUR!.",
            "Un nombre stocké comme du texte ne correspond pas au même nombre stocké comme un nombre : vérifiez le format des deux côtés.",
        ],
    },
    {
        "slug": "somme-si-ens",
        "titre": "Additionner selon plusieurs critères avec SOMME.SI.ENS",
        "court": "Additionner selon plusieurs critères",
        "description": "SOMME.SI.ENS additionne uniquement les lignes qui respectent une ou plusieurs conditions : total "
                       "par catégorie, par mois, par client. Syntaxe, exemple et erreurs courantes.",
        "bref": "SOMME.SI.ENS prend d'abord la colonne à additionner, puis des paires « colonne à tester ; critère ». "
                "Elle fonctionne à l'identique dans Excel et Google Sheets.",
        "outils": "Excel, Google Sheets", "niveau": "Intermédiaire", "date": "2026-11-11",
        "etapes": [
            "Indiquez d'abord la colonne qui contient les montants à additionner.",
            "Ajoutez la première colonne à tester, puis le critère attendu entre guillemets.",
            "Ajoutez autant de paires colonne et critère que nécessaire, séparées par des points-virgules.",
        ],
        "formules": [
            ('=SOMME.SI.ENS(C2:C100;A2:A100;"Courses";B2:B100;"Janvier")',
             "Additionne les montants de la colonne C pour la catégorie Courses au mois de Janvier."),
            ('=SOMME.SI.ENS(C2:C100;A2:A100;F1;C2:C100;">50")',
             "Le critère peut venir d'une cellule (F1) ou être une comparaison, ici les montants supérieurs à 50."),
        ],
        "texte": "<p>Toutes les conditions doivent être vraies en même temps pour qu'une ligne soit comptée. "
                 "Pour compter des lignes au lieu d'additionner des montants, la fonction NB.SI.ENS suit la même "
                 "logique, sans la première colonne.</p>",
        "sheets": "<p>Même nom et mêmes arguments dans Google Sheets.</p>",
        "pieges": [
            "L'ordre est inversé par rapport à SOMME.SI : ici, la colonne à additionner vient en premier.",
            "Toutes les plages doivent avoir la même taille, sinon la formule renvoie #VALEUR!.",
        ],
    },
]
