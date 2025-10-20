# Elabore um programa que calcule o valor a ser pago por um produto, 
# considerando o seu preço normal e condição de pagamento:
# – à vista dinheiro/cheque: 10% de desconto
# – à vista no cartão: 5% de desconto
# – em até 2x no cartão: preço formal 
# – 3x ou mais no cartão: 20% de juros

print(f' {' LOJAS BRAUN ':=^40}')
valor = float(input('Digite o valor total da compra: R$'))
op = input('''
 FORMAS DE PAGAMENTO:
[ 1 ] À vista no dinheiro.
[ 2 ] À vista no cartão.
[ 3 ] 2x no cartão.
[ 4 ] 3x ou mais no cartão.
''')
if op == '1':
    din = valor - (valor * 10 / 100)
    print(f'O valor total da compra ficou em: R${din}')
elif op == '2':
    din = valor - (valor * 5 / 100)
    print(f'O valor total da compra ficou em: R${din}')
elif op == '3':
    total = valor
    parcela = total / 2
    print(f'''
    O valor total a pagar é R${total:.2f}
    O valor das parcelas será de R${parcela:.2f}
''')
elif op == '4':
    par = int(input('Em quantas vezes você gostaria de parcelar? '))
    total = valor + (valor * 20 / 100)
    parcela = total / par
    print(f'''
    O valor total a pagar é R${total:.2f}
    O valor das parcelas será de R${parcela:.2f}
    Em {par} vezes.
            ''')
else:
    print('OPÇÂO INVÁLIDA, TENTE NOVAMENTE: ')