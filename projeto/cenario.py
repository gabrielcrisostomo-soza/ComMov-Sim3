#cenario.py
import parametros as p
import numpy as np


#desvanecimento larga escala - modelo close-in perda de percurso
def perda_percurso_db(distance, d0, pl_d0_db, n):   #eq57
    return pl_d0_db + 10*n*np.log10(distance/d0)

def distancias_rng(rng, k, r_min, radius): #eq56
    return np.sqrt(rng.uniform(r_min**2, radius**2, size=k))

def sombreamento_rng(rng, k, sig_sh): #eq 58
    return rng.normal(loc=0, scale=sig_sh, size=k)

def desv_larga_escala(rng, distancias, sigma_sh):
    perdas = perda_percurso_db(distancias, p.D0_M, p.PL_D0_DB, p.LOSS_N)
    sombras = sombreamento_rng(rng, distancias.size, sigma_sh)
    ganho_db = -perdas + sombras
    betas = 10 ** (ganho_db/10)

    return perdas, sombras, betas


#estimacao canal

def var_estimador_mmse(beta, tau_p, rho_u): #eq 61
    snr_piloto = tau_p*rho_u*beta
    return beta*snr_piloto/(1 + snr_piloto)

def canal__estimativa(rng, M, beta_k, gamma_k):
    K = len(beta_k)
    forma = (M, K)

    h1 = (rng.standard_normal(forma) + 1j*rng.standard_normal(forma))/ np.sqrt(2)
    h2 = (rng.standard_normal(forma) + 1j*rng.standard_normal(forma))/ np.sqrt(2)

    g_est = h1*np.sqrt(gamma_k)
    erro = h2*np.sqrt(beta_k - gamma_k)
    g = g_est + erro

    return g, g_est


#snr borda
def rho_d__snr_borda(snr_borda_db):

    perda_borda = perda_percurso_db(p.RADIUS, p.D0_M, p.PL_D0_DB, p.LOSS_N)
    beta_borda = 10**(-perda_borda/10)
    snr_borda_lin = 10**(snr_borda_db/10)

    return snr_borda_lin/beta_borda