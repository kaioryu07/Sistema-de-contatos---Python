frase = input('Digite uma frase:')

vogais = 'aeiouAEIOU'
contador = 0

for letra in frase:
    if letra in 'aeiouAEIOU':
        contador += 1

print(f'Total de vogais:{contador}')