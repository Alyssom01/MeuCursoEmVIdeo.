# Escreva um programa para aprovar o empréstimo bancario para a compra de uma casa. 
# O programa vai perguntar o valor da casa, o salario do comprador e em quantos anos ele vai pagar. 
# caulcule o valor da prestação mensal, sabendo que ela não pode exceder 30% do salário ou então o empréstimo será negado.

print('Sejas Bem-Vindo ao programa "Compre sua casa e venda sua alma".')
imovel = float(input('Digite o valor do imóvel que desejas comprar: '))
salario = float(input('Digite o valor do seu salário: '))
anos = int(input('Digite em quantos anos você gostaria de parcelar a sua compra: '))
parcelas = anos * 12
pm = imovel / parcelas
limite = salario * 0.3

if pm <= limite:
    print('APROVADO')
    print(f'O valor das prestações é de: {pm:.2f}')
else:
    print('NEGADO')