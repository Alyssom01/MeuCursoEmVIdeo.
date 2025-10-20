#Escreva um programa que leia um númeoro inteiro qualquer e peça para o usuario qual será a base da conversão
# [1] Binario [2] ocrtal e [3] hexadecimal

num = int(input('Digite um numero inteiro: '))
con = int(input('''
Escolha uma das bases para conversão:
[ 1 ] BINÁRIO
[ 2 ] OCTAL 
[ 3 ] HEXADECIMAl
                
Sua escolha: '''))

if con == 1:
    binario = bin(num)[2:]
    print(f'Convertido para BINARIO fica: {binario}')
elif con == 2:
    octal = oct(num)[2:]
    print(f'convertido para OCTAL fica: {octal}')
elif con == 3:
    hexa = hex(num)[2:]
    print(f'convertido para HEXADECIMAL fica: {hexa}')
else: 
    print(f'[ERROR 404] A opção {con} é invalida.')