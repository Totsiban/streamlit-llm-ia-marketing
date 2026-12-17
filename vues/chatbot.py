import time

import streamlit as st

import infos
from assistant import repondre

EXEMPLES = ["Quelle est sa formation ?", "C'est quoi Agent City ?", "Quels outils data maîtrise-t-il ?",
            "Est-il disponible à Atlanta ?"]


def ecrire(texte):
    """Affiche la réponse mot à mot, comme un chat."""
    for mot in texte.split(" "):
        yield mot + " "
        time.sleep(0.02)


st.title("💬 Pose une question sur Thomas")
st.caption("Assistant qui répond à partir des informations de ce portfolio (parcours, expériences, compétences, "
           "projets). Il fonctionne sans IA externe : il retrouve la fiche qui correspond à ta question.")

if "chat" not in st.session_state:
    st.session_state.chat = []

for message in st.session_state.chat:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Ta question…", max_chars=300)
if not st.session_state.chat:
    st.markdown("**Exemples :**")
    for colonne, exemple in zip(st.columns(len(EXEMPLES)), EXEMPLES):
        if colonne.button(exemple, width="stretch"):
            question = exemple

if question:
    reponse, _ = repondre(question)
    # Enregistrée avant l'affichage : une nouvelle question envoyée pendant l'écriture ne la fait pas disparaître.
    st.session_state.chat += [{"role": "user", "content": question}, {"role": "assistant", "content": reponse}]
    with st.chat_message("user"):
        st.markdown(question)
    with st.chat_message("assistant"):
        st.write_stream(ecrire(reponse))
    st.rerun()  # réaffiche l'historique proprement (et retire les exemples)

if st.session_state.chat and st.button("Effacer la conversation", icon="🗑️"):
    st.session_state.chat = []
    st.rerun()

st.caption(f"Une question sans réponse ? Écris à Thomas : {infos.EMAIL}")
