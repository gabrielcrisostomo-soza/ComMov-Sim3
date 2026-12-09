#main.py
import argparse

import analise_taxas
import analise_ruido_interferencia

import analise_usuarios
import validacao_homogenea

ANALISES = {
    "taxas": analise_taxas.executar,
    "ruido": analise_ruido_interferencia.executar,
    "usuarios": analise_usuarios.executar,
    "validacao": validacao_homogenea.executar
}

def main():
    parser = argparse.ArgumentParser(
        description="Executa uma análise de Massive MIMO."
    )
    parser.add_argument("analise",nargs="?",default="taxas",choices=ANALISES)
    args = parser.parse_args()
    ANALISES[args.analise]()

if __name__ == "__main__":
    main()