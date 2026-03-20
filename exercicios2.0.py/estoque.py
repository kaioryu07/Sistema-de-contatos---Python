def exibir_menu():
    print(f'#### Controle de Estoque #### \n'
          f'1. Adicionar Produto \n'
          f'2. Ver Produtos cadastrados \n'
          f'3. Atualizar quantidade de um produto \n'
          f'4. Sair')
    return input('Escolha uma função: ')

def adicionar_produto():
    nome = input('Digite o nome do produto: ').lower()
    preco = float(input('Digite o preço do produto: '))
    quantidade = int(input('Digite a quantidade do produto: '))

    with open('estoque.txt', 'a') as arquivo:
        arquivo.write(f'{nome},{preco},{quantidade} \n')
    print('Produto adicionado com sucesso!')

def ver_produtos():
    print('#### Produtos no Estoque ####')
    try:
        with open('estoque.txt', 'r') as arquivo:
            estoque = arquivo.readlines()
            if estoque:
                for i, produtos in enumerate(estoque, start=1):
                    nome, preco, quantidade  = produtos.strip().split(',')
                    print(f'{i}. {nome} - Preço: R${preco}- {quantidade} unidades. ')
            else:
                print('Nenhum produto cadastrado.')
    except FileNotFoundError:
        print('Nenhum produto cadastrado.')

def atualizar_quant():
    atualizar = input('Digite o nome do produto que deseja atualizar a quantidade:').lower()

    quantidade_atualizada = []
    encontrado = False

    try:
        with open('estoque.txt', 'r+') as arquivo:
            produto = arquivo.readlines()
            
        for qntd in produto:
            nome, preco, quantidade = qntd.strip().split(',')
            if nome == atualizar:
                atualizacao = int(input('Digite a quantidade que deseja: '))
                quantidade_atualizada.append(f'{nome},{preco},{atualizacao}\n')
                encontrado = True
            else:
                quantidade_atualizada.append(f'{nome}, {preco}, {quantidade}\n')

        with open('estoque.txt', 'w+') as arquivo:
            arquivo.writelines(quantidade_atualizada)

        if encontrado:
            print('Quantidade atualizada com sucesso!')
        else:
            print('Produto não encontrado!')

    except FileNotFoundError:
        print('Nenhum Produto Cadastrado.')

def estoque():
    while True:
        opcao = exibir_menu()

        if opcao == '1':
            adicionar_produto()
        elif opcao == '2':
            ver_produtos()
        elif opcao == '3':
            atualizar_quant()
        elif opcao == '4':
            print('Saindo do sistema...')
            break
        else:
            print('Opção inválida. Tente novamente.')

estoque()