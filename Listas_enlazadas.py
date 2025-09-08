# Paso 1 Definir un nodo
class Nodo:
    def __init__(self, dato):
        self.dato = dato # Valor del nodo
        self.siguiente = None # Apunta al siguiente nodo (inicialmente vacio)

class ListaEnlazada:
    def __init__(self):
        self.cabeza = None # Inicialmente la lista está vacia

    def insertar(self, dato):
        """Insertar un nuevo nodo al final de la lista"""
        nuevo_nodo = Nodo(dato)
        if not self.cabeza:
            self.cabeza = nuevo_nodo
            return
        actual = self.cabeza

        while actual.siguiente:
            actual = actual.siguiente
        actual.siguiente = nuevo_nodo

    def imprimir(self):
        """Imprime los valores de la lista"""
        actual = self.cabeza

        while actual:
            print(actual.dato, end=" → ")
            actual = actual.siguiente
        print("None")


lista = ListaEnlazada()

for i in range(10,60,10):
    lista.insertar(i)
"""
lista.insertar(1)
lista.insertar(2)
lista.insertar(3)
lista.insertar(4)
"""
lista.imprimir() # Salida: 10 → 20 → 30 → 40 → 50 → None