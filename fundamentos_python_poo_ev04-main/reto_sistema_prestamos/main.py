from equipo import Equipo
from usuario import Usuario
from prestamo import Prestamo

print("=== SISTEMA DE PRÉSTAMOS DE EQUIPOS ===\n")

# Diccionarios para organizar la información
equipos = {}
usuarios = {}

# Registro de equipo
equipo1 = Equipo("EQ001", "Portátil Lenovo", "Computador")
equipos[equipo1.codigo] = equipo1

# Registro de usuario
usuario1 = Usuario("1001234567", "Kevin Zapata", "ADSO")
usuarios[usuario1.documento] = usuario1

print("Equipo registrado:", equipo1.nombre)
print("Usuario registrado:", usuario1.nombre)
print()

# Crear préstamo
prestamo1 = Prestamo(usuario1, equipo1)
prestamo1.registrar_prestamo()
print()

# Consultar información
prestamo1.mostrar_prestamo()
print()

print("Estado del equipo después del préstamo:")
equipo1.mostrar_info()
print()

# Devolver equipo
prestamo1.devolver_prestamo()
print()

print("Estado del equipo después de la devolución:")
equipo1.mostrar_info()
