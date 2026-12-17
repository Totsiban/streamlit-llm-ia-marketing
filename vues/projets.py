import datetime as dt

import pandas as pd
import plotly.express as px
import streamlit as st

from commun import IMAGES, carte_projet, charger_fichiers
from infos import IMAGES as CAPTURES, LIENS, PROJETS


fichiers, erreurs, date_instantane = charger_fichiers()
if date_instantane:
    st.info(f"Hors de mon ordinateur, les chiffres de mes dossiers sont ceux du {date_instantane:%d/%m/%Y}.", icon="🧊")
infos = pd.DataFrame([(n, c, cadre) for n, c, cadre, *_ in PROJETS], columns=["Projet", "Catégorie", "Cadre"])

# --- Barre latérale : filtres ---
with st.sidebar:
    st.header("Filtres")
    categories = st.multiselect("Catégorie", sorted(infos["Catégorie"].unique()))
    cadre = st.segmented_control("Cadre", ["Perso", "École"], selection_mode="multi")
    if st.button("Rafraîchir les données", icon="🔄"):
        st.cache_data.clear()
        st.rerun()
    for e in erreurs:
        st.warning(e)

choisis = infos[infos["Catégorie"].isin(categories or infos["Catégorie"]) & infos["Cadre"].isin(cadre or infos["Cadre"])]
f = fichiers[fichiers["Projet"].isin(choisis["Projet"])] if not fichiers.empty else fichiers

par_projet = choisis.merge(
    f.groupby("Projet").agg(**{"Fichiers": ("Fichier", "count"), "Lignes de code": ("Lignes de code", "sum"),
                               "Dernière modif": ("Modifié le", "max")}).reset_index(),
    on="Projet", how="left").fillna({"Fichiers": 0, "Lignes de code": 0})

st.title("🧊 Mes projets")
st.caption("Mes projets en images, puis en chiffres calculés en direct à partir de mes dossiers de travail "
           "(fichiers, lignes de code, dates de modification).")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Projets", len(choisis))
c2.metric("Fichiers", f"{len(f):,}".replace(",", " "))
c3.metric("Lignes de code", f"{int(f['Lignes de code'].sum()):,}".replace(",", " ") if not f.empty else 0)
recents = (f.groupby("Projet")["Modifié le"].max() > dt.datetime.now() - dt.timedelta(days=30)).sum() if not f.empty else 0
c4.metric("Actifs ce mois-ci", int(recents), help="Projets avec au moins un fichier modifié dans les 30 derniers jours")

galerie, vue, activite, detail, donnees = st.tabs(["🖼️ Galerie", "📊 Vue d'ensemble", "📅 Activité", "🔎 Un projet",
                                                  "🗂️ Données"])

with galerie:
    # Projets avec capture d'abord, trois par ligne.
    ordre = sorted(choisis.itertuples(index=False), key=lambda p: p.Projet not in CAPTURES)
    colonnes = st.columns(3)
    for i, p in enumerate(ordre):
        description = next(x[4] for x in PROJETS if x[0] == p.Projet)
        with colonnes[i % 3]:
            carte_projet(p.Projet, p.Catégorie, p.Cadre, description, CAPTURES.get(p.Projet))

with vue:
    g, d = st.columns(2)
    g.plotly_chart(px.bar(par_projet.sort_values("Lignes de code"), x="Lignes de code", y="Projet",
                          color="Catégorie", orientation="h", title="Lignes de code par projet"), width="stretch")
    if not f.empty:
        d.plotly_chart(px.pie(f[f["Lignes de code"] > 0], names="Langage", values="Lignes de code",
                              hole=0.5, title="Langages utilisés"), width="stretch")
    st.plotly_chart(px.sunburst(par_projet[par_projet["Fichiers"] > 0], path=["Catégorie", "Projet"], values="Fichiers",
                                title="Fichiers par catégorie et projet"), width="stretch")

with activite:
    if f.empty:
        st.info("Aucun fichier à afficher.")
    else:
        mois = f.assign(Mois=f["Modifié le"].dt.to_period("M").dt.to_timestamp()).groupby(["Mois", "Projet"]).size().reset_index(name="Fichiers modifiés")
        st.plotly_chart(px.bar(mois, x="Mois", y="Fichiers modifiés", color="Projet",
                               title="Fichiers modifiés par mois"), width="stretch")
        st.subheader("Derniers fichiers touchés")
        st.dataframe(f.sort_values("Modifié le", ascending=False).head(15)[["Modifié le", "Projet", "Fichier"]],
                     hide_index=True, width="stretch",
                     column_config={"Modifié le": st.column_config.DatetimeColumn(format="DD/MM/YYYY HH:mm")})

with detail:
    nom = st.selectbox("Choisis un projet", choisis["Projet"])
    if nom:
        p = next(x for x in PROJETS if x[0] == nom)
        fp = f[f["Projet"] == nom]
        st.write(p[4])
        for fichier, legende in CAPTURES.get(nom, []):
            st.image(str(IMAGES / fichier), caption=legende, width="stretch")
        a, b, c = st.columns(3)
        a.metric("Fichiers", len(fp))
        b.metric("Lignes de code", int(fp["Lignes de code"].sum()))
        c.metric("Dernière modif", fp["Modifié le"].max().strftime("%d/%m/%Y") if not fp.empty else "—")
        if nom in LIENS:
            st.link_button("Ouvrir le projet", LIENS[nom], icon="🔗")
        if not fp.empty:
            st.subheader("Plus gros fichiers de code")
            st.dataframe(fp.nlargest(10, "Lignes de code")[["Fichier", "Langage", "Lignes de code"]], hide_index=True,
                         width="stretch",
                         column_config={"Lignes de code": st.column_config.ProgressColumn(
                             min_value=0, max_value=int(fp["Lignes de code"].max() or 1), format="%d")})

with donnees:
    st.dataframe(par_projet, hide_index=True, width="stretch", column_config={
        "Dernière modif": st.column_config.DatetimeColumn(format="DD/MM/YYYY"),
        "Lignes de code": st.column_config.NumberColumn(format="%d"),
        "Fichiers": st.column_config.NumberColumn(format="%d")})
    st.download_button("Télécharger le tableau (CSV)", par_projet.to_csv(index=False).encode("utf-8"),
                       "mes_projets.csv", "text/csv", icon="⬇️")
