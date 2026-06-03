# Sistema de Gestión y Reserva de Eventos

Proyecto académico desarrollado en Python para la administración y reserva de eventos culturales, educativos y recreativos.

## Descripción

Este sistema permite la gestión completa de eventos mediante diferentes tipos de usuarios y eventos. Los administradores pueden crear nuevos eventos, mientras que los clientes pueden registrarse, iniciar sesión, consultar eventos disponibles, realizar reservas, efectuar pagos y generar tickets de compra.

El proyecto fue desarrollado aplicando los principales conceptos de Programación Orientada a Objetos (POO), incluyendo abstracción, encapsulamiento, herencia y polimorfismo.

---

## Funcionalidades

### Administrador

* Inicio de sesión como administrador.
* Creación de nuevos eventos.
* Gestión del catálogo de eventos.

### Cliente

* Registro de usuarios.
* Inicio de sesión.
* Consulta de eventos disponibles.
* Reserva de entradas.
* Cancelación de reservas.
* Visualización de reservas realizadas.
* Generación automática de tickets.

### Sistema de Reservas

* Control de aforo disponible.
* Asignación automática de asientos.
* Gestión de estados de reserva.
* Simulación de proceso de pago.
* Cálculo automático de costos e impuestos.

---

## Conceptos de Programación Orientada a Objetos Aplicados

### Abstracción

Uso de clases abstractas mediante el módulo `abc`.

```python
class Usuario(ABC)
class Evento(ABC)
```

Implementación de métodos abstractos:

```python
@abstractmethod
def calcular_costo(self):
    pass
```

### Encapsulamiento

Protección de atributos utilizando atributos privados y propiedades.

```python
self._email
self._password
```

Uso de:

```python
@property
```

para controlar el acceso a la información.

### Herencia

Jerarquía de usuarios:

```python
Usuario
├── Admin
└── Cliente
```

Jerarquía de eventos:

```python
Evento
├── Concierto
├── Taller
└── Exposicion
```

### Polimorfismo

Cada tipo de evento implementa su propia versión del método:

```python
calcular_costo()
```

permitiendo que el sistema calcule automáticamente diferentes precios dependiendo del tipo de evento.

---

## Tecnologías Utilizadas

* Python 3
* Programación Orientada a Objetos (POO)
* Clases Abstractas (ABC)
* Herencia
* Polimorfismo
* Encapsulamiento
* Listas
* Menús interactivos por consola

---

## Estructura General

```text
Usuario
├── Admin
└── Cliente

Evento
├── Concierto
├── Taller
└── Exposicion

Espacio
Reserva
```

---

## Casos de Uso

* Gestión de conciertos.
* Gestión de talleres.
* Gestión de exposiciones.
* Reserva y compra de entradas.
* Administración de aforos.
* Emisión de tickets de compra.

---

## Autor

Brayan Ortega

Tecnología en Sistemas – UNIMINUTO
