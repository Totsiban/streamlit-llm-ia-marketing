"""Nettoie le jeu de données Spotify (TidyTuesday) pour l'onglet marketing musique.

~32 800 lignes = titres placés dans des playlists Spotify, collectés via l'API Spotify (paquet spotifyr), janvier 2020.
Source : https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-01-21
Lancer : python preparer_musique.py  ->  écrit data/musique_propre.csv
"""
from pathlib import Path

import pandas as pd

ICI = Path(__file__).parent
BRUT = ICI / "data/brut/spotify_songs.csv"
PROPRE = ICI / "data/musique_propre.csv"

GENRES = {"edm": "EDM", "rap": "Rap", "pop": "Pop", "r&b": "R&B", "latin": "Latin", "rock": "Rock"}


def preparer(brut: pd.DataFrame) -> pd.DataFrame:
    brut = brut.dropna(subset=["track_name", "track_artist"])
    # Un même titre apparaît une fois par playlist : on garde une ligne par titre et on compte ses playlists.
    playlists = brut.groupby("track_id")["playlist_id"].nunique()
    titres = brut.drop_duplicates("track_id").set_index("track_id")
    nom = titres["track_name"].str.lower()
    date = titres["track_album_release_date"]
    df = pd.DataFrame({
        "Titre": titres["track_name"],
        "Artiste": titres["track_artist"],
        "Popularité (0-100)": titres["track_popularity"],
        "Genre": titres["playlist_genre"].map(GENRES),
        "Sous-genre": titres["playlist_subgenre"],
        "Année de sortie": date.str[:4].astype(int),
        # Certaines dates n'ont que l'année : le mois reste vide pour celles-là.
        "Mois de sortie": pd.to_numeric(date.str[5:7], errors="coerce").astype("Int64"),
        "Nb de playlists": playlists,
        "Featuring": nom.str.contains(r"feat\.|\(with |ft\.", regex=True).map({True: "Oui", False: "Non"}),
        "Remix": nom.str.contains("remix").map({True: "Oui", False: "Non"}),
        "Durée (min)": (titres["duration_ms"] / 60000).round(1),
        "BPM": titres["tempo"].round(0).astype(int),
        "Dansabilité": titres["danceability"],
    }).reset_index(drop=True)
    manquants = df.drop(columns="Mois de sortie").columns[df.drop(columns="Mois de sortie").isna().any()].tolist()
    assert not manquants, f"Valeurs non reconnues dans : {manquants}"
    return df


if __name__ == "__main__":
    brut = pd.read_csv(BRUT)
    df = preparer(brut)
    assert len(df) == brut.dropna(subset=["track_name"])["track_id"].nunique()
    assert df["Nb de playlists"].min() >= 1
    df.to_csv(PROPRE, index=False)
    print(f"{len(brut)} lignes brutes -> {len(df)} titres uniques écrits dans {PROPRE.name}")
