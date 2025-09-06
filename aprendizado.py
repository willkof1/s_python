# Faça um Programa que verifique se uma letra digitada é vogal ou consoante
#letra = input("Digite uma letra: ")
#if letra in 'aeiouAEIOU':
#    print(f'A letra {letra} é uma vogal.')
#else:
#    print(f'A letra {letra} é uma consoante.')
# -*- coding: utf-8 -*-

# Faça um Programa que peça um número e informe se o número é inteiro ou decimal. Dica: utilize uma função de arredondamento.
#num = float(input("Digite um número: "))
#if num.is_integer():
#    print(f'O número {num} é um número inteiro.')
#else:
#    print(f'O número {num} é um número decimal.')
## -*- coding: utf-8 -*-

# Faça um Programa que leia três números inteiros, em seguida mostre o maior e o menor deles.
#num1 = int(input("Digite o primeiro número: "))
#num2 = int(input("Digite o segundo número: "))
#num3 = int(input("Digite o terceiro número: "))
#if num1 > num2 and num1 > num3:
#    print(f'O maior número é {num1}.')
#    if num2 < num3:
#        print(f'O menor número é {num2}.')
#    else:
#        print(f'O menor número é {num3}.')
#elif num2 > num1 and num2 > num3:
#    print(f'O maior número é {num2}.')
#    if num1 < num3:
#        print(f'O menor número é {num1}.')
#    else:
#        print(f'O menor número é {num3}.')
#else:
#    print(f'O maior número é {num3}.')
#    if num1 < num2:
#        print(f'O menor número é {num1}.')
#    else:
#        print(f'O menor número é {num2}.')
## -*- coding: utf-8 -*- 

# Faça um programa que pede dois inteiro e armazene em duas variáveis. Em seguida, troque o valor das variáveis e exiba na tela
#num1 = int(input("Digite o primeiro número: "))
#num2 = int(input("Digite o segundo número: "))
#if num1 != num2:
#    num1, num2 = num2, num1
#    print(f'Os valores trocados são: {num1} e {num2}.')
#else:
#    print('Os valores são iguais, não é possível trocar.')
## -*- coding: utf-8 -*-

# Faça um Programa que leia três números e mostre-os em ordem decrescente.
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
num3 = int(input("Digite o terceiro número: "))
if num1 > num2 and num1 > num3:
    if num2 > num3:
        print(f'A ordem decrescente é: {num1}, {num2}, {num3}.')
    else:
        print(f'A ordem decrescente é: {num1}, {num3}, {num2}.')
elif num2 > num1 and num2 > num3:
    if num1 > num3:
        print(f'A ordem decrescente é: {num2}, {num1}, {num3}.')
    else:
        print(f'A ordem decrescente é: {num2}, {num3}, {num1}.')
else:
    if num1 > num2:
        print(f'A ordem decrescente é: {num3}, {num1}, {num2}.')
    else:
        print(f'A ordem decrescente é: {num3}, {num2}, {num1}.')
# -*- coding: utf-8 -*-
