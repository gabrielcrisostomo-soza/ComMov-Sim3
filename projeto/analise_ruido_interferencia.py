#analise ruido interferencia
import numpy as np

import cenario
import parametros as p
import simulacao
import resultados


def executar():

    M = p.M_FIXO
    rng = np.random.default_rng(3)

    rho_d_values = []
    for snr_borda_db in p.SNR_BORDA_DL_DB:
        rho_d = cenario.rho_d__snr_borda(snr_borda_db)
        rho_d_values.append(rho_d)


    soma_mr = np.zeros(len(rho_d_values))
    soma_zf = np.zeros(len(rho_d_values))

    for n_d in range(p.N_D):

        distancias = cenario.distancias_rng(rng, p.K_FIXO, p.MIN_DIST, p.RADIUS)
        perda_k_db, sombra_k_db, beta_k = cenario.desv_larga_escala(rng, distancias, p.SHADOW_DB)
        gamma_k = cenario.var_estimador_mmse(beta_k, p.TAU_P, p.RHO_U)


        for coluna, rho_d in enumerate(rho_d_values):
            snr_db = p.SNR_BORDA_DL_DB[coluna]

            taxas_mr, taxas_zf = simulacao.taxas_mr_zf_m([M], beta_k, gamma_k, rho_d, p.FRAC_DOWNLINK)

            total_mr = taxas_mr[M].sum()
            total_zf = taxas_zf[M].sum()

            soma_mr[coluna] += total_mr
            soma_zf[coluna] += total_zf

            # Conferência temporária do primeiro cenário.
            if n_d == 0:
                print(
                    f"Primeiro cenário | M = {M} | SNR na borda = {snr_db:3d} dB | "
                    f"MR = {total_mr:.2f} | ZF = {total_zf:.2f} bit/s/Hz"
                )

    media_mr = soma_mr/p.N_D
    media_zf = soma_zf/p.N_D
    
    #print(f"\nMédia de {p.N_D} cenários")
    #for coluna, snr_db in enumerate(p.SNR_BORDA_DL_DB):
    #    print(
    #        f"M = {M} | SNR na borda = {snr_db:3d} dB | "
    #        f"MR = {media_mr[coluna]:.2f} | "
    #        f"ZF = {media_zf[coluna]:.2f} bit/s/Hz"
    #    )     
    linhas = []
    for coluna, snr_db in enumerate(p.SNR_BORDA_DL_DB):
        linhas.append((
            snr_db,
            rho_d_values[coluna],
            media_mr[coluna],
            media_zf[coluna],
            M,
            p.K_FIXO,
            p.N_D,
        ))

    resultados.salvar_resultados(
        rotulo=resultados.RUIDO_INTERFERENCIA,
        colunas=["snr_borda_db", "rho_d", "MR", "ZF", "M", "K", "N_D"],
        linhas=linhas,
    )
       

