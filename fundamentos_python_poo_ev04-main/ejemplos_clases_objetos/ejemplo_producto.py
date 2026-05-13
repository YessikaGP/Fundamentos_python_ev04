# Ejemplo de una clase Producto

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.precio = precio

    def mostrar_informacion(self):
        print("Producto:", self.nombre)
        print("Precio:", self.precio)


producto1 = Producto("Mouse inalámbrico", 45000)
producto1.mostrar_informacion()
