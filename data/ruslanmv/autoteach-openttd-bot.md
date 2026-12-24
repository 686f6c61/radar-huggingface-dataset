# ruslanmv/autoteach-openttd-bot

## Resumen

`ruslanmv/autoteach-openttd-bot` es un bot ejecutable para OpenTTD 13.4, un simulador de gestión de transporte de código abierto (GPL-2.0). Lo publica Ruslan Magana Vsevolodovna (ruslanmv.com) dentro del marco de investigación BOT-MMORPG-AI, y su propósito es demostrar que un agente puede operar un juego de estrategia a través de la interfaz oficial NoAI de OpenTTD sin intervención humana.

El repositorio no contiene una red neuronal entrenada. Se trata de un bot escrito a mano con reglas y búsqueda: empareja las dos ciudades más cercanas (20-70 casillas de distancia) maximizando el tamaño de la ciudad más pequeña, traza una carretera mediante búsqueda A*, construye dos paradas de autobús y un depósito, y pone en circulación hasta cinco autobuses. El repositorio tiene 0,0 GB, sin pesos ni checkpoints, y se distribuye como código congelado en un archivo zip.

Su relevancia es metodológica más que de rendimiento: sirve como entorno de pruebas reproducible ("dev-test-world") con evaluación determinista, seeds fijos y un protocolo de validación definido antes de ejecutar el test final, lo que lo convierte en una línea base útil para comparar futuros agentes entrenados en el mismo entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bot basado en reglas y búsqueda (A*) sobre la interfaz NoAI de OpenTTD; no es una red neuronal |
| Parametros totales | No aplica (0 parámetros aprendidos; código procedimental) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (el juego OpenTTD es GPL-2.0) |
| Formato de pesos | No hay pesos; el paquete es `bot.zip` con código congelado y archivos JSON/JSONL de resultados |

## Arquitectura y entrenamiento

No existe entrenamiento ni ajuste de pesos. El agente es un script de IA dentro del juego que utiliza la API NoAI oficial de OpenTTD 13.4. Su lógica se organiza en tres fases: selección del par de ciudades (distancia entre 20 y 70 casillas, priorizando la que maximiza el tamaño de la ciudad más pequeña), planificación de ruta con A* para construir la carretera, y despliegue de dos paradas más un depósito con hasta cinco autobuses en servicio.

No se aplicó RLHF, DPO ni ningún otro método de optimización estadística. El "entrenamiento" se sustituye por ingeniería de reglas y por un protocolo de evaluación precomprometido: la regla de aprobado se redactó antes del test (en 10 mapas nuevos con seeds 2000-2009, 3 años de juego y un máximo de 5 autobuses, el bot debía superar a la estrategia inactiva en caja final en al menos 8 de 10 mapas y superar la media de la estrategia aleatoria). El juego es determinista, lo que permite reproducir partidas idénticas a partir de la misma seed y el script congelado.

## Capacidades

- Planificación y construcción de infraestructura de transporte por carretera mediante búsqueda A*.
- Selección heurística de ciudades objetivo según distancia y tamaño poblacional.
- Construcción de paradas de autobús y depósito mediante la interfaz NoAI del juego.
- Gestión de flota de hasta 5 autobuses, con rutas operativas que generan ingresos.
- Ejecución completamente autónoma dentro de OpenTTD 13.4 sin supervisión humana.
- Reproducibilidad determinista: misma seed y mismo script producen la misma partida.
- Generación de registros de partida en JSONL y manifiestos de reproducción (`play_manifest.json`, esquema play-package.v1).
- Grabación de vídeo de evidencia a partir de la repetición de una partida concreta.
- No dispone de: procesamiento de lenguaje natural, visión, tool calling fuera del juego, razonamiento multilingüe, agentes multi-paso fuera del dominio del juego.

## Casos de uso

- Banco de pruebas para agentes de juegos de estrategia: usar el bot como línea base de referencia en un entorno determinista para medir agentes basados en LLM o RL bajo las mismas seeds (2000-2009) y el mismo protocolo de caja final.
- Validación de entornos de simulación reproducibles: el paquete `play_manifest.json` con el esquema v1 permite auditar partidas completas y verificar que una nueva versión del agente reproduce o supera los resultados del script congelado.
- Investigación en planificación con A* aplicada a entornos con restricciones económicas: el bot documenta una heurística simple cuyo gasto (carreteras largas y montañosas) hunde los ingresos, lo que ofrece un caso de estudio concreto de planificación coste-consciente.
- Generación de datos de demostración para juegos de gestión: los JSONL de las partidas finales y el vídeo `evidence.mp4` (primeros 4 meses del mapa 2000, mostrado a 5x de velocidad) sirven como material ilustrativo de una estrategia rentable.
- Integración en pipelines de investigación de agentes: el script `devtools/sim_games/ottd_route.py --seeds 2000-2009 --controllers planner,random,idle` permite automatizar experimentos headless sin interfaz gráfica.
- Docencia sobre evaluación precomprometida: el repositorio define la regla de aprobado antes del test y publica las limitaciones honestas (un mapa de 10 pierde dinero), lo que lo convierte en un ejemplo cerrado de protocolo experimental.

## Benchmarks y rendimiento

Resultados del test final publicado por el autor (una sola ejecución, 10 mapas nuevos con seeds 2000-2009, 3 años de juego, máximo 5 autobuses):

| Regla | Caja media tras 3 años | Mapas donde el bot lo hizo mejor |
|---|---|---|
| planner (bot) | 39.381 | — |
| random | -4.716 | 9 / 10 |
| idle | -6.709 | 9 / 10 |

Veredicto declarado: PASS. El bot supera a la estrategia inactiva en 9 de 10 mapas y su caja media es superior a la de la estrategia aleatoria. En el mapa 2000, una nueva ejecución headless con el script congelado termina con 63.555 de caja, coincidiendo con el registro.

No se han publicado benchmarks estándar (MMLU, HumanEval, GSM8K ni equivalentes) porque no es un modelo de lenguaje. Una de las 10 partidas pierde dinero: una carretera larga y montañosa absorbió el efectivo disponible.

## Requisitos de hardware

- VRAM: no aplica; el bot no ejecuta inferencia neuronal.
- CPU: cualquier procesador moderno; el juego OpenTTD 13.4 es ligero y el script requiere muy poco cómputo.
- GPU: no necesaria. Tanto ejecuciones headless como con gráficos OpenGFX funcionan en CPU.
- Cabe en cualquier equipo de consumo sin requisitos especiales.
- Opciones de despliegue: OpenTTD 13.4 (instalación por `apt install openttd` o desde openttd.org) con las gráficas libres OpenGFX; ejecución headless mediante `python3 devtools/sim_games/ottd_route.py`.
- Latencia y throughput: no disponible. No se publican tiempos por partida; las 10 partidas de 3 años de juego se completan en una ejecución de test, pero no se indica su duración.

## Comparativa con modelos similares

| Aspecto | autoteach-openttd-bot | Agente aleatorio (random) | Agente inactivo (idle) |
|---|---|---|---|
| Tipo | Bot de reglas y búsqueda A* | Política aleatoria | No ejecuta acciones |
| Parámetros | No aplica | No aplica | No aplica |
| Camino de decisión | Heurístico determinista | Estocástico sin estado | Ninguno |
| Caja media (10 mapas) | 39.381 | -4.716 | -6.709 |
| Licencia | Apache-2.0 | Apache-2.0 | Apache-2.0 |
| Disponibilidad | Repositorio de Hugging Face | Incluido en el mismo script | Incluido en el mismo script |

No se dispone de comparación con agentes NoAI de terceros ni con modelos de refuerzo entrenados en OpenTTD en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo entrenado: no generaliza a otros juegos, a otras versiones de OpenTTD ni a escenarios con competidores; el propio autor indica que no hay competencia en el mapa.
- El bot está endurecido para el mapa y la configuración del test: distancias entre 20 y 70 casillas, hasta 5 autobuses y una heurística concreta de selección de ciudades.
- Un mapa de 10 pierde dinero por una carretera larga y montañosa, lo que evidencia sensibilidad al coste de construcción en terreno adverso.
- Licencia Apache-2.0 para el código del bot y GPL-2.0 para OpenTTD: cualquier redistribución del juego debe cumplir la GPL. El juego no se incluye en el repositorio.
- El autor etiqueta explícitamente el espacio como "test world, not yet a recommended model": no debe presentarse como un agente listo para producción ni como estado del arte.
- Repositorio sin descargas ni likes en el momento de la consulta, con tamaño de 0,0 GB: no hay pesos ni artefactos de modelo que auditar, solo código y resultados.
- El campo `pipeline` de Hugging Face no está disponible, por lo que el repositorio no está pensado para `transformers` ni `diffusers`.
- Idiomas no disponibles y ausencia total de capacidades lingüísticas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ruslanmv/autoteach-openttd-bot
- Página oficial de OpenTTD: https://www.openttd.org/
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com/
