# Prompts utilisés pour construire l'application

Chaque demande importante faite à l'IA (Claude Code) suit la structure en 8 parties des consignes.

---

## 1. Analyse marketing (segmentation)

1. **TASK** : Crée une analyse marketing de mon dataset Spotify : segmente les titres et compare les segments.
2. **CONTEXT FILES** : `data/musique_propre.csv` (28 352 titres) produit par `preparer_musique.py`. Colonnes : Titre, Artiste, Popularité (0-100), Genre, Sous-genre, Année de sortie, Mois de sortie, Nb de playlists, Featuring, Remix, Durée (min), BPM, Dansabilité.
3. **REFERENCES** : Garde la structure de mon application Streamlit (dossier `vues/`, menu `st.navigation` dans `app.py`) et le style des pages existantes (KPI en haut, une explication « Comment lire » sous chaque graphique).
4. **SUCCESS BRIEF** : Une page Streamlit avec des KPI, 4 à 5 graphiques, un tableau de profil par segment et une courte liste de conclusions chiffrées.
5. **RULES** : N'invente aucune variable absente du dataset ni aucun résultat. Tous les chiffres doivent être calculés. Uniquement Python, pandas, Plotly et Streamlit. Ignore les groupes de moins de 100 titres.
6. **CONVERSATION** : Explique les modifications simplement. Si une information indispensable manque, demande-la avant de modifier le code.
7. **PLAN** : Identifie d'abord les variables disponibles, propose une segmentation simple et explicable, puis crée le code.
8. **ALIGNMENT** : Vérifie que le code fonctionne avec les colonnes réelles et que chaque conclusion va dans le sens des chiffres (auto-vérification dans `analyse.py`).

**Résultat** : `analyse.py` (calculs) + `vues/analyse_marketing.py` (page). Segments : Hits (≥ 70), Titres solides (40-69), Niche (1-39), Inactifs (0).

---

## 2. Stratégies marketing

1. **TASK** : Analyse les segments identifiés et propose, pour chaque segment, une stratégie marketing adaptée.
2. **CONTEXT FILES** : Les résultats de `analyse.py` (profil des segments, taux de hits par genre et sous-genre).
3. **REFERENCES** : Même style que la page Analyse marketing ; un bloc par segment.
4. **SUCCESS BRIEF** : Une page « Recommandations » : pour chaque segment, un objectif, un constat chiffré et 2 ou 3 actions concrètes, puis les genres et sous-genres prioritaires et les limites.
5. **RULES** : Chaque recommandation doit être justifiée par un chiffre du dataset, pas par une idée marketing générale. Les chiffres sont calculés, jamais écrits à la main. Signale les limites (corrélations, données de 2020).
6. **CONVERSATION** : Explique simplement ; demande si une information manque.
7. **PLAN** : Lis le profil de chaque segment, repère ce qui le distingue des hits, puis déduis l'action.
8. **ALIGNMENT** : Vérifie que le sens de chaque recommandation correspond aux données (ex. : les hits ont bien plus de playlists que la niche).

**Résultat** : `strategies()` dans `analyse.py` + `vues/recommandations.py`.

---

## 3. Chatbot

1. **TASK** : Crée un chatbot intégré à Streamlit qui répond aux questions sur mon profil, mon CV, mes compétences, mes expériences, mes projets, le dashboard, l'analyse et les recommandations.
2. **CONTEXT FILES** : `infos.py` (CV et projets) et `analyse.py` (conclusions et stratégies).
3. **REFERENCES** : Composants de chat de Streamlit (`st.chat_input`, `st.chat_message`), même navigation que le reste de l'application.
4. **SUCCESS BRIEF** : Une page de chat avec des exemples de questions, des réponses courtes et un message clair quand l'information n'existe pas.
5. **RULES** : Sans clé API ni service payant. Il répond uniquement avec les informations de l'application et n'invente rien.
6. **CONVERSATION** : Explique simplement le fonctionnement et ses limites.
7. **PLAN** : Construis une fiche par sujet à partir des fichiers existants, puis choisis la fiche la plus proche de la question.
8. **ALIGNMENT** : Teste les questions d'exemple des consignes (auto-test : `python assistant.py`).

**Résultat** : `assistant.py` + `vues/chatbot.py`.
