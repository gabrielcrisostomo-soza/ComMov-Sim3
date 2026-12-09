#analise_taxas.py
import parametros as p
import cenario
import metricas
import simulacao
import resultados
import numpy as np
import csv
from pathlib import Path


def executar():

    K = p.K_FIXO
    rng = np.random.default_rng(3)

    totais_mr = np.zeros((p.N_D, len(p.M_VALUE)))
    totais_zf = np.zeros((p.N_D, len(p.M_VALUE)))

    totais_mr_genie = np.zeros_like(totais_mr)
    totais_zf_genie = np.zeros_like(totais_zf)

    rng_canal = np.random.default_rng(4)



    ##testes
    #for M in p.M_VALUE:
    #    if M <= K:
    #        raise ValueError(f"ZF exige M > K. M={M} K={K}")
    #
    #    print(f"M={M} K={K}")


    #pl_borda_db = cenario.perda_percurso_db(p.RADIUS, p.D0_M, p.PL_D0_DB, p.LOSS_N) # teste distancia = 500


    #snr_dl = p.BS_PD_DBM - pl_borda_db - p.NOISE_DBM
    #snr_ul = p.US_PU_DBM - pl_borda_db - p.NOISE_DBM


    #print(f"Ruído:            {p.NOISE_DBM:.2f} dBm")
    #print(f"Perda na borda:   {pl_borda_db:.2f} dB")
    #print(f"SNR de downlink:  {snr_dl:.2f} dB")
    #print(f"SNR de uplink:    {snr_ul:.2f} dB")

    ##############################################################


    for n_d in range(p.N_D):

        distancias = cenario.distancias_rng(rng, p.K_FIXO, p.MIN_DIST, p.RADIUS) #eq 56
        perda_k_db, sombra_k_db, beta_k = cenario.desv_larga_escala(rng, distancias, p.SHADOW_DB) #
        gamma_k = cenario.var_estimador_mmse(beta_k, p.TAU_P, p.RHO_U)


        taxas_mr, taxas_zf = simulacao.taxas_mr_zf_m(p.M_VALUE, beta_k, gamma_k, p.RHO_D, p.FRAC_DOWNLINK)

        for coluna, M in enumerate(p.M_VALUE):
            #limitante endurecimento
            totais_mr[n_d, coluna] = taxas_mr[M].sum()
            totais_zf[n_d, coluna] = taxas_zf[M].sum()

            #genie aided
            taxas_mr_genie, taxas_zf_genie = simulacao.taxas_genie(rng_canal, M, beta_k, gamma_k, p.RHO_D, p.FRAC_DOWNLINK, p.N_R)
            totais_mr_genie[n_d, coluna] = taxas_mr_genie.sum()
            totais_zf_genie[n_d, coluna] = taxas_zf_genie.sum()
            
        
    media_mr = totais_mr.mean(axis=0)
    media_zf = totais_zf.mean(axis=0)

    media_mr_genie = totais_mr_genie.mean(axis=0)
    media_zf_genie = totais_zf_genie.mean(axis=0)    

    #for coluna, M in enumerate(p.M_VALUE):
    #    print(
    #        f"M = {M:3d} | "
    #        f"MR = {media_mr[coluna]:.2f} | "
    #        f"MR genie = {media_mr_genie[coluna]:.2f} | "
    #        f"ZF = {media_zf[coluna]:.2f} | "
    #        f"ZF genie = {media_zf_genie[coluna]:.2f} bit/s/Hz"
    #    )

    resultados.salvar_resultados(
        rotulo=resultados.COMPARACAO_GENIE_POR_ANTENAS,
        colunas=["M", "MR", "MR_genie", "ZF", "ZF_genie", "rho_d", "N_D", "N_R"],
        linhas=[
            (
                M,
                media_mr[coluna],
                media_mr_genie[coluna],
                media_zf[coluna],
                media_zf_genie[coluna],
                p.RHO_D,
                p.N_D,
                p.N_R,
            )
            for coluna, M in enumerate(p.M_VALUE)
        ],
    )


    #print("Distâncias (m):", distancias.round(1))
    #print("Perdas de percurso (dB):", perda_k_db.round(2))
    #print("Sombreamento (dB):", sombra_k_db.round(2))
    #print("Beta (linear):", beta_k)
    #print("Gamma (linear):", gamma_k)
    #print("Gamma / Beta:", (gamma_k / beta_k).round(3))
    #print(f"ruido:{p.NOISE_DBM:.2f} dBm")
    ##testes
    #for M in p.M_VALUE:
    #    if M <= K:
    #        raise ValueError(f"ZF exige M > K. M={M} K={K}")
    #
    #    print(f"M={M} K={K}")