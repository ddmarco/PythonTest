# Programa que calcula las comisiones de ventas

def numeros(num1,num2,num3,num4):
    lista_numeros = [num1,num2,num3,num4]

    """
    Find the sum of all the numbers and store it in a variable sum_of_numbers
    """
    sum_of_numbers = sum(lista_numeros)

    """
    Find the sum of float numbers among the numbers and store it in variable sum_of_float_numbers
    """
    sum_of_float_numbers = 0
    for numero in lista_numeros:
        if type(numero) is float:
            sum_of_float_numbers += numero
        else:
            pass

    """
    Find the smallest integer number among the numbers and store it in variable min_number
    """
    lista_enteros = []
    for numero in lista_numeros:
        if type(numero) is int:
            lista_enteros.append(numero)
        else:
            pass
    min_number = min(lista_enteros)

    """
    Find the count of prime numbers among the numbers and store it in variable prime_count
    """

    def is_prime(n):
        if not isinstance(n, int):  # Asegurar que es un número entero
            return False
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    prime_count = sum(1 for num in lista_numeros if is_prime(num))

    """
    Check for zeros. If there are zeros present among the numbers, store True else store False in the variable zero_check
    """
    if 0 in lista_numeros:
        zero_check = True
    else:
        zero_check = False

    print(sum_of_numbers)
    print(sum_of_float_numbers)
    print(min_number)
    print(prime_count)
    print(zero_check)

numeros(2,3.5,0,1)





