#metricas.py
import numpy as np


def sinr_mr(M, beta_k, gamma_k, rho_d): #eq64
    K = len(beta_k)
    eta_k = 1/K 
    return (M*rho_d*gamma_k*eta_k) / (1 + rho_d*beta_k)

def eficiencia_espectral(sinr_k, frac_downlink): #eq39
    return frac_downlink*np.log2(1+sinr_k)

def sinr_zf(M, beta_k, gamma_k, rho_d): #eq64
    K = len(beta_k)

    if M <= K:
        raise ValueError(f"M<=K")

    eta_k = 1/K

    var = beta_k - gamma_k
    return ((M - K)*rho_d*gamma_k*eta_k) / (1 + rho_d*var)


def sinr_inst(g, a, rho_d):

    K = g.shape[1]
    eta = 1/K

    ganhos = g.T@a
    potencias = rho_d*eta*np.abs(ganhos)**2

    sinal = potencias.diagonal().copy()
    np.fill_diagonal(potencias, 0)
    interf = potencias.sum(axis=1)

    return sinal/(1+interf)