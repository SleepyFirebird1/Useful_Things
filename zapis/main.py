from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from datetime import datetime, timedelta
import time
import os


# Ścieżka do WebDrivera
driver_path = (
    "/Users/sleepyfirebird/Studia/Repozytoria/Zapis/chromedriver-mac-x64/chromedriver"
)
# Oblicznie id
start_date = datetime(2025, 5, 12)
current_date = datetime.now()

delta_days = (current_date - start_date).days
weeks = delta_days // 7

id_fat_killer = 34072911
id_fat_killer += weeks + 1
id_fat_killer = str(id_fat_killer)

id_pilates = 34073973
id_pilates += weeks + 1
id_pilates = str(id_pilates)

id_test = 34073124
id_test += weeks + 1
id_test = str(id_test)
# Menu
message = """1) Fat Killer
2) Pilates
3) Test"""
print(message)
classes = input("Podaj nazwę zajęć: ")
if classes == "1":
    classes_id = f'//*[@*[local-name()="meta:id"]="{id_fat_killer}"]'
elif classes == "2":
    classes_id = f'//*[@*[local-name()="meta:id"]="{id_pilates}"]'
elif classes == "3":
    classes_id = f'//*[@*[local-name()="meta:id"]="{id_test}"]'
now = datetime.now()
midnight = now.replace(hour=0, minute=0, second=10, microsecond=0)
if now > midnight:
    midnight += timedelta(days=1)
delta = (midnight - now).total_seconds()
print("Czekam")
time.sleep(delta)

# Tworzenie obiektu service
service = Service(driver_path)

# Inicjalizacja WebDrivera z użyciem Service
driver = webdriver.Chrome(service=service)

# Otwarcie strony
driver.get(
    "https://fabrykaformy-poznanpasazrondo.cms.efitness.com.pl/Login/SystemLogin?returnurl=https%3A%2F%2Ffabrykaformy-poznanpasazrondo.cms.efitness.com.pl%2Fkalendarz-zajec"
)
user_name = driver.find_element(By.NAME, "Login")
user_name.send_keys("zuzannarobak@icloud.com")
password = driver.find_element(By.NAME, "Password")
password.send_keys("Czarnobyl.1234!")
login_button = driver.find_element(By.NAME, "SubmitCredentials")
login_button.click()

# Oczekiwanie na elementy
wait = WebDriverWait(driver, 10)
a_right = wait.until(EC.presence_of_element_located((By.XPATH, '//*[@title="Dalej"]')))
a_right.click()
classes = wait.until(EC.presence_of_element_located((By.XPATH, classes_id)))
classes.click()
register = wait.until(
    EC.presence_of_element_located((By.XPATH, '//*[@title="Zapisz się"]'))
)
register.click()
time.sleep(3)
driver.close()
os.system("pmset sleepnow")
