import time
import random
import os
import pandas as pd
from datetime import datetime

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from webdriver_manager.chrome import ChromeDriverManager


# -----------------------------
# HUMAN LIKE DELAY
# -----------------------------

def human_delay(a=3,b=7):
    time.sleep(random.uniform(a,b))


# -----------------------------
# START BROWSER
# -----------------------------

options = webdriver.ChromeOptions()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(
    service=Service(ChromeDriverManager().install()),
    options=options
)

wait = WebDriverWait(driver,10)


# -----------------------------
# JOB ROLES
# -----------------------------

roles = [
    "Python Developer",
    "Machine Learning Engineer",
    "AI Engineer",
    "Data Scientist"
]


# -----------------------------
# SAVE FILE
# -----------------------------

file = "jobs_found.csv"

if not os.path.exists(file):
    df = pd.DataFrame(columns=["company","role","date"])
    df.to_csv(file,index=False)


def save_job(company,role):

    df = pd.read_csv(file)

    if company not in df["company"].values:

        new = {
            "company":company,
            "role":role,
            "date":datetime.today().strftime("%Y-%m-%d")
        }

        df = pd.concat([df,pd.DataFrame([new])])
        df.to_csv(file,index=False)

        print("Saved:",company)


# =====================================================
# OPEN INDEED
# =====================================================

driver.get("https://in.indeed.com")

print("If CAPTCHA appears, solve it in the browser.")

input("Press ENTER after solving CAPTCHA...")


# =====================================================
# SEARCH JOBS
# =====================================================

for role in roles:

    print("\nSearching:",role)

    try:

        search = wait.until(
            EC.presence_of_element_located((By.NAME,"q"))
        )

        search.clear()

        human_delay()

        search.send_keys(role)

        human_delay()

        search.submit()

        human_delay(5,8)


        # scroll like human
        for i in range(3):
            driver.execute_script("window.scrollBy(0,600)")
            human_delay(2,4)


        jobs = driver.find_elements(By.CSS_SELECTOR,"h2.jobTitle")

        for job in jobs[:10]:

            title = job.text

            print("Found:",title)

            job.click()

            human_delay(4,8)

            try:
                company = driver.find_element(
                    By.CSS_SELECTOR,"span.companyName"
                ).text
            except:
                company = "Unknown"

            save_job(company,role)

    except:
        print("Search failed for:",role)


print("\nJob search finished.")

driver.quit()