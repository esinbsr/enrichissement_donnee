import requests
import pandas as pd

def search_books_by_author(author_name, limit=5):
    """Recherche des livres via l'API Open Library"""
    
    # API Open Library (gratuite, sans clé)
    base_url = "https://openlibrary.org/search.json"
    
    # TODO 1: Définir les paramètres de la requête
    params = {
        'author': author_name,
        'limit': limit
    }
    
    # TODO 2: Effectuer la requête GET
    response = requests.get(base_url, params=params)
    
    # TODO 3: Vérifier le statut de la réponse
    if response.status_code != 200:
        print(f"Erreur: {response.status_code}")
        return None
    
    # TODO 4: Parser la réponse JSON
    data = response.json()
    
    books = []
    
    # TODO 5: Extraire les informations des livres
    for doc in data.get('docs', []):
        book = {
            'titre': doc.get('title', 'Inconnu'),
            'auteur': ', '.join(doc.get('author_name', ['Inconnu'])),
            'annee': doc.get('first_publish_year', 'N/A'),
            'nb_pages': doc.get('number_of_pages_median', 'N/A'),
            'langue': ', '.join(doc.get('language', ['N/A'])[:3])
        }
        books.append(book)
    
    return pd.DataFrame(books)

# TODO 6: Tester avec plusieurs auteurs
auteurs = ['Albert Camus', 'Victor Hugo', 'Agatha Christie']

all_books = []
for auteur in auteurs:
    print(f"\nRecherche pour: {auteur}")
    df = search_books_by_author(auteur, limit=3)
    if df is not None:
        all_books.append(df)
        print(df)

# Combiner tous les résultats
df_final = pd.concat(all_books, ignore_index=True)
print(f"\n=== Total: {len(df_final)} livres trouvés ===")