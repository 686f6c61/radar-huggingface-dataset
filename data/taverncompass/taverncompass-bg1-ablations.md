# TavernCompass/TavernCompass-BG1-Ablations

## Resumen
TavernCompass-BG1-Ablations es un repositorio de 18 redes neuronales de aproximadamente 7 millones de parámetros cada una, publicadas por TavernCompass como registro de los experimentos de ablación que llevaron al modelo final TavernCompass-BG1-18M. El modelo resuelve el problema de la evaluación sistemática de decisiones de diseño en aprendizaje por refuerzo aplicado a auto-battlers (concretamente el modo Battlegrounds de Hearthstone): cada red representa una variante (hyperparámetros de PPO, diseño de recompensa, arquitectura, distribución de oponentes) y viene acompañada de su control, sus rondas de entrenamiento y métricas de colocación media.

La relevancia es inusual: se publican los pesos de ideas fallidas y de resultados negativos, algo poco frecuente en la bibliografía de RL. Cada red se evalúa con el mismo conjunto de 4096 lobbies simulados, con métricas `fair` y `hard` (colocación media; menor es mejor) y error estándar de 0,01 a 0,02, lo que permite comparaciones controladas. El entrenamiento emplea PPO con datos de refuerzo sobre entornos simulados de Battlegrounds, con soporte de idioma inglés y chino y licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformador (se menciona un experimento con capas en bucle o "looped transformer"); arquitectura concreta no detallada |
| Parametros totales | Aproximadamente 7M por red (18 redes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (con config.json y training_log.jsonl por carpeta) |

## Arquitectura y entrenamiento
El repositorio agrupa 18 redes de unos 7 millones de parámetros procedentes de distintos experimentos de ablación. Los detalles de arquitectura, observaciones y proceso de entrenamiento se remiten a la model card de TavernCompass-BG1-7M, por lo que no se especifican aquí. Las variantes cubren tres bloques: oponentes y recompensas (lambda-0.9, bonus por primer puesto, hechos adicionales en la entrada, escalera de oponentes, descuento por turno), juego guiado por una guía escrita (tres variantes de recompensa por seguir la guía) y arquitectura y práctica (capas en bucle, práctica forzada), además de continuaciones desde la versión v1.0 del modelo de 7M.

El entrenamiento se realiza con PPO y un entorno simulado. Las métricas se obtienen evaluando cada red sobre 4096 lobbies simulados idénticos para todas las redes, con colocación media `fair` (oponentes de fuerza estándar) y `hard` (oponentes más fuertes). El control `baseline` muestra que dos entrenamientos con los mismos ajustes difieren hasta 0,03 puestos, lo que acota la significancia de las diferencias observadas. Una "ronda" equivale a 524.288 decisiones.

## Capacidades
- Política de juego para Battlegrounds (auto-battler de Hearthstone): selección de acciones basada en el estado del tablero y de la partida.
- Inferencia con pesos safetensors y configuración en `config.json` (forma y ajustes de entrenamiento).
- Registro de entrenamiento disponible en la mayoría de carpetas (`training_log.jsonl`), excepto en `mixed-opponents` y `first-place-bonus`.
- Modelo de referencia/comparación: cada red funciona como control frente a una variante, y todos comparten los mismos lobbies de evaluación.
- Capacidad de transferencia parcial mencionada de forma cualitativa en las ablaciones (por ejemplo, `no-mechs` rinde mejor sin Mechas y peor con ellas).
- Idiomas de la documentación: inglés y chino (no aplica generación de lenguaje natural).
- No es un modelo de lenguaje generativo: no soporta tool calling, ni razonamiento multi-paso fuera del entorno, ni visión o audio.

## Casos de uso
- Reproducción de resultados negativos en RL: cargar cada red y evaluarla sobre los lobbies simulados para verificar las cifras de colocación `fair` y `hard` publicadas, y comprobar qué decisiones de diseño aportan o restan.
- Investigación comparativa de hyperparámetros PPO: usar `lambda-0.9` frente a `baseline` (misma configuración, solo cambia lambda) para medir el efecto real del ajuste.
- Estudio de recompensas en auto-battlers: contrastar `first-place-bonus`, `board-growth-reward` y las variantes de guía para entender cómo la forma de la recompensa altera la política aprendida (por ejemplo, tableros 40-50% más grandes pero peores colocaciones).
- Diseño de currículos de oponentes: reutilizar `opponent-ladder` y `replay-hard-positions` para evaluar si la mezcla de oponentes o la reutilización de posiciones difíciles mejora el rendimiento frente a entrenar de cero.
- Investigación sobre arquitectura en bucle: usar `looped-layers` para estudiar por qué la segunda pasada, inicializada a cero, quedó casi sin uso.
- Punto de partida para entrenamiento propio: `continued-baseline` permite continuar 160 rondas desde TavernCompass-BG1-7M v1.0 y comparar con tus propias variantes sobre el mismo protocolo de evaluación.
- Análisis de seguridad y comportamiento bajo instrucciones: las variantes `guide-*` documentan el caso de agentes que siguen una guía escrita y lo que ocurre cuando la recompensa incentiva atajos.

## Benchmarks y rendimiento

Métricas de colocación media (menor es mejor; 4096 lobbies por red, error estándar 0,01-0,02):

| Red | Origen | Rondas | Resultado | fair | hard |
|---|---|---|---|---|---|
| mixed-opponents | — | 416 | inicio | 2.016 | 3.060 |
| baseline | mixed-opponents | 576 | control | 1.899 | 2.994 |
| lambda-0.9 | mixed-opponents | 576 | adoptado | 1.833 | 2.961 |
| first-place-bonus | mixed-opponents | 576 | usado | 1.926 | 3.047 |
| extra-facts | mixed-opponents | 576 | mantenido | 1.930 | 3.001 |
| opponent-ladder | mixed-opponents | 576 | sin ganancia | 1.852 | 2.902 |
| turn-discount | mixed-opponents | 521 | descartado | 2.111 | 3.355 |
| buff-target-teacher | mixed-opponents | 576 | sin ganancia | 1.917 | 3.069 |
| guide-placement-only | mixed-opponents | 576 | descartado | 1.886 | 2.963 |
| guide-fixed-reward | mixed-opponents | 576 | descartado | 1.913 | 3.001 |
| guide-adaptive-reward | mixed-opponents | 576 | descartado | 1.914 | 3.041 |
| looped-layers | lambda-0.9, con texto de cartas | 960 | sin ganancia | 1.717 | 2.715 |
| forced-practice | lambda-0.9, con texto de cartas | 320 | descartado | 1.841 | 2.939 |
| continued-baseline | BG1-7M v1.0 | 160 | control | 1.716 | 2.689 |
| replay-hard-positions | BG1-7M v1.0 | 160 | sin ganancia | 1.659 | 2.659 |
| replay-any-positions | BG1-7M v1.0 | 160 | sin ganancia | 1.714 | 2.752 |
| no-mechs | BG1-7M v1.0 | 160 | descartado | 1.686 | 2.691 |
| board-growth-reward | BG1-7M v1.0 | 160 | descartado | 1.915 | 3.036 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores son específicas del entorno de Battlegrounds.

## Requisitos de hardware
- Inferencia: al tratarse de redes de unos 7M de parámetros, el peso en safetensors ocupa decenas de megabytes por red; el repositorio completo ocupa 0,9 GB. Cabe con holgura en cualquier GPU de consumo y en CPU.
- VRAM estimada: no disponible de forma explícita; por tamaño de parámetros, del orden de 100-300 MB en fp32 considerando buffers de inferencia del entorno.
- GPU recomendadas: no se especifican; el bloqueo real no es el modelo sino la simulación del entorno de juego.
- Opciones de despliegue: no se mencionan (no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI); se distribuyen como checkpoints PyTorch/safetensors para el repositorio TavernCompass.
- Latencia y throughput: no disponible. El coste dominante documentado es el de evaluación: 4096 lobbies por red y 524.288 decisiones por ronda de entrenamiento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Métrica principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TavernCompass-BG1-Ablations | ~7M por red (18 redes) | no disponible | colocación fair/hard en 4096 lobbies | AGPL-3.0 | Hugging Face, 47 descargas |
| TavernCompass-BG1-7M / BG1-18M | 7M / 18M | no disponible | colocación fair/hard | no especificada en los datos disponibles | Hugging Face |
| Otros agentes para auto-battlers | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen en la información proporcionada alternativas comparables de la misma categoría con datos verificables.

## Limitaciones y advertencias
- No es un modelo de lenguaje: no genera texto, código ni respuestas; es una política entrenada para un entorno concreto (Battlegrounds simulado).
- Las métricas solo son válidas dentro del simulador propio; no hay evidencia de transferencia a partidas reales.
- El ruido de entrenamiento es relevante: dos ejecuciones con los mismos ajustes difieren hasta 0,03 puestos, comparable a varias de las diferencias reportadas.
- Doce de las dieciocho variantes no ofrecen ganancia o fueron descartadas; no deben usarse como modelos "mejores" sin leer su grupo y su control.
- Dependencia de dientes del entorno: `no-mechs` mejora 0,04 sin Mechas pero empeora "otro tanto o más" con ellas; el rendimiento depende fuertemente de la composición de oponentes.
- Herramientas explícitamente probadas y fallidas: `turn-discount` (señal más clara pero empeora con entrenamiento largo), `guide-*` (el agente rodea la guía o empeora las colocaciones), `board-growth-reward` (tableros 40-50% mayores con peores puestos).
- Licencia AGPL-3.0: obligaciones de copyleft aplicables a obras derivadas y al uso en red; revisar antes de integrar en productos comerciales cerrados.
- Solo hay documentación en inglés y chino; no se reporta soporte para español ni para otros idiomas.
- No se documentan sesgos, riesgos de alucinación ni requisitos de seguridad de uso; el alcance es investigación sobre RL.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/TavernCompass/TavernCompass-BG1-Ablations
- Modelo relacionado (7M): https://huggingface.co/TavernCompass/TavernCompass-BG1-7M
- Modelo relacionado (18M): https://huggingface.co/TavernCompass/TavernCompass-BG1-18M
- Repositorio de código: https://github.com/lihan3238/TavernCompass
- Carpeta de redes (ruta en el repo): TavernCompass/ai
