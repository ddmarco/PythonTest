import math
# Enter your code here. Read input from STDIN. Print output to STDOUT
'''
Write the function list_oper that takes two list as input.

Function should return a string after performing the operations specified below
 - Check for the squares and cubes of elements in list1 is present in list2
 - Return "Squares and Cubes are present" if squares and cubes of all elements in list1 are present in list2.
 - Return "Squares are only present" if squares of all elements in list1 are only present in list2.
 - Return "Cubes are only present" if cubes of all the elements in list1 are only present in list2.
 - Return "No such pattern is present" if there are squares and cubes of any element in list1 is not present in list2
'''
def list_oper(list1, list2):
    # Verificar si los cuadrados están presentes en list2
    all_squares = all(x**2 in list2 for x in list1)
    # Verificar si los cubos están presentes en list2
    all_cubes = all(x**3 in list2 for x in list1)

    # Si tanto los cuadrados como los cubos están presentes
    if all_squares and all_cubes:
        return "Squares and Cubes are present"
    # Si solo los cuadrados están presentes
    elif all_squares:
        return "Squares are only present"
    # Si solo los cubos están presentes
    elif all_cubes:
        return "Cubes are only present"
    # Si ninguno de los patrones está presente
    else:
        return "No such pattern is present"

def list_oper(list1,list2):
    all_cubes = all(x**2 in list2 for x in list1)
    all_squares = all(x**3 in list2 for x in list1)

    if all_squares and all_cubes:
        return "Squares and Cubes are present"
    elif all_squares:
        return "Squares are only present"
    elif all_cubes:
        return "Cubes are only present"
    else:
        return "No such pattern is present"

"""
Write the function amstrong which takes two numbers(num1,num2) as input. Function should return the list of amstrong numbers between num1 and num2
Example : [0,1,..]

Un número Armstrong (o número de Narcisista) es un número que es igual a la suma de sus propios dígitos cada uno elevado a la potencia del número de dígitos.
"""
def amstrong(num1,num2):
    """

    :param num1:
    :param num2:
    :return:
    """
    armstrong_numbers =[]

    for num in range(num1,num2 + 1):
        # Convertir el número a una lista de dígitos
        digits = [int(digit) for digit in str(num)]

        # Calcular la suma de los dígitos elevados a la potencia de la cantidad de dígitos
        power_sum = sum(digit ** len(digits) for digit in digits)
        if power_sum == num:
            armstrong_numbers.append(num)

    return armstrong_numbers

'''
Write the function string_oper which takes a string as input and return another string after removing words that have characters repeated

Input : "This is an example"
Output : "This is an"
'''
def string_oper(cadena):
    """
    :param cadena: cadena de texto
    :return: devuelve otra cadena después de eliminar las palabras que tienen caracteres repetidos.
    """
    cadena_split = cadena.split()
    # Filtrar palabras que no tienen caracteres repetidos
    filtered_words = [word for word in cadena_split if len(word) == len(set(word))]

    # Unir las palabras filtradas de nuevo en una cadena
    result_string = ' '.join(filtered_words)

    return result_string
'''
Write a function string_reverse which takes a string as input and return another string with each word in reversed order.

Example : "START OF THE PROJECT"
Output :  "TRATS FO EHT TCEJORP"
'''
def string_reverse(input_string):
    cadena = input_string.split()

    # Invertir cada palabra
    reversed_words = [word[::-1] for word in cadena]

    # Unir las palabras invertidas en una nueva cadena
    result_string = ' '.join(reversed_words)

    return result_string



lista1 = [1,2,3,4]
lista2 = [12,13,20,1,8,16,9,2,4,27,10,64]

list_oper(lista1,lista2)
resultado_2 = amstrong(10,200)

result = string_reverse("This is an example")
print(result)