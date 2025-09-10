# FAÇA UM PROGRAMA QUE PEGUE A MEDIDA DE 3 RETAS E FALE SE ESSAS RETAS FORMAM UM TRIÂNGULO

import os # IMPORTANDO A BIBLIOTECA 
os.system("cls") # LIMPANDO A TELA TERMINAL 

r1 = float(input('Digite a medida da primeira reta: ')) #CRIEI 3 VARIAVEIS PARA RECEBER E ARMAZENAR O VALOR QUE USUÁRIO DIGITAR
r2 = float(input('Digite a medida da segunda reta: '))#CRIEI 3 VARIAVEIS PARA RECEBER E ARMAZENAR O VALOR QUE USUÁRIO DIGITAR
r3 = float(input('Digite a medida da terceira reta: '))#CRIEI 3 VARIAVEIS PARA RECEBER E ARMAZENAR O VALOR QUE USUÁRIO DIGITAR
if r1 < r2 + r3 and r2 < r1 + r3 and r3 < r1 + r2: # USANDO A FUNÇÃO IF E ELSE PARA VÊ A CONDIÇÃO E APLICAR A SOMA DAS RETAS PARA SABER SE PODEM FORMAR UM TRIÂNGULO    
    print('As retas podem formar um triângulo.')# MOSTRANDO O RESULTADO POSITIVO ( PODEM FORMAR UM TRIÂNGULO)
else:
    print('As retas não podem formar um triângulo.')# MOSTRANDO O RESULTADO NEGATIVO ( NÃO PODEM FORMAR UM TRIÂNGULO)
