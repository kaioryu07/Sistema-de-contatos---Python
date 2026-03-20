senha = input('Digite sua senha: ')
confirmacao = input('Confirme a senha: ')

while confirmacao != senha:
    print('Senha incorreta - Tente novamente.')
    confirmacao = input('Confirme a senha: ')

print('Senha confirmada com sucesso!')