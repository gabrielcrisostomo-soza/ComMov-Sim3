import parametros as p
import simulacao
import cenario
import numpy as np
import resultados

def executar():

    linhas = []

    M = p.M_FIXO
    rho_d = cenario.rho_d__snr_borda(p.SNR_BORDA_DB_FIXA)

    for K in p.K_VALUE:

        tau_p = K
        frac_downlink = (p.BLOCK_C - tau_p)/p.BLOCK_C

        rng = np.random.default_rng(3)
        soma_mr = 0.0
        soma_zf = 0.0

        for n_d in range(p.N_D):
            distancias = cenario.distancias_rng(rng, K, p.MIN_DIST, p.RADIUS)
            perda_k_db, sombra_k_db, beta_k = cenario.desv_larga_escala(rng, distancias, p.SHADOW_DB)
            gamma_k = cenario.var_estimador_mmse(beta_k, tau_p, p.RHO_U)

            taxas_mr, taxas_zf = simulacao.taxas_mr_zf_m([M], beta_k, gamma_k, rho_d, frac_downlink)

            soma_mr += taxas_mr[M].sum()
            soma_zf += taxas_zf[M].sum()            

        media_mr = soma_mr / p.N_D
        media_zf = soma_zf / p.N_D
        
        linhas.append((K, M, tau_p, frac_downlink,p.SNR_BORDA_DB_FIXA, media_mr, media_zf, p.N_D,))



        print(
            f"M = {M:3d} | K = {K:2d} | fração DL = {frac_downlink:.3f} | "
            f"MR = {media_mr:.2f} | ZF = {media_zf:.2f} bit/s/Hz"
        )        

    resultados.salvar_resultados(
    rotulo=resultados.CARGA_USUARIOS,
    colunas=["K", "M", "tau_p", "frac_downlink", "snr_borda_db", "MR", "ZF", "N_D"],
    linhas=linhas)