import shutil
import time
import glob
import os

def mover_arquivo(pasta_download, caminho_destino, timeout=30):
    try:
        arquivo_encontrado = None
        while timeout > 0:
            arquivos_xls = glob.glob(os.path.join(pasta_download, '*.xls'))
            if arquivos_xls:
                arquivo_encontrado = arquivos_xls[0]  # Pega o primeiro que aparecer
                break
            time.sleep(1)
            timeout -= 1

        if arquivo_encontrado:
            shutil.move(arquivo_encontrado, caminho_destino)
            print('Arquivo movido com sucesso!')
        else:
            print('Arquivo não encontrado após o tempo limite.')
    except Exception as e:
        print(f'Não foi possível mover o arquivo: {e}')
    finally:
        time.sleep(1)