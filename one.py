from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

driver_path = r"C:\Users\Admin\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe"
service = Service(driver_path)
driver = webdriver.Chrome(service=service)

wait = WebDriverWait(driver, 30)  # Increased timeout

driver.get("https://www.bookmyshow.com")

# === Step 1: Handle location popup if it appears ===
try:
    location_input = wait.until(
        EC.visibility_of_element_located((By.XPATH, "//input[@placeholder='Search for your city']"))
    )
    location_input.click()
    location_input.clear()
    location_input.send_keys("Hyderabad")

    hyderabad_option = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//li[contains(text(),'Hyderabad')]"))
    )
    hyderabad_option.click()
    print("Selected city: Hyderabad")

except Exception:
    # If popup didn't appear, it might mean location was already selected manually
    print("Location popup did not appear or already handled.")

# === Step 2: Wait for homepage to load fully with selected city ===
try:
    # Wait for the header city name to be Hyderabad
    city_name_header = wait.until(
        EC.text_to_be_present_in_element((By.XPATH, "//div[contains(@class,'styles__CityName')]"), "Hyderabad")
    )
    print("Confirmed city is Hyderabad on homepage.")
except Exception as e:
    print(f"Could not confirm city selection: {e}")

time.sleep(2)

# === Step 3: Search for the movie ===
try:
    search_box = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//input[@placeholder='Search for Movies, Events, Plays, Sports and Activities']"))
    )
    search_box.click()
    search_box.clear()
    search_box.send_keys("They Call Him OG")

    # Wait for suggestion list and click first item
    first_suggestion = wait.until(
        EC.element_to_be_clickable((By.XPATH, "//ul[contains(@class,'sc-chPdSV')]//li[1]"))
    )
    first_suggestion.click()
    print("Selected movie: They Call Him OG")

except Exception as e:
    print(f"Error searching/selecting movie: {e}")

# Keep browser open to observe
time.sleep(15)
driver.quit()
