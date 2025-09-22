from modules.RealEstateModule import RealEstateModule

if __name__ == "__main__":
    print("=== RealEstateOS ===")
    # Exemple : lancer un scraping
    response = RealEstateModule.run("Lance un cycle de scraping")
    print(response.content)
