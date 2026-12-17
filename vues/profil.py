from pathlib import Path

import streamlit as st

import infos
from commun import surtitre

# Le contenu de cette page est dans infos.py : modifie-le là-bas.
CV_PDF = Path(__file__).parent.parent / "cv.pdf"  # dépose ton CV sous ce nom pour afficher un bouton de téléchargement

surtitre("CV · ICY · Data marketing & IA")
st.title(infos.NOM)
st.subheader(infos.ACCROCHE)

c1, c2, c3, c4 = st.columns(4)
c1.metric("Basé à", infos.VILLE)
c2.metric("Diplôme", infos.DIPLOME)
c3.metric("Langues", "FR · ES · EN", help=infos.LANGUES)
c4.metric("Objectif", "Atlanta", help=infos.OBJECTIF)

st.write(infos.A_PROPOS)
if CV_PDF.exists():
    st.download_button("Télécharger mon CV (PDF)", CV_PDF.read_bytes(), "CV-Thomas-Ibanez.pdf", "application/pdf",
                       icon="📄")

st.divider()
experiences, formation, competences = st.tabs(["💼 Expériences", "🎓 Formation", "🛠️ Compétences"])

with experiences:
    for poste, lieu, periode, details in infos.EXPERIENCES:
        with st.container(border=True):
            st.markdown(f"**{poste}** · {lieu} · _{periode}_")
            st.write(details)

with formation:
    for diplome, ecole, periode in infos.FORMATION:
        with st.container(border=True):
            st.markdown(f"**{diplome}** · {ecole} · _{periode}_")
    st.markdown("**Travaux d'école**")
    st.dataframe(infos.TRAVAUX_ECOLE, hide_index=True, width="stretch")

with competences:
    colonnes = st.columns(2)
    for i, (titre, outils) in enumerate(infos.COMPETENCES.items()):
        colonnes[i % 2].markdown(f"**{titre}**")
        colonnes[i % 2].pills(titre, outils, label_visibility="collapsed", key=titre)

st.divider()
st.markdown(f"**Contact** : {infos.EMAIL}")
st.page_link("vues/projets.py", label="Voir mes projets", icon="🧊")
st.page_link("vues/chatbot.py", label="Poser une question à mon assistant", icon="💬")
