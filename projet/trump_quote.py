import requests

def obtenir_citation_trump():
    # URL de l'API pour une citation aléatoire
    url = "https://api.whatdoestrumpthink.com/api/v1/quotes/random"
    
    try:
        # Envoi de la requête GET
        response = requests.get(url)
        
        # Vérification si la requête a réussi (code 200)
        response.raise_for_status()
        
        # Extraction des données JSON
        data = response.json()
        
        # La citation se trouve dans la clé 'message'
        citation = data.get('message')
        
        print(f"Citation de Donald Trump : \n\"{citation}\"")
        
    except requests.exceptions.RequestException as e:
        print(f"Erreur lors de la connexion à l'API : {e}")

if __name__ == "__main__":
    obtenir_citation_trump()