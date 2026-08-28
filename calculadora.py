# Calculadora básica com While
while True:
    numero_1 = input('Digite um número: ')
    numero_2 = input('Digite outro número: ')
    operador = input('Digite o operador (+-/*): ')

    numeros_validos = None

    try:
        num_1_float = float(numero_1)
        num_2_float = float(numero_2)
        numeros_validos = True
    except ValueError:
        numeros_validos = None

    if numeros_validos is None:
        print('Um ou ambos os números digitados são inválidos.\n')
        continue

    operadores_permitidos = '+-/*'

    if operador not in operadores_permitidos:
        print('Operador inválido.\n')
        continue

    if len(operador) > 1:
        print('Digite apenas um operador.\n')
        continue

    print('\nRealizando sua conta. Confira o resultado abaixo:')

    
    if operador == '+':
        print(f'{num_1_float} + {num_2_float} = {num_1_float + num_2_float}')
    elif operador == '-':
        print(f'{num_1_float} - {num_2_float} = {num_1_float - num_2_float}')
    elif operador == '*':
        print(f'{num_1_float} * {num_2_float} = {num_1_float * num_2_float}')
    elif operador == '/':
        if num_2_float == 0:
            print('Erro: Não é possível dividir por zero.')
        else:
            print(f'{num_1_float} / {num_2_float} = {num_1_float / num_2_float}')

    
    sair = input('\nQuer sair? [s]im: ').lower().startswith('s')
    if sair:
        print('Calculadora encerrada. Até mais!')
        break