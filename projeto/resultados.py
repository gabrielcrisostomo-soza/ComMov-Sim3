#resultados.py
import csv
from pathlib import Path


PASTA_DADOS = Path(__file__).resolve().parent / "dados"

# Rótulos
TAXA_TOTAL_POR_ANTENAS = "taxa_total_por_antenas"
COMPARACAO_GENIE_POR_ANTENAS = "comparacao_genie_por_antenas"
RUIDO_INTERFERENCIA = "ruido_interferencia_por_snr_borda"
CARGA_USUARIOS = "eficiencia_por_numero_usuarios"
VALIDACAO_HOMOGENEA = "validacao_canal_homogeneo"

def salvar_resultados(rotulo, colunas, linhas):

    PASTA_DADOS.mkdir(exist_ok=True)
    caminho = PASTA_DADOS / f"{rotulo}.csv"

    with caminho.open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(colunas)
        escritor.writerows(linhas)

    print(f"dados salvos em {caminho}")
    return caminho


def carregar_resultados(rotulo):

    caminho = PASTA_DADOS / f"{rotulo}.csv"

    with caminho.open(encoding="utf-8", newline="") as arquivo:
        return list(csv.DictReader(arquivo))