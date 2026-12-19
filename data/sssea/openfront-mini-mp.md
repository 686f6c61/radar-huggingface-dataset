# SSSEA/openfront-mini-mp

## Resumen

`SSSEA/openfront-mini-mp` es un repositorio publicado en Hugging Face que no contiene un modelo de inteligencia artificial en el sentido habitual (pesos, tokenizador o arquitectura neuronal), sino el código fuente de un videojuego multijugador de conquista territorial en navegador llamado OpenFront, en su variante "Mini Multiplayer + Bot AI + JOINER (v3)". El autor es el usuario SSSEA y el repositorio se creó el 19 de diciembre de 2026 con 0 descargas y 0 likes en el momento de la consulta.

El proyecto implementa un servidor autoritativo en Node.js que comparte reglas deterministas (`public/sim.mjs`) entre servidor, bots, cliente y pruebas, con una capa de comunicación por WebSocket. Incluye bots controlados por reglas (no por un modelo de lenguaje), un sistema de alianzas (`allyOf`), una entidad automática llamada JOINER que se infiltra en lobbies grandes y un modo de lobby simulado con 64 jugadores falsos.

Su relevancia es limitada para la comunidad de IA: se trata de un artefacto de ingeniería de juego, no de un modelo entrenado. La ficha se redacta igualmente para dejar constancia de que el repositorio no ofrece pesos, benchmarks ni capacidades de inferencia, y para evitar que se confunda con un modelo utilizable en pipelines de IA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: servidor de juego en Node.js con reglas deterministas (`public/sim.mjs`) y bots basados en reglas |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (la documentación está en turco; la interfaz no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene código JavaScript, no pesos) |

## Arquitectura y entrenamiento

No existe arquitectura de red neuronal ni proceso de entrenamiento. El sistema se compone de un servidor (`server.js`) que gestiona lobbies, flujo de partida, IA de bots, JOINER y servicio de ficheros estáticos, y de un módulo de simulación determinista (`public/sim.mjs`) con funciones como `spawnGrid`, `canMove`, `applyMove`, `captureSize`, `houseGrowCell` y `sortIntents`. El cliente (`public/client.js`) dibuja en canvas y envía órdenes por WebSocket; existe un cliente antiguo (`public/client.mjs`) conservado como referencia.

La "IA" de los bots es una heurística de reglas: en la fase de comando cada jugador emite una intención (`attack`, `build` o `idle`), los bots pueden recibir órdenes del propietario (`bot_order` con `auto`, `hold`, `move` o `attack`) y el sistema de alianzas impide emitir ataques contra el aliado. El cálculo de frontera (`frontierCell`) usa BFS multi-fuente con coste O(W·H). No hay datos de entrenamiento, RLHF, DPO ni innovaciones de inferencia que reportar.

## Capacidades

- Servidor de juego multijugador autoritativo con comunicación por WebSocket y hasta 128 jugadores por lobby (`MAX_PLAYERS`).
- Rejilla configurable (`GRID_SIZE`, por defecto 30×30), hasta 600 turnos (`MAX_TURNS`) y tick de 250 ms (4 Hz).
- Fase de expansión automática de 30 segundos (`EXPANSION_SECONDS`) con tope de captura por turno (`expansionCap`).
- Comandos de jugador: `attack` (contra un jugador objetivo), `build` (hasta 3 casas) e `idle`.
- Bots controlables por el propietario mediante `bot_order` (`auto`, `hold`, `move`, `attack`).
- Sistema de alianzas (`allyOf`) que bloquea órdenes de ataque contra el aliado, tanto en `order` como en `bot_order`.
- Entidad JOINER que vigila el mayor lobby abierto (umbral `JOINER_WATCH=64`), se une al superar `JOINER_JOIN=65` y se alía con el humano entrante.
- Lobby de demostración con `SIM_PLAYERS=64`, que añade 2 bots aliados al jugador real y arranca la partida unos 2,5 segundos después.
- Tres condiciones de victoria: dominación (mitad de las casillas), eliminación (último superviviente) o tiempo (mayor territorio al agotar turnos).
- Herramienta CLI (`state1.mjs`) que se conecta por WebSocket, obtiene el estado y lo representa en ASCII.
- No dispone de generación de texto, razonamiento, código, visión, tool calling genérico ni capacidades multilingües propias de un LLM.

## Casos de uso

- Prototipado de juegos de conquista territorial en navegador: el servidor autoritativo y las reglas deterministas permiten iterar sobre mecánicas sin reescribir la lógica en cliente y servidor.
- Pruebas de sistemas de alianzas y órdenes restringidas: el par `allyOf` y `bot_order` sirve para validar que las restricciones se aplican en ambos caminos de comando.
- Simulación de lobbies con carga sintética: `SIM_PLAYERS=64` genera un lobby falso que permite medir el comportamiento del servidor con decenas de entidades antes de abrir a jugadores reales.
- Investigación sobre bots basados en reglas: el proyecto ofrece un entorno cerrado y determinista para comparar heurísticas de ataque, construcción y expansión.
- Automatización de pruebas de integración: `state1.mjs` y la API WebSocket permiten escribir clientes de prueba que validen transiciones de estado (`lobby_list`, `state`, `turn`, `game_over`).
- Demostraciones educativas de WebSocket y estado compartido: el código ilustra un patrón de servidor autoritativo con reglas comunes en un solo módulo.
- Análisis de escalado de lobbies: los parámetros `MAX_PLAYERS`, `MAX_BOTS` y `JOINER_SCAN_MS` permiten estudiar el coste de escaneo y emparejamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente pruebas funcionales: una partida con 3 humanos y 3 bots procesó 37 turnos en 9 segundos, con bots y casas creciendo y un ranking coherente (Host 20, Bot2 18, Bot3 18, Oyuncu32 18, Bot1 8, Oyuncu31 1; total 90/900 casillas). También se verificó que `bot_order attack` contra un objetivo concreto ("Oyuncu32", 18 casillas) funciona y que el ataque contra un aliado devuelve el error "Müttefikine saldırı emri verilemez".

## Requisitos de hardware

- VRAM: no aplica; no hay pesos ni inferencia neuronal.
- CPU y memoria: cualquier máquina capaz de ejecutar Node.js con la dependencia `ws`; el consumo depende del número de lobbies y de la rejilla (`GRID_SIZE`).
- GPU: no requerida.
- Despliegue: `npm install` y `npm start` (por defecto en `http://localhost:9000`), con variables de entorno `PORT`, `GRID_SIZE`, `MAX_TURNS`, `TICK_MS`, `MAX_PLAYERS`, `MAX_BOTS`, `EXPANSION_SECONDS`, `SIM_PLAYERS`, `JOINER_WATCH`, `JOINER_JOIN` y `JOINER_SCAN_MS`.
- Latencia y throughput: tick configurado a 250 ms (4 Hz); en la prueba documentada se procesaron 37 turnos en 9 segundos con 6 entidades. No hay mediciones de throughput con el lobby máximo de 128 jugadores.

## Comparativa con modelos similares

No disponible. El repositorio no es un modelo de IA y no se han identificado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de IA: no hay pesos, tokenizador, arquitectura ni capacidades de generación. No debe emplearse como sustituto de un LLM.
- La licencia no está declarada en la información disponible, por lo que no puede asumirse su uso comercial sin consultar al autor.
- La documentación está redactada en turco y no se declaran idiomas soportados por la interfaz.
- Los bots son heurísticos y no aprenden; su comportamiento depende por completo de las reglas de `public/sim.mjs`.
- El proyecto tiene 0 descargas y 0 likes, y se creó y actualizó en un intervalo de menos de un minuto, lo que sugiere un artefacto recién subido sin validación externa.
- El cliente antiguo (`public/client.mjs`) se conserva como referencia y no es el que usa `index.html`; mezclarlos puede provocar comportamientos inconsistentes.
- No hay datos de rendimiento bajo carga real con `MAX_PLAYERS=128` ni de estabilidad en despliegues prolongados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SSSEA/openfront-mini-mp
- No se han encontrado otros enlaces (paper, blog, demo o repositorio de código) en la información proporcionada.
