"""Toutes les informations du portfolio, au même endroit.

La page Profil, la page Projets et le chatbot lisent ce fichier :
modifie-le ici et tout le site se met à jour.
"""
from pathlib import Path

HOME = Path.home()
DOCS = HOME / "Documents"

NOM = "Thomas Ibanez"
ACCROCHE = "Data marketing & IA — je construis les outils data et IA dont une équipe marketing a besoin pour décider."
A_PROPOS = (
    "En dernière année de Bachelor Data Marketing & IA à l'Efrei Paris, en alternance à la SMA BTP. "
    "J'ai commencé par la prépa ingénieur de l'Efrei avant de passer au marketing digital et à la data. "
    "À côté, je gère une petite activité de DJ freelance à Paris (ICY), qui a servi de premier terrain "
    "d'essai à mes agents IA."
)
VILLE = "Paris"
DIPLOME = "Juin 2027"
ECOLE = "Efrei Paris"
MODULE = "LLM et IA au service du marketing"
LANGUES = "Français (langue maternelle), espagnol C2, anglais C1"
OBJECTIF = "Un poste en marketing data, analytics ou automatisation IA à Atlanta, à partir de juillet 2027."
EMAIL = "thomasibanez1@gmail.com"

# (poste, entreprise, période, détails)
EXPERIENCES = [
    ("Apprenti marketing digital", "SMA BTP", "2026–27",
     "Visibilité du groupe dans les moteurs de recherche et dans les réponses des IA : analyse des contenus YouTube, "
     "SEO, référencement payant, e-réputation (rapports et recommandations), mise à jour des sites, "
     "posts planifiés dans Meta Business Suite et Hootsuite."),
    ("Stage, six semaines", "Vision Agency", "2026", "Données de booking dans Excel."),
    ("Stage marketing", "The Boost Society", "2025", "Benchmark réseaux sociaux."),
    ("Jobs d'été", "SMA BTP", "2023–24", "Archivage électronique."),
]

# (diplôme, école, période)
FORMATION = [
    ("Bachelor 3 Data Marketing & IA (alternance)", "Efrei Paris", "2026–27"),
    ("Licence Marketing Digital & Data (années 1 et 2)", "Efrei Paris", "2024–26"),
    ("Prépa ingénieur intégrée (1re année)", "Efrei Paris", "2023–24"),
    ("Baccalauréat général, avec mention", "France", "2023"),
]

TRAVAUX_ECOLE = [
    {"Projet": "Refonte de la page Azureva", "Contenu": "Audit UX, maquette haute fidélité, équipe de 4", "Année": "B3"},
    {"Projet": "Notebooks de machine learning", "Contenu": "Prédiction (régression logistique), segmentation (K-means)", "Année": "B3"},
    {"Projet": "Méthode de veille", "Contenu": "Intelligence marché, cinq axes, hebdomadaire", "Année": "B3"},
    {"Projet": "Plan de lancement Burgouzz", "Contenu": "Plan média AARRR, 1 200 commandes, 5 k€", "Année": "L2"},
    {"Projet": "Finance avec DeepSeek", "Contenu": "Série de prompts, IA générative", "Année": "L2"},
    {"Projet": "Site sur les métiers de la data", "Contenu": "HTML et CSS, quatre métiers", "Année": "L1"},
]

COMPETENCES = {
    "Data": ["Python", "SQL", "R", "GA4", "Power BI", "Looker", "Streamlit"],
    "Marketing": ["SEO", "Google Ads", "Meta Ads", "Hootsuite"],
    "IA": ["Claude Code", "Codex", "ChatGPT", "DeepSeek"],
    "Développement & design": ["JavaScript", "Three.js", "Swift", "Figma", "Illustrator"],
}

# Liste des projets : ajoute une ligne ici pour un nouveau projet (dossier = None s'il n'y a rien sur le disque).
# (nom, catégorie, cadre, dossier, description)
PROJETS = [
    ("Portfolio Data Streamlit", "Data / dashboard", "École", DOCS / "dashboard-projets",
     "Cette application : étude de cas sur 28 352 titres Spotify (nettoyage en Python, dashboard, segmentation, "
     "recommandations marketing), CV, projets et chatbot. Technologies : Python, pandas, Plotly, Streamlit."),
    ("Agent City", "IA / automatisation", "Perso", DOCS / "ICY-Ocean/agent-city",
     "Système multi-agents conçu et construit seul : un chef d'orchestre répartit chaque demande entre dix agents "
     "spécialisés (recherche, mails, planning, contenu, budget…). Tout ce qui sort du système attend une validation "
     "humaine, et chaque correction est mémorisée pour ne pas refaire la même erreur."),
    ("ICY Ocean", "Web / 3D", "Perso", DOCS / "ICY-Ocean/agent-city/bridge",
     "La salle de contrôle d'Agent City : un monde 3D dans le navigateur où chaque agent est une île qui s'allume quand "
     "il travaille. Serveur Python, scène Three.js et app macOS en Swift."),
    ("Second cerveau", "IA / automatisation", "Perso", DOCS / "ICY-Ocean/agent-city/automations/cerveau",
     "Script Python qui génère automatiquement un coffre Obsidian : notes de projets, mémoire et journal."),
    ("ICY Notch", "App Mac", "Perso", DOCS / "ICY-Ocean/notch",
     "Petite app macOS en Swift qui s'affiche dans l'encoche de l'écran."),
    ("DJ Bureau", "IA / automatisation", "Perso", DOCS / "Codex/2026-10-05/cr",
     "Assistant pour mon activité de DJ : mails, factures, planning. Lecture seule sur Gmail, Agenda et Drive, "
     "validation avant chaque action."),
    ("Portfolio ICY", "Web / 3D", "Perso", DOCS / "ICY-Ocean/portfolio", "Site vitrine de mon activité de DJ."),
    ("Portfolio Atlanta", "Web / 3D", "Perso", DOCS / "ICY-Ocean/portfolio-atlanta",
     "Portfolio en anglais pour ma recherche d'emploi à Atlanta (juillet 2027)."),
    ("Refonte Azureva", "UX / UI", "École", DOCS / "MonDossier/azureva-destinations",
     "Cours d'ergonomie UX/UI, équipe de 4 : audit UX de la page Destinations et maquette HTML haute fidélité."),
    ("Draft Duel", "Jeu", "Perso", HOME / "Downloads", "Jeu de draft NBA + foot en une seule page HTML, avec bots et tournoi."),
    ("Glacimon Version Givre", "Jeu", "Perso", None, "Jeu de fan façon Pokémon, avec des créatures originales."),
]
LIENS = {"Glacimon Version Givre": "https://claude.ai/artifact/CKJJgrniWLMhEZEpxrifm8"}

# Captures des projets (dossier assets/projets) : (fichier, légende). La première sert de couverture.
IMAGES = {
    "Portfolio Data Streamlit": [("spotify-segments.jpg", "Les 4 segments de titres et leurs chiffres clés"),
                                 ("spotify-dashboard.jpg", "Le dashboard : playlists, featuring, genres"),
                                 ("spotify-recommendations.jpg", "Une stratégie marketing par segment")],
    "Agent City": [("agent-city-archipelago.jpg", "L'archipel des agents : un QG relié à dix îles spécialisées")],
    "ICY Ocean": [("icy-ocean-hud.jpg", "La salle de contrôle : l'équipage à gauche, les missions en bas"),
                  ("icy-ocean-islands.jpg", "Une île par agent, qui raconte sa fonction")],
    "Portfolio ICY": [("icy-dj-site.jpg", "Le site DJ : lettrage ICY sur un champ de particules de glace")],
    "Portfolio Atlanta": [("portfolio-atlanta.jpg", "Le portfolio en anglais pour Atlanta")],
    "Refonte Azureva": [("azureva-desktop.jpg", "La page Destinations refaite, version ordinateur"),
                        ("azureva-audit.jpg", "L'audit UX de la page d'origine")],
    "Draft Duel": [("draft-duel.jpg", "L'écran d'accueil du jeu : modes de jeu et thèmes")],
}
