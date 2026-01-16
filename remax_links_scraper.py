import requests
import json
import time
import pandas as pd
from bs4 import BeautifulSoup
from tqdm import tqdm
from concurrent.futures import ThreadPoolExecutor



BASE_URL = "https://www.remax.ca/{province}?lang=en&pageNumber={page}"
HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
}
LAST_PAGE = 500  # Total number of pages to scrape


with open("VanouverHousing/provinces1.json", "r") as file:
    provinces = json.load(file)


def scrape_page(page, url):
    url = url.format(page)
    
    try:
        response = requests.get(url, headers=HEADERS, timeout=50)
        response.raise_for_status()  # Raise an error for failed requests
    except requests.RequestException as e:
        print(f"⚠️ Failed to fetch page {page}: {e}")
        return None

    soup = BeautifulSoup(response.content, "html.parser")
    links = [link.get("href") for link in soup.select("a[data-cy='listing-card']") if link.get("href")]

    if not links:
        print(f"⚠️ No listings found on page {page}")
        print(url)

    return links


def get_all_pages(location):
    
    all_links = []

    for page in range(1, LAST_PAGE+1):
        print(f"Scraping LOCATION: {location}, PAGE: {page}")

        url = BASE_URL.format(province=location, page=page)
        links = scrape_page(page, url)

        if links is None:
            print(f"⚠️ Skipping page {page} due to an error for {location}")
            continue  # Continue to the next page if there's an error

        if not links:
            # Break the loop if no listings are found on the current page
            break  # Break the loop if no listings are found

        all_links += links

    return all_links
        


for province, cities in provinces.items():
    print(f"Scraping province {province}")

    all_links = get_all_pages(province)

    for city in cities:

        location = f"{province}/{city}"
        links = get_all_pages(location)
        all_links += links


    # Save to CSV
    df = pd.DataFrame(all_links, columns=["link"])
    df.to_csv(f"VanouverHousing/links/links_{province}.csv", index=False)


    print(f"✅ Done! Scraped province {province} with {len(all_links)} listings. Data saved to 'links_{province}.csv'.")
    print(df.shape)

print(f"✅ Done! Scraped all provinces with cities.")
