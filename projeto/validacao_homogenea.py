import numpy as np

import cenario
import simulacao
import resultados

def executar():
    valores_m = (50, 100, 150, 200, 250, 300, 350, 400)
    K = 10
    beta_k = np.ones(K)
    tau_p = K
    rho_u = 1.0          # 0 dB
    rho_d = 10.0         # 10 dB
    frac_downlink = 1.0  # Convenção da Figura 10
    n_r = 1000
    linhas = []

    gamma_k = cenario.var_estimador_mmse(beta_k, tau_p, rho_u)

    # A função de forma fechada já aceita todos os valores de M.
    taxas_mr, taxas_zf = simulacao.taxas_mr_zf_m(
        valores_m, beta_k, gamma_k, rho_d, frac_downlink
    )

    for M in valores_m:
        # Reiniciar a semente por ponto reproduz o teste isolado em M=100.
        rng_canal = np.random.default_rng(4)

        mr_genie, zf_genie = simulacao.taxas_genie(
            rng_canal, M, beta_k, gamma_k, rho_d, frac_downlink, n_r
        )

        linhas.append((
            M,
            taxas_mr[M].sum(),
            taxas_zf[M].sum(),
            mr_genie.sum(),
            zf_genie.sum(),
            rho_d,
            n_r,
        ))

    resultados.salvar_resultados(
        rotulo=resultados.VALIDACAO_HOMOGENEA,
        colunas=["M", "MR", "ZF", "MR_genie", "ZF_genie", "rho_d", "N_R"],
        linhas=linhas,
    )