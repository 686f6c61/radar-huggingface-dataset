# yangxuupup/Apotheosis-7M

## Resumen

Apotheosis-7M es un modelo de aprendizaje por refuerzo (RL) de 7,2 millones de parámetros entrenados para jugar la fase de reclutamiento de Hearthstone Battlegrounds, un auto-battler de cartas. Lo desarrolla el usuario yangxuupup sobre la infraestructura de TavernCompass (motor, arquitectura y entrenador), con recompensa y calendario de entrenamiento propios. El objetivo declarado es terminar primero en cada partida, no solo quedar "bien": puntúa cada acción legal visible para un jugador y predice el puesto final (1.º a 8.º).

El modelo es un transformer pequeño (ancho 256, 6 capas, 8 cabezas) con 7,2 millones de parámetros entrenables; los metadatos del Hub indican 19.273.122 parámetros totales porque incluyen dos tablas fijas que describen cartas y atributos, sin entrenar. Acepta hasta 50 entidades (jugador, tablero, mano, taberna, opciones, oponentes) junto con el texto de cada carta, y emite puntuaciones para 245 acciones y la probabilidad de cada uno de los ocho puestos. La versión v1.0 se entrenó con 3.520 rondas (1.850 millones de decisiones) mediante PPO.

Es relevante por su rendimiento en Top4Bench, el banco de pruebas del dataset publicado TavernCompass/Top4Bench: alcanza 77,1 puntos de índice frente a 72,8 de BG2-7M v1.0 y 71,1 de BG1-18M v1.2, y supera claramente a ambos en la frecuencia de primer puesto en los seis conjuntos evaluados. Se trata de un proyecto de investigación de nicho, con descargas y likes nulos en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ancho 256, 6 capas, 8 cabezas de atencion) para RL de accion |
| Parametros totales | 19.273.122 en metadatos del Hub; 7,2 millones entrenables (el resto son dos tablas fijas de cartas y atributos) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible como ventana de tokens; entrada de hasta 50 entidades con texto de carta |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) segun etiquetas del modelo |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (biblioteca pytorch); repositorio de 0,1 GB |

## Arquitectura y entrenamiento

Siguiendo la arquitectura de TavernCompass, Apotheosis-7M es un transformer de 7,2 millones de parámetros entrenables (ancho 256, 6 capas, 8 cabezas) que codifica hasta 50 entidades del estado de juego (jugador, tablero, mano, taberna, opciones legales, oponentes) junto con el texto de cada carta, y produce dos salidas: una puntuación para cada una de las 245 acciones legales y la probabilidad de cada uno de los ocho puestos finales. El objetivo de RL es la recompensa personalizada para terminar primero, entrenado con PPO según las etiquetas y el script `tcai.ppo` del repositorio.

La versión v1.0 se entrenó desde cero durante 3.520 rondas, equivalentes a 1.850 millones de decisiones, con un formato de entrada anterior que se convirtió al formato actual mediante una conversión capa por capa (la misma que transforma BG1-18M v1.1 en v1.2). La versión del juego considerada es la 260747. No se detallan la composición exacta del dataset ni el uso de RLHF/DPO, al tratarse de un entrenamiento puramente por refuerzo sobre partidas simuladas.

## Capacidades

- Selección de acciones en la fase de reclutamiento de Hearthstone Battlegrounds: puntúa cada una de las 245 acciones legales y elige la mejor.
- Predicción del puesto final (1.º a 8.º) con probabilidad por puesto.
- Representación del estado con hasta 50 entidades y texto de cartas, lo que permite manejar tableros, manos, taberna y oponentes.
- Capacidad de "tomar el control" de un asiento en una mesa de cuatro plazas: según la model card, jugando cuatro asientos en las mismas 512 mesas logró un puesto medio de 4,26 frente a 4,74 de BG1-18M v1.2.
- Evaluación reanudable con `tcai.exam` y ajuste posterior (continuar entrenamiento) con `tcai.ppo --init` a partir de pesos propios.
- Idiomas: las etiquetas indican en y zh, aunque la funcionalidad principal es la selección de acciones, no la generación lingüística.
- No dispone de tool calling, uso de agentes generales ni razonamiento en lenguaje natural fuera del dominio del juego.

## Casos de uso

- Simulación y evaluación de agentes de Battlegrounds: ejecutar `tcai.exam` sobre Top4Bench para medir un agente en índice, primer puesto y puesto medio, siguiendo exactamente la metodología del autor.
- Generación de datos y política de referencia para investigación en RL: usar Apotheosis-7M como política inicial o adversaria en partidas propias (el script `tcai.ppo --init runs/apotheosis.pt` permite afinarlo con partidas reales).
- Entrenamiento de modelos más potentes por destilación o continuado: su pequeño tamaño (7,2 M entrenables, 0,1 GB) permite cargarlo en la misma máquina y continuar o combinar entrenamientos con presupuesto ajustado.
- Análisis del juego en fases tardías: la model card mide la suma de ataque y vida del tablero (turnos 10, 12 y 14), útil para estudiar estrategias de escalado (568, 1.733 y 3.358 de mediana en Apotheosis frente a 505, 1.222 y 2.053 de BG1-18M v1.2).
- Prototipado de herramientas de asistencia en partida: la salida de puntuaciones por acción y probabilidad de puesto puede integrarse en overlays o paneles que resalten la jugada recomendada.
- Experimentación reproducida con código abierto: el flujo de instalación fijado a un commit concreto (`checkout dcca5cf721b3`) permite reproducir resultados en entornos de laboratorio con una GPU consumo.

## Benchmarks y rendimiento

Datos declarados por el autor (metrics `verified: false` en el model-index) sobre Top4Bench, test set 2027-01-02. La metrica es Points, con 100 si siempre termina primero y 0 si siempre último.

| Jugador | Index | Standard | Elite | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|---:|
| **Apotheosis-7M v1.0** | **77,1** | **89,9** | **72,0** | **43,3** | **89,5** | **88,6** | **79,1** |
| BG2-7M v1.0 | 72,8 | 86,0 | 65,2 | 42,6 | 85,6 | 84,5 | 72,9 |
| BG1-18M v1.2 | 71,1 | 84,3 | 63,3 | 42,6 | 81,9 | 82,9 | 71,5 |

Frecuencia de primer puesto:

| Jugador | Standard | Elite | Takeover | New patch | Barehand | Off-meta |
|---|---:|---:|---:|---:|---:|---:|
| **Apotheosis-7M v1.0** | **62,9 %** | **29,9 %** | **11,6 %** | **61,5 %** | **59,8 %** | **45,3 %** |
| BG2-7M v1.0 | 47,2 % | 15,2 % | 9,9 % | 46,3 % | 42,4 % | 29,5 % |
| BG1-18M v1.2 | 40,9 % | 11,1 % | 9,6 % | 36,0 % | 36,6 % | 23,6 % |

Notas del autor: en mesas de cuatro asientos con las mismas 512 partidas frente a BG1-18M v1.2, el puesto medio fue 4,26 frente a 4,74; en la misma máquina, BG1-18M v1.2 obtuvo 70,9 en índice. No hay Elo porque el modelo no se ha enfrentado a las demás redes de la escalera. Escalado en fase tardía (suma de ataque y vida del tablero):

| Métrica | BG1-18M v1.2 | Apotheosis-7M | Jugadores reales |
|---|---:|---:|---:|
| Mediana turno 10 | 505 | 568 | 425 |
| Mediana turno 12 | 1.222 | 1.733 | 1.262 |
| Mediana turno 14 | 2.053 | 3.358 | 3.229 |
| Turno 14, décima parte superior desde | 4.447 | 11.506 | 12.019 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K, etc.), al no ser un modelo lingüístico general.

## Requisitos de hardware

- Inferencia: el modelo tiene 7,2 millones de parámetros entrenables y un repositorio de 0,1 GB, por lo que cabe ampliamente en memoria de cualquier GPU moderna. La VRAM exacta no está publicada; la ejecución de referencia descrita es un flujo PyTorch sobre Tabla 50 entidades y puntuación de 245 acciones, sin cifras de memoria dadas.
- GPU recomendadas: no disponibles específicamente; por tamaño, es viable para evaluar en CPU o en GPU de gama consumo. No hay guía de perfil de hardware en la model card.
- Cabe en GPU de consumo: sí, dado que el repositorio completo pesa 0,1 GB; se desconoce el hardware mínimo declarado.
- Opciones de despliegue: Python/PyTorch con el proyecto TavernCompass (`tcai.hub`, `tcai.exam`, `tcai.ppo`, con `PYTHONPATH=ARENA:.:..`), más la librería `hf` para descargar. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Entrenables | Index (Top4Bench) | Primer puesto (Standard / Elite / Takeover) | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| **Apotheosis-7M v1.0** | 7,2 M | 77,1 | 62,9 % / 29,9 % / 11,6 % | AGPL-3.0 | Hub (yangxuupup/Apotheosis-7M) |
| BG2-7M v1.0 | no disponible | 72,8 | 47,2 % / 15,2 % / 9,9 % | no disponible | redes de la escalera de TavernCompass |
| BG1-18M v1.2 | cuenta con 18 M en el nombre; no disponible el reparto exacto | 71,1 | 40,9 % / 11,1 % / 9,6 % | no disponible | redes de la escalera de TavernCompass |

En el mismo equipo, BG1-18M v1.2 obtuvo 70,9 de índice. Apotheosis-7M v1.0 se evalúa con el mismo banco y metodología que ambos, por lo que la comparación es directa en rendimiento; los datos de licencia y disponibilidad de los otros dos modelos no aparecen en la información proporcionada.

## Limitaciones y advertencias

- Dominio cerrado: solo juega la fase de reclutamiento de Hearthstone Battlegrounds (versión 260747). No es un modelo de texto general ni responde preguntas en lenguaje natural.
- Sobresolapamiento con el test set: de sus 1.359 tableros con cuatro o más súbditos, 18 (1,3 %) estaban en las partidas de entrenamiento, casi todos procedentes de 72 partidas propias entrenadas sin reservar nada; otro 92 % estaba entre los tableros retenidos para comparar rondas durante el entrenamiento. Esto puede inflar ligeramente los resultados.
- Resultados no verificados: las métricas del model-index tienen `verified: false`; las evaluaciones las realizó el propio autor ("examined by its author").
- Sin Elo ni evaluación frente a otras redes de la escalera; la comparación se limita a las 512 mesas documentadas.
- Rara vez gana en entornos hostiles: en "Takeover" obtiene 43,3 de índice y un 11,6 % de primeros puestos, muy por debajo de "Standard" (89,9 / 62,9 %).
- Licencia AGPL-3.0 (copyleft fuerte): cualquier distribución de código derivado o servicio en red requiere publicar el código fuente. Supone un caveat importante para uso comercial o integración en productos cerrados.
- Persistencia a cambios de parche: es un modelo entrenado desde cero para una versión concreta del juego y una interfaz de entrada específica (convertida capa por capa desde el formato antiguo); futuros cambios de cartas o reglas requieren reentrenamiento.
- Sesgos: el entrenamiento desde cero sobre partidas simuladas puede reforzar políticas oportunistas y no se han publicado estudios de sesgo; el rendimiento con tableros extremos o fuera de la distribución de entrenamiento no está documentado.
- La arquitectura y el motor dependen de TavernCompass fijado a un commit concreto (`dcca5cf721b3`) y de compilar el arena (`ARENA`, paso 1 de ai/README.md); la reproducibilidad exige respetar ese entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yangxuupup/Apotheosis-7M
- Repositorio TavernCompass (motor, arquitectura y entrenador): https://github.com/lihan3238/TavernCompass
- Dataset de evaluación: https://huggingface.co/datasets/TavernCompass/Top4Bench
- Demo/benchmark en Spaces: https://huggingface.co/spaces/TavernCompass/Top4Bench
- README en chino: ./README_zh.md (referenciado dentro del repositorio del modelo)
