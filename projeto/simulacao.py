#simulacao.py
import metricas
import numpy as np
import cenario


def taxas_mr_zf_m(m_range, beta_k, gamma_k, rho_d, frac_downlink):

    taxas_mr = {}
    taxas_zf = {}

    for M in m_range:
        sinr_mr_k = metricas.sinr_mr(M, beta_k, gamma_k, rho_d)
        sinr_zf_k = metricas.sinr_zf(M, beta_k, gamma_k, rho_d)

        taxas_mr[M] = metricas.eficiencia_espectral(sinr_mr_k, frac_downlink)
        taxas_zf[M] = metricas.eficiencia_espectral(sinr_zf_k, frac_downlink)

        #taxa_total = taxas_mr[M].sum()

    return taxas_mr, taxas_zf

def precod_mr(g_est, gamma_k): #eq65
    M = g_est.shape[0]
    return g_est.conj()/np.sqrt(M*gamma_k)

def precod_zf(g_est, gamma_k): #65

    M, K = g_est.shape
    if M <= K:
        raise ValueError(f"M<=K")
    
    gtgc = g_est.T @ g_est.conj() #(GTG*)
    sq = np.diag(np.sqrt((M-K)*gamma_k)) #sqrt( (M-K)  Diagonalgamma)

    pesos = np.linalg.solve(gtgc, sq) #
    return g_est.conj()@pesos



def taxas_genie(rng, M, beta_k, gamma_k, rho_d, frac_downlink, n_r):


    if n_r < 1:
        raise ValueError("n_r<1")

    K = len(beta_k)
    soma_mr = np.zeros(K)
    soma_zf = np.zeros(K)

    for _ in range(n_r):
        g, g_est = cenario.canal__estimativa(rng, M, beta_k, gamma_k)

        a_mr = precod_mr(g_est, gamma_k)
        a_zf = precod_zf(g_est, gamma_k)

        sinr_mr = metricas.sinr_inst(g, a_mr, rho_d)
        sinr_zf = metricas.sinr_inst(g, a_zf, rho_d)

        soma_mr += metricas.eficiencia_espectral(sinr_mr, frac_downlink)
        soma_zf += metricas.eficiencia_espectral(sinr_zf, frac_downlink)

    return soma_mr/n_r, soma_zf/n_r


if __name__ == "__main__":

    rng = np.random.default_rng(3)
    M = 8
    beta_k = np.array([0.4, 0.7, 1.0])
    gamma_k = np.array([0.2, 0.5, 0.8])
    K = len(gamma_k)

    g, g_est = cenario.canal__estimativa(rng, M, beta_k, gamma_k)
    a_zf = precod_zf(g_est, gamma_k)

    ganho_estimado = g_est.T @ a_zf
    esperado = np.diag(np.sqrt((M - K) * gamma_k))

    print("ZF confere com a equação (65)?",
          np.allclose(ganho_estimado, esperado))
    print("Módulo dos ganhos no canal estimado:")
    print(np.round(np.abs(ganho_estimado), 3))
    print("Módulo dos ganhos no canal verdadeiro:")
    print(np.round(np.abs(g.T @ a_zf), 3))

    rho_d = 10.0  # Escala linear, equivalente a 10 dB
    a_mr = precod_mr(g_est, gamma_k)

    frac_downlink = 0.95

    g_teste, est_teste = cenario.canal__estimativa(
        np.random.default_rng(7), M, beta_k, gamma_k
    )
    mr_medio, zf_medio = taxas_genie(
        np.random.default_rng(7), M, beta_k, gamma_k,
        rho_d, frac_downlink, n_r=1
    )

    for nome, a, taxa_media in [
        ("MR", precod_mr(est_teste, gamma_k), mr_medio),
        ("ZF", precod_zf(est_teste, gamma_k), zf_medio),
    ]:
        sinr = metricas.sinr_inst(g_teste, a, rho_d)
        taxa_direta = metricas.eficiencia_espectral(sinr, frac_downlink)
        print(f"{nome}: média com N_R=1 confere?", np.allclose(taxa_media, taxa_direta))
    print("SINR instantânea MR:", metricas.sinr_inst(g, a_mr, rho_d))
    print("SINR instantânea ZF:", metricas.sinr_inst(g, a_zf, rho_d))    
