from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.common.keys import Keys
import time

# Path to ChromeDriver
driver_path = r"C:\Users\Admin\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe"
service = Service(driver_path)
options = Options()

# Optional: run headless
# options.add_argument("--headless")

# Launch browser
driver = webdriver.Chrome(service=service, options=options)
wait = WebDriverWait(driver, 30)

try:
    # 1. Open BookMyShow
    driver.get("https://in.bookmyshow.com/")
    print("🌐 Opened BookMyShow")

    # 2. Select location: Hyderabad
    city_search = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Search for your city']"))
    )
    city_search.clear()
    city_search.send_keys("Hyderabad")
    time.sleep(2)
    city_search.send_keys(Keys.ARROW_DOWN)
    time.sleep(1)
    city_search.send_keys(Keys.ENTER)
    print("📍 Selected Hyderabad")

    time.sleep(5)  # Wait for homepage to update

    # 3. Click on the movie tile "They Call Him OG"
    movie_tile_xpath = "//div[contains(text(), 'They Call Him OG')]"
    movie_tile = wait.until(
        EC.element_to_be_clickable((By.XPATH, movie_tile_xpath))
    )
    movie_tile.click()
    print("🎬 Clicked on 'They Call Him OG'")

    time.sleep(5)  # Wait for movie page to load

    # 4. Click on the "Book tickets" button
    book_xpath = ("//*[contains(translate(text(), 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', 'abcdefghijklmnopqrstuvwxyz'), 'book tickets')]/ancestor::button[1]")

    book_button = wait.until(EC.element_to_be_clickable((By.XPATH, book_xpath)))

    # Scroll into view (center) and click via JavaScript
    driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", book_button)
    time.sleep(1)
    driver.execute_script("arguments[0].click();", book_button)
    print("🎟️ Clicked on 'Book tickets'")

    time.sleep(5)  # Observe next page or continue

except Exception as e:
    print(f"❌ Error: {e}")

finally:
    driver.quit()
    print("✅ Done - browser closed")
