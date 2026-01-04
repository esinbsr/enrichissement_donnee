# Constituer une base de données des entreprises de la région Auvergne–Rhône-Alpes exerçant dans le secteur de la confiserie et toujours en activité. Pour cela, vous devrez développer un script Python interrogeant l’API suivante :https://www.data.gouv.fr/dataservices/api-recherche-dentreprises/
import requests
import pandas as pd
import time

def get_confiseries_auvergne_rhone_alpes(limit_pages=5, per_page=25):
    """
    Récupère les entreprises du secteur de la confiserie
    situées en Auvergne–Rhône-Alpes et actives.
    """
    base_url = "https://recherche-entreprises.api.gouv.fr/search"
    
    all_results = []
    page = 1

    while page <= limit_pages:
        params = {
            "q": "confiserie",
            "etat_administratif": "A", # entreprises actives
            "code_region": "84", # auvergne–rhône-alpes
            "page": page,
            "per_page": per_page       
        }

        print(f"Récupération page {page} ...")
        response = requests.get(base_url, params=params)

        if response.status_code != 200:
            print(f" Erreur {response.status_code}: {response.text}")
            break

        data = response.json()
        entreprises = data.get("results", [])
        if not entreprises:
            print("Aucun autre résultat trouvé.")
            break

        for ent in entreprises:
            siege = ent.get("siege", {})
            all_results.append({
                "nom": ent.get("nom_entreprise", "N/A"),
                "siren": ent.get("siren", "N/A"),
                "code_postal": siege.get("code_postal", "N/A"),
                "commune": siege.get("libelle_commune", "N/A"),
                "activite": ent.get("activite_principale", "N/A"),
                "date_creation": ent.get("date_creation", "N/A"),
                "statut": ent.get("etat_administratif", "N/A")
            })
        
        page += 1
        time.sleep(1) 

    df = pd.DataFrame(all_results)
    df.to_csv("confiseries_auvergne_rhone_alpes.csv", index=False, encoding='utf-8')
    
    print(f"\n{len(df)} entreprises sauvegardées dans 'confiseries_auvergne_rhone_alpes.csv'")
    return df


# Exécution
if __name__ == "__main__":
    df_confiseries = get_confiseries_auvergne_rhone_alpes(limit_pages=10)
    print(df_confiseries.head())
