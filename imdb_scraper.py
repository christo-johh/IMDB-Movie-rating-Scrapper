import os
import pandas as pd
from datetime import datetime
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager

# Create data folder
if not os.path.exists("data"):
    os.makedirs("data")
options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
try:
    url = "https://www.imdb.com/chart/top/"
    driver.get(url)

    wait = WebDriverWait(driver, 15)

    # Wait for movie list to load (UPDATED locator)
    wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")))

    movies = driver.find_elements(By.CSS_SELECTOR, "li.ipc-metadata-list-summary-item")

    movie_data = []
    for movie in movies:
        title = movie.find_element(By.CSS_SELECTOR, "h3").text
        rating = movie.find_element(By.CSS_SELECTOR, "span.ipc-rating-star--rating").text
        
        try:
            metadata = movie.find_elements(By.CSS_SELECTOR, "span.cli-title-metadata-item")
            year = "N/A"
            for item in metadata:
                text = item.text.strip()
                if text.isdigit() and len(text) == 4:
                    year = text
                    break
        except:
            year = "N/A"

        movie_data.append({
            "Title": title,
            "Year": year,
            "Rating": rating
        })
    df = pd.DataFrame(movie_data)
    filename = f"data/imdb_top_250_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
    df.to_csv(filename, index=False)
    print("Data saved successfully:", filename)
finally:
    driver.quit()