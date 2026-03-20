quantidade = int(input('Quantos alunos serão cadastrados? '))

print('\n --- Cadastro de Alunos ---\n')

for i in range(quantidade):
    print(f'Aluno {i+1}:')

    nome = input('Nome do aluno: ')
    n1 = float(input("Nota 1: "))
    n2 = float(input("Nota 2: "))
    n3 = float(input("Nota 3: "))

    media = (n1+n2+n3) / 3

    print(f'Média de {nome}: {media:.2f}')

    if media >= 7:
        print('Aprovado')
    elif media >=5:
        print('Recuperação')
    else:
        print('Reprovado')

    print('-' * 30)

print('Cadastro finalizado!')