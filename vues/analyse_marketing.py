import plotly.express as px
import streamlit as st

from analyse import MIN_TITRES, POP, REGLE_SEGMENTS, SEGMENTS, conclusions, donnees, profil_segments, taux_hits
from commun import GLACIER

COULEURS = {"Hits": "#6FE3F7", "Titres solides": "#2F9FC4", "Niche": "#1C5E7A", "Inactifs": "#5B6B75"}

st.title("📈 Analyse marketing : les segments de titres")
st.caption("Segmentation des 28 352 titres Spotify selon leur popularité, puis comparaison du comportement de "
           f"chaque segment avec les variables réellement présentes dans le dataset. Règle : {REGLE_SEGMENTS}.")

df = donnees()
genres = st.pills("Filtrer par genre", ["Rap", "Pop", "R&B", "Latin", "EDM", "Rock"], selection_mode="multi")
if genres:
    df = df[df["Genre"].isin(genres)]
profil = profil_segments(df)

# KPI : taille de chaque segment
for colonne, segment in zip(st.columns(len(SEGMENTS)), SEGMENTS):
    if segment in profil.index:
        colonne.metric(segment, f"{profil.loc[segment, 'Part (%)']} %",
                       help=f"{int(profil.loc[segment, 'Titres'])} titres · popularité moyenne "
                            f"{int(profil.loc[segment, 'Popularité moy.'])}")

st.subheader("1. Qui sont les hits ? Profil de chaque segment")
st.dataframe(profil, width="stretch", column_config={
    "Part (%)": st.column_config.ProgressColumn(min_value=0, max_value=100, format="%.1f %%"),
    "Année médiane": st.column_config.NumberColumn(format="%d")})
st.caption("**Comment lire** : chaque ligne décrit un segment. Compare les colonnes Playlists, Featuring et Remix "
           "entre les Hits et les autres : ce sont elles qui changent le plus. BPM et dansabilité bougent à peine.")

g, d = st.columns(2)
with g:
    st.subheader("2. Leviers par segment")
    leviers = profil[["Playlists moy.", "Featuring (%)", "Remix (%)"]].reset_index().melt(
        id_vars="Segment", var_name="Indicateur", value_name="Valeur")
    st.plotly_chart(px.bar(leviers, x="Indicateur", y="Valeur", color="Segment", barmode="group",
                           color_discrete_map=COULEURS, facet_col="Indicateur", category_orders={"Segment": SEGMENTS})
                    .update_xaxes(matches=None, showticklabels=False).update_yaxes(matches=None, showticklabels=True)
                    .for_each_annotation(lambda a: a.update(text=a.text.split("=")[-1])), width="stretch")
    st.caption("**Comment lire** : un groupe de barres par indicateur, une couleur par segment. "
               "Les hits ont plus de playlists et de featurings, et moins de remix.")

with d:
    st.subheader("3. Quel genre produit le plus de hits ?")
    composition = (df.groupby(["Genre", "Segment"]).size().reset_index(name="Titres"))
    st.plotly_chart(px.histogram(composition, x="Genre", y="Titres", color="Segment", barnorm="percent",
                                 color_discrete_map=COULEURS, category_orders={"Segment": SEGMENTS})
                    .update_layout(yaxis_title="Part des titres du genre (%)"), width="stretch")
    st.caption("**Comment lire** : chaque barre fait 100 % des titres d'un genre, découpée par segment. "
               "Plus la partie la plus claire (Hits) est grande, plus le genre est porteur.")

st.subheader("4. Opportunités : les sous-genres qui produisent le plus de hits")
sous = taux_hits(df, "Sous-genre")
if sous.empty:
    st.info(f"Pas assez de titres pour comparer les sous-genres (minimum {MIN_TITRES} par sous-genre).")
else:
    st.plotly_chart(px.scatter(sous, x="Titres", y="Taux de hits (%)", size="Hits", text="Sous-genre",
                               color="Taux de hits (%)", color_continuous_scale=GLACIER)
                    .update_traces(textposition="top center"), width="stretch")
    st.caption("**Comment lire** : chaque bulle est un sous-genre (au moins "
               f"{MIN_TITRES} titres). Plus elle est haute, plus la part de hits est forte ; sa taille = nombre de hits. "
               "En haut : les sous-genres où un titre a le plus de chances de percer.")

st.subheader("5. Ancienneté et popularité")
st.plotly_chart(px.box(df, x="Segment", y="Année de sortie", color="Segment", color_discrete_map=COULEURS,
                       category_orders={"Segment": SEGMENTS}, points=False), width="stretch")
st.caption("**Comment lire** : la boîte montre les années de sortie de la moitié centrale des titres de chaque "
           "segment. Les inactifs sont nettement plus anciens.")

st.subheader("🔎 Conclusions")
for phrase in conclusions(df):
    st.markdown(f"- {phrase}")
st.caption("Ce sont des corrélations observées en janvier 2020, pas des causes prouvées.")
st.page_link("vues/recommandations.py", label="Voir les stratégies marketing recommandées", icon="🎯")
