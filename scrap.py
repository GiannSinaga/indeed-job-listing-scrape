import undetected_chromedriver as uc
import csv 
import time

from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from urllib.parse import urljoin
from bs4 import BeautifulSoup

def scrape_indeed(keyword, location, max_pages=3):

    options = uc.ChromeOptions()
    options.add_argument("--window-size=1280,800")
    options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/5.36 (KHTML, like Gecko) Chrome/115.0.0.0 Safari/537.36")
    options.add_argument("--disable-popup-blocking")

    driver = uc.Chrome(options=options, version_main=151)
    results = []
    base_url = "https://id.indeed.com"


    url = f"{base_url}/jobs?q={keyword}&l={location}"
    driver.get(url)
    print("-> Please complete the captcha/verification in the browser that appears ")
    input("-> Press Enter if the verification is complete") 

    for page in range(max_pages):
        start = page * 10
        page_url = f"{base_url}/jobs?q={keyword}&l={location}&start={start}"
        print(f"Scrape Page {page+1}: {page_url}")
        driver.get(page_url)

        try:
            WebDriverWait(driver, 15).until(
                EC.presence_of_all_elements_located((By.CSS_SELECTOR, "div.job_seen_beacon"))
            )
        except Exception as e:
            print(f"Can't find job listing on page {page+1}. Error: {e}")
            break

        soup = BeautifulSoup(driver.page_source, "html.parser")
        
        job_cards = soup.select("div.job_seen_beacon")

        for job in job_cards:
            title_tag = job.select_one('a.jcs-JobTitle')
            company_tag = job.select_one('span[data-testid="company-name"]')
            location_tag = job.select_one('div[data-testid="text-location"]')
            
            job_title = title_tag.get_text(strip=True) if title_tag else "N/A"
            company_name = company_tag.get_text(strip=True) if company_tag else "N/A"
            job_location = location_tag.get_text(strip=True) if location_tag else "N/A"
            job_description = "N/A" 

            if title_tag and 'href' in title_tag.attrs:
                relative_url = title_tag['href']
                detail_page_url = urljoin(base_url, relative_url)
                
                print(f"    -> Visit the details page for '{job_title}'...")
                original_window = driver.current_window_handle
                driver.execute_script("window.open('');")

                WebDriverWait (driver, 10).until(EC.number_of_windows_to_be(2)) 

                for window_handle in driver.window_handles:
                    if window_handle != original_window:
                        driver.switch_to.window(window_handle)
                        break
                driver.get(detail_page_url)

                try:
                    WebDriverWait(driver, 10).until(
                        EC.presence_of_element_located((By.ID, "jobDescriptionText"))
                    )
                    detail_soup = BeautifulSoup(driver.page_source, "html.parser")
                    desc_tag = detail_soup.select_one("div#jobDescriptionText")
                    if desc_tag:
                        job_description = desc_tag.get_text(strip=True)
                except Exception as e:
                    print(f"Can't find the description. Error: {e}")
                
                driver.close()
                driver.switch_to.window(original_window)

            results.append({
                "Job Title": job_title,
                "Company Name": company_name,
                "Location": job_location,
                "Job Description": job_description
            })
            time.sleep(1)

    driver.quit()
    return results


keyword = input("Enter Keyword : ")  # Input the keyword here
location = input("Enter the location (e.g., Jakarta) : ")  # Input the location here

data = scrape_indeed(keyword, location, max_pages=3) 
print(f"Total data: {len(data)}")



# Save to CSV
with open("vacancies_indeed.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["Job Title", "Company Name", "Location","Job Description"])
    writer.writeheader()
    writer.writerows(data)

print("Dataset saved to vacancies_indeed.csv")
#


