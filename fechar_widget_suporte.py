from selenium.webdriver.support import expected_conditions as EC 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
import time

def fechar_widget_suporte(navegador):
    espera = WebDriverWait(navegador, 10)
    try:
        tela_suporte = espera.until(
            EC.element_to_be_clickable((By.XPATH, '/html/body/div[1]/div/div/div[2]/div/div[2]/button'))
        )
        tela_suporte.click()
        print('Tela de suporte fechada pelo selenium')
    except:
        navegador.execute_script('arguments[0].click', tela_suporte)
        print('Tela de suporte fechada pelo JavaScript')
    finally:
        time.sleep(1)