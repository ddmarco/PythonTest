from collections import Counter

# Enter your code here. Read input from STDIN. Print output to STDOUT
def data_oper(string1, string2):
    '''
    Split the string string1 with whitespace as delimiter
    Remove the words that contain characters that are not alphabets
    Remove the words whose length is less than 3
    Convert first letter of each word in to Upper case
    Store it in variable list1
    Type of list1 - List
    '''
    cadena1 = string1.split()
    palabras_filtradas = [word for word in cadena1 if word.isalpha()]
    palabras_mas_tres_caracteres = [word for word in palabras_filtradas if len(word) >= 3]
    list1 = [word.capitalize() for word in palabras_mas_tres_caracteres]  # Capitalize each word
    #print(list1)

    '''
    Split the string string2 with whitespace as delimiter
    Remove the words that contain characters that are not alphabets
    Remove the words whose length is less than 3
    Convert first letter of each word in to Upper case
    Store it in variable list2
    Type of list2 - List
    '''
    cadena2 = string2.split()
    filtro1 = [word for word in cadena2 if word.isalpha()]
    filtro2 = [word for word in filtro1 if len(word) >= 3]
    list2 = [word.capitalize() for word in filtro2]  # Capitalize each word
    #print(list2)

    '''
    Concatinate the lists list1,list2 and store it in variable list3
    Type of list3 - List
    '''

    list3 = list1 + list2
    print(list3)

    '''
    Find the count of each word in the list list3 and store it in variable count_dictionary
    Type of count_dictionary - Dictionary
    Keys have to be words
    Dictionary must be ordered based on Keys
    '''
    # Count the occurrences of each word using Counter
    count_dictionary = dict(Counter(list3))

    # Sort the dictionary by its keys
    sorted_count_dictionary = dict(sorted(count_dictionary.items()))

    # Print the result
    print(sorted_count_dictionary)
    '''
    Find the unique words from words of list3 and store it in variable list3_uni
    Type of list3_uni - list
    list3_uni must be sorted in ascending order
    '''

    list3_uni = sorted(list(set(list3)))
    print(list3_uni)

    '''
    Find the common words in list1,list2 and store it in variable common_tuple
    Type of common_tuple - tuple
    Words have to unique and sorted in ascending order
    If there are no common words in list1,list2 store an empty tuple
    '''
    common_words = sorted(set(list1) & set(list2))
    common_tuple = tuple(common_words)
    print(common_tuple)
    '''
    Find the words of list3 that ends with 's' and store it in variable ends_with
    Type of ends_with - tuple
    Words have to be unique and sorted in ascending order
    If there are no words in list3 that ends with 's', store an empty tuple
    '''
    ends_with = tuple(sorted(set(word for word in list3 if word.endswith('s'))))
    print(ends_with)
'''
    print(list3)
    print(count_dictionary)
    print(list3_uni)
    print(common_tuple)
    print(ends_with)

'''


data_oper("A glance at the outline map on page 4 may shows the location of theseancient works.",
          "To begin with the Mounds and Earthworks themselves, it may be said that there are many thousands of them.")