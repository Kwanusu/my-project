from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from webdriver_manager.chrome import ChromeDriverManager
import pandas as pd
import time

# Browser configuration
chrome_options = Options()
chrome_options.add_argument("---start-maximized---")

# Start driver
driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=chrome_options
)

# Open page
driver.get("https://jumia.co.ke/smartphones")
time.sleep(5)

# Scrape products
products = driver.find_elements(By.CSS_SELECTOR, "article.prd")

data = []

for product in products:
    try:
        name = product.find_element(By.CSS_SELECTOR, "h3.name").text
    except:
        name = None

    try:
        price = product.find_element(By.CSS_SELECTOR, "div.prc").text
    except:
        price = None

    data.append({
        "Product Name": name,
        "Price": price
    })

# Save to CSV
df = pd.DataFrame(data)
df.to_csv("jumia_smartphones.csv", index=False)

# Close browser
driver.quit()
