# TavernCompass/Lodestar-1-Ablations

## Resumen

Lodestar-1-Ablations es un repositorio de 18 redes neuronales de aproximadamente 7 millones de parámetros cada una, publicadas por TavernCompass como resultado de los experimentos de ablación que precedieron al modelo Lodestar-1 (y a su sucesor Lodestar-1.1-18M). Todas las redes están entrenadas mediante aprendizaje por refuerzo con PPO para jugar a Battlegrounds, el modo auto-battler de Hearthstone, en un entorno simulado.

El interés de esta publicación es metodológico: reúne tanto las variantes que mejoraron el rendimiento como las que fracasaron, incluyendo controles con los que comparar cada idea. Cada red se evalúa en las mismas 4096 partidas simuladas (colocación media "fair" y "hard", donde menor es mejor, con error estándar de 0,01 a 0,02). Es relevante ahora porque publica pesos de resultados negativos que normalmente no se liberan, permitiendo reproducir y auditar decisiones de diseño de RL en juegos complejos.

Los modelos se distribuyen en formato safetensors con configuración en PyTorch, están etiquetados en inglés y chino, y se publican bajo licencia AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de decisión para RL (transformer con variante looped en una de las ablaciones); forma exacta no disponible |
| Parametros totales | ~7M por red (18 redes en el repositorio) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors de precisión estándar) |
| Idiomas soportados | en, zh |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (`model.safetensors` por carpeta) + `config.json` y `training_log.jsonl` (ausente en `mixed-opponents` y `first-place-bonus`) |

## Arquitectura y entrenamiento

Las 18 redes derivan de una red base de unos 7M de parámetros entrenada con PPO sobre un simulador de Hearthstone Battlegrounds. Una de las ablaciones (`looped-layers`) explora una arquitectura transformer en la que cada capa se recorre dos veces, aunque la segunda pasada, inicializada a cero, permaneció prácticamente sin uso. El resto de variantes modifican el esquema de recompensas, la mezcla de oponentes, las características de entrada o el régimen de práctica.

El entrenamiento se mide en rondas de 524.288 decisiones cada una. La línea base parte de `mixed-opponents` (ronda 416), con mitades de mesas contra sí misma y sus versiones pasadas y mitades contra tableros de jugadores reales. Las ablaciones cubren varias familias: descuento de ventaja (lambda 0,9 adoptado; descuento por turno descartado), bonificaciones de recompensa (primer puesto, crecimiento de tablero), características extra de entrada, escalera de oponentes, destilación de objetivos de buff, guías escritas de juego (tres variantes descartadas), capas en bucle, práctica forzada, repetición de posiciones difíciles y eliminación de la tribu Mechs. Los resultados se reportan con las métricas `fair` y `hard` (colocación media; menor es mejor) sobre las mismas 4096 partidas simuladas.

## Capacidades

- Toma de decisiones en un entorno de juego auto-battler (Hearthstone Battlegrounds) mediante política entrenada con PPO.
- Evaluación comparativa de 18 variantes experimentales con controles por grupo.
- Variantes con características de entrada ampliadas (cartas en mano, cartas por llegar, keywords que expiran, resultado del último combate).
- Variantes con esquemas de recompensa alternativos (bonificación por primer puesto, recompensa por crecimiento de tablero, recompensas por seguir una guía).
- Variantes de práctica y repetición de posiciones (posiciones difíciles vs. posiciones aleatorias).
- Soporte de tool calling: no disponible.
- Capacidades multilingües de generación: no aplica; el modelo no es un modelo de lenguaje generativo, aunque la documentación está en inglés y chino.
- Capacidades especiales: publicación explícita de resultados negativos y pesos de ideas descartadas.

## Casos de uso

- Investigación en RL para juegos: usar las 18 redes como referencia reproducible para estudiar qué modificaciones de PPO mejoran o empeoran el rendimiento en un entorno de decisiones secuenciales complejo.
- Diseño de esquemas de recompensa: comparar `first-place-bonus`, `board-growth-reward` y `lambda-0.9` para entender el efecto de cada función de recompensa sobre la colocación media.
- Estudio de resultados negativos: analizar por qué `turn-discount`, las tres variantes de guía y `forced-practice` empeoraron pese a señales aparentemente mejores, evitando repetir esos experimentos.
- Benchmark de agentes de juego: emplear las métricas `fair` y `hard` sobre las mismas 4096 partidas para comparar nuevas políticas con los controles publicados.
- Análisis de arquitectura: evaluar `looped-layers` frente a `Lodestar-1-7M` para estudiar el uso efectivo de capas recurrentes en transformers pequeños.
- Reproducción académica: partir de las redes publicadas y sus `training_log.jsonl` para replicar curvas de entrenamiento y validar metodologías de evaluación en simuladores de auto-battler.
- Auditoría de práctica y repetición de experiencias: examinar `replay-hard-positions` y `replay-any-positions` como base para estudiar currículos de entrenamiento en juegos de estrategia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento son las colocaciones medias sobre 4096 partidas simuladas (menor es mejor, error estándar 0,01-0,02):

| Red | Desde | Rondas | Resultado | fair | hard |
|---|---|---|---|---|---|
| `mixed-opponents` | — | 416 | inicio | 2,016 | 3,060 |
| `baseline` | `mixed-opponents` | 576 | control | 1,899 | 2,994 |
| `lambda-0.9` | `mixed-opponents` | 576 | adoptado | 1,833 | 2,961 |
| `first-place-bonus` | `mixed-opponents` | 576 | usado | 1,926 | 3,047 |
| `extra-facts` | `mixed-opponents` | 576 | conservado | 1,930 | 3,001 |
| `opponent-ladder` | `mixed-opponents` | 576 | sin mejora | 1,852 | 2,902 |
| `turn-discount` | `mixed-opponents` | 521 | descartado | 2,111 | 3,355 |
| `buff-target-teacher` | `mixed-opponents` | 576 | sin mejora | 1,917 | 3,069 |
| `guide-placement-only` | `mixed-opponents` | 576 | descartado | 1,886 | 2,963 |
| `guide-fixed-reward` | `mixed-opponents` | 576 | descartado | 1,913 | 3,001 |
| `guide-adaptive-reward` | `mixed-opponents` | 576 | descartado | 1,914 | 3,041 |
| `looped-layers` | `lambda-0.9` con texto de cartas | 960 | sin mejora | 1,717 | 2,715 |
| `forced-practice` | `lambda-0.9` con texto de cartas | 320 | descartado | 1,841 | 2,939 |
| `continued-baseline` | `Lodestar-1-7M` | 160 | control | 1,716 | 2,689 |
| `replay-hard-positions` | `Lodestar-1-7M` | 160 | sin mejora | 1,659 | 2,659 |
| `replay-any-positions` | `Lodestar-1-7M` | 160 | sin mejora | 1,714 | 2,752 |
| `no-mechs` | `Lodestar-1-7M` | 160 | descartado | 1,686 | 2,691 |
| `board-growth-reward` | `Lodestar-1-7M` | 160 | descartado | 1,915 | 3,036 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; cada red tiene ~7M de parámetros (decenas de MB en FP32), por lo que cabe holgadamente en cualquier GPU.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el cuello de botella real es el simulador del juego, no la red.
- Cabe en GPU de consumo: sí, en cualquier RTX o equivalente, e incluso en CPU para la inferencia de la política.
- Opciones de despliegue: PyTorch nativo (formato safetensors + `config.json`). No se indica soporte de vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El coste dominante es ejecutar el simulador de Battlegrounds para la evaluación (4096 partidas por red).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Lodestar-1-Ablations | ~7M por red (18 redes) | No disponible | AGPL-3.0 | Hugging Face (este repo) |
| Lodestar-1-7M | ~7M | No disponible | No disponible en la información | Hugging Face (TavernCompass) |
| Lodestar-1.1-18M | ~18M | No disponible | No disponible en la información | Hugging Face (TavernCompass) |
| Otros agentes de Battlegrounds | No disponible | No disponible | No disponible | No disponible en la información |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el comportamiento está acotado al simulador de Battlegrounds y a la distribución de oponentes usada en entrenamiento.
- Riesgo de alucinación: no aplica como modelo de lenguaje; el riesgo es de sobreajuste a patrones del simulador y de degradación ante cambios en el entorno.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; las etiquetas en y zh se refieren a la documentación.
- Restricciones de licencia: AGPL-3.0, licencia copyleft que impone obligaciones de distribución del código fuente en caso de uso en red; revisar compatibilidad para uso comercial cerrado.
- Compatibilidad: las redes dependen del código del 29-12-2026 (commit `c9ea5d1`); con código más reciente no cargan. Para continuar con el código actual se indica migrar a Lodestar-1.1-18M.
- En dos carpetas (`mixed-opponents` y `first-place-bonus`) no existe `training_log.jsonl`, lo que limita la reproducibilidad del entrenamiento.
- Muchas variantes son resultados negativos descartados; no deben usarse como modelos de referencia de rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/TavernCompass/Lodestar-1-Ablations
- Lodestar-1.1-18M: https://huggingface.co/TavernCompass/Lodestar-1.1-18M
- Lodestar-1-7M: https://huggingface.co/TavernCompass/Lodestar-1-7M
