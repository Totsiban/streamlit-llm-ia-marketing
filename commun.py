import datetime as dt
from pathlib import Path

import pandas as pd
import streamlit as st

IMAGES = Path(__file__).parent / "assets/projets"
# Dégradé glacier des graphiques (lisible sur fond sombre).
GLACIER = ["#12303D", "#2F9FC4", "#B8F1FB"]


def surtitre(texte):
    """Petit libellé en capitales au-dessus d'un titre, comme sur le portfolio Atlanta."""
    st.markdown(f'<p class="icy-surtitre">{texte}</p>', unsafe_allow_html=True)


def carte_projet(nom, categorie, cadre, description, images):
    """Carte d'un projet : capture de couverture, catégorie, nom, description."""
    with st.container(border=True):
        if images:
            st.image(str(IMAGES / images[0][0]), width="stretch")
        surtitre(f"{categorie} · {cadre}")
        st.markdown(f"**{nom}**")
        st.caption(description)


def moyenne_par(df, col, valeur):
    return (df.groupby(col)[valeur].agg(["mean", "size"]).round(1)
            .rename(columns={"mean": valeur, "size": "Titres"}).reset_index())


# Noms de colonnes acceptés pour chaque champ prospect (comparés en minuscules, sans espaces autour).
COLONNES_PROSPECT = {
    "name": ["name", "nom", "full name", "prénom nom"],
    "email": ["email", "e-mail", "mail", "courriel"],
    "phone": ["phone", "téléphone", "telephone", "tel", "tél", "mobile"],
    "linkedin": ["linkedin", "linkedin url", "url linkedin", "profil linkedin"],
}


def detecter_colonnes(colonnes):
    """Renvoie {champ: colonne du CSV} pour les champs trouvés."""
    normalisees = {str(c).strip().lower(): c for c in colonnes}
    return {champ: normalisees[nom] for champ, noms in COLONNES_PROSPECT.items()
            for nom in noms if nom in normalisees}


# --- Page Projets : lecture de mes dossiers de travail ---
from infos import PROJETS  # noqa: E402

LANGAGES = {".py": "Python", ".js": "JavaScript", ".ts": "TypeScript", ".html": "HTML", ".css": "CSS",
            ".swift": "Swift", ".sh": "Shell", ".md": "Markdown", ".json": "JSON", ".csv": "Données (CSV)"}
CODE = {".py", ".js", ".ts", ".html", ".css", ".swift", ".sh"}
IGNORES = {"node_modules", ".git", ".venv", "venv", "__pycache__", "dist"}

@st.cache_data(ttl=600, show_spinner="Lecture des dossiers…")
def scanner():
    # Un dossier imbriqué dans un autre projet (ex. bridge dans agent-city) n'est compté qu'une fois.
    dossiers = [d for *_, d, _ in PROJETS if d]
    lignes, erreurs = [], []
    for nom, _, _, dossier, _ in PROJETS:
        if dossier is None:
            continue
        sous_projets = [d for d in dossiers if d != dossier and dossier in d.parents]
        try:
            fichiers = [f for f in dossier.rglob("*") if f.is_file()] if nom != "Draft Duel" \
                else list(dossier.glob("Draft Duel*.html"))
        except PermissionError:
            fichiers = []
        if not fichiers:
            erreurs.append(f"{nom} : aucun fichier lisible (macOS bloque peut-être {dossier})")
        for f in fichiers:
            if IGNORES & set(f.parts) or f.name.startswith(".") or any(s in f.parents for s in sous_projets):
                continue
            ext = f.suffix.lower()
            stat = f.stat()
            nb_lignes = 0
            if ext in CODE and stat.st_size < 2_000_000:
                try:
                    nb_lignes = f.read_bytes().count(b"\n")
                except OSError:
                    pass
            lignes.append({"Projet": nom, "Fichier": str(f.relative_to(dossier)), "Langage": LANGAGES.get(ext, "Autre"),
                           "Lignes de code": nb_lignes, "Taille (Ko)": round(stat.st_size / 1024, 1),
                           "Modifié le": dt.datetime.fromtimestamp(stat.st_mtime)})
    return pd.DataFrame(lignes), erreurs

# En ligne (Streamlit Cloud), mes dossiers n'existent pas : on lit un instantané fait sur mon Mac
# par instantane_projets.py. shortcut: chiffres figés, relancer ce script avant chaque mise en ligne.
INSTANTANE = Path(__file__).parent / "data/projets_instantane.csv"


def charger_fichiers():
    """(fichiers, erreurs, date de l'instantané ou None si tout est lu en direct sur le disque).

    Un projet dont le dossier est absent (autre ordinateur, Streamlit Cloud) est complété par l'instantané.
    """
    fichiers, erreurs = scanner()
    if not INSTANTANE.exists():
        return fichiers, erreurs, None
    instantane = pd.read_csv(INSTANTANE, parse_dates=["Modifié le"])
    lus = set(fichiers["Projet"]) if not fichiers.empty else set()
    manquants = set(instantane["Projet"]) - lus
    if not manquants:
        return fichiers, erreurs, None
    fichiers = pd.concat([fichiers, instantane[instantane["Projet"].isin(manquants)]], ignore_index=True)
    erreurs = [e for e in erreurs if e.split(" : ")[0] not in manquants]
    return fichiers, erreurs, instantane["Modifié le"].max()  # dernier fichier touché = date de l'instantané
