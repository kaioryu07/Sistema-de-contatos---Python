#Sistema de contatos
def menu():
    print(f'===== SISTEMA DE CONTATOS =====\n'
          f'1. Adicionar contato\n'
          f'2. Buscar contato\n'
          f'3. Mostrar contatos\n'
          f'4. Excluir contato\n'
          f'5. Sair')
    return input('Digite a função que deseja realizar: ')

def add():
    nome = input('Digite o nome do contato: ').lower()
    while True:
        numero = input('Digite o número do contato com DDD: ')
        formatado = f"({numero[:2]}) {numero[2:7]}-{numero[7:]}".format()
        try:
            tel = int(numero)
            if len(numero) == 11:
                break
            else:
                print('Número incorreto. Necessita de 11 digitos!')
        except ValueError:
            print('Erro! Por favor, digite apenas número.')
    
    with open('contato.txt', 'a')as arquivo:
        arquivo.write(f'{nome},{formatado} \n')
    print('Contato adicionado com sucesso!')
    
def buscar_ctt():
    ctt = input('Digite o nome do contato que deseja buscar: ').lower()
    try:
        with open('contato.txt', 'r')as arquivo:
            buscar = arquivo.readlines()
            
            encontrado = False
            
            for nome in buscar:
                nome, numero = nome.strip().split(',')
                if nome == ctt:
                    print(f'{nome} - {numero}.')
                    encontrado = True
            
            if not encontrado:
                print('Contato não encontrado!')
    except FileNotFoundError:
        print('Nenhum contato salvo!')

def lista_de_ctt():
    try:
        with open('contato.txt', 'r')as arquivo:
            lista = arquivo.readlines()
            if lista:
                for i, mostrar in enumerate(lista, start=1):
                    nome, formatado = mostrar.strip().split(',')
                    print(f'{i}. {nome} - {formatado}')
            else:
                print('Nenhum contato salvo!')
    except FileNotFoundError:
        print('Nenhum contato salvo!')

def excluir():
    excluir = input('Digite o nome do contato que deseja excluir: ').lower()
    try:
        with open('contato.txt', 'r') as arquivo:
            contatos = arquivo.readlines()

        novos = []
        removido = False

        for linha in contatos:
            nome, numero = linha.strip().split(',')

            if nome != excluir:
                novos.append(linha)
            else:
                removido = True

        with open('contato.txt', 'w') as arquivo:
            arquivo.writelines(novos)
            
        if removido:
            print('Contato excluido com sucesso!')
        else:
            print('Contato não encontrado!')

    except FileNotFoundError:
        print('Contato não encontrado!')
        
def sistema():
    while True:
        
        opcao = menu()
            
        if opcao == '1':
            add()
        elif opcao == '2':
            buscar_ctt()
        elif opcao == '3':
            lista_de_ctt()
        elif opcao == '4':
            excluir()
        elif opcao == '5':
            print('Saindo do sistema...')
            break
        else:
            print('Opcão invalida. Tente novamente.')

sistema()