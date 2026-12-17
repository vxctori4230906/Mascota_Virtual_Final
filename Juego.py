# PROYECTO FINAL: MASCOTA VIRTUAL


class Juego:
    def __init__(self, jugador):
        self.jugador = jugador  # Agregacion
        self.turno = 1
        self.activo = True
        self.meta_turnos = 20
        self.historial = []

    def mostrar_menu(self):
        nombre = self.jugador.mascota.nombre
        print(f"\n--- CUIDADOS DE {nombre.upper()} ---")
        print(f"Turno: {self.turno}/{self.meta_turnos}")
        print(f"Monedas disponibles: {self.jugador.monedas}")
        print("1. Trabajar (+30 monedas)")
        print("2. Alimentar (20 monedas)")
        print("3. Jugar (20 de energia)")
        print("4. Dormir (+30 de energia)")
        print("5. Curar (40 monedas)")
        print("6. Acariciar (+10 de felicidad)")
        print("7. Mostrar estado")
        print("8. Mostrar historial")
        print("9. Salir")

    def avanzar_turno(self, accion):
        self.jugador.mascota.actualizar_estado()
        self.historial.append(f"Turno {self.turno}: {accion}")
        self.turno += 1

    def mostrar_historial(self):
        print("\n--- HISTORIAL ---")
        if len(self.historial) == 0:
            print("Todavia no realizaste ninguna accion.")
        else:
            for registro in self.historial:
                print(registro)

    def iniciar(self):
        print("\n=== BIENVENIDO A MASCOTA VIRTUAL ===")
        print(f"Hola, {self.jugador.nombre}!")
        print(f"Cuida a {self.jugador.mascota.nombre} durante {self.meta_turnos} turnos.")
        while (self.activo and self.jugador.mascota.esta_viva()
               and self.turno <= self.meta_turnos):
            self.jugador.mascota.mostrar_estado()
            self.mostrar_menu()
            entrada = input("\nSelecciona una opcion: ").strip()
            if entrada not in ("1", "2", "3", "4", "5", "6", "7", "8", "9"):
                print("Opcion incorrecta. Intenta nuevamente.")
                continue

            opcion = int(entrada)
            accion_realizada = False
            accion = ""

            if opcion == 1:
                accion = "Trabajar"
                accion_realizada = self.jugador.trabajar()
            elif opcion == 2:
                accion = "Alimentar"
                accion_realizada = self.jugador.alimentar_mascota()
            elif opcion == 3:
                accion = "Jugar"
                accion_realizada = self.jugador.jugar_con_mascota()
            elif opcion == 4:
                accion = "Dormir"
                accion_realizada = self.jugador.dormir_mascota()
            elif opcion == 5:
                accion = "Curar"
                accion_realizada = self.jugador.curar_mascota()
            elif opcion == 6:
                accion = "Acariciar"
                accion_realizada = self.jugador.acariciar_mascota()
            elif opcion == 7:
                self.jugador.mostrar_estado()
            elif opcion == 8:
                self.mostrar_historial()
            else:
                self.activo = False

            if accion_realizada:
                self.avanzar_turno(accion)

        self.finalizar()

    def finalizar(self):
        nombre = self.jugador.mascota.nombre
        print("\n=== FIN DE LA PARTIDA ===")
        if not self.jugador.mascota.esta_viva():
            print(f"{nombre} se ha quedado sin salud. Has perdido la partida.")
        elif self.turno > self.meta_turnos:
            print(f"Felicidades! {nombre} sobrevivio {self.meta_turnos} turnos.")
            print("Has ganado la partida!")
        else:
            print(f"Hasta pronto, {self.jugador.nombre}!")

        print(f"Turnos completados: {self.turno - 1}")
        print(f"Acciones realizadas: {len(self.historial)}")
        self.jugador.mostrar_estado()
        self.mostrar_historial()


class Jugador:
    def __init__(self, nombre, nombre_mascota):
        self.nombre = nombre
        self.monedas = 100
        self.mascota = Mascota(nombre_mascota)  # Composicion

    def trabajar(self):
        self.monedas += 30
        print(f"{self.nombre}, has ganado 30 monedas.")
        return True

    def alimentar_mascota(self):
        if self.mascota.hambre == 0:
            print(f"{self.mascota.nombre} no tiene hambre.")
            return False
        elif self.monedas < 20:
            print("No tienes suficientes monedas para alimentar.")
            return False
        else:
            self.monedas -= 20
            return self.mascota.alimentar()

    def jugar_con_mascota(self):
        return self.mascota.jugar()

    def dormir_mascota(self):
        return self.mascota.dormir()

    def curar_mascota(self):
        if self.mascota.salud == 100:
            print(f"{self.mascota.nombre} tiene buena salud.")
            return False
        elif self.monedas < 40:
            print("No tienes suficientes monedas para curar.")
            return False
        else:
            self.monedas -= 40
            return self.mascota.curar()

    def acariciar_mascota(self):
        return self.mascota.acariciar()

    def mostrar_estado(self):
        print(f"\n--- ESTADO DE {self.nombre.upper()} ---")
        print(f"Nombre: {self.nombre}")
        print(f"Monedas: {self.monedas}")
        self.mascota.mostrar_estado()


class Mascota:
    def __init__(self, nombre):
        self.nombre = nombre
        self.hambre = 50
        self.energia = 100
        self.felicidad = 50
        self.salud = 100

    def alimentar(self):
        self.hambre = max(0, self.hambre - 20)
        print(f"{self.nombre} ha comido.")
        return True

    def jugar(self):
        if self.energia >= 20:
            self.felicidad = min(100, self.felicidad + 20)
            self.energia -= 20
            self.hambre = min(100, self.hambre + 10)
            print(f"{self.nombre} se ha divertido.")
            return True
        else:
            print(f"{self.nombre} necesita descansar.")
            return False

    def dormir(self):
        if self.energia == 100:
            print(f"{self.nombre} no necesita descansar todavia.")
            return False
        self.energia = min(100, self.energia + 30)
        print(f"{self.nombre} ha descansado.")
        return True

    def curar(self):
        self.salud = min(100, self.salud + 20)
        print(f"{self.nombre} ha recuperado salud.")
        return True

    def acariciar(self):
        self.felicidad = min(100, self.felicidad + 10)
        print(f"{self.nombre} se siente querido.")
        return True

    def actualizar_estado(self):
        self.hambre = min(100, self.hambre + 5)
        self.energia = max(0, self.energia - 5)
        self.felicidad = max(0, self.felicidad - 5)
        if self.hambre >= 90 or self.energia == 0 or self.felicidad == 0:
            self.salud = max(0, self.salud - 10)
            print(f"Advertencia: {self.nombre} esta perdiendo salud.")

    def esta_viva(self):
        return self.salud > 0

    def barra(self, valor):
        bloques = valor // 10
        return "[" + "#" * bloques + "-" * (10 - bloques) + "]"

    def mostrar_estado(self):
        print(f"\n--- ESTADO DE {self.nombre.upper()} ---")
        print(f"Hambre:    {self.barra(self.hambre)} {self.hambre}/100")
        print(f"Energia:   {self.barra(self.energia)} {self.energia}/100")
        print(f"Felicidad: {self.barra(self.felicidad)} {self.felicidad}/100")
        print(f"Salud:     {self.barra(self.salud)} {self.salud}/100")
        if self.hambre >= 90:
            print("Alerta: tiene mucha hambre.")
        if self.energia < 20:
            print("Alerta: necesita dormir.")
        if self.felicidad <= 20:
            print("Alerta: necesita atencion.")
        if self.salud <= 30:
            print("Alerta: salud critica.")


# PROGRAMA PRINCIPAL
if __name__ == "__main__":
    while True:
        print("\n============================")
        print("       NUEVA PARTIDA")
        print("============================")
        nombre_jugador = input("Escribe tu nombre: ").strip()
        nombre_mascota = input("Nombre de tu mascota: ").strip()
        if not nombre_jugador or not nombre_mascota:
            print("Los nombres no pueden estar vacios.")
            continue

        jugador = Jugador(nombre_jugador, nombre_mascota)
        juego = Juego(jugador)
        juego.iniciar()

        respuesta = input("\nDeseas jugar otra vez? (s/n): ").lower().strip()
        while respuesta not in ("s", "n"):
            respuesta = input("Escribe s o n: ").lower().strip()
        if respuesta == "n":
            print("Gracias por jugar. Hasta pronto!")
            break
