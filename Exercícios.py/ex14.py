usuario = input('Cadastre um nome de usuário: ')
senha = input('Cadastre uma senha: ')
tentativas = 0

while tentativas < 3:
    login_usuario = input('Usuário: ')
    login_senha = input('senha: ')

    if login_usuario == usuario and login_senha == senha:
        print('Login efetuado com sucesso!')
        break
    else:
        tentativas += 1
        print('Usuário ou senha errados! Tente novamente.')

    if tentativas == 3:
        print('Conta bloqueada. Tente novamente mais tarde!')