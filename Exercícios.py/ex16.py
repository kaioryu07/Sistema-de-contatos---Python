valor = int(input('Digite o valor que deseaja sacar: '))
notas = [100, 50, 20, 10, 5, 2]

for nota in notas:
    quantidade = valor // nota
    valor = valor % nota
    print(f'{quantidade} nota(s) de R${nota}')

if valor != 0:
    print(f'\nNão foi possível entregar R${valor}, valor restantes sem nota correspondente')