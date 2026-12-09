from pathlib import Path
from math import log10

import matplotlib.pyplot as plt
import cenario
import parametros as p
import resultados
import numpy as np


PASTA_FIGURAS = Path(__file__).resolve().parent / "figuras"

# Largura para uma coluna do relatório IEEE e altura para a legenda.
TAMANHO_FIGURA = (3.5, 3.3)

CORES = {
    "MR": "#008940",
    "ZF": "#003A63",
}


def legenda_acima(ax, titulo=None):
    ax.legend(
        title=titulo,
        loc="lower center",
        bbox_to_anchor=(0.5, 1.02),
        ncol=2,
        fontsize=8,
        title_fontsize=8,
        frameon=False,
        columnspacing=1.2,
        handlelength=1.8,
        borderaxespad=0,
    )


def salvar_figura(fig, rotulo):
    PASTA_FIGURAS.mkdir(exist_ok=True)

    fig.savefig(PASTA_FIGURAS / f"{rotulo}.pdf", bbox_inches="tight")
    fig.savefig(PASTA_FIGURAS / f"{rotulo}.png", dpi=300, bbox_inches="tight")


def grafico_taxa_total_por_antenas():
    rotulo = resultados.TAXA_TOTAL_POR_ANTENAS
    linhas = resultados.carregar_resultados(rotulo)


    antenas = [int(linha["M"]) for linha in linhas]
    mr = [float(linha["MR"]) for linha in linhas]
    zf = [float(linha["ZF"]) for linha in linhas]

    fig, ax = plt.subplots(figsize=TAMANHO_FIGURA, constrained_layout=True)

    estilo_rho_d = "-"

    ax.plot(
        antenas, mr,
        color=CORES["MR"], linestyle=estilo_rho_d, marker="o",
        label="MR", linewidth=1.5, markersize=5,
    )
    ax.plot(
        antenas, zf,
        color=CORES["ZF"], linestyle=estilo_rho_d, marker="s",
        label="ZF", linewidth=1.5, markersize=5,
    )

    # ax.set_xscale("log", base=2)
    # ax.set_xticks(antenas, labels=[str(m) for m in antenas])
    ax.set_xscale("linear")
    ax.set_xticks([16, 64, 128, 192, 256])

    ax.set_xlabel("Número de antenas $M$")
    ax.set_ylabel("Eficiência espectral total (bit/s/Hz)")
    ax.set_ylim(bottom=0)
    ax.set_axisbelow(True)
    ax.grid(True, linestyle=":", linewidth=0.6)

    titulo_legenda = None
    # rho_d = float(linhas[0]["rho_d"])
    # rho_d_db = 10 * log10(rho_d)
    # titulo_legenda = rf"$\rho_d = {rho_d_db:.1f}$ dB"
    legenda_acima(ax, titulo_legenda)

    salvar_figura(fig, rotulo)
    plt.show()


def grafico_comparacao_genie():
    rotulo = resultados.COMPARACAO_GENIE_POR_ANTENAS
    linhas = resultados.carregar_resultados(rotulo)

    antenas = [int(linha["M"]) for linha in linhas]

    fig, ax = plt.subplots(figsize=TAMANHO_FIGURA, constrained_layout=True)

    for metodo, marcador in [("MR", "o"), ("ZF", "s")]:
        cor = CORES[metodo]
        limitante = [float(linha[metodo]) for linha in linhas]
        genie = [float(linha[f"{metodo}_genie"]) for linha in linhas]


        ax.plot(
            antenas, limitante,
            color=cor, linestyle="-", linewidth=1.5,
            label=f"{metodo}, limitante",
        )


        ax.plot(
            antenas, genie,
            color=cor, linestyle="none",
            marker=marcador, markerfacecolor="none", markersize=4.5,
            label=f"{metodo}, genie-aided",
        )

    ax.set_xscale("linear")
    ax.set_xticks(antenas)
    rotulos = ax.get_xticklabels()
    rotulos[0].set_ha("right")  # 16: texto à esquerda da marca
    #rotulos[1].set_ha("left")   # 32: texto à direita da marca
    ax.set_xlabel("Número de antenas $M$")
    ax.set_ylabel("Eficiência espectral total (bit/s/Hz)")
    ax.set_ylim(bottom=0)
    ax.set_axisbelow(True)
    ax.grid(True, linestyle=":", linewidth=0.6)

    titulo_legenda = None
    # rho_d_db = 10 * log10(float(linhas[0]["rho_d"]))
    # titulo_legenda = rf"$\rho_d = {rho_d_db:.1f}$ dB"
    legenda_acima(ax, titulo_legenda)

    salvar_figura(fig, rotulo)
    plt.show()

def grafico_ruido_interferencia():
    rotulo = resultados.RUIDO_INTERFERENCIA
    linhas = resultados.carregar_resultados(rotulo)

    snr_borda_db = [float(linha["snr_borda_db"]) for linha in linhas]
    mr = [float(linha["MR"]) for linha in linhas]
    zf = [float(linha["ZF"]) for linha in linhas]

    M = int(linhas[0]["M"])
    K = int(linhas[0]["K"])

    fig, ax = plt.subplots(figsize=TAMANHO_FIGURA, constrained_layout=True)

    ax.plot(
        snr_borda_db, mr,
        color=CORES["MR"], linestyle="-", marker="o",
        linewidth=1.5, markersize=5, label="MR",
    )
    ax.plot(
        snr_borda_db, zf,
        color=CORES["ZF"], linestyle="-", marker="s",
        linewidth=1.5, markersize=5, label="ZF",
    )

    ax.set_xticks(snr_borda_db)
    ax.set_xlabel("SNR de downlink na borda (dB)")
    ax.set_ylabel("Eficiência espectral total (bit/s/Hz)")
    ax.set_ylim(bottom=0)
    ax.set_axisbelow(True)
    ax.grid(True, linestyle=":", linewidth=0.6)

    legenda_acima(ax, titulo=rf"$M={M},\ K={K}$")
    salvar_figura(fig, rotulo)
    plt.show()


def grafico_carga_usuarios():
    rotulo = resultados.CARGA_USUARIOS
    linhas = resultados.carregar_resultados(rotulo)

    usuarios = [int(linha["K"]) for linha in linhas]
    mr = [float(linha["MR"]) for linha in linhas]
    zf = [float(linha["ZF"]) for linha in linhas]

    M = int(linhas[0]["M"])
    snr_borda_db = float(linhas[0]["snr_borda_db"])

    fig, ax = plt.subplots(figsize=TAMANHO_FIGURA, constrained_layout=True)

    ax.plot(
        usuarios, mr,
        color=CORES["MR"], linestyle="-", marker="o",
        linewidth=1.5, markersize=5, label="MR",
    )
    ax.plot(
        usuarios, zf,
        color=CORES["ZF"], linestyle="-", marker="s",
        linewidth=1.5, markersize=5, label="ZF",
    )

    ax.set_xticks(usuarios)
    ax.set_xlabel("Número de usuários $K$")
    ax.set_ylabel("Eficiência espectral total (bit/s/Hz)")
    ax.set_ylim(bottom=0)
    ax.set_axisbelow(True)
    ax.grid(True, linestyle=":", linewidth=0.6)

    legenda_acima(ax, titulo=rf"$M={M}$, SNR na borda = {snr_borda_db:g} dB")
    salvar_figura(fig, rotulo)
    plt.show()

def grafico_media_usuario():
    rotulo = resultados.CARGA_USUARIOS
    linhas = resultados.carregar_resultados(rotulo)

    usuarios = [int(linha["K"]) for linha in linhas]
    mr = [float(linha["MR"]) / int(linha["K"]) for linha in linhas]
    zf = [float(linha["ZF"]) / int(linha["K"]) for linha in linhas]

    M = int(linhas[0]["M"])
    snr_borda_db = float(linhas[0]["snr_borda_db"])

    fig, ax = plt.subplots(figsize=TAMANHO_FIGURA, constrained_layout=True)

    ax.plot(
        usuarios, mr,
        color=CORES["MR"], linestyle="-", marker="o",
        linewidth=1.5, markersize=5, label="MR",
    )
    ax.plot(
        usuarios, zf,
        color=CORES["ZF"], linestyle="-", marker="s",
        linewidth=1.5, markersize=5, label="ZF",
    )

    ax.set_xticks(usuarios)
    ax.set_xlabel("Número de usuários $K$")
    ax.set_ylabel("Eficiência média por usuário (bit/s/Hz)")
    ax.set_ylim(bottom=0)
    ax.set_axisbelow(True)
    ax.grid(True, linestyle=":", linewidth=0.6)

    legenda_acima(ax, titulo=rf"$M={M}$, SNR na borda = {snr_borda_db:g} dB")
    salvar_figura(fig, "eficiencia_media_por_usuario")
    plt.show()


if __name__ == "__main__":
    #grafico_taxa_total_por_antenas()
    #grafico_comparacao_genie()
    #grafico_ruido_interferencia()
    #grafico_carga_usuarios()
    grafico_media_usuario()
