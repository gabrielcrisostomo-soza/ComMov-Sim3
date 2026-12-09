#parametros.py
import numpy as np



# ========= PARAMETROS

RADIUS = 500 #metros
MIN_DIST = 35 #metros

F_C = 2e9 #2GHz ferquencia portadora
BANDW_HZ = 20e6 #20MHz  largura de banda
NOISE_FIG_DB = 9    #figura de ruido
D0_M = 1    #distancia de referencia perda de percurso
LOSS_N = 3  #expoente n perda de percurso
SHADOW_DB = 8 #dB sigma sombreamento
BS_PD_DBM = 40  #potencia base station
US_PU_DBM = 23  #potencia usuario



# analise qtd de antenas - Endurecimento, MR x ZF

M_VALUE = (16, 32, 64, 128, 256)    #numero de antenas variavel pra analise   
#M_VALUE = list(range(16, 257, 16))
K_FIXO = 10 
BLOCK_C = 200 # bloco de coerencia

# analise snr  x interferencia, MR x ZF
M_FIXO = 100    
SNR_BORDA_DL_DB = (-10, 0, 10, 20, 30)  #snr

#analise K
K_VALUE = (2, 5, 10, 20, 30, 40, 50)
SNR_BORDA_DB_FIXA = 10

#numero de realizacoes de sorteios de posicoes
N_D = 200
#realizacoes pequena escala
N_R = 100




# ========= PARAMETROS 
NOISE_DBM = -174 + 10*np.log10(BANDW_HZ) + NOISE_FIG_DB #eq59

#perdas de percurso 
PL_D0_DB = 20*np.log10(4*np.pi*(D0_M*F_C/3e8)) #eq57

#valores para estimador mmse
TAU_P = K_FIXO
FRAC_DOWNLINK = (BLOCK_C - TAU_P)/BLOCK_C #(eq2)
RHO_U = 10**((US_PU_DBM - NOISE_DBM)/ 10) #eqs 60
RHO_D = 10**((BS_PD_DBM - NOISE_DBM)/ 10)


