import time
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from webdriver_manager.chrome import ChromeDriverManager
import platform

def get_driver():
    options = Options()
    options.add_argument("--headless")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--remote-debugging-port=9222")
    options.add_argument("--user-data-dir=/tmp/chromium-profile")

    if platform.system() == "Windows":
        from webdriver_manager.chrome import ChromeDriverManager
        service = Service(ChromeDriverManager().install())
    else:
        service = Service("/usr/bin/chromedriver")

    return webdriver.Chrome(service=service, options=options)


def collect_leads(category: str, city: str, max_results: int = 20) -> list:
    driver = get_driver()
    leads = []

    try:
        query = f"{category} em {city}"
        url = f"https://www.google.com/maps/search/{query.replace(' ', '+')}"
        driver.get(url)

        wait = WebDriverWait(driver, 10)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "div[role='feed']")))

        # Scroll para carregar mais resultados
        feed = driver.find_element(By.CSS_SELECTOR, "div[role='feed']")
        last_count = 0

        while len(leads) < max_results:
            cards = driver.find_elements(By.CSS_SELECTOR, "div[role='feed'] > div > div > a")

            if len(cards) == last_count:
                break
            last_count = len(cards)

            for card in cards[len(leads):]:
                if len(leads) >= max_results:
                    break
                try:
                    card.click()
                    time.sleep(2)

                    name = _get_text(driver, "h1.DUwDvf")
                    address = _get_text(driver, "button[data-item-id='address']")
                    phone = _get_text(driver, "button[data-item-id^='phone']")

                    if name:
                        leads.append({
                            "nome": name,
                            "endereco": address or "N/A",
                            "telefone": phone or "N/A",
                            "categoria": category,
                            "cidade": city
                        })
                except Exception:
                    continue

            driver.execute_script("arguments[0].scrollTop += 1000", feed)
            time.sleep(1.5)

    finally:
        driver.quit()

    return leads


def _get_text(driver, selector: str) -> str:
    try:
        el = driver.find_element(By.CSS_SELECTOR, selector)
        return el.text.strip()
    except Exception:
        return ""


def save_csv(leads: list, filename: str):
    df = pd.DataFrame(leads)
    df.to_csv(filename, index=False, encoding="utf-8-sig")
    print(f"✅ {len(leads)} leads salvos em {filename}")