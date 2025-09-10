# CRIE UM PROGRAMA QUE O USUÁRIO DIGITE UM NÚMERO E O SISTEMA FALE SE IMPAR OU PAR ESSE NÚMERO..


import os # importando biblioteca
os.system('cls')# LIMPANDO A TELA DO TERMINAL

num=int(input('DIGITE UM NÚMERO,POR FAVOR ----->  ')) # PEDINDO AO  USUÁRIO O NÚMERO
 
 
if num % 2 ==0: # USANDO A CONDIÃO IF E ELSE PARA DETERMINA SE IMPAR OU PAR. E TAMBÉM % 2, == PARA A COMPARAÇÃO.
    print(f'O NÚMERO DIGITADO É PAR -----> {num}') # MOSTRANDO AO USUÁRIO QUE O NÚMERO É PAR 
    
else:
    print(f'O NÚMERO DIGITADO É IMPAR -----> {num}') # MOSTRANDO AO USUÁRIO QUE O NÚMERO É IMPAR
