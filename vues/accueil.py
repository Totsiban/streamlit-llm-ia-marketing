import streamlit as st

import infos
from analyse import donnees, profil_segments
from commun import IMAGES, carte_projet, surtitre

# --- En-tête : qui je suis, à côté de la salle de contrôle ICY Ocean ---
texte, visuel = st.columns([1.05, 1], gap="large", vertical_alignment="center")
with texte:
    surtitre(f"{infos.ECOLE} · Module « {infos.MODULE} »")
    st.markdown('<h1 class="icy-titre">Data, IA et marketing, <em>construits</em> pour servir</h1>',
                unsafe_allow_html=True)
    st.markdown(
        f'<p class="icy-intro">Je suis <b>{infos.NOM}</b>, en dernière année de Bachelor Data Marketing &amp; IA à '
        "l'Efrei Paris et en alternance à la SMA BTP. Je construis les outils dont une équipe marketing se sert "
        "vraiment : <b>des systèmes d'agents IA avec validation humaine</b>, <b>des applications d'analyse qui "
        "finissent par une recommandation</b>, et des automatisations qui gardent les données propres.</p>",
        unsafe_allow_html=True)
    b1, b2 = st.columns(2)
    b1.page_link("vues/musique.py", label="Voir l'étude de cas", icon="📊")
    b2.page_link("vues/projets.py", label="Voir mes projets", icon="🧊")
with visuel:
    st.image(str(IMAGES / "icy-ocean-hud.jpg"), caption="ICY Ocean : la salle de contrôle de mes 11 agents IA",
             width="stretch")

st.write("")
df = donnees()
profil = profil_segments(df)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Titres analysés", f"{len(df):,}".replace(",", " "))
c2.metric("Segments identifiés", len(profil))
c3.metric("Part de hits", f"{profil.loc['Hits', 'Part (%)']} %")
c4.metric("Projets au portfolio", len(infos.PROJETS))

# --- Projets à la une ---
st.write("")
surtitre("Projets à la une")
st.subheader("Ce que je construis")
for colonne, nom in zip(st.columns(3), ["Agent City", "ICY Ocean", "Portfolio Data Streamlit"]):
    with colonne:
        n, categorie, cadre, _, description = next(p for p in infos.PROJETS if p[0] == nom)
        carte_projet(n, categorie, cadre, description, infos.IMAGES.get(n))

# --- Parcours de l'application ---
st.write("")
surtitre("Mode d'emploi")
st.subheader("Le parcours de l'application")
pages = [
    ("vues/musique.py", "📊", "Dashboard et KPI", "Les grands chiffres de 28 352 titres Spotify, avec filtres par genre et année."),
    ("vues/analyse_marketing.py", "📈", "Analyse marketing", "Segmentation des titres (Hits, Solides, Niche, Inactifs) et leurs différences."),
    ("vues/recommandations.py", "🎯", "Recommandations", "Une stratégie marketing par segment, justifiée par les données."),
    ("vues/profil.py", "👤", "CV", "Profil, formation, expériences, compétences et coordonnées."),
    ("vues/projets.py", "🧊", "Projets", "Mes projets data, IA et web, en images et en chiffres tirés de mes dossiers."),
    ("vues/chatbot.py", "💬", "Assistant", "Pose une question sur mon profil, mes projets ou l'analyse."),
]
colonnes = st.columns(3)
for i, (page, icone, titre, texte_page) in enumerate(pages):
    with colonnes[i % 3].container(border=True):
        st.page_link(page, label=titre, icon=icone)
        st.caption(texte_page)
