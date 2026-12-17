import pandas as pd
import streamlit as st

import infos
from commun import IMAGES, detecter_colonnes

st.set_page_config(page_title="Thomas Ibanez — Portfolio", page_icon="🧊", layout="wide")

# Style ICY commun à toutes les pages (couleurs et polices dans .streamlit/config.toml).
st.markdown("""<style>
.icy-surtitre{font-family:"JetBrains Mono",monospace;font-size:.72rem;letter-spacing:.14em;text-transform:uppercase;
  color:#6FE3F7;margin:0 0 .25rem}
.icy-titre{font-family:"Imbue",serif;font-weight:500;font-size:clamp(2.6rem,1.4rem + 3.6vw,4.8rem);line-height:.95;
  text-transform:uppercase;margin:.3rem 0 1.1rem;color:#EAF2F5}
.icy-titre em{font-style:normal;color:#6FE3F7}
.icy-intro{font-size:1.08rem;line-height:1.65;color:#B9C6CC}
.icy-intro b{color:#EAF2F5;font-weight:500}
.icy-module{font-family:"Imbue",serif;font-size:1.6rem !important;line-height:1.05;text-transform:uppercase;color:#EAF2F5;margin:0}
.icy-ecole{font-size:.8rem;color:#8FA3AD;margin:.35rem 0 0}
[data-testid="stSidebarHeader"] img{height:2.6rem;max-width:100%}
[data-testid="stMetric"]{background:#10161B;border:1px solid #1E2A31;border-radius:10px;padding:14px 18px}
[data-testid="stImage"] img{border-radius:10px;border:1px solid #1E2A31}
</style>""", unsafe_allow_html=True)

# Logo de l'école en haut du menu, et rappel du module dans la barre latérale.
st.logo(str(IMAGES.parent / "efrei/logo-efrei-sombre.png"), size="large", link="https://www.efrei.fr")

# --- Barre latérale : données du prospect (visible sur toutes les pages) ---
with st.sidebar:
    st.markdown(f'<p class="icy-surtitre">Module</p><div class="icy-module">{infos.MODULE}</div>'
                f'<p class="icy-ecole">{infos.ECOLE} · Bachelor Data Marketing &amp; IA</p>', unsafe_allow_html=True)
    st.divider()
    st.header("Données du prospect")
    telephone = st.text_input("Téléphone", key="prospect_tel")
    email = st.text_input("E-mail", key="prospect_email")
    if email and ("@" not in email or "." not in email.split("@")[-1]):
        st.warning("Cet e-mail ne semble pas valide.")
    linkedin = st.text_input("URL LinkedIn", key="prospect_linkedin", placeholder="https://www.linkedin.com/in/…")
    if linkedin and "linkedin.com/" not in linkedin.lower():
        st.warning("Ce lien ne semble pas être un profil LinkedIn.")

    cv = st.file_uploader("CV (PDF ou DOCX)", type=["pdf", "docx"], key="prospect_cv")
    if cv:
        st.caption(f"📄 {cv.name} — {cv.size / 1024:.0f} Ko")

    # Import de plusieurs prospects : séparateur (, ou ;) deviné automatiquement.
    fichier = st.file_uploader("Importer des prospects (CSV)", type="csv", key="prospects_csv")
    if fichier:
        try:
            # dtype=str : garde le 0 du début des numéros de téléphone.
            prospects = pd.read_csv(fichier, sep=None, engine="python", encoding="utf-8-sig", dtype=str)
        except (pd.errors.ParserError, UnicodeDecodeError) as e:
            st.error(f"CSV illisible : {e}")
        else:
            trouvees = detecter_colonnes(prospects.columns)
            manquantes = [c for c in ["name", "email", "phone", "linkedin"] if c not in trouvees]
            st.caption(f"{len(prospects)} prospects · colonnes détectées : {', '.join(trouvees) or 'aucune'}")
            if manquantes:
                st.caption(f"Non trouvées : {', '.join(manquantes)}")
            # Aperçu : colonnes reconnues renommées en name/email/phone/linkedin, sinon le fichier tel quel.
            apercu = prospects[list(trouvees.values())].set_axis(list(trouvees), axis=1) if trouvees else prospects
            st.dataframe(apercu.head(20), hide_index=True)

# Menu du portfolio : chaque page est un fichier du dossier vues/.
st.navigation({
    "": [st.Page("vues/accueil.py", title="Accueil", icon="🏠", default=True)],
    "Étude de cas : marketing musical": [
        st.Page("vues/musique.py", title="Dashboard et KPI", icon="📊"),
        st.Page("vues/analyse_marketing.py", title="Analyse marketing", icon="📈"),
        st.Page("vues/recommandations.py", title="Recommandations", icon="🎯"),
    ],
    "Portfolio": [
        st.Page("vues/profil.py", title="CV", icon="👤"),
        st.Page("vues/projets.py", title="Projets", icon="🧊"),
    ],
    "Assistant": [st.Page("vues/chatbot.py", title="Chatbot", icon="💬")],
}).run()
