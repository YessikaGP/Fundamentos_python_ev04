# Taller de encapsulación: Producto

class Producto:
    def __init__(self, nombre, precio):
        self.nombre = nombre
        self.__precio = precio

    def get_precio(self):
        return self.__precio

    def set_precio(self, nuevo_precio):
        if nuevo_precio > 0:
            self.__precio = nuevo_precio
            print("Precio actualizado correctamente.")
        else:
            print("El precio debe ser mayor que cero.")

    def mostrar_producto(self):
        print("Producto:", self.nombre)
        print("Precio:", self.__precio)


producto1 = Producto("Teclado", 80000)
producto1.mostrar_producto()
producto1.set_precio(95000)
producto1.mostrar_producto()
