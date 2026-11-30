"""api.py — Recherche d'une série via l'API gratuite TVMaze (sans clé)."""

import requests


def chercher_serie(titre):
    url = "https://api.tvmaze.com/singlesearch/shows"
    try:
        reponse = requests.get(url, params={"q": titre}, timeout=10)
    except requests.exceptions.RequestException:
        print("  Pas de connexion au réseau.")
        return None

    if reponse.status_code != 200:
        print("  Série introuvable ou erreur API.")
        return None

    data = reponse.json()
    genres = data.get("genres") or []
    premiere = str(data.get("premiered") or "")
    annee = int(premiere[:4]) if premiere[:4].isdigit() else 0
    note = (data.get("rating") or {}).get("average") or 0.0

    return {
        "titre": data.get("name", titre),
        "genre": genres[0] if genres else "Non classé",
        "annee": annee,
        "note": float(note),
        "statut": "À voir",
    }