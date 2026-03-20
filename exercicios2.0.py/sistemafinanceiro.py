def exibir_menu():
    print(f'#### Gestão Financeira #### \n'
          f'1. Registrar Receita \n'
          f'2. Registrar Despesa \n'
          f'3. Ver Transações \n'
          f'4. Ver Saldo \n'
          f'5. Sair')
    return input('Escolha a função que deseja realizar: ')

def banco():
    tipo = input('Deseja registrar o que? ').lower()
    descricao = input('Digite para o que será destinada: ')
    try:
        valor = int(input('Digite o valor: '))
    except ValueError:
        print('Valor inválido!')

    with open('banco.txt', 'a') as arquivo:
        arquivo.write(f'{tipo},{descricao},{valor} \n')
    print('Registrado com sucesso!')

def ver_transacoes():
    print('\nTransações realizadas: ')
    try:
        with open('banco.txt', 'r') as arquivo:
            transacoes = arquivo.readlines()
            if transacoes:
                for i, transacao in enumerate(transacoes, start=1):
                    tipo, descricao, valor = transacao.strip().split(',')
                    print(f'{i}. {tipo} - {descricao} - Valor: R${valor}')
            else:
                print('Nenhuma transação realizada.')
    except FileNotFoundError:
        print('Nenhuma transação realizada.')

def saldo():
    try:
        saldo = 0
        with open('banco.txt', 'r') as arquivo:
            transacoes = arquivo.readlines()
            if transacoes:
                for transacao in transacoes:
                    tipo, descricao, valor = transacao.strip().split(',')
                    num = int(valor)
                    if tipo == 'receita':
                        saldo += num
                    else:
                        saldo -= num
                print(f'O saldo atual é: R${saldo}')
    except ValueError:
        print('Valor inválido!')

def sistema_financeiro():
    while True:
        opcao = exibir_menu()

        if opcao == '1':
            banco()
        elif opcao == '2':
            banco()
        elif opcao == '3':
            ver_transacoes()
        elif opcao == '4':
            saldo()
        elif opcao == '5':
            print('Saindo do sistema...')
            break
        else:
            print('Opção inválida. Digite entre 1 e 5!')

sistema_financeiro()