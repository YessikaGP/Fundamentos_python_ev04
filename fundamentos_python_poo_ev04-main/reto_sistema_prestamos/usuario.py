class Usuario:
    def __init__(self, documento, nombre, programa):
        self.documento = documento
        self.nombre = nombre
        self.programa = programa

    def mostrar_info(self):
        print(f"Documento: {self.documento}")
        print(f"Nombre: {self.nombre}")
        print(f"Programa: {self.programa}")
