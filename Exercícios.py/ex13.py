numero = int(input('Digite um número:'))

print(f'\nA tabuada do {numero}:\n')

for i in range (1, 11):
    resultado = numero * i
    print(f'{numero} x {i} = {resultado}')