import streamlit as st

from analyse import donnees, strategies, taux_hits

st.title("🎯 Recommandations marketing")
st.caption("Une stratégie par segment de titres. Chaque recommandation part d'un constat chiffré tiré du dataset "
           "(page Analyse marketing). Public visé : labels, artistes et managers qui veulent faire écouter un titre.")

df = donnees()
for s in strategies(df):
    with st.container(border=True):
        st.subheader(f"{s['segment']} — {s['objectif']}")
        st.markdown(f"📊 **Constat** : {s['constat']}")
        st.markdown("✅ **Actions recommandées**")
        for action in s["actions"]:
            st.markdown(f"- {action}")

st.subheader("Où investir en priorité ?")
genres = taux_hits(df, "Genre")
g, d = st.columns(2)
g.markdown("**Genres les plus porteurs**")
g.dataframe(genres.head(3), hide_index=True, width="stretch")
d.markdown("**Sous-genres les plus porteurs**")
d.dataframe(taux_hits(df, "Sous-genre").head(5)[["Sous-genre", "Titres", "Taux de hits (%)"]], hide_index=True,
            width="stretch")

st.warning("**Limites** : ces données datent de janvier 2020 et ne contiennent ni budget marketing, ni nombre "
           "d'écoutes, ni pays. Les recommandations s'appuient sur des corrélations : à tester (A/B test, suivi des "
           "écoutes) avant de les généraliser.")
