salario_anterior = float(input('Digite seu salario atual:'))
atual = 0.0
diferença = 0.0
aumento = 0.0

if salario_anterior <= 280:
    aumento = 20
elif salario_anterior <= 750:
    aumento = 15
elif salario_anterior <= 1500:
    aumento = 10
else:
    aumento = 5

diferenca_entre_salarios = salario_anterior * (aumento / 100)
salario_atual = salario_anterior + diferenca_entre_salarios

print(f'Seu salário antes do reajuste era de R${salario_anterior}')
print(f'Seu salário foi aumentado em {aumento}%')
print(f'Seu salário foi aumentado em R${diferenca_entre_salarios}')
print(f'Seu salário atual é de R${salario_atual}')