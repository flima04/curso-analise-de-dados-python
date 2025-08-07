num1 = int(input('Digite o primeiro número: '))
num2 = int(input('Digite o segundo número: '))
num3 = int(input('Digite o terceiro número: '))

def soma (a, b, c):
    soma = a + b + c
    return soma

print(f'A soma dos números é {soma(num1, num2, num3)}')