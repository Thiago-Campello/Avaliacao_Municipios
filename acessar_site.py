from selenium.webdriver.support import expected_conditions as EC 
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
from fechar_widget_suporte import fechar_widget_suporte
import os
from dotenv import load_dotenv

load_dotenv()

def acessar_esusfeedback(navegador, municipio):
    espera = WebDriverWait(navegador, 10)

    user = os.getenv('LOGIN_ESUSFEEDBACK')
    password = os.getenv('SENHA_ESUSFEEDBACK')

    navegador.get('https://esusfeedback.com.br/login')
    navegador.maximize_window()

    


    # Aceitar os Cookies
    try:
        cookies = WebDriverWait(navegador, 1.5).until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="cookies"]/div/div[2]/button[2]'))
        )
        cookies.click()
    except:
        print('Botão de cookies não apareceu...')


    # Preencher o usuário
    login = espera.until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="form"]/span/form/div[2]/span/div[1]/input'))
    )
    login.send_keys(user)
    print('Login preenchido com sucesso')


    # Botão de continuar
    navegador.find_element('xpath', '//*[@id="form"]/span/form/div[3]/button').click() 


    # Escolher o município de Areia como o primeiro acesso
    if(municipio == 'Escada'):
        valor = '2605202-2'
    elif(municipio == 'Cabo de Santo Agostinho'):
        valor = '2602902-2'
    elif(municipio == 'Areia'):
        valor = '2501104-2'
    elif(municipio == 'Ribeirão'):
        valor = '2611804-2'
    elif(municipio == 'Itacuruba'):
        valor = '2607406-2'

    select_element = WebDriverWait(navegador, 10).until(
        EC.visibility_of_element_located((By.XPATH, '//*[@id="form"]/span/form/div[3]/div/select'))
    )
    select = Select(select_element)
    select.select_by_value(valor)
    print('Município selecionado')


    # Preencher Senha
    senha = espera.until(
        EC.element_to_be_clickable((By.XPATH, '//*[@id="form"]/span/form/div[4]/div/input'))
    )
    senha.send_keys(password)
    print('Senha preenchida com sucesso')


    # Botão de fazer Login
    navegador.find_element('xpath', '//*[@id="form"]/span/form/div[6]/button[2]/span').click() 


    # Fechar tela de suporte
    #fechar_widget_suporte(navegador)