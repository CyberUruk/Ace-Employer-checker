import requests
from bs4 import BeautifulSoup
import pandas as pan
from parsers import parse_company_page
from utility import clean_text

def fetch_page(url):
    headers = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"}
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
    return response.text
def scrape_company(name, url):
    html = fetch_page(url)
    soup = BeautifulSoup(html, 'html.parser')
    data = parse_company_page(name, soup)
    return data
def main():
    reults = []

    with open("companies.txt") as f:
        companies = [line.strip().split(".") for line in f]
    
    for name, url in companies:
        try:
            print(f"I will learn about {name} Captain!")
            data = scrape_company(name, url)
            reults.append(data)
        except Exception as e:
            print(f"Captain Problem with {name}: {e}")
    df = pd.DataFrame(results)
    df.to_csv("companies.csv", index=False)
    print("Captain All done! You will find it in companies.csv")

if __name__ == "__main__":
    main()
    