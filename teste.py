from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC 
from selenium.webdriver.common.by import By
from bs4 import BeautifulSoup
import time
import pandas as pd

def teste(navegador):
    time.sleep(5)
    navegador.get('https://esusfeedback.com.br/desempenho-por-equipe/geral')

    # Aguarda o carregamento da tabela no DOM
    WebDriverWait(navegador, 10).until(EC.presence_of_element_located((By.TAG_NAME, "table")))

    # Espera adicional se necessário (JavaScript lento)
    time.sleep(2)

    # 3. Extrai o HTML da página
    html = navegador.page_source

    # 4. Usa BeautifulSoup para extrair os dados da tabela
    soup = BeautifulSoup(html, "html.parser")
    table = soup.find("table")

    # 5. Extrai as linhas e colunas
    data = []
    for row in table.tbody.find_all("tr"):
        cols = [col.text.strip() for col in row.find_all("td")]
        if cols:  # Evita linhas vazias
            data.append(cols)

    # 6. Converte para DataFrame do pandas (opcional)
    columns = ["Ordem", "Equipe", "INE", "I1", "I2", "I3", "I4", "I5", "I6", "I7", "I8", "Meta", "Competência"]
    df = pd.DataFrame(data, columns=columns)

    print(df)