# OPERADORES EM PYTHON:
# +  --- SOMA
# -  --- SUBTRAÇÃO
# *  --- MULTIPLICAÇÃO
# /  --- DIVISÃO
# // --- DIVISÃO INTEIRA
# %  --- MÓDULO (MOD)
# ** --- POTENCIAÇÃO
# == --- IGUAL A
# != --- DIFERENTE DE
# >  --- MAIOR QUE
# <  --- MENOR QUE
# >= --- MAIOR OU IGUAL A 
# <= --- MENOR OU IGUAL A

# ORDEM DE PRECEDÊNCIA DOS OPERADORES:
# 1ª Parênteses
# 2ª Potenciação
# 3ª Multiplicação / Divisão
# 4ª Soma / Subtração
# 5ª Esquerda para Direita

# CASTING: Processo de conversão de dados em Python.
# IMPRIMINDO VALOR:
print('Olá Mundo!')

a = 10
b = 5
c = 11

# TRÊS VARIÁVEIS DE TIPO INTEIRO COM O MESMO VALOR:
x = y = z = 0

# x = 7
# x = 9

x = int(input('Digite um NÚMERO: '))
y = int(input('Digite outro Número: '))

z = x = y 
print('A SOMA dos dois valores é: ', z)

# COMPARANDO DADOS:
a = 5
b = 5

# a == b --> true
# b == 6 --> false
# b == a --> true
# a != b --> false
# b != a + 1 --> true
# a > 2 and b --> true

# CONCATENAR COM VÍRGULA (,): Junta dados de tipos diferentes.
# CONCATENAR COM ADIÇÃO (+): Junta apenas dados do tipo string.
a = b = c = False
n1 = n2 = 0

print('Digite um NÚMERO: ')
n1 = int(input())
n2 = int(input('Digite outro NÚMERO: '))

a = n1 == n2
print('São iguais?' , a, '\n')

c = n1 == n2
print(n1, 'é MAIOR que ', n2, '?', c, '\n')

b = n1 != n2
print('São DIFERENTES?' + str(b))

# VARIÁVEIS EM PYTHON:
nome = 'Rhamon Ramirys'
print(nome)

# VARIÁVEIS DO TIPO FLUTUANTE:
n1 = n2 = n3 = n4 = 0.0

# ASSOCIAÇÃO DE VARIÁVEIS:
nome, idade = 'Rhamon', 26
media = 12

# VARIÁVEL BOOLEANA (TRUE/FALSE):
estado_bool = True

# FUNÇÃO TYPE():
print(type(media))
print(type(n2))
print(type(nome))
print(type(estado_bool))
print(type(1+2))

# FUNÇÃO ISINTANCE():
a = 10
b = 'Sol'

print(isinstance(a, int))
print(isinstance(a, float))
print(isinstance(a, (int, float)))

# CÁLCULOS:
a = 40
c = 3
r = a * c
print(r)