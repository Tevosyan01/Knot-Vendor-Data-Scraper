from selenium.webdriver.common.action_chains import ActionChains
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import undetected_chromedriver as uc
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import TimeoutException
import csv, os
import re

uc.Chrome.__del__ = lambda self: None


def create_driver(url):
    options = uc.ChromeOptions()
    options.add_argument("--window-size=1920,1080")
    # options.add_argument("--headless=new")
    # options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-blink-features=AutomationControlled")
    driver = uc.Chrome(options=options)
    driver.implicitly_wait(7)
    driver.get(url)
    return driver


EMAIL_RE = re.compile(r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}", re.I)

def extract_email(driver):
    try:
        a = driver.find_element(By.CSS_SELECTOR, "a[href^='mailto:']")
        href = a.get_attribute("href") or ""
        return href.split("mailto:")[-1].strip()
    except Exception:
        pass

    html = driver.page_source or ""
    m = EMAIL_RE.search(html)
    if m:
        return m.group(0)

    return "Not found"


def find_data(driver):
    data = []
    try:
        company_name = driver.find_element(By.XPATH, '//div[@id="section-vendor-info"]/div/div/h1').text
        data.append(company_name)
    except:
        data.append('Not found')
        print('Company name not found')

    try:
        phone= driver.find_element(By.CSS_SELECTOR, 'span[itemprop="telephone"] a[href^="tel:"]').get_attribute('href')
        data.append(phone)
    except:
        data.append('Not found')
        print('Phone not found')


    email = extract_email(driver)
    data.append(email)


    try:
        website = driver.find_element(By.XPATH,"//span[@class='link--fc65f']/a[@title='Website']").get_attribute('href')
        data.append(website)
    except:
        data.append('Not found')
        print('Website not found')

    try:
        facebook = driver.find_element(By.CSS_SELECTOR, "a[title='facebook']").get_attribute('href')
        data.append(facebook)
    except:
        data.append('Not found')
        print('Facebook not found')

    try:
        instagram = driver.find_element(By.CSS_SELECTOR, "a[title='instagram']").get_attribute('href')
        data.append(instagram)
    except:
        data.append('Not found')
        print('Instagram not found')

    try:
        twitter = driver.find_element(By.CSS_SELECTOR, "a[title='twitter']").get_attribute('href')
        data.append(twitter)
    except:
        data.append('Not found')
        print('Twitter not found')

    return data


def csv_view(data, filename="results.csv"):
    header = ["Company Name", "Phone", "Email", "Website", "Facebook", "Instagram", 'Twitter']
    with open(filename, "a", newline="", encoding="utf-8-sig") as f:
        writer = csv.writer(f)
        if f.tell() == 0:
            writer.writerow(header)
        writer.writerow(data)
    print(f"Saved one row into {filename}")



def load_urls(path):
    urls = []
    if path.lower().endswith(".txt"):
        with open(path, "r", encoding="utf-8") as f:
            for line in f:
                u = line.strip()
                if u:
                    urls.append(u)
    elif path.lower().endswith(".csv"):
        with open(path, "r", encoding="utf-8-sig") as f:
            reader = csv.reader(f)
            header = next(reader, [])
            url_idx = 0
            if header:
                for i, h in enumerate(header):
                    if h.strip().lower() == "url":
                        url_idx = i
                        break
                else:
                    urls.append(header[0]) if header[0].startswith("http") else None
            for row in reader:
                if row and row[url_idx].strip():
                    urls.append(row[url_idx].strip())
    else:
        print("Supported formats: .txt or .csv")
    return urls

def main():
    driver = None
    try:
        user_input = input("Enter a URL or path to file with URLs: ").strip()
        if os.path.isfile(user_input):
            urls = load_urls(user_input)
            if not urls:
                print("No URLs found in file")
                return
            driver = create_driver(url=urls[0])
            row = find_data(driver)
            csv_view(row)
            for u in urls[1:]:
                driver.get(u)
                row = find_data(driver)
                csv_view(row)
        else:
            driver = create_driver(url=user_input)
            row = find_data(driver)
            csv_view(row)
    finally:
        if driver:
            try:
                driver.quit()
            except Exception:
                pass

if __name__ == '__main__':
    main()
