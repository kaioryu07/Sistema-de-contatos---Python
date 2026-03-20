print('------Digite suas notas para descobrir seu resultado------')

n1 = float(input('Nota 1: '))
n2 = float(input('Nota2: '))
n3 =float(input('Nota 3: '))
media = (n1+n2+n3) / 3

if media >= 7:
    print(f'\nSua média foi {media} \nAprovado!')
elif media >= 5:
    print(f'\nSua média foi {media} \nRecuperação!')
else:
    print(f'\nSua média foi {media} \nReprovado!')