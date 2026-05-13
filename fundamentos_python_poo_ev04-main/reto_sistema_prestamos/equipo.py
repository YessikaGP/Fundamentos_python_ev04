class Equipo:
    def __init__(self, codigo, nombre, tipo):
        self.codigo = codigo
        self.nombre = nombre
        self.tipo = tipo
        self.__disponible = True

    def esta_disponible(self):
        return self.__disponible

    def prestar(self):
        if self.__disponible:
            self.__disponible = False
            return True
        return False

    def devolver(self):
        self.__disponible = True

    def mostrar_info(self):
        estado = "Disponible" if self.__disponible else "Prestado"
        print(f"Código: {self.codigo}")
        print(f"Equipo: {self.nombre}")
        print(f"Tipo: {self.tipo}")
        print(f"Estado: {estado}")
