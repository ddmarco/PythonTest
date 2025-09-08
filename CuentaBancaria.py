
class CuentaBancaria:
    """Clase que representa una cuenta bancaria"""
    def __init__(self, titular, saldo):
        self.titular = titular
        self.__saldo = saldo

    @property
    def saldo(self):
        return self.__saldo

    def depositar(self, cantidad):
        self.__saldo += cantidad
        print(f"Deposito de ${cantidad} exitoso\n Saldo actual: ${self.__saldo}")

    def retirar(self, cantidad):
        if 0 < cantidad <= self.__saldo:
            self.__saldo -= cantidad
            print(f"Retiro de ${cantidad} exitoso!")
        else:
            print(f"Fondos insuficientes")

# Uso
cuenta = CuentaBancaria("Sofia",4000)
cuenta.depositar(9000)
cuenta.retirar(3000)
print(cuenta.saldo)

#####################################################################
class Persona:
    # Constructor
    def __init__(self, nombre, edad, nacionalidad):
        self.nombre = nombre
        self.edad = edad
        self.nacionalidad = nacionalidad

    def saludar(self):
        print(f"Hola, te saluda {self.nombre}")

    def info(self):
        print(f"Nombre: {self.nombre}\nEdad: {self.edad}\nNacionalidad: {self.nacionalidad}\n")

'''
# Uso Clase Persona
persona1 = Persona("Sofia",26,"Mexicana")
persona2 = Persona("Nicole",28,"Argentina")

print(persona1.info())
persona2.saludar()
'''

class Estudiante(Persona):
    def __init__(self, nombre,edad,nacionalidad, universidad, carrera):
        super().__init__(nombre,edad,nacionalidad)
        self.universidad = universidad
        self.carrera = carrera

    def estudiante_info(self):
        print(f"{self.nombre} estudia {self.carrera} en {self.universidad}")

"""
estudiante1 = Estudiante("Karen",23,"Mexicana", "ITESM","Arquitectura")
estudiante2 = Estudiante("Fernando", 19,"Italiano", "IPN", "Ingenieria")

estudiante2.saludar()
print(estudiante1.estudiante_info())
"""

class Producto:
    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock
    def __str__(self):
        return f"{self.nombre} (${self.precio})"

class CarritoCompras:
    def __init__(self):
        self.carrito = []

    def agregar_producto(self, producto, cantidad=1):
        if producto.stock >= cantidad:
            self.carrito.append((producto, cantidad))
            producto.stock -= cantidad
            print(f"Se agrego {cantidad} unidad(es) de {producto}")
        else:
            print(f"Stock insuficiente!")

    def total(self):
        return sum(p.precio * cantidad for p, cantidad in self.carrito)

    def mostrar_carrito(self):
        print("Carrito: ")
        for p, cantidad in self.carrito:
            print(f"- {p.nombre}: {cantidad} x ${p.precio}")

    #def eliminar_producto(self, producto):

p1 = Producto("Laptop",12000, 10)
p2 = Producto("Pantalla", 29000, 5)

carrito = CarritoCompras()
carrito.agregar_producto(p1, 2)
carrito.agregar_producto(p2,3)

carrito.mostrar_carrito()
print("Total a pagar: ", carrito.total())
