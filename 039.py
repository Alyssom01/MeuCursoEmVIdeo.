# Faça um programa que leia o ano de nascimento de um jovem e informe, de acordo com sua idade, se ele ainda vai se alistar
# Se é hora de se alistar ou se já passou do tempo. Seu programa também deverá mostrar o tempo que falta ou que passou do prazo.

from datetime import date
atual = date.today().year
print('''Sejas Bem-Vindo ao Alistamento Militar ONLINE''')
data = int(input('Digite o ano de seu nascimento: '))
anos = atual - data
print(f'Quem nasceu em {data} tem {anos} anos em {atual}')
if anos == 18:
    print(f'Você tem {anos} e deve se alistar OBRIGATORIAMENTE até o final desse ano.')
elif anos < 18:
    saldo = atual + (18 - anos)
    marmota = atual + saldo
    print(f'Você tem {anos} e deverá se alistar em {saldo}')
elif anos > 18:
    saldo = atual - (data + 18)
    marmota = atual - saldo
    print(f'O prazo passou a "{saldo}" anos.')
    print(f'Seu alistamento foi em: {marmota}')