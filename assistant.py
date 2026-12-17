"""Assistant du portfolio sans IA ni clé API.

Il compare les mots de la question à des fiches construites depuis infos.py
et renvoie la fiche qui correspond le mieux. Il ne peut donc rien inventer.
"""
import re
import unicodedata

import analyse
import infos

MOTS_VIDES = {"quelle", "quelles", "quel", "quels", "est", "sont", "ses", "son", "sa", "les", "des", "une", "dans",
              "pour", "avec", "qui", "que", "quoi", "comment", "fait", "faire", "il", "elle", "thomas", "ibanez",
              "what", "his", "the", "does", "is", "are", "and", "about", "tell", "me"}


def mots(texte):
    """Mots en minuscules, sans accents ni pluriel simple : « Compétences » -> « competence »."""
    texte = unicodedata.normalize("NFD", texte.lower())
    texte = "".join(c for c in texte if unicodedata.category(c) != "Mn")
    return {m.rstrip("s") if len(m) > 3 else m for m in re.findall(r"[a-z0-9]+", texte)} - MOTS_VIDES


def _fiche(titre, cles, reponse):
    return {"titre": titre, "cles": mots(" ".join(cles)), "texte": mots(reponse), "reponse": reponse}


def _liste(lignes):
    return "\n".join(f"- {ligne}" for ligne in lignes)


def construire_fiches():
    fiches = [
        _fiche("Présentation", ["présente", "présentation", "profil", "résumé", "who", "presentation", "toi", "lui"],
               f"**{infos.NOM}** — {infos.ACCROCHE}\n\n{infos.A_PROPOS}"),
        _fiche("Formation", ["formation", "études", "école", "diplôme", "bachelor", "licence", "efrei", "prépa", "bac",
                             "education", "study", "degree", "school", "étudie", "étudiant"],
               "**Formation**\n" + _liste(f"{d} — {e} ({p})" for d, e, p in infos.FORMATION)
               + f"\n\nDiplôme prévu : {infos.DIPLOME}."),
        _fiche("Expériences", ["expérience", "stage", "travail", "job", "emploi", "alternance", "entreprise", "poste",
                               "sma", "btp", "vision", "boost", "society", "work", "internship", "apprenti"],
               "**Expériences**\n" + _liste(f"**{p}**, {e} ({per}) : {d}" for p, e, per, d in infos.EXPERIENCES)),
        _fiche("Compétences", ["compétence", "outil", "logiciel", "skill", "tool", "maîtrise", "technologie",
                               "programmation", "code", "data", "marketing"]
               + [o for outils in infos.COMPETENCES.values() for o in outils],
               "**Compétences**\n" + _liste(f"**{c}** : {', '.join(o)}" for c, o in infos.COMPETENCES.items())),
        _fiche("Langues", ["langue", "anglais", "espagnol", "français", "parle", "language", "english", "spanish"],
               f"**Langues** : {infos.LANGUES}."),
        _fiche("Objectif", ["objectif", "atlanta", "usa", "états", "unis", "amérique", "disponible", "disponibilité",
                            "2027", "juillet", "recherche", "avenir", "embauche", "recrutement", "goal", "available",
                            "hire", "hiring"],
               f"**Objectif** : {infos.OBJECTIF}\n\nDiplôme prévu : {infos.DIPLOME}. Basé à {infos.VILLE}."),
        _fiche("Contact", ["contact", "contacter", "mail", "email", "joindre", "écrire", "reach"],
               f"**Contact** : {infos.EMAIL}"),
        _fiche("DJ", ["dj", "icy", "mix", "soirée", "freelance", "musicien"],
               "En plus de ses études, Thomas a une petite activité de **DJ freelance à Paris (ICY)**. "
               "Elle a servi de premier terrain d'essai à ses agents IA (voir le projet DJ Bureau)."),
        _fiche("Projets", ["projet", "réalisation", "réalisé", "portfolio", "project", "créé", "construit"],
               "**Projets**\n" + _liste(f"**{n}** ({c}, {cadre})" for n, c, cadre, _, _ in infos.PROJETS)
               + "\n\nDemande-moi le détail d'un projet, par exemple « C'est quoi Agent City ? »."),
        _fiche("Travaux d'école", ["cours", "travaux", "devoir", "scolaire", "burgouzz", "machine", "learning",
                                   "deepseek", "veille", "classe"],
               "**Travaux d'école**\n" + _liste(f"**{t['Projet']}** ({t['Année']}) : {t['Contenu']}"
                                                for t in infos.TRAVAUX_ECOLE)),
        _fiche("Étude Spotify", ["spotify", "étude", "cas", "dataset", "données", "musique", "source", "tidytuesday"],
               "**Étude de cas : marketing musical sur Spotify**\n\n28 352 titres Spotify (données TidyTuesday issues "
               "de l'API Spotify, janvier 2020), nettoyés en Python avec pandas, puis analysés dans cette application "
               "Streamlit : dashboard et KPI, analyse marketing (segmentation), recommandations. "
               "Demande-moi les conclusions ou les stratégies recommandées."),
        _fiche("Dashboard", ["dashboard", "kpi", "graphique", "indicateur", "tableau", "bord", "filtre", "application",
                             "page", "visualisation"],
               "**Le dashboard** (page « Dashboard et KPI ») montre 4 indicateurs (titres, popularité moyenne, part de "
               "featurings, BPM moyen) et 7 graphiques : poids des playlists, featuring et remix, genres et "
               "sous-genres, tempo par genre, calendrier des sorties, durée et popularité, popularité selon l'année. "
               "Filtres : genre et année de sortie. Chaque graphique a une explication « Comment lire »."),
        _fiche("Conclusions de l'analyse", ["conclusion", "résultat", "analyse", "marketing", "segment", "segmentation",
                                            "hit", "enseignement", "principal", "insight", "finding", "trouvé"],
               f"**Principales conclusions de l'analyse marketing** ({analyse.REGLE_SEGMENTS})\n\n"
               + _liste(analyse.conclusions(analyse.donnees()))),
        _fiche("Stratégies recommandées", ["stratégie", "recommandation", "recommandé", "conseil", "action",
                                           "préconisation", "marketing", "plan", "strategy", "recommend"],
               "**Stratégies marketing recommandées** (une par segment)\n"
               + _liste(f"**{s['segment']} — {s['objectif']}** : {s['actions'][0]}"
                        for s in analyse.strategies(analyse.donnees()))
               + "\n\nLe détail et les chiffres sont sur la page « Recommandations »."),
    ]
    # Une fiche par projet : le nom du projet compte comme mot-clé.
    for nom, cat, cadre, _, desc in infos.PROJETS:
        fiches.append(_fiche(nom, [nom], f"**{nom}** ({cat}, {cadre})\n\n{desc}"))
    return fiches


FICHES = construire_fiches()
SEUIL = 3


def repondre(question):
    """Renvoie (réponse, titre de la fiche) ; titre = None si rien ne correspond."""
    q = mots(question)
    # Un mot-clé vaut 3 points, un mot du texte de la fiche vaut 1 point.
    scores = [(3 * len(q & f["cles"]) + len(q & f["texte"]), i) for i, f in enumerate(FICHES)]
    score, i = max(scores, key=lambda s: (s[0], -s[1]))  # égalité : la fiche générale (placée avant) gagne
    if score < SEUIL:
        projets = {nom for nom, *_ in infos.PROJETS}
        sujets = ", ".join(f["titre"] for f in FICHES if f["titre"] not in projets)
        return (f"Je n'ai pas trouvé cette information dans le portfolio. Je peux parler de : {sujets}, "
                f"ou d'un projet en particulier. Pour le reste, écris à Thomas : {infos.EMAIL}"), None
    return FICHES[i]["reponse"], FICHES[i]["titre"]


if __name__ == "__main__":
    # Auto-vérification : python assistant.py
    attendus = {
        "Quelle est sa formation ?": "Formation",
        "Où a-t-il fait ses stages ?": "Expériences",
        "Quels outils data maîtrise-t-il ?": "Compétences",
        "Est-ce qu'il sait utiliser Power BI ?": "Compétences",
        "Parle-t-il anglais ?": "Langues",
        "Est-il disponible à Atlanta ?": "Objectif",
        "Comment le contacter ?": "Contact",
        "C'est quoi Agent City ?": "Agent City",
        "Explique-moi ICY Ocean": "ICY Ocean",
        "Quels projets a-t-il réalisés ?": "Projets",
        "What are his skills?": "Compétences",
        "Parle-moi de l'étude Spotify": "Étude Spotify",
        # Exemples donnés dans les consignes du TP
        "Quelles sont les compétences Python de cette personne ?": "Compétences",
        "Quels projets Data a-t-elle réalisés ?": "Projets",
        "Quelles sont les principales conclusions de l'analyse marketing ?": "Conclusions de l'analyse",
        "Quelles stratégies marketing sont recommandées ?": "Stratégies recommandées",
        "Que montre le dashboard ?": "Dashboard",
        "Il est DJ ?": "DJ",
        "C'est quoi DJ Bureau ?": "DJ Bureau",
        "Raconte la refonte Azureva": "Refonte Azureva",
        "Présente-toi": "Présentation",
        "Quelle est la capitale du Pérou ?": None,
    }
    for question, titre in attendus.items():
        obtenu = repondre(question)[1]
        assert obtenu == titre, f"{question!r} -> {obtenu!r}, attendu {titre!r}"
    print(f"{len(attendus)} questions OK")
