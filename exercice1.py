import requests
from bs4 import BeautifulSoup
import pandas as pd

def scrape_quotes():
    """Scrape les citations depuis quotes.toscrape.com"""
    
    url = "https://quotes.toscrape.com/"
    
    # TODO 1: Effectuer la requête HTTP
    response = requests.get(url)
    
    # TODO 2: Parser le HTML
    soup = BeautifulSoup(response.content, 'html.parser')
    
    # TODO 3: Trouver toutes les citations (classe "quote")
    quotes_divs = soup.find_all('div', class_='quote')
    
    quotes_data = []
    
    for quote in quotes_divs[:10]:
        # TODO 4: Extraire le texte (classe "text")
        text = quote.find('span', class_='text').get_text()
        
        # TODO 5: Extraire l'auteur (classe "author")
        author = quote.find('small', class_='author').get_text()
        
        # TODO 6: Extraire les tags
        tags = [tag.get_text() for tag in quote.find_all('a', class_='tag')]
        
        quotes_data.append({
            'texte': text,
            'auteur': author,
            'tags': ', '.join(tags)
        })
    
    # TODO 7: Créer un DataFrame
    df = pd.DataFrame(quotes_data)
    return df

# Exécution
df_quotes = scrape_quotes()
print(df_quotes)
print(f"\n{len(df_quotes)} citations récupérées")