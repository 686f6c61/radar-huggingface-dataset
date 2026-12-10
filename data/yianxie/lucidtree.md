# YianXie/LucidTree

## Resumen

LucidTree es un conjunto de dos redes de política-valor (policy-value networks) para el juego de Go en tablero de 19×19, desarrolladas por YianXie como parte del motor de Go homónimo. El motor combina estas redes neuronales con búsqueda en árbol de Monte Carlo (MCTS con PUCT al estilo AlphaZero) y con minimax alfa-beta. A diferencia de los motores de Go más potentes, que se entrenan mediante self-play con aprendizaje por refuerzo, LucidTree se entrena únicamente con aprendizaje supervisado sobre partidas profesionales, lo que lo convierte en un predictor de jugadas humanas más que en un motor de fuerza competitiva.

Se publican dos checkpoints. `v1.pt` es una CNN plana de 10 capas y 128 canales con GroupNorm, de 1,71 millones de parámetros y 6 planos de entrada; es el modelo desplegado detrás de la API de LucidTree. `v2.pt` es una ResNet de 6 bloques residuales y 128 canales con BatchNorm y global pooling al estilo KataGo, de 1,84 millones de parámetros y 18 planos de entrada, y constituye el predictor de jugadas más preciso de los dos.

La relevancia de este modelo reside en su tamaño reducido (menos de 2 millones de parámetros, apto para CPU y para hardware de consumo), su licencia MIT y la publicación del dataset de entrenamiento (unas 23 000 partidas profesionales en SGF). Es un recurso útil para investigación en imitación de juego humano, para experimentación con arquitecturas policy-value ligeras y como base didáctica de un motor AlphaZero completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | v1: CNN plana de 10 capas; v2: ResNet de 6 bloques residuales (policy-value network) |
| Parametros totales | v1: 1,71 M; v2: 1,84 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: tablero de 19×19; v1 con 6 planos, v2 con 18 planos) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de juego, sin capacidades de lenguaje) |
| Licencia | MIT |
| Formato de pesos | dict de `torch.save` (`model_state_dict`, `model_config` opcional y estado de entrenamiento); carga con `weights_only=True` |

## Arquitectura y entrenamiento

Ambas redes reciben como entrada la posición del tablero para el jugador al que le toca mover y producen dos salidas: una política de 362 logits (361 intersecciones del tablero de 19×19 más el pase en el índice 361) y un valor escalar en [-1, 1] pasado por `tanh`, donde +1 indica que gana el jugador al que le toca mover. Ninguna de las dos redes recibe komi como entrada.

La v1 usa un tronco de 10 capas convolucionales de 128 canales, cada una con Conv → GroupNorm → ReLU. La cabeza de política aplica una convolución 1×1 a un mapa de 19×19 y añade un logit de pase calculado a partir del promedio global de las características del tronco; la cabeza de valor usa una convolución 1×1 seguida de capas lineales y `tanh`. Sus 6 planos de entrada codifican piedras negras, piedras blancas, puntos vacíos, lado a mover, última jugada y punto de ko, sin historial de jugadas.

La v2 emplea un stem seguido de 6 bloques residuales de 128 canales con BatchNorm. Cada tercer bloque y la cabeza de política incorporan un sesgo de global pooling al estilo KataGo, y la cabeza de valor usa pooling en lugar de aplanado. Sus 18 planos de entrada codifican piedras propias y del rival, vacíos, unos, grupos propios y rivales con 1, 2 y 3+ libertades, ko, las últimas 6 jugadas y el turno de negras. Su coste de evaluación en CPU es aproximadamente 1,3 veces el de la v1.

El entrenamiento se realizó sobre unas 23 000 partidas profesionales de 19×19 en SGF, publicadas como `YianXie/LucidTree-Dataset`. La v1 usó todas las partidas, con el resultado de la partida como objetivo de valor y 2 simetrías aleatorias por partida, con AdamW a tasa constante de 2,8e-4, batch de 256 y entropía cruzada con label smoothing más MSE de valor. La v2 filtró el dataset (eliminando partidas con handicap o piedras de setup, tableros distintos de 19×19, partidas sin resultado o de menos de 30 movimientos y komi fuera de 5,5–7,5), quedándose con 22 783 partidas y 4,9 millones de posiciones divididas por partida (3,9 millones para entrenamiento). Aplica las 8 simetrías del tablero al vuelo, con LR máximo de 1e-3 tras 1000 pasos de warmup y decaimiento coseno hasta el 2%, 20 épocas (unos 78 millones de posiciones vistas) y batch de 256, en unas 22 horas sobre GPU de Apple Silicon (MPS). Las curvas de validación se estabilizan tras unos 50 millones de posiciones mientras la pérdida de entrenamiento sigue bajando, lo que sugiere que ampliar datos ayudaría más que ampliar épocas.

## Capacidades

- Predicción de jugadas en Go 19×19: genera una distribución de probabilidad sobre las 361 intersecciones más el pase.
- Evaluación de posición: estima el valor de la posición para el jugador al que le toca mover en el rango [-1, 1].
- Integración con MCTS: la política y el valor alimentan una búsqueda PUCT al estilo AlphaZero dentro del motor LucidTree.
- Integración con minimax alfa-beta: el motor combina la red con búsqueda alfa-beta.
- Motor GTP: se puede ejecutar como motor de Go compatible con GTP (por ejemplo, con la interfaz Sabaki) mediante `python -m lucidtree.gtp`.
- Carga polivalente de checkpoints: `load_model` detecta automáticamente la arquitectura v1 o v2 a partir de `model_config`.
- Sin capacidades de lenguaje, visión, audio, tool calling ni razonamiento multi-paso fuera del ámbito del juego.

## Casos de uso

- Análisis de partidas profesionales: dado que el modelo se entrena por imitación de juego humano, su política puede usarse para comparar las jugadas de un jugador con las que un profesional habría elegido con mayor probabilidad, útil en herramientas de revisión de partidas.
- Motor de Go ligero en local: con menos de 2 millones de parámetros, la v2 puede ejecutarse en CPU y servir como oponente o asistente en aplicaciones de escritorio sin GPU.
- Investigación en imitación de juego humano: el modelo y el dataset de 22 783 partidas permiten estudiar hasta qué punto una red pequeña captura el estilo profesional y medir precisión top-1 y top-5 de predicción de jugadas.
- Base para experimentos de RL: al ser un motor AlphaZero completo con MCTS y licencia MIT, sirve como punto de partida para añadir self-play y comparar la fuerza resultante frente al modelo supervisado.
- Docencia y divulgación: el código y los checkpoints permiten ilustrar de forma práctica cómo se combinan una policy-value network y una búsqueda en árbol en un motor de Go.
- Benchmark de arquitecturas ligeras: la comparación entre la CNN plana v1 (6 planos) y la ResNet v2 (18 planos) con coste 1,3× ofrece un caso controlado para evaluar el impacto de la codificación de entrada y de los bloques residuales.
- Integración en GUI de Go vía GTP: cualquier interfaz compatible con GTP puede usar el motor como oponente configurando el número de simulaciones (`--sims`).

## Benchmarks y rendimiento

| Modelo | Métrica | Resultado |
|---|---|---|
| v2 | Precisión top-1 / top-5 (test) | 50,5% / 83,3% |
| v2 | Mejor pérdida de validación | 2,608 |
| v1 | Precisión top-1 / top-5 (validación) | ≈ 47% / 84% |
| v1 | Elo con 200 simulaciones MCTS frente a GnuGo nivel 10 | +0 Elo (IC 95%: −90 a +90) |
| v1 | Elo con 200 simulaciones MCTS frente a GnuGo nivel 1 | +108 |

No se ha medido la fuerza de juego (Elo) de la v2. No se han publicado resultados de benchmarks estándar de Go (por ejemplo, frente a KataGo u otros motores) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 1,71–1,84 M de parámetros en FP32, el modelo ocupa del orden de 7 MB de pesos, por lo que cabe en cualquier GPU de consumo e incluso en CPU.
- GPU recomendadas: no se requieren; el entrenamiento de la v2 se realizó en GPU de Apple Silicon (MPS) en 22 horas. Para inferencia basta con CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU con unos pocos MB de memoria libre (RTX 4090, RTX 3060, integradas, etc.).
- Opciones de despliegue: PyTorch (`torch.save`/`weights_only=True`) con las clases del repositorio LucidTree; motor GTP mediante `python -m lucidtree.gtp --model models/v2.pt --sims 400`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no se publican cifras absolutas; solo se indica que la evaluación de la v2 cuesta aproximadamente 1,3 veces la de la v1 en CPU. El número de simulaciones MCTS (`--sims`) determina el coste por jugada.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LucidTree v1 | 1,71 M | 6 planos | Supervisado (23k partidas) | MIT | Hugging Face + GitHub |
| LucidTree v2 | 1,84 M | 18 planos | Supervisado (22 783 partidas) | MIT | Hugging Face + GitHub |
| KataGo | no disponible en la información | codificación al estilo KataGo | Self-play con RL | no disponible en la información | no disponible en la información |
| GnuGo | no aplica (motor clásico) | no aplica | no aplica | no disponible en la información | no disponible en la información |

La información disponible solo permite comparar internamente v1 y v2, y referenciar a KataGo y GnuGo como términos de comparación citados por el autor (LucidTree es "mucho más débil que KataGo" y la v1 empata en Elo con GnuGo nivel 10). No se dispone de parámetros, contexto ni licencia de esos motores en la información proporcionada, por lo que no se incluyen cifras no verificadas.

## Limitaciones y advertencias

- Entrenado solo con partidas profesionales de 19×19 sin handicap; no es adecuado para partidas con handicap ni para otros tamaños de tablero.
- Sin entrada de komi: la cabeza de valor asume un komi típico de aproximadamente 6,5–7,5.
- Es imitación supervisada de juego humano, no self-play; es mucho más débil que motores como KataGo.
- La fuerza de juego (Elo) de la v2 no se ha medido; solo se conoce su precisión de predicción de jugadas.
- Riesgo de sesgo hacia el estilo de los profesionales presentes en el dataset; no se documentan análisis de sesgo.
- No hay datos publicados sobre alucinación en el sentido de evaluación errónea sistemática, pero al ser un modelo de valor escalar sin komi, sus estimaciones pueden desviarse en posiciones con komi atípico.
- Licencia MIT, que permite uso comercial y modificación con atribución; se recomienda conservar el aviso de copyright.
- Para producción, conviene fijar el número de simulaciones MCTS, ya que determina tanto la fuerza como la latencia, y validar el comportamiento en tableros distintos de 19×19, donde el modelo no está entrenado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YianXie/LucidTree
- Dataset de entrenamiento: https://huggingface.co/datasets/YianXie/LucidTree-Dataset
- Repositorio del motor LucidTree: https://github.com/YianXie/LucidTree
- Licencia del código: https://github.com/YianXie/LucidTree/blob/main/LICENSE
