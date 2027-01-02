# TavernCompass/Apotheosis-7M

## Resumen
Apotheosis-7M es un modelo de reinforcement learning basado en transformer (7,2M parametros entrenables; 256 de ancho, 6 capas y 8 cabezas de atencion) desarrollado por TavernCompass. Resuelve un problema especifico: jugar la fase de reclutamiento (recruit phase) de Hearthstone Battlegrounds, asignando una puntuacion a cada una de las 245 acciones legales y estimando la probabilidad de cada uno de los ocho puestos finales a partir de la informacion visible por un jugador.

Se entrena con PPO desde cero (v1.0, 3.520 rondas y 1.850 millones de decisiones) y ejecuta sobre el motor del propio proyecto TavernCompass. Su interes actual radica en que demuestra que una red de solo 7,2M de parametros supera a modelos mas grandes de la misma familia (BG2-7M y BG1-18M) en el benchmark Top4Bench, con un indice global de 77,1 frente a 72,8 y 71,1 respectivamente.

El modelo esta destinado a investigacion en IA para juegos (game-ai) y experimentacion con auto-battlers. Los pesos ocupan 0,1 GB y se distribuyen en formato safetensors con libreria pytorch, bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (256 de ancho, 6 capas, 8 cabezas de atencion) |
| Parametros totales | 19.273.122 segun metadatos del Hub; 7,2M entrenables (el resto corresponde a dos tablas fijas de cartas) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 50 entidades: jugador, tablero, mano, taberna, opciones y oponentes |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y chino |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento
Apotheosis-7M es un transformer pequeno (256 de dimension, 6 capas, 8 cabezas) que recibe como entrada hasta 50 entidades con el texto de cada carta y produce dos salidas: una puntuacion para cada una de las 245 acciones legales y una distribucion sobre los ocho puestos finales. La arquitectura, el motor y el entrenador provienen del proyecto TavernCompass; la recompensa y el calendario de entrenamiento son propios del modelo.

El entrenamiento se realizo con PPO (Proximal Policy Optimization) desde una inicializacion aleatoria (v1.0), a lo largo de 3.520 rondas y 1.850 millones de decisiones, con el objetivo de terminar primero en lugar de simplemente puntuar bien. Segun la model card, fue entrenado con un formato de entrada anterior y convertido al formato actual del codigo. En la informacion disponible no se detallan la composicion exacta del dataset de entrenamiento, si hubo tecnicas como RLHF o DPO (que no son aplicables a un problema de RL puro), ni innovaciones tecnicas adicionales mas alla de la propia formulacion del entorno. El aviso de solapamiento indica que el modelo fue entrenado con partidas propias del autor sin reserva de validacion para 72 partidas.

## Capacidades
- Seleccion de acciones en la fase de reclutamiento de Hearthstone Battlegrounds: puntua las 245 acciones legales disponibles en un estado dado.
- Prediccion de puesto final: estima la probabilidad de cada uno de los ocho puestos posibles.
- Juego basado en informacion parcial: interpreta el estado tal como lo ve un unico jugador, incluyendo el texto de las cartas.
- Soporte multilenguaje de interfaz/utilidades: etiquetado para ingles y chino.
- Entrenamiento continuado: puede seguir optimizandose con PPO mediante el script `tcai.ppo` sobre partidas reales propias.
- Examinable mediante la herramienta `tcai.exam` contra el conjunto Top4Bench.
- No dispone de capacidades de generacion de texto libre, codigo, matematicas comunicadas ni vision; su dominio es estrictamente el juego mencionado.

## Casos de uso
- Investigacion en IA para juegos: ejecutar el modelo como baselina o agente de referencia en entornos de auto-battler, dado que reproduce un pipeline completo (motor, entrenador y evaluator) de codigo abierto.
- Desarrollo de agentes de Hearthstone Battlegrounds: usarlo como politica de reclutamiento dentro de un bot que se integre en el motor TavernCompass, extrayendo la puntuacion por accion y la estimacion de puesto.
- Entrenamiento por RL: partir de los pesos v1.0 como inicializacion y afinarlos con PPO sobre partidas del usuario, aprovechando que la model card documenta el flujo completo.
- Evaluacion de politica contra bancos de prueba: emplear Top4Bench (index, standard, elite, takeover, newpatch, barehand, offmeta) para medir la calidad de la seleccion de acciones en escenarios de dificultad creciente.
- Analisis de secundarios (late game): comparar las metricas de ataque y vida total del tablero que produce el agente frente a jugadores reales en los turnos 10, 12 y 14 para estudiar su estilo de escalado.
- Sistemas de asistencia (overlay): un asistente de jugador puede mostrar las acciones mejor puntuadas y la probabilidad de podio, siempre que se cumplan las condiciones de licencia y sujeta a las limitaciones de la version del juego.
- Revision de modelos de la familia: validar conversiones de formato de entrada (como la documentada de BG1-18M v1.1 a v1.2) comparando resultados en el mismo banco de pruebas y equipo.

## Benchmarks y rendimiento

Resultados del propio autor con la metrica Points (100: siempre primero; 0: ultimo) sobre Top4Bench, conjunto de prueba de 2027-01-02. Segun la model card, verificacion del autor; el parametro "verified" figura como false en model-index.

| Player | Index | Standard | Elite | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|---:|
| Apotheosis-7M v1.0 | 77,1 | 89,9 | 72,0 | 43,3 | 89,5 | 88,6 | 79,1 |
| BG2-7M v1.0 | 72,8 | 86,0 | 65,2 | 42,6 | 85,6 | 84,5 | 72,9 |
| BG1-18M v1.2 | 71,1 | 84,3 | 63,3 | 42,6 | 81,9 | 82,9 | 71,5 |

Frecuencia de terminar primero:

| Player | Standard | Elite | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|
| Apotheosis-7M v1.0 | 62,9% | 29,9% | 11,6% | 61,5% | 59,8% | 45,3% |
| BG2-7M v1.0 | 47,2% | 15,2% | 9,9% | 46,3% | 42,4% | 29,5% |
| BG1-18M v1.2 | 40,9% | 11,1% | 9,6% | 36,0% | 36,6% | 23,6% |

Ademas, en partidas de cuatro asientos sobre las mismas 512 mesas, el modelo obtuvo una posicion media de 4,26 frente a 4,74 de BG1-18M v1.2. No se ha enfrentado a otras redes de la escalera, por lo que no se proporciona Elo.

Metricas de juego tardio (ataque mas vida total del tablero, tablero completo y unidades vivas):

| | BG1-18M v1.2 | Apotheosis-7M | Jugadores reales |
|---|---:|---:|---:|
| Turno 10, mediana | 505 | 568 | 425 |
| Turno 12, mediana | 1.222 | 1.733 | 1.262 |
| Turno 14, mediana | 2.053 | 3.358 | 3.229 |
| Turno 14, decimo mas grande, desde | 4.447 | 11.506 | 12.019 |

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial; con 7,2M parametros entrenables y pesos en safetensors de 0,1 GB en el repositorio, la huella en memoria es muy reducida y cabe en cualquier GPU consumer.
- GPU recomendadas: no se especifican. Por tamano de modelo, cabe en GPU consumer (incluidas RTX 4090, series 30xx/20xx y integradas), CPU y, potencialmente, portatiles.
- Opciones de despliegue: el flujo documentado usa Python con el proyecto TavernCompass (`tcai.hub`, `tcai.exam`, `tcai.ppo`) y `hf download`. No se citan vLLM, llama.cpp, Ollama ni TGI para un modelo RL de este tipo; no disponible.
- Latencia y throughput estimados: no disponibles.
- Requiere un ejecutable/entorno "ARENA" (el arena compilado conforme a `ai/README.md`, paso 1) y la version del juego 260747.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento (Index Top4Bench) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Apotheosis-7M v1.0 | 7,2M entrenables (19,3M totales en Hub) | Hasta 50 entidades | 77,1 | AGPL-3.0 | Hugging Face, via repo TavernCompass |
| BG2-7M v1.0 | 7M | No disponible | 72,8 | No disponible | No disponible |
| BG1-18M v1.2 | 18M | No disponible | 71,1 | No disponible | No disponible |

Los tres comparten dominio y banco de pruebas (Top4Bench) y pertenecen al entorno TavernCompass. Apotheosis-7M supera a ambos en todas las categorias de Top4Bench. No se ofrecen datos de arquitectura, contexto ni licencia de los modelos comparados mas alla de lo indicado.

## Limitaciones y advertencias
- Dominio muy restringido: solo juega la fase de reclutamiento de Hearthstone Battlegrounds; no es un modelo de proposito general ni genera texto.
- Sesgo y solapamiento con el test set: segun el aviso de la model card, de 1.359 tableros con cuatro o mas secuaces, 18 (1,3%) aparecieron en las partidas de entrenamiento, casi todos de 72 partidas propias entrenadas sin reserva de validacion; otro 92% de los tableros estuvieron entre los apartados para comparar rondas.
- Resultados no verificados: el campo "verified" de model-index es false y las metricas proceden de una evaluacion del propio autor.
- Dependencia de version del juego: entrenado y evaluado sobre la version 260747; los cambios de parche pueden degradar el rendimiento (la categoria "takeover" obtiene 43,3 puntos, sensiblemente inferior al resto).
- Sin Elo frente a la escalera: el modelo no se ha enfrentado a otras redes, por lo que la comparacion se limita a Top4Bench y mesas simuladas.
- Licencia AGPL-3.0: impone obligaciones copyleft respecto a las obras derivadas y a la distribucion de red; comprobar compatibilidad antes de integrarlo en productos o servicios comerciales.
- Requiere un ejecutable "ARENA" compilado y un checkout concreto del repositorio TavernCompass; no esta documentado como un modelo de chat o biblioteca estandar.
- Idiomas: solo en y zh; el uso en otros idiomas de interfaz no esta soportado.
- No hay informacion sobre cuantizacion, latencia, throughput ni sesgos particulares mas alla del sesgo derivado de los datos de entrenamiento del autor.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TavernCompass/Apotheosis-7M
- Model card en chino: ./README_zh.md (relativa al repositorio del modelo)
- Repositorio TavernCompass: https://github.com/lihan3238/TavernCompass
- Dataset Top4Bench: https://huggingface.co/datasets/TavernCompass/Top4Bench
- Space Top4Bench: https://huggingface.co/spaces/TavernCompass/Top4Bench
- Conjunto de prueba (2027-01-02): https://huggingface.co/datasets/TavernCompass/Top4Bench
