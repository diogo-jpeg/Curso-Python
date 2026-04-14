nome = 'Diogo Nascimento'
altura = 1.72
peso = 55
imc = peso / (altura ** 2)

"""f antes da string permite colocar variaveis
dentro de uma string usando{}

:.2f define que o numero tem 2 casas
decimais após a vírgula"""
linha_1 = f'{nome} tem {altura:.2f} de altura,'
linha_2 = f'pesa {peso} quilos e seu IMC é'
linha_3 = f'{imc:.2f}'

print(linha_1)
print(linha_2)
print(linha_3)