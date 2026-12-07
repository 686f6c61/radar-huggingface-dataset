# nikaata007/chessnet-wide

## Resumen

chessnet-wide es una red neuronal de ajedrez desarrollada por nikaata007 dentro del proyecto chessnet, un motor de ajedrez con búsqueda MCTS al estilo AlphaZero/Leela Chess Zero. El modelo es una red de política y valor (policy-value network) que evalúa posiciones y propone jugadas, y se distribuye como pesos preentrenados para el motor chessnet, no como un modelo de lenguaje. Su relevancia radica en que permite jugar al ajedrez con un motor open source ligero y reproducible, entrenado íntegramente en una GPU T4 de Kaggle en menos de 9 horas.

La arquitectura es una SE-ResNet de tipo Leela Chess Zero: una torre residual de 10 bloques con 192 filtros y módulos de squeeze-excitation, con una cabeza de política de 4.672 logits de jugada y una cabeza de valor de 3 logits (victoria, tablas, derrota). El modelo tiene 7.572.332 parámetros y recibe 19 planos de 8x8 desde la perspectiva del bando que mueve.

Esta variante "wide" se publicó como comparación de igual cómputo frente a chessnet-base (10 bloques de 128 filtros): entrena con el mismo dataset y la misma receta, pero con más anchura de canales. Se publica en safetensors y ONNX con licencia MIT, lo que facilita su integración en pipelines propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNet policy-value (torre residual estilo Leela Chess Zero) |
| Parametros totales | 7.572.332 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 19 x 8 x 8 planos) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos fp32 en safetensors y ONNX) |
| Idiomas soportados | no aplica (modelo de ajedrez, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (state dict de PyTorch) y ONNX (batch dinamico) |

## Arquitectura y entrenamiento

La red tiene un tronco compuesto por una convolución 3x3 que proyecta los 19 planos de entrada a 192 canales, seguida de 10 bloques residuales de 192 filtros. Cada bloque sigue el patrón conv-BN-ReLU-conv-BN, añade un módulo de squeeze-excitation con ratio 4 (pooling global medio, 192 → 48 con ReLU → 384, con una mitad como escala sigmoide por canal y la otra como sesgo), conexión residual y ReLU. La cabeza de política aplica una convolución 3x3 (192 → 192), BN, ReLU y una convolución 1x1 (192 → 73), produciendo 73 x 8 x 8 = 4.672 logits de jugada. La cabeza de valor usa una convolución 1x1 (192 → 32), BN, ReLU, una capa fully connected 2.048 → 128 con ReLU y otra 128 → 3 para los logits de victoria, tablas y derrota del bando que mueve.

El entrenamiento es supervisado sobre partidas humanas del dataset nikaata007/chessnet-lichess-2000plus: la política aprende la jugada jugada con entropía cruzada y label smoothing de 0,05, y el valor aprende el resultado de la partida con entropía cruzada WDL. La pérdida total es la entropía cruzada de política más 0,5 veces la de valor, sin máscara de jugadas legales. Se usó AdamW (β1 = 0,9, β2 = 0,999, ε = 1e-08), learning rate pico de 0,001, weight decay de 0,0001 solo en pesos de convolución y lineales, warmup lineal de 2.000 pasos y decaimiento coseno hasta 0,01 del pico en el paso 75.144, batch de 2.048 posiciones, 2 épocas (75.144 pasos), clipping de norma global 5, precisión fp16 con GradScaler y torch.compile. Se entrenó con chessnet 0.2.0.dev0 (commit fd50dcf) en una T4 de Kaggle durante 8,73 horas; el checkpoint publicado es el paso 75.000 (época 2), el de menor pérdida de validación.

## Capacidades

- Evaluación de posiciones de ajedrez mediante cabeza de valor con salida WDL (victoria, tablas, derrota) para el bando que mueve.
- Predicción de jugadas mediante cabeza de política con 4.672 logits sobre el espacio de jugadas codificado.
- Integración en búsqueda MCTS: el modelo actúa como evaluador dentro del motor chessnet, que combina la red con búsqueda de árbol.
- Juego como motor UCI: el binario `chessnet-uci` acepta la ruta de los pesos en su opción `Weights`.
- Exportación a ONNX con batch dinámico para despliegue fuera de PyTorch.
- Carga sin pickle desde safetensors, con verificación SHA-256 de los ficheros distribuidos.
- No soporta tool calling, agentes, razonamiento multi-paso genérico, visión, audio ni capacidades multilingües: es un modelo específico de ajedrez.

## Casos de uso

- Motor de ajedrez local: cargar los pesos con `chessnet play --weights checkpoints/hf/chessnet-wide/model.safetensors` para jugar partidas interactivas desde terminal, aprovechando la búsqueda MCTS del motor sobre la evaluación de la red.
- Integración en GUI de ajedrez mediante UCI: configurar el binario `chessnet-uci` como engine en interfaces compatibles (Arena, CuteChess, lichess-bot) apuntando la opción `Weights` a los pesos descargados, para análisis de partidas y juego contra humanos.
- Análisis de posiciones y entrenamiento: usar la cabeza de valor para estimar la probabilidad de victoria/tablas/derrota en posiciones concretas, útil en herramientas de estudio o anotación de partidas.
- Investigación en motores AlphaZero-style: servir como baseline reproducible de 7,57 M de parámetros con receta de entrenamiento documentada (dataset, hiperparámetros, horas de GPU) para experimentos de ablación sobre anchura, profundidad y datos.
- Despliegue en producción con ONNX: exportar `model.onnx` en un servicio de inferencia con batch dinámico para evaluar lotes de posiciones, por ejemplo en un backend que precalcule evaluaciones o entrene modelos de imitación.
- Benchmarking de hardware para ajedrez: comparar el rendimiento de la red en GPU frente a CPU; la model card documenta que en CPU la variante base completa unas 490 jugadas simuladas por segundo frente a unas 257 de wide, lo que permite dimensionar despliegues según el hardware objetivo.
- Reproducibilidad y auditoría: verificar la integridad de los pesos con `SHA256SUMS` y reconstruir la red desde `config.json` con `load_network`, útil en entornos que exigen trazabilidad de artefactos.

## Benchmarks y rendimiento

Predicción sobre 51.200 posiciones de partidas no vistas (subconjunto de validación en el paso del checkpoint):

| Metrica | Valor |
|---|---:|
| Precisión top-1 / top-3 / top-5 de jugada | 54,94% / 83,21% / 91,74% |
| Top-1 con blancas / con negras | 54,60% / 55,28% (diferencia 0,68 puntos) |
| Top-1 en apertura / medio juego / final | 54,65% / 53,78% / 57,01% |
| Precisión WDL | 57,69% |
| Pérdida de valor (entropía cruzada WDL) | 0,848 |
| Pérdida de política (entropía cruzada con label smoothing) | 1,907 |

Comparación frente a chessnet-base (suite completa de evaluación de base, 50 aperturas balanceadas jugadas con ambos colores, 2 x Tesla T4, chessnet 0.2.0.dev0):

| Enfrentamiento | Partidas | V / T / D | Puntuación | Elo (IC 95%) |
|---|---:|---|---:|---|
| wide-best vs base, 800 playouts cada uno | 50 | 12 / 25 / 13 | 49,0% | -7 (-76 a +62) |
| wide-best vs base, 1 s por jugada cada uno | 50 | 13 / 29 / 8 | 55,0% | +35 (-27 a +99) |
| wide-best vs base, 1 s por jugada (CPU de portátil) | 20 | 0 / 2 / 18 | 5,0% | -512 (≤ -353) |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 7,57 M de parámetros; en fp32 ocupa unos 30 MB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con más de 1 GB de VRAM. La memoria dominante en juego real proviene de la búsqueda MCTS y del tamaño de batch.
- GPU recomendadas: se entrenó en una Tesla T4; funciona en cualquier GPU CUDA compatible con PyTorch. Para partidas con muchos playouts, una GPU dedicada (T4, A100, H100) reduce la latencia frente a CPU.
- GPU consumer: sí cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.); el cuello de botella es la búsqueda, no el modelo.
- Despliegue: el proyecto chessnet (instalable con uv) para juego y UCI; ONNX Runtime para servir `model.onnx` con batch dinámico; PyTorch para cargar el state dict desde safetensors.
- Latencia y throughput: en CPU de portátil (Intel Core i3-1115G4) la variante wide completa unas 257 jugadas simuladas por segundo frente a unas 490 de base; en GPU T4 el bucle de búsqueda en Python marca el ritmo, no la red. No se publican cifras de latencia por inferencia individual.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---:|---|---|---|---|
| chessnet-wide | 7.572.332 | 19 x 8 x 8 | MIT | Hugging Face (safetensors + ONNX) | 10 bloques de 192 filtros; 2 épocas; igual fuerza que base con 800 playouts |
| chessnet-base | 7.572.332 en la model card de wide se cita como 7.572.332 para wide; base usa 10 bloques de 128 filtros (recuento exacto no disponible en la informacion proporcionada) | 19 x 8 x 8 | MIT | Hugging Face | 5 épocas; más rápido en CPU (unas 490 playouts/s) |
| Leela Chess Zero (redes públicas) | no disponible | codificaciones propias de Lc0 | GPL y otras según la red | lczero.org | Referencia arquitectónica del estilo de torre residual; no comparable directamente por diferencias de entrenamiento y búsqueda |

## Limitaciones y advertencias

- Es un modelo específico de ajedrez: no genera texto, no razona en lenguaje natural y no admite instrucciones; cualquier uso fuera del dominio ajedrecístico no es válido.
- La política se entrena sin máscara de jugadas legales, por lo que la red puede asignar probabilidad a jugadas ilegales; la legalidad debe garantizarla la búsqueda o el motor que la envuelva.
- En CPU, wide es claramente inferior a base en igualdad de tiempo: pierde 18 de 20 partidas a 1 segundo por jugada, porque completa unas 257 playouts frente a 490. En hardware sin GPU conviene usar base.
- En GPU, la diferencia frente a base a igualdad de tiempo no es estadísticamente significativa (+35 Elo, IC -27 a +99) y a igualdad de playouts es indistinguible (-7 Elo, IC -76 a +62); no debe presentarse como una mejora de fuerza.
- El entrenamiento es supervisado sobre partidas humanas de Lichess con rating 2000+, no con refuerzo; la calidad está acotada por el dataset y la receta, y no se han publicado evaluaciones frente a motores externos (Stockfish, Lc0) en la información disponible.
- Solo 2 épocas de entrenamiento y un checkpoint (paso 75.000); no hay garantías de convergencia más allá de la pérdida de validación reportada.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene conservar el aviso de copyright.
- El proyecto requiere uv y la versión de chessnet indicada (≥ 1.1 para `download-weights --source hf`); versiones anteriores pueden no cargar los pesos correctamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikaata007/chessnet-wide
- Modelo base: https://huggingface.co/nikaata007/chessnet-base
- Dataset de entrenamiento: https://huggingface.co/datasets/nikaata007/chessnet-lichess-2000plus
- Repositorio del motor chessnet: https://github.com/NikaAtanelishvili/chess-ai
- Documentación de uv: https://docs.astral.sh/uv/
