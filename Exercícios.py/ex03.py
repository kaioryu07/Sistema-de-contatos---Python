peso = float(input('Digite o peso da pesca em Kg:'))

excesso = peso - 50
multa = excesso * 4

print(f'Foram {excesso}Kg de excesso, \n'f'logo a multa será de R${multa}')