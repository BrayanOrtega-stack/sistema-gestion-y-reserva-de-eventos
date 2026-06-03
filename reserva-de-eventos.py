from abc import ABC, abstractmethod

class Usuario(ABC):
    def __init__(self, email, password):
        self._email = email
        self._password = password
        self.rol = None

    @property
    def email(self):
        return self._email

    @property
    def password(self):
        return self._password


class Admin(Usuario):
    def __init__(self, email, password):
        super().__init__(email, password)
        self.rol = "Admin"

    def crear_evento(self):
        print("\n--- CREAR EVENTO ---")
        id_e   = input("ID del evento: ")
        nombre = input("Nombre: ")
        fecha  = input("Fecha: ")
        hora   = input("Hora: ")
        tipo   = input("Tipo (Concierto/Taller/Exposicion): ").lower()
        aforo  = int(input("Aforo máximo: "))
        espacio = Espacio(input("Nombre del espacio: "), int(input("Capacidad: ")), input("Tipo de espacio: "))

        if tipo == "concierto":
            return Concierto(id_e, nombre, fecha, hora, aforo, espacio, input("Artista: "), input("Genero: "))
        elif tipo == "taller":
            return Taller(id_e, nombre, fecha, hora, aforo, espacio, input("Tema: "), int(input("Duración en horas: ")))
        else:
            return Exposicion(id_e, nombre, fecha, hora, aforo, espacio, input("Tipo de exposición: "))


class Cliente(Usuario):
    def __init__(self, email, password):
        super().__init__(email, password)
        self.rol = "Cliente"
        self.reservas = []

class Espacio:
    def __init__(self, nombre, capacidad, tipo):
        self.nombre = nombre
        self.capacidad = capacidad
        self.tipo = tipo

class Evento(ABC):
    IMPUESTO = 0.19

    def __init__(self, id_e, nombre, fecha, hora, tipo, aforo, espacio):
        self.id_e = id_e
        self.nombre = nombre
        self.fecha = fecha
        self.hora = hora
        self.tipo = tipo
        self.aforo = aforo
        self.espacio = espacio
        self.asiento_actual = 1

    @abstractmethod
    def calcular_costo(self):
        pass

    def mostrar_info(self, i):
        print(f"\n--- {i}. {self.nombre} ---")
        print(f"Tipo: {self.tipo} | Fecha: {self.fecha} | Hora: {self.hora}")
        print(f"Aforo disponible: {self.aforo} | Espacio: {self.espacio.nombre}")
        print(f"Precio: ${self.calcular_costo():,.0f}")


class Concierto(Evento):
    def __init__(self, id_e, nombre, fecha, hora, aforo, espacio, artista, genero):
        super().__init__(id_e, nombre, fecha, hora, "Concierto", aforo, espacio)
        self.artista = artista
        self.genero = genero

    def calcular_costo(self):
        return 50000 * (1 + self.IMPUESTO)

    def mostrar_info(self, i):
        super().mostrar_info(i)
        print(f"Artista: {self.artista} | Género: {self.genero}")


class Taller(Evento):
    def __init__(self, id_e, nombre, fecha, hora, aforo, espacio, tema, duracion):
        super().__init__(id_e, nombre, fecha, hora, "Taller", aforo, espacio)
        self.tema = tema
        self.duracion = duracion

    def calcular_costo(self):
        return 15000 * (1 + self.IMPUESTO)

    def mostrar_info(self, i):
        super().mostrar_info(i)
        print(f"Tema: {self.tema} | Duración: {self.duracion} horas")


class Exposicion(Evento):
    def __init__(self, id_e, nombre, fecha, hora, aforo, espacio, tipo_exposicion):
        super().__init__(id_e, nombre, fecha, hora, "Exposicion", aforo, espacio)
        self.tipo_exposicion = tipo_exposicion

    def calcular_costo(self):
        return 25000 * (1 + self.IMPUESTO)

    def mostrar_info(self, i):
        super().mostrar_info(i)
        print(f"Tipo exposición: {self.tipo_exposicion}")

class Reserva:
    def __init__(self, cliente, evento, cantidad):
        self.cliente = cliente
        self.evento = evento
        self.cantidad = cantidad
        self.estado = "Pendiente"
        self.asientos = []

    def formato_pesos(self, valor):
        return "${:,.0f}".format(valor).replace(",", ".")

    def asignar_asientos(self):
        for _ in range(self.cantidad):
            self.asientos.append("A" + str(self.evento.asiento_actual))
            self.evento.asiento_actual += 1

    def pagar(self):
        subtotal = self.evento.calcular_costo()
        total = subtotal * self.cantidad

        print("\n========== RESUMEN DE COMPRA ==========")
        print(f"Cliente: {self.cliente.email}")
        print(f"Evento: {self.evento.nombre} | Tipo: {self.evento.tipo}")
        print(f"Fecha: {self.evento.fecha} | Hora: {self.evento.hora}")
        print(f"Espacio: {self.evento.espacio.nombre}")
        print(f"Entradas: {self.cantidad} | Valor c/u: {self.formato_pesos(subtotal)}")
        print(f"Total: {self.formato_pesos(total)}")
        print("=======================================")

        if input("\n¿Desea continuar con el pago? (si/no): ").lower() != "si":
            self.cancelar_entradas()
            return

        print("\n--- PAGO ---")
        input("Número de tarjeta: ")
        input("Nombre del titular: ")
        input("Fecha de vencimiento: ")
        input("CVV: ")

        self.estado = "Pagada"
        self.asignar_asientos()
        self.generar_ticket(total)

    def cancelar_entradas(self):
        self.estado = "Cancelada"
        self.evento.aforo += self.cantidad
        print("\nReserva cancelada")

    def generar_ticket(self, total):
        print("\n========== TICKET ==========")
        print(f"Cliente: {self.cliente.email}")
        print(f"Evento: {self.evento.nombre} | Tipo: {self.evento.tipo}")
        print(f"Fecha: {self.evento.fecha} | Hora: {self.evento.hora}")
        print(f"Espacio: {self.evento.espacio.nombre}")
        print(f"Entradas: {self.cantidad} | Asientos: {self.asientos}")
        print(f"Total pagado: {self.formato_pesos(total)} | Estado: {self.estado}")
        print("================================")

def ejecutar():
    print("======================================")
    print("      CASA DE EVENTOS AURORA          ")
    print("======================================")

    administrador = Admin("admin@aurora.com", "1234")
    clientes = []

    catalogo = [
        Concierto("E001", "Festival Aurora", "15-06-2026", "7:00 PM", 200, Espacio("Sala Principal", 300, "Auditorio"), "Kris R", "Trap"),
        Taller("E002", "Taller de Pintura", "20-06-2026", "3:00 PM", 30, Espacio("Sala Creativa", 50, "Taller"), "Arte Moderno", 3),
        Exposicion("E003", "Exposición Renacimiento", "25-06-2026", "5:00 PM", 80, Espacio("Galeria Central", 100, "Exposicion"), "Arte Histórico")
    ]

    while True:
        print("\n========== MENÚ ==========")
        print("1. Registrarse\n2. Iniciar sesión\n3. Salir")
        opcion = input("Seleccione: ")

        if opcion == "1":
            clientes.append(Cliente(input("Email: "), input("Contraseña: ")))
            print("\nCuenta creada correctamente")

        elif opcion == "2":
            email    = input("Email: ")
            password = input("Contraseña: ")

            if email == administrador.email and password == administrador.password:
                print("\nBienvenido Administrador")
                while True:
                    print("\n--- PANEL ADMIN ---\n1. Crear evento\n2. Salir")
                    op = input("Seleccione: ")
                    if op == "1":
                        catalogo.append(administrador.crear_evento())
                        print("\nEvento agregado correctamente")
                    elif op == "2":
                        break
                    else:
                        print("\nOpción inválida")

            else:
                cliente_encontrado = None
                for c in clientes:
                    if c.email == email and c.password == password:
                        cliente_encontrado = c

                if cliente_encontrado is None:
                    print("\nUsuario no encontrado")
                    continue

                print("\nLogin exitoso")
                while True:
                    print("\n===== MENÚ CLIENTE =====\n1. Ver eventos\n2. Ver reservas\n3. Salir")
                    op = input("Seleccione: ")

                    if op == "1":
                        print("\n--- EVENTOS DISPONIBLES ---")
                        for i, evento in enumerate(catalogo):
                            evento.mostrar_info(i)

                        seleccion = int(input("\nSeleccione número del evento: "))
                        cantidad  = int(input("Cantidad de entradas: "))

                        if cantidad > catalogo[seleccion].aforo:
                            print("\nNo hay aforo suficiente")
                            continue

                        catalogo[seleccion].aforo -= cantidad
                        nueva_reserva = Reserva(cliente_encontrado, catalogo[seleccion], cantidad)
                        cliente_encontrado.reservas.append(nueva_reserva)

                        print("\n1. Pagar reserva\n2. Cancelar reserva")
                        if input("Seleccione: ") == "1":
                            nueva_reserva.pagar()
                        else:
                            nueva_reserva.cancelar_entradas()

                    elif op == "2":
                        print("\n--- MIS RESERVAS ---")
                        if not cliente_encontrado.reservas:
                            print("No tiene reservas")
                        for r in cliente_encontrado.reservas:
                            print(f"\nEvento: {r.evento.nombre} | Cantidad: {r.cantidad} | Estado: {r.estado} | Asientos: {r.asientos}")

                    elif op == "3":
                        print("\nCerrando sesión")
                        break
                    else:
                        print("\nOpción inválida")

        elif opcion == "3":
            print("\nGracias por usar el sistema")
            break
        else:
            print("\nOpción inválida")


if __name__ == "__main__":
    ejecutar()