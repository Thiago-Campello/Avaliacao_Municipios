from selenium import webdriver
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
import os

def configurar_driver_selenium():
    pasta_download = r'C:\dev\Projetos_Reais\Avaliacao_Municipios\data'
    perfil_selenium = r'C:\dev\Projetos_Reais\Avaliacao_Municipios\perfil_selenium'

    os.makedirs(perfil_selenium, exist_ok=True)

    opcoes = Options()

    opcoes.add_argument(f'user-data-dir={perfil_selenium}')
    # opcoes.add_argument('--disable-popup-blocking')

    prefs = {
        "download.default_directory": pasta_download,  # onde salvar os arquivos
        "download.prompt_for_download": False,         # não perguntar onde salvar
        "directory_upgrade": True,                     # atualizar se a pasta mudar
        "safebrowsing.enabled": True,                   # evitar bloqueio de segurança
        "profile.exit_type": "Normal",
        "profile.exited_cleanly": True
    }
    opcoes.add_experimental_option('prefs', prefs)
    opcoes.add_experimental_option("excludeSwitches", ["enable-automation", "enable-logging", "enable-crash-reporter"])

    servico = Service(ChromeDriverManager().install())
    navegador = webdriver.Chrome(service=servico, options=opcoes)
    return navegador, pasta_download