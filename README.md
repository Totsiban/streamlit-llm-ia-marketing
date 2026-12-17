# Portfolio Data & Marketing — Thomas Ibanez

**Module : LLM et IA au service du marketing** · Efrei Paris · Bachelor Data Marketing & IA

🔗 **Application en ligne / Deployed app :** LIEN_APP

📦 **Code :** https://github.com/Totsiban/streamlit-llm-ia-marketing

---

## What the application does

A Streamlit application (interface in French) with two parts:

1. **Marketing data case study** on 28,352 Spotify tracks (TidyTuesday dataset, January 2020):
   - **Dashboard & KPIs**: 7 interactive charts with genre and year filters;
   - **Marketing analysis**: tracks split into 4 segments (Hits, Solid, Niche, Inactive) and compared;
   - **Recommendations**: one marketing strategy per segment, each backed by a figure from the data.
2. **Portfolio**: résumé, projects with screenshots, and a **chatbot** that answers questions about the profile and the analysis (keyword matching, no external AI and no API key needed).

---

## How to install and run

**Requirements:** Python **3.11 or newer** (tested with Python 3.12).

1. Unzip the folder and open a terminal inside it.

2. (Recommended) Create and activate a virtual environment:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate        # macOS / Linux
   .venv\Scripts\activate           # Windows
   ```

3. Install the dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Run the application:

   ```bash
   streamlit run app.py
   ```

   It opens in your browser at http://localhost:8501.

No account, API key or internet connection is needed: all data and images are included in the folder.

### Optional checks

```bash
python preparer_musique.py   # rebuilds data/musique_propre.csv from the raw Spotify file
python analyse.py            # self-test of the marketing calculations
python assistant.py          # self-test of the chatbot (22 questions)
```

---

## Project structure

| File / folder | Role |
|---|---|
| `app.py` | Entry point: navigation menu, sidebar (prospect form and CSV import), style |
| `vues/` | One file per page: home, dashboard, analysis, recommendations, résumé, projects, chatbot |
| `analyse.py` | All marketing calculations (segments, conclusions, strategies) |
| `assistant.py` | Chatbot logic |
| `infos.py` | Résumé, projects and screenshots, in one place |
| `commun.py` | Shared helpers (project cards, chart colours, project folder scan) |
| `preparer_musique.py` | Cleaning of the raw Spotify data |
| `instantane_projets.py` | Saves the project statistics so the Projects page works on any computer |
| `data/` | Raw Spotify data (`brut/`), cleaned data, project statistics |
| `assets/` | Efrei logo and project screenshots |
| `.streamlit/config.toml` | Theme (colours and fonts) |
| `prompts.md` | Prompts used to build the application with an AI coding assistant |

**Tools:** Python, pandas, Plotly, Streamlit, Claude Code.

**Data source:** [TidyTuesday — Spotify songs (2020-01-21)](https://github.com/rfordatascience/tidytuesday/tree/master/data/2020/2020-01-21), collected through the Spotify API.
