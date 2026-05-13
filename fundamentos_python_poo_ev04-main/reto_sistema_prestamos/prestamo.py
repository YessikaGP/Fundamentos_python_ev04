class Prestamo:
    def __init__(self, usuario, equipo):
        self.usuario = usuario
        self.equipo = equipo
        self.__activo = False

    def registrar_prestamo(self):
        if self.equipo.prestar():
            self.__activo = True
            print("Préstamo realizado correctamente.")
        else:
            print("No se puede prestar el equipo porque no está disponible.")

    def devolver_prestamo(self):
        if self.__activo:
            self.equipo.devolver()
            self.__activo = False
            print("Devolución realizada correctamente.")
        else:
            print("No hay un préstamo activo para devolver.")

    def mostrar_prestamo(self):
        estado = "Activo" if self.__activo else "Finalizado"
        print("Información del préstamo:")
        print("Usuario:", self.usuario.nombre)
        print("Equipo:", self.equipo.nombre)
        print("Estado:", estado)
