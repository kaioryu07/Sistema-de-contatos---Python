alunos = []

def menu():
    print(f'===== MÉDIA SEMESTRAL =====\n'
          f'1. Adicionar Aluno\n'
          f'2. Mostrar Alunos\n'
          f'3. Mostrar Aprovados\n'
          f'4. Mostrar Reprovados\n'
          f'5. Sair')
    return input('Digite a função que deseja realizar: ')

def add():
    nome = input('Nome do aluno: ')

    notas = []
    
    try:
            for i in range(4):
                nota = float(input(f'Nota {i+1}: '))
                if 0 <= nota <=10:
                    notas.append(nota)
                else:
                    print('Nota inválida. Digite entre 0 a 10!')
    except ValueError:
            print('Digite apenas números!')

    media = sum(notas) / 4

    aluno = {
        'nome': nome,
        'notas': notas,
        'media': media
    }

    alunos.append(aluno)
    print('Aluno adicionado com sucesso!')

def lista():
    if not alunos:
          print('Nenhum aluno cadastrado!')
          return

    for aluno in alunos:
        print('\nNome:', aluno["nome"])
        print('Notas:', aluno["notas"])
        print(f'Média: {aluno["media"]:.2f}')

def aprovados():
     for aluno in alunos:
        if aluno['media'] >= 7:
                print(f'{aluno["nome"]} - Média: {aluno["media"]:.2f}')
        else:
            print('Nenhum aluno aprovado.')

def reprovados():
    for aluno in alunos:
        if aluno["media"] < 7:
            print(f'{aluno["nome"]} - Média: {aluno["media"]:.2f}')
        else:
             print('Nenhum aluno reprovado.')

def sistema():
    while True:
        opcao = menu()
            
        if opcao == '1':
            add()
        elif opcao == '2':
            lista()
        elif opcao == '3':
            aprovados()
        elif opcao == '4':
            reprovados()
        elif opcao == '5':
            print('Saindo do sistema...')
            break
        else:
            print('Opcão invalida. Tente novamente.')

sistema()