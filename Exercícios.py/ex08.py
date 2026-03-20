carne = input('Qual o tipo de carne deseja? (Digite F para filé duplo, A para alcatra e P para picanha) ').lower()
peso = float(input('Quantos Kg deseja?'))
pagamento = input('Dinheiro ou cartão Tabajara?(5% de desconto)? D ou C:')
preco_total = 0

print('\nHipermercado Tabajara \nCupom Fiscal\n')
if carne == 'f':
    print('Item: Filé Duplo')
    if peso > 5:
        preco_total = peso * 5.8
    else:
        preco_total = peso * 4.9
elif carne == 'a':
    print('Item: Alcatra')
    if peso > 5:
        preco_total = peso * 6.8
    else:
        preco_total = peso * 5.9
elif carne == 'p':
    print('Item: Picanha')
    if peso > 5:
        peso_total = peso * 7.8
    else:
        peso_total = peso * 6.9
print(f'Quantidade: {peso:.2f}Kg')
print(f'Preço total: R${preco_total:.2f}')
if pagamento == 'd':
    print('Tipo de pagamento: Dinheiro')
    desconto = 0
    print(f'Desconto: R${desconto:.2f}')
    print(f'Valor a pagar: R${preco_total - desconto:.2f}')
elif pagamento == 'c':
    print('Tipo de pagamento: Cartão')
    desconto = preco_total * 5 / 100
    print(f'Desconto: R${desconto:.2f}')
    print(f'Valor a pagar: R${preco_total - desconto:.2f}')