"""Fige les chiffres de la page Projets pour la version en ligne (Streamlit Cloud n'a pas accès à mes dossiers).

Lancer sur mon Mac avant chaque mise en ligne : python instantane_projets.py -> data/projets_instantane.csv
Les noms des fichiers qui ne sont pas du code sont masqués : ils peuvent révéler des données privées.
"""
from pathlib import Path

from commun import CODE, INSTANTANE, scanner

fichiers, erreurs = scanner()
assert not fichiers.empty, "Aucun dossier lu : à lancer sur le Mac, pas en ligne."
code = fichiers["Fichier"].map(lambda f: Path(f).suffix.lower() in CODE)
fichiers["Fichier"] = fichiers["Fichier"].where(code, "(fichier privé)").map(lambda f: Path(f).name)
fichiers.to_csv(INSTANTANE, index=False)
assert not fichiers["Fichier"].str.contains("/").any()
print(f"{len(fichiers)} fichiers de {fichiers['Projet'].nunique()} projets -> {INSTANTANE.name}", *erreurs, sep="\n")
