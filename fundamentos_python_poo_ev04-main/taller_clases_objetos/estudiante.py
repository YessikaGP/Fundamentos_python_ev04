# Taller de clases y objetos: Estudiante

class Estudiante:
    def __init__(self, nombre, programa, nota):
        self.nombre = nombre
        self.programa = programa
        self.nota = nota

    def mostrar_datos(self):
        print("Nombre:", self.nombre)
        print("Programa:", self.programa)
        print("Nota:", self.nota)

    def verificar_aprobacion(self):
        if self.nota >= 3.0:
            print("Estado: Aprobado")
        else:
            print("Estado: No aprobado")


estudiante1 = Estudiante("Kevin Zapata", "ADSO", 4.2)
estudiante1.mostrar_datos()
estudiante1.verificar_aprobacion()
