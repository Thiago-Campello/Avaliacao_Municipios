import pandas as pd

colunas = ['NOME DA EQUIPE', 'Pré-Natal (6 consultas) (%)', 'Pré-Natal (Sífilis e HIV) (%)', 'Gestantes Saúde Bucal (%)', 'Cobertura Citopatológico (%)', 'Cobertura Polio e Penta (%)', 'Hipertensão (PA Aferida) (%)', 'Diabetes (Hemoglobina Glicada) (%)', 'ISFE', 'DESEMPENHO']

def gerar_dataframe(caminho_arquivo):
    try:
        df = pd.read_html(caminho_arquivo, encoding='utf-8')[0]
        df = df[colunas]
        df = df.fillna(0)
        return df
    except Exception as e:
        print(f'Não foi possível ler o arquivo {caminho_arquivo}. {e}')