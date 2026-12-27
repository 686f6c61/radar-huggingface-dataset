# rakkateichou/balatro-brain

## Resumen

balatro-brain es un agente de refuerzo para el juego de cartas Balatro, desarrollado por el usuario rakkateichou, que combina una red neuronal de valores de aproximadamente 1 MB con un motor de simulación escrito en C++. El modelo decide todas las acciones de una partida: qué cartas jugar o descartar, qué comprar, vender, rerollear, abrir o saltar, y el orden de los jokers. Incluye un mod para el juego real que muestra la mejor jugada y puede ejecutarla con la tecla F8.

La relevancia de este proyecto radica en su eficiencia: consigue vencer partidas completas del juego real con 0,4 segundos por decisión en un solo hilo de CPU y sin necesidad de GPU. La política se entrenó mediante self-play y aprendizaje por diferencias temporales (TD-learning) sobre un motor propio del juego, lo que permite despliegue local con bajos requisitos de hardware.

El repositorio tiene 0 descargas y 0 likes, con un tamaño de 0,0 GB reportado en Hugging Face y pesos en un formato binario propio (`net.bin`). Es un proyecto no oficial, sin relación con LocalThunk ni Playstack.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de valores (value network) entrenada con TD-learning y self-play |
| Parámetros totales | No disponible (el autor indica que la red ocupa aproximadamente 1 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en formato binario propio `net.bin`) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Binario propio (`net.bin`) |

## Arquitectura y entrenamiento

La pieza central es una red neuronal de valores de aproximadamente 1 MB que estima el valor de las acciones disponibles en un estado dado de Balatro. El entrenamiento se realiza mediante learning por diferencias temporales (TD-learning) y self-play dentro de un motor propio del juego escrito en C++ (`game.hpp`, `sim.hpp`, `score.hpp`), que recrea las reglas del juego. El proceso de entrenamiento se puede reproducir con el binario `train.cpp`, que soporta entrenamiento multi-hilo (`--threads 8`) y partidas de evaluación.

El agente incluye un componente de búsqueda hacia delante: antes de responder, simula muchas veces una jugada por delante ("plays a move ahead many times before it answers"). El asesor `brain.cpp` lee el estado de la partida como JSON (una línea por pregunta) y devuelve las mejores jugadas; el mod `link.lua` expone los campos del protocolo. El modelo juega de forma limpia: no consulta el orden del mazo, las cartas boca abajo ni el contenido de los sobres, salvo una excepción: los jokers no descubiertos se identifican por su nombre. El proyecto no documenta en la información disponible el número de tokens ni la composición de datasets, al no tratarse de un modelo de lenguaje.

## Capacidades

- Decisiones de partida completa en Balatro: jugar o descartar cartas, comprar, vender, rerollear, abrir o saltar sobres y ordenar jokers.
- Búsqueda hacia delante con simulación de la jugada siguiente antes de responder.
- Self-play y TD-learning para estimar valores de estado-acción.
- Ejecución sobre CPU sin GPU, con 0,4 segundos por decisión en un hilo.
- Integración con el juego real mediante mod y tecla F8, y modo automático con `--play` y `--play --endless`.
- Conocimiento de los 150 jokers, mazos y apuestas del juego base.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, código, matemáticas, visión ni tool calling.

## Casos de uso

- **Asistente en partida real:** el mod muestra la mejor jugada en pantalla con un marco en las cartas y permite ejecutarla con F8; resulta adecuado porque el agente razona sobre el estado real del juego en 0,4 segundos por decisión.
- **Entrenamiento de jugadores:** el modo `--ms 3000` permite pedirle al agente más tiempo de reflexión para estudiar decisiones complejas; apropiado porque aumenta la profundidad de la búsqueda hacia delante.
- **Partidas automáticas y benchmarks:** con `--play` y `--play --endless` el agente juega la partida solo hasta ganarla o perderla; útil para validar estrategias y comparar mazos y apuestas.
- **Evaluación sin interfaz:** el binario `arena` ejecuta partidas con el motor propio (`--runs 20 --stake 8 --deck 4`); adecuado porque, por ejemplo, permite probar Gold Stake con Black Deck de forma reproducible.
- **Punto de partida para investigación en RL:** `train.cpp` permite continuar el entrenamiento del modelo con partidas propias (`--test 600 --stake 1 --deck 0`); útil para experimentar con TD-learning sobre juegos de cartas.
- **Integración en un cliente propio:** `brain.cpp` y `link.lua` documentan un protocolo JSON que permite sustituir `play.py` por un cliente personalizado; apropiado porque el protocolo es explícito y desacoplado.
- **Estudio de eficiencia en inferencia:** la red de 1 MB sin GPU sirve para estudiar despliegues de RL en entornos de recursos limitados; útil porque funciona en un solo hilo de CPU.

## Benchmarks y rendimiento

Partidas completas del juego real (código del propio juego ejecutado sin pantalla), 0,4 segundos por decisión en un hilo de CPU:

| Mazo y apuesta | Partidas ganadas |
|---|---|
| Red Deck, White Stake | 22 de 24 |
| Blue Deck, stake 4 | 80 de 84 |
| Red Deck, stake 4 | 32 de 40 |
| Black Deck, Gold Stake | 0 de 24 |

- Tras ganar, el agente continúa en modo endless: habitualmente llega al ante 11 y como máximo al 13.
- Gold Stake con Black Deck queda fuera de su alcance: suele llegar al ante 5 y en una ocasión al ante 8.
- Un asesor manual anterior ganó 3 de 24 en White Stake.
- El autor advierte que las tres primeras filas se usaron parcialmente para elegir esta red frente a otra, por lo que deben tomarse como ligeramente favorecedoras.

Sin búsqueda hacia delante, solo con reglas rápidas y la red, en partidas del motor propio (8,000 partidas por configuración, % de victorias):

| Apuesta | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|
| Red Deck | 82,8 | 78,5 | 61,7 | 55,4 | 49,1 | 24,2 | 13,0 | 6,9 |
| Black Deck | 70,6 | 62,6 | 42,7 | 37,2 | 26,6 | 11,4 | 5,2 | 2,4 |

## Requisitos de hardware

- Inferencia sin GPU: el autor indica que no necesita GPU; la red ocupa aproximadamente 1 MB y el asesor se ejecuta en CPU.
- Procesador: el `brain.exe` precompilado está compilado para procesadores x86-64-v3 (aproximadamente de 2013 en adelante).
- Latencia: 0,4 segundos por decisión en un solo hilo de CPU en partidas del juego real; el tiempo de reflexión es configurable con `--ms` (1 segundo por defecto).
- Compilación: se necesita un compilador C++17 (g++ o clang, con extensiones GNU); en Linux o Windows con MinGW se compila con `-O3 -march=native -ffast-math -pthread`.
- Entrega: `brain.exe` listo para Windows; compilación propia documentada para Linux, Steam Deck (Proton con `WINEDLLOVERRIDES="winmm=n,b" %command%`) y Mac; estas plataformas no están probadas por el autor.
- Impacto en el juego real: requiere Lovely (probado con Balatro 1.0.1 y Lovely 0.10.0 en Windows 11), Python 3.8 o superior y `winmm.dll` en la carpeta del juego.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| balatro-brain | Red de valores RL (TD-learning, self-play) para Balatro | No disponible (~1 MB) | No disponible | 22/24 en White Stake; 80/84 en Blue Deck stake 4; 0/24 en Black Deck Gold Stake | MIT | Hugging Face |
| Asesor manual anterior (mismo proyecto) | Reglas hechas a mano | No aplica | No disponible | 3 de 24 victorias en White Stake | No disponible | No disponible |

No se dispone en la información proporcionada de otros modelos de IA para Balatro comparables; el único punto de comparación es el asesor manual mencionado por el autor.

## Limitaciones y advertencias

- **Rendimiento en apuestas altas:** Black Deck Gold Stake está claramente fuera de su capacidad (0 de 24; llega típicamente al ante 5).
- **Sesgos por selección de benchmarks:** las tres primeras filas de resultados del juego real se usaron también para elegir esta red frente a otra, por lo que pueden estar ligeramente favorecidas.
- **Uso en el juego real irreversible:** las jugadas hechas con F8 o `--play` cuentan como propias: desbloquean logros de Steam y aumentan estadísticas y progreso, y no se puede volver atrás (los logros son por cuenta de Steam).
- **Mods y desafíos:** con mods que añaden cartas o cambian reglas la recomendación es, en el mejor de los casos, una conjetura; no conoce las reglas especiales de los desafíos.
- **Juego limpio con excepción:** no consulta el orden del mazo, las cartas boca abajo ni el contenido de los sobres, pero los jokers no descubiertos se identifican por su nombre.
- **Red local:** el mod solo escucha programas del mismo PC (puerto 29324 o `BALATRO_BRAIN_PORT`) y no hace nada si no hay ninguno conectado.
- **Plataformas no validadas:** Linux, Steam Deck y Mac solo se documentan con compilación propia y no han sido probados por el autor.
- **Licencia y marca:** licencia MIT, pero es un proyecto no oficial, sin relación con LocalThunk ni Playstack; el repositorio no incluye archivos, arte, sonido ni fuentes del juego.
- **Formato de pesos propietario:** los pesos van en `net.bin`, un formato binario propio sin cuantización documentada ni interoperabilidad con ecosistemas estándar (GGUF, safetensors).
- **Capacidad fuera de alcance:** no es un modelo de lenguaje; no resuelve tareas generales de texto, código ni visión.

## Enlaces

- Hugging Face: https://huggingface.co/rakkateichou/balatro-brain
- Juego Balatro: https://www.playbalatro.com/
- Python: https://www.python.org/downloads/
- Lovely injector: https://github.com/ethangreen-dev/lovely-injector
- Releases de Lovely (Windows): https://github.com/ethangreen-dev/lovely-injector/releases
