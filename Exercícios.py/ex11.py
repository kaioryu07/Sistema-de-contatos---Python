import random

numero_secreto = random.randint(1, 10)

while True:
    tentativa = int(input('Tente adivinhar o número de 1 a 10: '))
    if tentativa == numero_secreto:
        print('Você acertou!')
        break
    else:
        print('Tente novamente...')
