#Desafio 1 - Boas-vindas com o nome da pessoa.
name=input('Qual é o seu nome? ')

print(f'Boas-vindas, {name}.')

#Desafio 2 - Script que lê d/m/a de nascimento.

dia=input('Que dia você nasceu? ')
mes=input('Qual seu mês de nascimento? ')
ano=input('Em que ano você nasceu? ')

print(f'Você nasceu no dia {dia} de {mes}, no ano de {ano}.')

#Desafio 3 - Um script que leia e some dois números.

print('Digite dois números para que seja executada uma SOMA dos valores:')
n1=int(input('Número 1='))
n2=int(input('Número 2='))

soma=n1+n2

print(f'A soma dos dois números é {soma}.')

#Desafio Bônus - Um script que leia e subtraia dois números.

print('Digite dois números para que seja executada a SUBTRAÇÃO de dois valores:')
n3=int(input('Número 1='))
n4=int(input('Número 2='))

soma=n3-n4

print(f'A subtração dos dois números é igual a: {soma}.')