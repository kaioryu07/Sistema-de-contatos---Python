def custo_hotel(noites):
    return noites * 140

def custo_aviao(cidade):
    custo = 0

    if cidade == 'São Paulo':
        custo = 312
    elif cidade == 'Porto Alegre':
        custo = 447
    elif cidade == 'Recife':
        custo = 831
    elif cidade == 'Manaus':
        custo = 986
    
    return custo

def custo_carro(dias):
    custo = dias * 40

    if dias >= 7:
        custo -= 50
    elif dias >= 3:
        custo = custo - 20
    
    return custo

def custo_total(noites, cidade, dias_carro, gasto_extra):
    return custo_hotel(noites) + custo_aviao(cidade) + custo_carro(dias_carro) + gasto_extra

noites = int(input('Quantas noites você irá passar?'))
cidade = input('Para qual cidade você vai?')
dias_carro = int(input('Quantos dias você usará o carro?'))
gasto_extra = float(input('Qual será o seu gasto extra?'))

custo = custo_total(noites, cidade, dias_carro, gasto_extra)

print(f'O custo total para viajar para {cidade}, passar {noites} noites, passar {dias_carro} dias com o carro e com R${gasto_extra:.2f} de gasto extra é de R${custo:.2f}'.format(cidade, noites, dias_carro, gasto_extra, custo))