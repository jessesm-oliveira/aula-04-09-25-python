# Para que um ano seja bissexto, ele precisa satisfazer algumas condições:

#É divisível por 4? Se não for, não é bissexto.

#É divisível por 100? Se for divisível por 4 e por 100, ele só é bissexto se também for divisível por 400.

#É divisível por 400? Se for divisível por 4 e por 100, mas não por 400, não é bissexto.

import os # IMPORTANDO A BIBLIOTECA
os.system('cls') # LIMPANDO A TELA DO TERMINAL 

ano=int(input(' INFORME O ANO ----->  ')) #CRIEI UMA VARIAVEL ANO PARA RECEBER E ARMAZENAR  O VALOR QUE USUÁRIO DIGITAR 

if (ano % 4 == 0 and ano % 100 != 0) or (ano % 400 == 0): # USANDO A FUNÇÃO IF E ELSE PARA VÊ A CONDIÇÃO E APLICAR AS DIVISÕES POR 4,100 E 400 PARA ASSIM SABER SE É ANO BISSEXTO OU NÃO
    print(f"O ano {ano} é bissexto.") # MOSTRANDO O RESULTADO POSITIVO ( É BISSEXTO)
else:
    print(f"O ano {ano} não é bissexto.") ## MOSTRANDO O RESULTADO NEGATIVO ( NÃO  É BISSEXTO)
    
    




