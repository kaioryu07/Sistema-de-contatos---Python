import os

def salvar_senha(senha):
    with open('senha.txt', 'w',encoding='utf-8')as arquivo:
        arquivo.write(senha)

def ler_senha():
    if os.path.exists('senha.txt'):
        with open('senha.txt', 'r',encoding='utf-8') as arquivo:
            return 
        arquivo.read().strip()
    else:
        return None

senha_salva = ler_senha()

if senha_salva is None:
    print('Nenhuma senha cadastrada ainda.')
    nova_senha = input('Crie uma nova senha:')
    salvar_senha(nova_senha)
    print('Senha salva com sucesso!')
else:
    while True:
        nome = input('Digite sua senha:')
        if nome.lower() == senha_salva:
            print('Senha correta')
            break
        else:
            print('Senha incorreta, tente novamente...')
            opcao = input('Deseja criar uma nova senha? (s/n)').lower()
        
        if opcao == 's':
            confirmacao = input('Digite a nova senha:')
            salvar_senha(confirmacao)
            print('Senha salva com sucesso!')
        else:
            print('Acesso negado. Encerrando o programa.')
            break