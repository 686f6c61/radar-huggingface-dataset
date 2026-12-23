# ruslanmv/autoteach-robocode-bot

## Resumen

"Hunter" es un bot ejecutable para Robocode Tank Royale, un entorno de combate de tanques por turnos en tiempo real escrito en Java. Lo publica ruslanmv (Ruslan Magana Vsevolodovna) dentro del proyecto BOT-MMORPG-AI y forma parte de la línea AutoTeach de bots de "mundo de prueba". No es una red neuronal entrenada: es código escrito a mano con reglas y búsqueda heurística que controla el radar, la puntería, el movimiento y el disparo del tanque.

El bot mantiene el radar fijado sobre el enemigo, apunta a la posición futura mediante targeting lineal, se desplaza lateralmente para esquivar proyectiles y aumenta la potencia de disparo a medida que se acerca al objetivo. El autor reporta un resultado de 30 victorias en 30 partidas contra los bots Spinner y Walls del motor oficial, con un umbral de aceptación del 80 % fijado antes de ejecutar la prueba.

Su relevancia es limitada pero concreta: sirve como referencia reproducible de un agente de juego completo, con código congelado, manifiesto de partidas, evidencias de vídeo y un procedimiento de re-ejecución documentado. No es un modelo de lenguaje ni un modelo de fundación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: bot basado en reglas y búsqueda heurística, no es una red neuronal |
| Parametros totales | No disponible (código Java sin pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible: se distribuye `bot.zip` con el código Java congelado (sha256 `abbdcba0b614bd5064564f7d1623d147ad554a055dd6e2e9124edd5ee0bfa5ed`) |

## Arquitectura y entrenamiento

El bot no se entrena: su política se compone de módulos deterministas que leen el estado del motor (posición del enemigo, rumbo, velocidad, distancia) y emiten órdenes de giro de torreta, radar, movimiento y disparo. Las componentes descritas son seguimiento continuo de radar, targeting lineal para intercepción de trayectoria, desplazamiento lateral evasivo y escalado de la potencia de fuego en función de la distancia.

La evaluación se realizó una única vez sobre partidas nuevas: 30 combates de 10 rondas cada uno contra Spinner y 30 contra Walls, con una regla de éxito escrita con anterioridad (ganar al menos el 80 %). El autor incluye un manifiesto `play_manifest.json` con todas las partidas de la prueba final y ficheros `final-test/*.jsonl` con una línea por partida. Como Tank Royale no dispone de semilla, las partidas no son reproducibles; la evidencia visual se reconstruyó a partir del log de ticks del motor (`Replay.java` y `render_replay.py`).

## Capacidades

- Control autónomo de un tanque en Robocode Tank Royale mediante la API oficial de bots.
- Bloqueo de radar sobre el enemigo durante toda la partida.
- Puntería por targeting lineal, apuntando a la posición futura del rival.
- Esquiva mediante movimiento lateral.
- Ajuste de la potencia de disparo en función de la proximidad del objetivo.
- Ejecución reproducible mediante el runner oficial de Java con el comando `Bench`.
- No dispone de generación de texto, razonamiento en lenguaje natural, visión, tool calling, soporte multilingüe ni modo de pensamiento.

## Casos de uso

- Prueba de integración del motor Robocode Tank Royale: el bot actúa como referencia funcional para verificar que la API del motor, el runner y la carga de bots funcionan correctamente en un entorno nuevo.
- Benchmark local de bots propios: el comando `Bench Hunter Spinner 30 10` permite ejecutar un rival conocido y estable contra el que comparar nuevos bots de forma consistente.
- Docencia en agentes basados en reglas: el código muestra cómo estructurar percepción, predicción de movimiento, control de radar y toma de decisiones sin aprender parámetros.
- Demostración de diseño de evidencia experimental: el paquete incluye manifiesto, registros por partida, hash del artefacto y una regla de éxito fijada a priori, lo que lo convierte en un ejemplo de evaluación reproducible aplicable a otros desarrollos.
- Plataforma para comparar heurísticas de puntería: el targeting lineal y la gestión de radar son puntos de partida modificables para medir mejoras frente a Spinner y Walls.
- Validación de pipelines de automatización de torneos: los ficheros JSONL y el manifiesto permiten alimentar herramientas de reporte con resultados por ronda.
- Generación de contenido para demostraciones técnicas: los logs de ticks del motor se renderizan con `render_replay.py` para producir clips de combate.

## Benchmarks y rendimiento

| Oponente | Partidas ganadas | Umbral exigido | Resultado |
|---|---|---|---|
| Spinner | 30 / 30 | 80 % | Superado |
| Walls | 30 / 30 | 80 % | Superado |

Nótese que el propio autor declara que Spinner y Walls son los bots simples incluidos de serie en el motor, no jugadores fuertes, por lo que la cifra no debe extrapolarse a rivales competitivos. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- No requiere GPU: es código Java ejecutado por el motor Robocode Tank Royale (JVM).
- Requiere Java 17 o superior y los JAR oficiales de Robocode Tank Royale, descargables con `bash devtools/robocode/fetch_lib.sh`.
- El tamaño del repositorio es de 0,0 GB, por lo que el despliegue es trivial en cualquier máquina de sobremesa o portátil.
- Opciones de despliegue: ejecución directa con el runner oficial (`robocode-tankroyale-runner.jar`), sin soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de pesos.
- Latencia y throughput no disponibles; dependen de la velocidad de tick del motor y del hardware de la JVM.

## Comparativa con modelos similares

| Bot | Tipo | Licencia | Disponibilidad | Resultado frente a Spinner y Walls |
|---|---|---|---|---|
| Hunter (este bot) | Reglas y búsqueda | Apache-2.0 | Hugging Face, código en `bot.zip` | 30/30 y 30/30 según el autor |
| Spinner | Bot integrado del motor | Apache-2.0 (motor Tank Royale) | Incluido en el motor | No disponible como referencia propia |
| Walls | Bot integrado del motor | Apache-2.0 (motor Tank Royale) | Incluido en el motor | No disponible como referencia propia |

No se han localizado otros bots comparables en la información proporcionada con resultados publicados equiparables.

## Limitaciones y advertencias

- No es un modelo entrenado: no hay pesos, no hay entrenamiento y no debe presentarse como red neuronal ni como modelo de lenguaje.
- El resultado 30/30 se obtuvo únicamente contra los bots simples incluidos en el motor; el rendimiento frente a jugadores competitivos no está medido.
- Tank Royale no utiliza semilla, por lo que las partidas de la prueba final no son reproducibles; el vídeo muestra combates nuevos a partir del log de ticks.
- El bot no está etiquetado como "modelo recomendado" por el autor: se describe explícitamente como entorno de prueba.
- El juego no se distribuye en el repositorio; hay que descargarlo de la página oficial de Robocode Tank Royale.
- La licencia Apache-2.0 permite uso comercial y modificación, con las obligaciones habituales de atribución y aviso de licencia.
- No hay idiomas, contexto ni cuantizaciones que evaluar, al tratarse de código Java sin modelo asociado.
- El repositorio registra 0 descargas y 0 "likes", por lo que no existe validación independiente por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ruslanmv/autoteach-robocode-bot
- Robocode Tank Royale (motor y API oficial): https://robocode-dev.github.io/tank-royale/
- Proyecto BOT-MMORPG-AI: https://github.com/ruslanmv/BOT-MMORPG-AI
- Sitio del autor: https://ruslanmv.com
