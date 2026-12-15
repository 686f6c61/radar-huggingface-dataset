# rfoel/retrucada-zero-paulista

## Resumen

`retrucada-zero-paulista` es una red neuronal de política y valor de tamaño muy reducido (48.651 parámetros) que juega a truco paulista 1×1, el modo estándar del juego Retrucada. La desarrolla el usuario rfoel y se entrenó desde cero mediante self-play con PPO, sin partidas humanas ni datos externos: el modelo únicamente conoce las reglas a través de las acciones legales que expone el motor del juego. Esta versión continúa el entrenamiento de una versión anterior con 200 iteraciones adicionales en las que el 50% de las partidas se juega contra robots con hábitos aleatorios (farol, cantar siempre, retirarse fácil, no subir, jugar boca abajo).

El modelo no es un LLM ni un transformer: es un MLP pequeño (239 entradas → 128 → 128 con ReLU → cabeza de política de 10 logits y cabeza de valor con tanh) empaquetado en `model.safetensors`. Su relevancia radica en que demuestra que un agente competitivo para un juego de cartas con información imperfecta puede entrenarse íntegramente en TypeScript sin librerías de ML y en una sola CPU en 28 minutos, superando a los robots heurísticos y minimax del propio juego.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MLP (239 → 128 → 128, ReLU) con cabeza de política (10 logits) y cabeza de valor (1, tanh) |
| Parámetros totales | 48.651 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: entrada fija de 239 características) |
| Tipos de cuantización | no disponible (pesos en float32) |
| Idiomas soportados | pt, en (metadatos del Hub; el modelo no procesa lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, layout `nn.Linear` de PyTorch, `weight` en `[out, in]`) |

## Arquitectura y entrenamiento

La red es un perceptrón multicapa de dos capas ocultas de 128 unidades con activación ReLU. Recibe un vector de 239 características que codifica únicamente lo que un jugador puede ver: sus cartas, la carta volteada, las cartas jugadas boca arriba, el marcador y el estado de las apuestas. Nunca ve la mano del rival. La cabeza de política produce 10 logits (acciones `play0`, `play1`, `play2`, `hide0`, `hide1`, `hide2`, `raise`, `accept`, `fold`, `playHand`), que deben enmascararse con `actionMask` antes del softmax; la cabeza de valor produce un escalar con tanh. El layout de características está documentado en `config.json` (`feature_blocks`) y el codificador de referencia es `encode.js`, sin dependencias.

El entrenamiento se realizó con PPO en TypeScript puro, sin librerías de ML, sobre una sola CPU y en 28 minutos. Cada iteración juega 384 partidas: 20% contra sí mismo, 15% contra versiones pasadas, 15% contra los robots del juego (easy, medium, hard a partes iguales) y 50% contra robots con hábitos aleatorios. Cada iteración aplica una actualización PPO (4 épocas, minibatches de 512, Adam, learning rate 0.0003 con decaimiento lineal hasta 0.0001). La recompensa es +1 por ganar la partida y -1 por perder, sin señal intermedia. Durante el entrenamiento se usó un crítico privilegiado que ve la mano del rival y los hábitos del robot para reducir el ruido de las ventajas; ese crítico no forma parte del modelo final. Esta versión continuó 200 iteraciones (76.800 partidas) desde la anterior, con versión de reglas 14 y versión de características 1.

## Capacidades

- Juego de truco paulista 1×1 con información imperfecta: selección de carta, juego boca abajo (`hide`), subir la apuesta (`raise`), aceptar (`accept`), retirarse (`fold`) y jugar la mano (`playHand`).
- Política estocástica con enmascarado de acciones ilegales mediante `actionMask`.
- Estimación de valor del estado (cabeza de valor con tanh) utilizable para búsqueda o evaluación.
- Generalización frente a oponentes con hábitos aleatorios gracias al entrenamiento mixto de la última fase.
- No soporta tool calling, agentes multi-paso, visión, audio ni procesamiento de lenguaje natural: su entrada es un vector numérico fijo de 239 dimensiones.

## Casos de uso

- Agente de referencia para el juego Retrucada: integrar la red en el motor del juego para sustituir o complementar a los robots easy, medium y hard, ya que supera a los tres en partidas a 12 puntos con semillas no vistas en entrenamiento.
- Entrenamiento de oponentes más fuertes: usar el modelo congelado como sparring para entrenar agentes nuevos por self-play, dado que un agente entrenado solo contra esta versión gana el 61,3% de las partidas y sirve como curriculum.
- Investigación en RL con información imperfecta: el código de entrenamiento en TypeScript sin librerías de ML y el crítico privilegiado son un caso de estudio reproducible en una sola CPU.
- Evaluación de políticas en juegos de cartas: la cabeza de valor permite comparar estados y analizar decisiones sin necesidad de simular partidas completas.
- Benchmark de motores de juego: medir el rendimiento de implementaciones del motor comparando tasas de victoria contra esta política con semillas fijas.
- Educación en PPO y self-play: el repositorio incluye el codificador de referencia (`encode.js`) y el layout de características documentado, lo que facilita usarlo como ejemplo didáctico de RL aplicado a juegos.
- Análisis de explotabilidad: estudiar cómo un oponente que se adapta a la política encuentra debilidades, un escenario relevante en investigación de robustez en RL.

## Benchmarks y rendimiento

Partidas a 12 puntos, 2000 por oponente, asientos alternos, acciones muestreadas de la política, semillas no usadas en entrenamiento:

| Oponente | Tasa de victoria | Intervalo de confianza al 95% |
|---|---|---|
| easy | 71,8% | 69,8% – 73,7% |
| medium | 68,2% | 66,1% – 70,2% |
| hard | 65,5% | 63,3% – 67,5% |
| versión anterior | 56,1% | 53,9% – 58,3% |

Los robots del juego: easy usa heurísticas simples y casi nunca farolea; medium estima por simulación la probabilidad de ganar la mano y sube o acepta por umbrales, faroleando a veces; hard muestrea 200 manos posibles del rival (ponderando las fuertes si el rival subió) y resuelve cada una con minimax.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 MB para los pesos en float32 (48.651 parámetros); el vector de entrada ocupa 239 floats (956 bytes).
- GPU recomendadas: no requiere GPU; el entrenamiento completo se hizo en una sola CPU en 28 minutos.
- Cabe en cualquier GPU consumer y también en CPU sin problemas.
- Opciones de despliegue: carga directa en PyTorch con `safetensors.torch.load_file` (el README incluye la clase `RetrucadaNet`); el codificador de referencia es `encode.js` en JavaScript sin dependencias, por lo que también puede ejecutarse en Node.js o en el navegador.
- Latencia y throughput estimados: no disponible en la información proporcionada, aunque por tamaño de red (dos capas de 128) la inferencia por estado es del orden de microsegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| retrucada-zero-paulista | 48.651 | MLP de política/valor para truco paulista | no aplica (entrada fija de 239) | 71,8% vs easy, 68,2% vs medium, 65,5% vs hard | MIT | Hugging Face |
| Robots easy/medium/hard de Retrucada | no disponible | Heurístico, simulación y minimax | no aplica | Referencia de comparación | no disponible | Integrados en el juego |
| Versión anterior de retrucada-zero | no disponible | MLP de política/valor | no aplica | 56,1% de victoria frente a esta versión | MIT | no disponible |

No se han identificado otros modelos públicos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre el juego estándar (paulista): no incluye los rasgos de los oponentes de campaña, amuletos ni barajas modificadas.
- Un cambio en la versión de reglas del juego puede hacer que el modelo juegue mal; debe reentrenarse.
- El rendimiento se ha medido únicamente contra los robots del juego, no contra personas.
- Es explotable: una red entrenada solo contra esta versión congelada gana el 61,3% de las partidas; un oponente que se adapta encuentra debilidades.
- La red solo ve lo que ve un jugador; no modela explícitamente el historial de manos del rival en la partida (una variante que lo hacía aportó como máximo 2–3 puntos y se descartó).
- Los metadatos declaran idiomas pt y en, pero el modelo no procesa texto: la entrada es un vector numérico fijo.
- No hay información sobre sesgos, alucinación o cuantización porque no aplican a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/rfoel/retrucada-zero-paulista
- Juego Retrucada: https://retrucada.com
