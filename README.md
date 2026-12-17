# Portfolio Data & Marketing — Thomas Ibanez

**Module : LLM et IA au service du marketing** · Efrei Paris · Bachelor Data Marketing & IA

Application Streamlit qui réunit :

- une **étude de cas data marketing** sur 28 352 titres Spotify (TidyTuesday, janvier 2020) : dashboard et KPI, segmentation des titres (Hits, Titres solides, Niche, Inactifs) et recommandations marketing chiffrées ;
- mon **CV** et mes **projets**, avec leurs captures ;
- un **chatbot** qui répond aux questions sur mon profil et sur l'analyse, sans IA externe ni clé API.

## Lancer l'application

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Organisation

| Fichier | Rôle |
|---|---|
| `app.py` | Menu, barre latérale (prospects), style |
| `vues/` | Une page par fichier |
| `analyse.py` | Tous les calculs marketing (auto-test : `python analyse.py`) |
| `assistant.py` | Le chatbot (auto-test : `python assistant.py`) |
| `infos.py` | CV, projets et captures, au même endroit |
| `preparer_musique.py` | Nettoyage des données Spotify brutes |
| `instantane_projets.py` | Fige les chiffres de la page Projets pour la version en ligne |
| `prompts.md` | Les prompts utilisés pour construire l'application |

Outils : Python, pandas, Plotly, Streamlit, Claude Code.
