# Mascota virtual
Juego de consola en Python. Administra monedas y cuidados para mantener viva a tu mascota durante 20 turnos.

## Cómo ejecutarlo
Instala Python 3. Abre la carpeta en VS Code y ejecuta `python Juego.py` (o `py Juego.py` en Windows). También puedes abrir el archivo en Thonny y presionar F5. No necesita librerías externas.

## Reglas
La partida comienza con 100 monedas, hambre 50, energía 100, felicidad 50 y salud 100.
- Trabajar: +30 monedas.
- Alimentar: cuesta 20 monedas, hambre -20; no se permite sin monedas o con hambre 0.
- Jugar: felicidad +20, energía -20, hambre +10; requiere al menos 20 de energía.
- Dormir: energía +30; no se permite con energía 100.
- Curar: cuesta 40 monedas, salud +20; no se permite sin monedas o con salud 100.
- Acariciar: felicidad +10, gratis.
- Cada acción exitosa aumenta hambre 5, reduce energía 5 y reduce felicidad 5. Los indicadores se mantienen entre 0 y 100. Si hambre >=90, energía 0 o felicidad 0, se pierden 10 de salud (una sola vez por turno).
- Consultas, opciones inválidas y acciones rechazadas no avanzan el turno.
- Se gana al completar 20 turnos con salud positiva. Si la salud llega a 0 se pierde. Se puede salir antes.

## Cómo se usa
Ejemplo: inicia como Ana y llama a la mascota Max. Escribe 5 para intentar curar (rechazado por salud completa), 1 para trabajar, 2 para alimentar, 3 para jugar, 4 para dormir, 6 para acariciar, 8 para ver el historial y 9 para salir. Responde n para terminar. Consulta la [ejecución real](demostracion.txt).

Ejemplo del resultado en consola:

```text
=== FIN DE LA PARTIDA ===
Hasta pronto, Ana!
Turnos completados: 5
Acciones realizadas: 5

--- ESTADO DE ANA ---
Nombre: Ana
Monedas: 110

--- ESTADO DE MAX ---
Hambre:    [######----] 65/100
Energia:   [########--] 85/100
Felicidad: [#####-----] 55/100
Salud:     [##########] 100/100

--- HISTORIAL ---
Turno 1: Trabajar
Turno 2: Alimentar
Turno 3: Jugar
Turno 4: Dormir
Turno 5: Acariciar
```

## Diagrama UML
![Diagrama UML](diagrama_uml.png)

## Las clases
- Juego: administra el menú, turnos, objetivo e historial.
- Jugador: administra las monedas y las acciones de cuidado.
- Mascota: controla sus indicadores y sus cambios.

## Relaciones
- Agregación Juego–Jugador: el jugador se crea afuera y se pasa al constructor; puede existir sin Juego.
- Composición Jugador–Mascota: la mascota se crea dentro del constructor del jugador; en este diseño pertenece a él.

## Autor
[Escribe aquí tu nombre]
