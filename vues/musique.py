from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

from commun import GLACIER, moyenne_par

POPULARITE = "Popularité (0-100)"
MOIS = ["Janv.", "Févr.", "Mars", "Avr.", "Mai", "Juin", "Juil.", "Août", "Sept.", "Oct.", "Nov.", "Déc."]


@st.cache_data
def charger_musique():
    return pd.read_csv(Path(__file__).parent.parent / "data/musique_propre.csv")


st.title("📊 Dashboard Spotify : qu'est-ce qui rend un titre populaire ?")
st.caption("Étude de cas data marketing : quels leviers (playlists, featuring, genre, durée, date de sortie) "
           "sont liés à la popularité d'un titre.")

with st.expander("📘 À propos des données", expanded=True):
    st.markdown(
        "- **Source** : API officielle de Spotify, publiée par le projet open source "
        "[TidyTuesday](https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-01-21) (janvier 2020).\n"
        "- **Contenu** : 32 833 lignes = des titres placés dans des playlists Spotify de 6 genres. "
        "Après nettoyage par `preparer_musique.py` : **28 352 titres uniques** (une ligne par titre).\n"
        "- **Popularité** : note de 0 à 100 calculée par Spotify, surtout à partir du nombre d'écoutes **récentes**.\n"
        "- **Colonnes ajoutées par le script** : nombre de playlists du titre, featuring (« feat. », « ft. », « with » "
        "dans le titre) et remix (« remix » dans le titre).\n"
        "- **Limite** : ce sont des **liens**, pas des causes. Un titre n'est pas forcément populaire *parce qu'il* est "
        "dans beaucoup de playlists : il est peut-être dans beaucoup de playlists *parce qu'il* est populaire."
    )

mu = charger_musique()
genres = st.pills("Genre", ["Rap", "Pop", "R&B", "Latin", "EDM", "Rock"], selection_mode="multi")
annees = st.slider("Année de sortie", int(mu["Année de sortie"].min()), int(mu["Année de sortie"].max()), (2010, 2020))
mu = mu[mu["Genre"].isin(genres or mu["Genre"]) & mu["Année de sortie"].between(*annees)]

if mu.empty:
    st.info("Aucun titre avec ces filtres.")
    st.stop()

k1, k2, k3, k4 = st.columns(4)
k1.metric("Titres", f"{len(mu):,}".replace(",", " "))
k2.metric("Popularité moyenne", f"{mu[POPULARITE].mean():.0f} / 100")
k3.metric("Titres en featuring", f"{(mu['Featuring'] == 'Oui').mean():.0%}")
k4.metric("BPM moyen", f"{mu['BPM'].mean():.0f}", help="Battements par minute : le tempo du morceau")

# 1. Courbe : playlists
st.subheader("1. Le poids des playlists")
playlists = mu.assign(**{"Nb de playlists": mu["Nb de playlists"].clip(upper=4).astype(str).replace("4", "4 et +")})
pl = moyenne_par(playlists, "Nb de playlists", POPULARITE)
# type="category" : sinon Plotly lit « 1, 2, 3 » comme des nombres et ignore « 4 et + ».
st.plotly_chart(px.line(pl, x="Nb de playlists", y=POPULARITE, markers=True, hover_data=["Titres"],
                        range_y=[0, 100]).update_xaxes(type="category"), width="stretch")
fiable = pl.query("Titres >= 30")
if len(fiable) > 1:
    st.caption(f"**Comment lire** : chaque point est la popularité moyenne des titres présents dans 1, 2, 3 ou 4+ playlists. "
               f"Ici, on passe de **{fiable.iloc[0][POPULARITE]:.0f}** à **{fiable.iloc[-1][POPULARITE]:.0f}** sur 100. "
               f"En marketing musical, c'est le « playlisting » : se faire placer dans des playlists est un levier majeur.")

g, d = st.columns(2)

# 2. Boîtes : featuring et remix
with g:
    st.subheader("2. Featuring et remix")
    st.plotly_chart(px.box(mu, x="Featuring", y=POPULARITE, color="Remix", points=False,
                           category_orders={"Featuring": ["Non", "Oui"], "Remix": ["Non", "Oui"]}), width="stretch")
    ft = mu.groupby("Featuring")[POPULARITE].median()
    st.caption("**Comment lire** : chaque boîte montre comment la popularité se répartit. Le trait du milieu est la "
               "**médiane** (la moitié des titres sont au-dessus), la boîte contient la moitié centrale des titres. "
               + (f"Médiane avec featuring : **{ft['Oui']:.0f}**, sans : **{ft['Non']:.0f}**."
                  if {"Oui", "Non"} <= set(ft.index) else ""))

# 3. Treemap : genres et sous-genres
with d:
    st.subheader("3. Genres et sous-genres")
    arbre = mu.groupby(["Genre", "Sous-genre"]).agg(Titres=(POPULARITE, "size"), Popularité=(POPULARITE, "mean")).reset_index()
    st.plotly_chart(px.treemap(arbre, path=["Genre", "Sous-genre"], values="Titres", color="Popularité",
                               color_continuous_scale=GLACIER, hover_data={"Popularité": ":.0f"})
                    .update_traces(root_color="white"), width="stretch")
    st.caption("**Comment lire** : la **taille** d'un rectangle = le nombre de titres, la **couleur** = la popularité "
               "moyenne (plus c'est clair, plus c'est populaire). Clique sur un genre pour zoomer sur ses sous-genres.")

g, d = st.columns(2)

# 4. Violons : tempo par genre
with g:
    st.subheader("4. Le tempo de chaque genre")
    st.plotly_chart(px.violin(mu[mu["BPM"] > 0], x="Genre", y="BPM", color="Genre", box=True), width="stretch")
    st.caption("**Comment lire** : plus le « violon » est large à une hauteur, plus il y a de titres à ce tempo. "
               "Utile pour un DJ : on voit dans quelles plages de BPM chaque genre se mixe.")

# 5. Polaire : calendrier des sorties
with d:
    st.subheader("5. Quand les titres sortent-ils ?")
    sorties = mu.dropna(subset=["Mois de sortie"]).groupby("Mois de sortie").size().reindex(range(1, 13), fill_value=0)
    cal = pd.DataFrame({"Mois": MOIS, "Titres sortis": sorties.values})
    st.plotly_chart(px.bar_polar(cal, r="Titres sortis", theta="Mois", color="Titres sortis",
                                 color_continuous_scale=GLACIER), width="stretch")
    top = cal.loc[cal["Titres sortis"].idxmax()]
    st.caption(f"**Comment lire** : un calendrier en cercle, chaque part est un mois, plus elle est longue plus il y a "
               f"eu de sorties. Le mois le plus chargé est **{top['Mois']}**. "
               "(Ces mois portent sur la date de sortie de l'album ; certains titres n'ont qu'une année et sont exclus.)")

# 6. Carte de chaleur : durée et popularité
st.subheader("6. Durée du titre et popularité")
st.plotly_chart(px.density_heatmap(mu, x="Durée (min)", y=POPULARITE, nbinsx=30, nbinsy=20, range_x=[1.5, 6.5],
                                   color_continuous_scale=GLACIER).update_coloraxes(colorbar_title="Titres"),
                width="stretch")
st.caption("**Comment lire** : chaque case compte les titres qui ont cette durée et cette popularité ; plus la case est "
           f"claire, plus il y en a. La plupart des titres durent entre 2,5 et 4 minutes (médiane : "
           f"**{mu['Durée (min)'].median():.1f} min**). Avec le streaming, les morceaux courts sont la norme. "
           f"La bande du bas, ce sont les titres à 0 de popularité (**{(mu[POPULARITE] == 0).mean():.0%}** des titres) : "
           "Spotify ne les écoute presque plus.")

# 7. Aire : popularité selon l'année de sortie
st.subheader("7. Les titres récents sont-ils favorisés ?")
par_an = moyenne_par(mu, "Année de sortie", POPULARITE)
st.plotly_chart(px.area(par_an, x="Année de sortie", y=POPULARITE, hover_data=["Titres"]), width="stretch")
st.caption("**Comment lire** : popularité moyenne des titres selon leur année de sortie (change la période avec le "
           "curseur en haut). Attention : Spotify calcule la popularité sur les écoutes récentes, donc les vieux titres "
           "sont désavantagés, sauf les classiques encore très écoutés.")

st.subheader("Top 10 des titres les plus populaires")
st.dataframe(mu.nlargest(10, POPULARITE)[["Titre", "Artiste", "Genre", POPULARITE, "Nb de playlists",
                                          "Featuring", "Année de sortie", "BPM"]],
             hide_index=True, width="stretch",
             column_config={POPULARITE: st.column_config.ProgressColumn(min_value=0, max_value=100, format="%d"),
                            "Année de sortie": st.column_config.NumberColumn(format="%d")})
with st.expander("Voir toutes les données nettoyées"):
    st.dataframe(mu, hide_index=True, width="stretch")
    st.download_button("Télécharger (CSV)", mu.to_csv(index=False).encode("utf-8"),
                       "musique_filtre.csv", "text/csv", icon="⬇️")
