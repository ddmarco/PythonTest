class Auto:
    # Atributo de clase (compartido por todas las instancias)
    modelo = "Deportivo"

    # Metodo __init__(constructor)
    def __init__(self, marca, motor):
        self.marca = marca
        self.motor = motor

    # Metodo de instancia
    def encender(self):
        print(f"Auto {self.marca} encendido")

    def info(self):
        return f"Este auto {self.marca} {self.modelo} tiene un motor {self.motor}"


# Instanciar objetos de la clase Auto
Auto1 = Auto("Mercedes", "V6")
Auto2 = Auto("Ferrari","V12")

# Acceder a los atributos
print(Auto1.marca)
print(Auto2.motor)

# Llamar a los metodos
Auto1.encender()
print(Auto2.info())

