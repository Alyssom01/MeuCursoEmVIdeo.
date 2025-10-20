# Crie um programa que faça o computador jogar Jokenpô com você.

from time import sleep
from random import randint 
itens = ('pedra', 'papel', 'tesoura')
computador = randint(0,2)
print('''SUA OPÇÕES:
[ 0 ] PEDRA
[ 1 ] PAPEL
[ 2 ] TESOURA
      ''')
jogador = int(input('Qual a sua jogada? '))
print('JO')
sleep(1)
print('KEN')
sleep(1)
print('PO!!!')
print('-='*13)
print(f'Computador jogou {itens[computador]}')
print(f'O jogador jogou {itens[jogador]}')
print('-='*13)
if computador == 0: #PEDRA
    if jogador == 0:
        print('EMPATE')
    elif jogador == 1: 
        print('JOGADOR VENCEU')
    elif jogador == 2:
        print('COMPUTADOR VENCEU')
    else:
        print('JOGADA INVÁLIDA.')
elif computador == 1: #PAPEL
    if  jogador == 0:
        print('COMPUTADOR VENCEU')
    elif jogador == 1:
        print('EMPATE')
    elif jogador == 2:
        print('JOGADOR VENCEU')
    else:
        print('JOGADA INVÁLIDA')
elif computador == 2: #TESOURA
      if jogador == 0:
          print('JOGADOR VENCEU')
      elif jogador == 1:
          print('COMPUTADOR VENCEU')
      elif jogador == 2:
          print('EMPATE')
      else:
          print('JOGADA INVÁLIDA')