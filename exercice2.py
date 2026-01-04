import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

def crawl_quotes(max_pages=3):
    """Crawle plusieurs pages de citations"""
    
    base_url = "https://quotes.toscrape.com"
    current_url = base_url
    all_quotes = []
    page_count = 0
    
    while current_url and page_count < max_pages:
        print(f"Crawling page {page_count + 1}: {current_url}")
        
        # TODO 1: Récupérer la page
        response = requests.get(current_url)
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # TODO 2: Extraire les citations (réutiliser la logique de l'exercice 1)
        for quote in soup.find_all('div', class_='quote'):
            text = quote.find('span', class_='text').get_text()
            author = quote.find('small', class_='author').get_text()
            tags = [tag.get_text() for tag in quote.find_all('a', class_='tag')]
            
            all_quotes.append({
                'texte': text,
                'auteur': author,
                'tags': ', '.join(tags),
                'page': page_count + 1
            })
        
        # TODO 3: Trouver le lien vers la page suivante
        next_btn = soup.find('li', class_='next')
        if next_btn:
            next_link = next_btn.find('a')['href']
            current_url = base_url + next_link
        else:
            current_url = None
        
        page_count += 1
        
        # Pause respectueuse
        time.sleep(1)
    
    return pd.DataFrame(all_quotes)

# Exécution
df_crawled = crawl_quotes(max_pages=3)
print(f"\nTotal: {len(df_crawled)} citations sur {df_crawled['page'].max()} pages")
print(df_crawled.head(15))