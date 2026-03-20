# manter o código em loop

while True:
    entrada = input('Digite "sair" para terminar o loop:')
    if entrada.lower() == "sair":
        print('Saindo do loop.')
        break #interrompe o loop
    else:
        print(f'Você digitou:{entrada}. O loop continua...')