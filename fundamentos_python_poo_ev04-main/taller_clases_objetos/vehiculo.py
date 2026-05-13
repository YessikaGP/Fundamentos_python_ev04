# Taller de clases y objetos: Vehículo

class Vehiculo:
    def __init__(self, marca, modelo, velocidad):
        self.marca = marca
        self.modelo = modelo
        self.velocidad = velocidad

    def acelerar(self):
        self.velocidad += 10
        print("El vehículo aceleró. Velocidad actual:", self.velocidad, "km/h")

    def frenar(self):
        self.velocidad -= 10
        if self.velocidad < 0:
            self.velocidad = 0
        print("El vehículo frenó. Velocidad actual:", self.velocidad, "km/h")


vehiculo1 = Vehiculo("Suzuki", "AX4", 0)
vehiculo1.acelerar()
vehiculo1.acelerar()
vehiculo1.frenar()
