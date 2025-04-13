from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from mover_arquivo_pasta_designada import mover_arquivo
from fechar_widget_suporte import fechar_widget_suporte
import time

def baixar_dados_indicadores_previne(navegador, pasta_download, caminho_destino_indicadores):
    print('Iniciando download dos dados do Previne...')
    espera = WebDriverWait(navegador, 10)


    # Abrir tela de Desempenho por Equipe - Indicadores Previne
    navegador.get('https://esusfeedback.com.br/desempenho-por-equipe/geral')


    # Fechar widget de suporte
    fechar_widget_suporte(navegador)


    # Clicar no Botão para baixar XLS dos Indicadores
    try:
        botao_download = espera.until(
            EC.element_to_be_clickable((By.CLASS_NAME, "btn-xls"))
        )
        botao_download.click()
        navegador
        print('Botão de download clicado pelo Selenium')
    except:
        navegador.execute_script('arguments[0].click()', botao_download)
        print('Botão de download clicado pelo JavaScript')

    # Mover arquivo para pasta correta do município
    mover_arquivo(pasta_download, caminho_destino_indicadores)



def baixar_dados_indicadores_cofinanciamento(navegador, pasta_download, caminho_destino_cofinanciamento):
    print('Iniciando download dos dados do Cofinanciamento...')
    espera = WebDriverWait(navegador, 10)


    # Acessar página de Escores do Cofinanciamento
    navegador.get('https://esusfeedback.com.br/diagnostico-situacional')


    # Fechar widget de suporte
    fechar_widget_suporte(navegador)

    navegador.implicitly_wait(1.5)

    # Clicando no botão Escore
    try:
        btn_escore = espera.until(
            EC.element_to_be_clickable((By.XPATH, "//a[contains(@class, 'nav-link') and contains(., 'Escore')]"))
        )
        btn_escore.click()
        print('Campo escore clicado normalmente')
    except:
        navegador.execute_script('arguments[0].click()', btn_escore)
        print('Campo escore clicado pelo JS')


    # Aguardando 1 seg
    navegador.implicitly_wait(1.5)


    # Clicando no campo Período
    try:
        campo_periodo = espera.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'div.vs__selected-options'))
        )
        campo_periodo.click()
        print('Campo período clicado normalmente')
    except:
        campo_periodo = navegador.find_element(By.CSS_SELECTOR, 'div.vs__selected-options')
        navegador.execute_script('arguments[0].click()', campo_periodo)
        print('Campo período clicado pelo JS')


    # Aguardando 1 seg
    navegador.implicitly_wait(1.5)


    # Selecionando a primeira opção do campo Período
    try:
        input_pesquisa = espera.until(
            EC.element_to_be_clickable((By.CSS_SELECTOR, 'input.vs__search'))
        )
        input_pesquisa.send_keys(Keys.ENTER)
        print('Campo input clicado normalmente')
    except:
        input_pesquisa = navegador.find_element(By.CSS_SELECTOR, 'input.vs__search')
        navegador.execute_script('arguments[0].click()', input_pesquisa)
        print('Campo input clicado pelo JS')


    # Aguardando 1 seg
    navegador.implicitly_wait(1.5)


    # Clicar no Botão para baixar XLS dos Escores
    # try:
    #     btn_download = espera.until(
    #         EC.presence_of_element_located((By.XPATH, "//button[contains(@class, 'dropdown-toggle') and normalize-space()='Exportar']"))
    #     )
    # except Exception as e:
    #     print(f"Falhou ao esperar botão EXPORTAR: {e}")
    #     try:
    #         # Tentativa sem espera explícita
    #         btn_download = navegador.find_element(By.XPATH, "//button[contains(@class, 'dropdown-toggle') and normalize-space()='Exportar']")
    #     except Exception as e:
    #         print(f"Falhou ao localizar diretamente: {e}")
    #         btn_download = None

    # # Se encontrou, tenta clicar
    # if btn_download:
    #     try:
    #         btn_download.click()
    #         print('Clicado normalmente (com .click())')
    #     except:
    #         navegador.execute_script("arguments[0].click();", btn_download)
    #         print('Clicado via JavaScript (com execute_script())')
    # else:
    #     print('❌ Não foi possível encontrar o botão EXPORTAR')

    try:
        btn_xls = espera.until(
            EC.presence_of_element_located((By.CSS_SELECTOR, 'div.dropdown-files-xls'))
        )
        navegador.execute_script('arguments[0].click()', btn_xls)

    except Exception as e:
        print(f'Não foi possível clicar diretamente no botão XLS: {e}')


    # Mover arquivo para pasta correta do município
    mover_arquivo(pasta_download, caminho_destino_cofinanciamento)