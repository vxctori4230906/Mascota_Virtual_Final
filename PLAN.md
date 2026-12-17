# Plan: Mascota virtual
**Idea y objetivo:** administrar los recursos del jugador y cuidar a una mascota para que sobreviva 20 turnos.
## Reglas numéricas y prohibiciones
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

**Ejemplo:** Ana adopta a Max. Intenta curarlo con salud completa y el juego lo impide. Trabaja, alimenta, juega, duerme y acaricia. Tras cinco turnos tiene 110 monedas; Max tiene hambre 65, energía 85, felicidad 55 y salud 100. Consulta el historial y sale.
**Clases:** Juego, Jugador y Mascota.
