"""Analyse marketing du dataset Spotify : segmentation, conclusions, stratégies.

Utilisé par les pages Analyse et Recommandations et par le chatbot : les chiffres sont
calculés une seule fois ici, à partir de data/musique_propre.csv. Rien n'est écrit à la main.
"""
from functools import lru_cache
from pathlib import Path

import pandas as pd

POP = "Popularité (0-100)"
SEGMENTS = ["Hits", "Titres solides", "Niche", "Inactifs"]
REGLE_SEGMENTS = "Hits : popularité 70 et plus · Titres solides : 40 à 69 · Niche : 1 à 39 · Inactifs : 0"
MIN_TITRES = 100  # en dessous, un groupe est trop petit pour conclure


@lru_cache
def donnees():
    df = pd.read_csv(Path(__file__).parent / "data/musique_propre.csv")
    df["Segment"] = pd.cut(df[POP], [-1, 0, 39, 69, 100], labels=SEGMENTS[::-1]).astype(str)
    return df


def _part(serie, valeur="Oui"):
    return round((serie == valeur).mean() * 100, 1)


def profil_segments(df):
    """Une ligne par segment : taille et comportement moyen des titres."""
    g = df.groupby("Segment")
    profil = pd.DataFrame({
        "Titres": g.size(),
        "Part (%)": (g.size() / len(df) * 100).round(1),
        "Popularité moy.": g[POP].mean().round(0),
        "Playlists moy.": g["Nb de playlists"].mean().round(2),
        "Featuring (%)": g["Featuring"].apply(_part),
        "Remix (%)": g["Remix"].apply(_part),
        "Genre principal": g["Genre"].agg(lambda s: s.mode().iloc[0]),
        "Durée médiane (min)": g["Durée (min)"].median(),
        "BPM moyen": g["BPM"].mean().round(0),
        "Dansabilité moy.": g["Dansabilité"].mean().round(2),
        "Année médiane": g["Année de sortie"].median().round(0),
    })
    return profil.reindex([s for s in SEGMENTS if s in profil.index])


def taux_hits(df, colonne):
    """Part de hits par genre ou sous-genre (groupes d'au moins MIN_TITRES titres)."""
    t = df.groupby(colonne).agg(Titres=(POP, "size"), Hits=("Segment", lambda s: (s == "Hits").sum()))
    t["Taux de hits (%)"] = (t["Hits"] / t["Titres"] * 100).round(1)
    return t[t["Titres"] >= MIN_TITRES].sort_values("Taux de hits (%)", ascending=False).reset_index()


def conclusions(df):
    """Les constats clés, en phrases, avec les chiffres du dataset."""
    p = profil_segments(df)
    genres = taux_hits(df, "Genre")
    sous = taux_hits(df, "Sous-genre")
    h, n, i = p.loc["Hits"], p.loc["Niche"], p.loc["Inactifs"]
    return [
        f"Seuls **{h['Part (%)']} %** des titres sont des hits ; **{p.loc['Titres solides', 'Part (%)']} %** sont des "
        f"titres solides, le plus gros segment, et **{i['Part (%)']} %** ne sont plus écoutés (popularité 0).",
        f"Les hits sont présents dans **{h['Playlists moy.']} playlists** en moyenne, contre **{n['Playlists moy.']}** "
        "pour les titres de niche : la présence en playlists est le facteur le plus lié à la popularité.",
        f"**{h['Featuring (%)']} %** des hits sont des featurings, contre **{n['Featuring (%)']} %** des titres de niche.",
        f"Les remix sont plus fréquents chez les inactifs (**{i['Remix (%)']} %**) que chez les hits "
        f"(**{h['Remix (%)']} %**) : le remix n'est pas un levier de popularité dans ces données.",
        f"Le genre compte : **{genres.iloc[0]['Genre']}** a le meilleur taux de hits (**{genres.iloc[0]['Taux de hits (%)']} %**), "
        f"**{genres.iloc[-1]['Genre']}** le plus faible (**{genres.iloc[-1]['Taux de hits (%)']} %**). Sous-genre le plus "
        f"porteur : **{sous.iloc[0]['Sous-genre']}** ({sous.iloc[0]['Taux de hits (%)']} % de hits).",
        f"Les inactifs sont plus anciens (année médiane **{int(i['Année médiane'])}** contre **{int(h['Année médiane'])}** "
        f"pour les hits) et un peu plus longs (**{i['Durée médiane (min)']} min** contre **{h['Durée médiane (min)']} min**).",
        f"Le tempo (**{int(h['BPM moyen'])}** BPM pour les hits, **{int(n['BPM moyen'])}** pour la niche) et la dansabilité "
        "sont presque identiques d'un segment à l'autre : ce ne sont pas des leviers marketing.",
    ]


def strategies(df):
    """Une stratégie par segment, justifiée par les chiffres du segment."""
    p = profil_segments(df)
    genres = taux_hits(df, "Genre")
    sous = taux_hits(df, "Sous-genre")
    h, s, n, i = (p.loc[x] for x in SEGMENTS)
    par_pl = df.groupby(df["Nb de playlists"].clip(upper=4))[POP].mean()
    feat = df.groupby("Featuring")[POP].mean()
    faible = genres.iloc[-1]
    return [
        {"segment": "Hits", "objectif": "Capitaliser et durer",
         "constat": f"{h['Part (%)']} % des titres ; {h['Playlists moy.']} playlists en moyenne ; "
                    f"{h['Featuring (%)']} % de featurings ; seulement {h['Remix (%)']} % de remix.",
         "actions": ["Garder ces titres dans plusieurs playlists de genres différents : c'est leur point commun le plus net.",
                     "S'en servir comme porte d'entrée : featurings avec des artistes du segment « Titres solides ».",
                     "Ne pas compter sur le remix pour les relancer : il est rare chez les hits."]},
        {"segment": "Titres solides", "objectif": "Faire passer les meilleurs en hits",
         "constat": f"Le plus gros segment ({s['Part (%)']} %) ; seulement {s['Playlists moy.']} playlists en moyenne. "
                    f"Popularité moyenne : {par_pl[1]:.0f} avec 1 playlist, {par_pl[4]:.0f} avec 4 ou plus.",
         "actions": ["Priorité au placement en playlists (pitch aux curateurs, playlists éditoriales) : "
                     "c'est l'écart le plus fort entre ce segment et les hits.",
                     f"Multiplier les featurings : {feat['Oui']:.0f} de popularité moyenne avec featuring, "
                     f"{feat['Non']:.0f} sans."]},
        {"segment": "Niche", "objectif": "Cibler plutôt que viser la masse",
         "constat": f"{n['Part (%)']} % des titres ; genre principal : {n['Genre principal']} ; "
                    f"{faible['Genre']} n'a que {faible['Taux de hits (%)']} % de hits.",
         "actions": [f"Pour le {faible['Genre']}, viser la communauté (playlists spécialisées) plutôt que les gros volumes.",
                     f"Tester des featurings avec les genres les plus porteurs ({genres.iloc[0]['Genre']}, "
                     f"sous-genre {sous.iloc[0]['Sous-genre']}) pour toucher un public plus large."]},
        {"segment": "Inactifs", "objectif": "Réactiver le catalogue",
         "constat": f"{i['Part (%)']} % des titres ; année médiane {int(i['Année médiane'])} ; "
                    f"{i['Remix (%)']} % de remix ; durée médiane {i['Durée médiane (min)']} min.",
         "actions": ["Les replacer dans des playlists thématiques (rétro, « années 2010 ») : ils n'en ont presque pas "
                     f"({i['Playlists moy.']} en moyenne).",
                     "Mettre en avant la version originale plutôt que les remix.",
                     "Tester des versions plus courtes : les inactifs sont un peu plus longs que les hits."]},
    ]


if __name__ == "__main__":
    # Auto-vérification : python analyse.py — les phrases des stratégies supposent ces sens de variation.
    df = donnees()
    p = profil_segments(df)
    assert list(p.index) == SEGMENTS and p["Titres"].sum() == len(df)
    assert p.loc["Hits", "Playlists moy."] > p.loc["Niche", "Playlists moy."]
    assert p.loc["Hits", "Featuring (%)"] > p.loc["Niche", "Featuring (%)"]
    assert p.loc["Inactifs", "Remix (%)"] > p.loc["Hits", "Remix (%)"]
    assert p.loc["Inactifs", "Année médiane"] < p.loc["Hits", "Année médiane"]
    assert p.loc["Inactifs", "Durée médiane (min)"] > p.loc["Hits", "Durée médiane (min)"]
    assert p.loc["Titres solides", "Part (%)"] == p["Part (%)"].max()
    assert abs(p.loc["Hits", "BPM moyen"] - p.loc["Niche", "BPM moyen"]) <= 5
    print(p.to_string())
    print(*conclusions(df), sep="\n")
    print(len(strategies(df)), "stratégies OK")
