# GA1-220501093-04-AA1-EV04 – Fundamentos de Python: Clases, Objetos y Encapsulación

## Descripción del proyecto

Este proyecto fue desarrollado como evidencia de aprendizaje del SENA para practicar Programación Orientada a Objetos en Python.

La actividad trabaja los conceptos de clases, objetos y encapsulación mediante ejemplos sencillos, talleres prácticos y un reto integrador llamado **Sistema de Préstamos de Equipos**.

## Estructura del proyecto

```text
GA1-220501093-04-AA1-EV04_POO/
│── ejemplos_clases_objetos/
│   ├── ejemplo_persona.py
│   └── ejemplo_producto.py
│
│── taller_clases_objetos/
│   ├── estudiante.py
│   └── vehiculo.py
│
│── taller_encapsulacion/
│   ├── cuenta_bancaria.py
│   └── producto_encapsulado.py
│
│── reto_sistema_prestamos/
│   ├── equipo.py
│   ├── usuario.py
│   ├── prestamo.py
│   └── main.py
│
└── README.md
```

## Temas trabajados

- Creación de clases.
- Creación de objetos.
- Atributos y métodos.
- Constructor `__init__`.
- Encapsulación de atributos usando guion bajo.
- Métodos `get` y `set`.
- Uso de listas y diccionarios para almacenar información.
- Aplicación de POO en un sistema sencillo de préstamos.

## Cómo ejecutar los archivos

Desde la terminal, ubicarse dentro de la carpeta principal del proyecto y ejecutar los archivos con Python.

Ejemplos:

```bash
python ejemplos_clases_objetos/ejemplo_persona.py
python taller_clases_objetos/estudiante.py
python taller_encapsulacion/cuenta_bancaria.py
python reto_sistema_prestamos/main.py
```

## Explicación del reto integrador

El reto final consiste en un sistema básico para registrar préstamos de equipos.

Se crearon tres clases principales:

### Clase Equipo

Representa un equipo que puede ser prestado. Tiene atributos como código, nombre y disponibilidad. La disponibilidad se maneja de forma encapsulada para evitar modificarla directamente desde fuera de la clase.

### Clase Usuario

Representa a la persona que solicita un préstamo. Guarda datos como documento, nombre y programa de formación.

### Clase Prestamo

Relaciona un equipo con un usuario. Permite registrar el préstamo, consultar la información y devolver el equipo.

## Ejemplo de salida esperada

```text
=== SISTEMA DE PRÉSTAMOS DE EQUIPOS ===

Equipo registrado: Portátil Lenovo
Usuario registrado: Kevin Zapata

Préstamo realizado correctamente.
El equipo Portátil Lenovo ahora no está disponible.

Información del préstamo:
Usuario: Kevin Zapata
Equipo: Portátil Lenovo
Estado: Activo

Devolución realizada correctamente.
El equipo Portátil Lenovo vuelve a estar disponible.
```

## Reflexión personal

Con esta actividad aprendí que la Programación Orientada a Objetos permite organizar mejor el código porque cada clase representa una parte del problema real. También entendí que la encapsulación ayuda a proteger datos importantes, como el estado de disponibilidad de un equipo o el saldo de una cuenta. Al principio puede parecer más largo que hacer todo en un solo archivo, pero después se vuelve más ordenado y fácil de modificar.

## Capturas de ejecución

### Ejemplo Persona
![Persona](images/persona.PNG)

### Ejemplo Producto
![Producto](images/producto.PNG)

### Taller Estudiante
![Estudiante](images/estudiante.PNG)

### Taller Vehículo
![Vehiculo](images/vehiculo.png)

### Cuenta Bancaria
![Cuenta](images/cuenta.PNG)

### Producto Encapsulado
![Producto Encapsulado](images/producto_encapsulado.PNG)

### Sistema de Préstamos
![Prestamos](images/prestamos.png)