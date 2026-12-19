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

Para reproducir exactamente la partida de [demostracion.txt](demostracion.txt):

1. Escribe `Ana` como nombre del jugador y `Max` como nombre de la mascota.
2. Ingresa estas opciones, presionando Enter después de cada una:

| Entrada | Acción o resultado |
|---|---|
| `5` | Intentar curar: se rechaza porque la salud está completa. |
| `4` | Intentar dormir: se rechaza porque la energía está completa. |
| `x` | Probar una opción inválida. |
| `8` | Mostrar el historial vacío. |
| `1` | Trabajar. |
| `2` | Alimentar. |
| `3` | Jugar. |
| `4` | Dormir. |
| `6` | Acariciar. |
| `7` | Mostrar el estado. |
| `8` | Mostrar el historial de acciones. |
| `9` | Salir de la partida. |
| `n` | No iniciar otra partida. |

Secuencia completa de opciones: `5, 4, x, 8, 1, 2, 3, 4, 6, 7, 8, 9, n`.

Las acciones rechazadas, las consultas y la opción inválida no avanzan el turno. Al finalizar, se han realizado cinco acciones exitosas.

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
Victoria Castro
