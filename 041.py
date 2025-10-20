# Exercício Python 041: A Confederação Nacional de Natação precisa de um programa que leia 
# o ano de nascimento de um atleta e mostre sua categoria, de acordo com a idade:
# – Até 9 anos: MIRIM
# – Até 14 anos: INFANTIL
# – Até 19 anos: JÚNIOR
# – Até 25 anos: SÊNIOR
# – Acima de 25 anos: MASTER

from datetime import date 
ano = date.today().year
idade = int(input('Digite seu ano de nascimento: '))
clas = ano - idade
if   clas <= 9:
    print(f'A idade {clas} se enquadra na categoria MIRIM. ')
elif clas <= 14:
    print(f'A idade {clas} se enquadra na categoria INFANTIL. ')
elif clas <= 19:
    print(f'A idade {clas} se enquadra na categoria JÚNIOR. ')
elif clas <= 25:
    print(f'A idade {clas} se enquadra na categoria SÊNIOR. ')
else:
    print(f'A idade {clas} se enquadra na categoria MASTER.')
