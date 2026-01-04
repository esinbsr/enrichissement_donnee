import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def pipeline_enrichissement():
    """Pipeline complet : Scraping + API"""
    
    # ÉTAPE 1: Scraper les auteurs uniques
    print("=== ÉTAPE 1: Scraping des auteurs ===")
    url = "https://quotes.toscrape.com/"
    response = requests.get(url)
    soup = BeautifulSoup(response.content, 'html.parser')
    
    auteurs = set()
    for quote in soup.find_all('div', class_='quote'):
        auteur = quote.find('small', class_='author').get_text()
        auteurs.add(auteur)
    
    print(f"Auteurs trouvés: {auteurs}")
    
    # ÉTAPE 2: Enrichir via API
    print("\n=== ÉTAPE 2: Enrichissement via API ===")
    enriched_data = []
    
    for auteur in list(auteurs)[:3]:  # Limiter à 3 pour le TP
        print(f"Recherche livres de {auteur}...")
        
        params = {'author': auteur, 'limit': 2}
        response = requests.get(
            "https://openlibrary.org/search.json",
            params=params
        )
        
        if response.status_code == 200:
            data = response.json()
            for doc in data.get('docs', []):
                enriched_data.append({
                    'auteur': auteur,
                    'livre': doc.get('title', 'N/A'),
                    'annee': doc.get('first_publish_year', 'N/A'),
                    'source': 'Open Library API'
                })
        
        time.sleep(0.5)  # Respecter l'API
    
    # ÉTAPE 3: Créer le rapport
    print("\n=== ÉTAPE 3: Rapport final ===")
    df = pd.DataFrame(enriched_data)
    print(df)
    
    return df

# Exécution du pipeline
resultat = pipeline_enrichissement()