import random

numero_secreto = random.randint(1, 50)
chances = 7
contador = 0

print('\n---- JOGO DE ADIVINHAÇÃO ----\nAdivinhe o número entre 1 e 50!')

while True:
    tentativa = int(input('Tente adivinhar o número: '))
    if tentativa == numero_secreto:
        print('Parabéns, você acertou!')
        print(f'Você acertou na {contador+1}° tentativa.')
        break
    elif contador == chances:
        print(f'\nChances esgotadas...\nO número secreto era {numero_secreto}.')
        break
    elif tentativa < numero_secreto:
        print('O número secreto é maior!')
        contador += 1
    elif tentativa > numero_secreto:
        print('O número secreto é menor!')
        contador += 1