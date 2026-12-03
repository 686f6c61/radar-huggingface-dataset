# nikaata007/chessnet-wide

## Resumen

chessnet-wide es una red neuronal de ajedrez desarrollada por nikaata007 como parte del proyecto chessnet, un motor de ajedrez open source que combina una red de política-valor con búsqueda MCTS al estilo AlphaZero. El modelo es una variante "ancha" de chessnet-base: mantiene 10 bloques residuales pero incrementa los filtros de 128 a 192, resultando en 7.572.332 parámetros. Resuelve el problema de evaluar posiciones de ajedrez y proponer jugadas, y su relevancia radica en que forma parte de un ecosistema reproducible y de código abierto para investigación en motores neuronales de ajedrez.

La arquitectura es una SE-ResNet (red residual con squeeze-excitation) de tipo política-valor, inspirada en la torre residual de Leela Chess Zero. Se entrenó mediante aprendizaje supervisado sobre partidas humanas del dataset nikaata007/chessnet-lichess-2000plus, con dos cabezas: una de política que predice la jugada jugada (4.672 logits de movimiento) y otra de valor que estima victoria/tablas/derrota para el lado que mueve.

El modelo se publica con pesos en safetensors y una exportación ONNX, junto con un manifiesto del dataset y sumas SHA-256. Su interés actual es servir como comparación controlada frente a chessnet-base bajo el mismo cómputo de entrenamiento, y como ejemplo de red de ajedrez ligera desplegable en CPU y GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNet política-valor (torre residual estilo Leela Chess Zero) |
| Parametros totales | 7.572.332 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 19 x 8 x 8 planos) |
| Tipos de cuantizacion | no disponible (pesos en fp32 safetensors y ONNX; entrenamiento en fp16 autocast) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; representa posiciones de ajedrez) |
| Licencia | MIT |
| Formato de pesos | safetensors (state dict de PyTorch) y ONNX (batch dinámico) |

## Arquitectura y entrenamiento

La red consta de un tronco con una convolución 3x3 que proyecta los 19 planos de entrada a 192 canales, seguida de 10 bloques residuales de 192 filtros. Cada bloque aplica conv-BN-ReLU-conv-BN, un módulo de squeeze-excitation con ratio 4 (pooling global promedio, 192 → 48 con ReLU → 384, con una mitad como escala sigmoide por canal y la otra como sesgo) y una conexión residual con ReLU. La cabeza de política usa una convolución 3x3 (192 → 192), BN, ReLU y una convolución 1x1 (192 → 73), produciendo 73 x 8 x 8 = 4.672 logits de movimiento. La cabeza de valor usa una convolución 1x1 (192 → 32), BN, ReLU, una capa fully connected 2.048 → 128 con ReLU y otra 128 → 3 que emite logits de victoria, tablas y derrota para el lado que mueve. La entrada son 19 planos de 8x8 desde la perspectiva del lado que mueve, con versión de codificación 1.

El entrenamiento fue supervisado sobre partidas humanas: la política aprende la jugada jugada con entropía cruzada y suavizado de etiquetas de 0,05, y el valor aprende el resultado de la partida para el lado que mueve con entropía cruzada WDL. La pérdida total es la entropía cruzada de política más 0,5 veces la de valor, sin máscara de jugadas legales. Se usó el comando `chessnet train` (chessnet 0.2.0.dev0, commit fd50dcf) en Kaggle, con AdamW (β1=0,9, β2=0,999, ε=1e-08), learning rate pico de 0,001, weight decay de 0,0001 solo en pesos de convolución y lineales, warmup lineal de 2.000 pasos seguido de decaimiento coseno hasta 0,01 del pico en el paso 75.144, batch de 2.048 posiciones, 2 épocas completas, checkpoint en el paso 75.000 (menor pérdida de validación), recorte de gradiente por norma global 5, fp16 autocast con GradScaler, torch.compile y semilla 0. Se entrenó en una única GPU T4 durante 8,73 horas.

## Capacidades

- Evaluación de posiciones de ajedrez: produce una distribución sobre 4.672 movimientos y una estimación WDL (victoria, tablas, derrota) para el lado que mueve.
- Selección de jugada: la cabeza de política permite elegir movimientos de forma directa o como prior en una búsqueda MCTS.
- Búsqueda con MCTS: integrable en el motor chessnet para búsqueda de árbol con política y valor como guías.
- Inferencia en CPU y GPU: exportación ONNX con batch dinámico y pesos safetensors cargables sin pickle.
- Integración como motor UCI: el binario `chessnet-uci` del proyecto acepta la ruta de los pesos.
- Reproducibilidad: incluye config.json con arquitectura y procedencia, manifest.json del dataset y SHA256SUMS para verificación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso general, multilingüismo, visión ni audio: es un modelo específico de ajedrez, no un modelo de lenguaje.

## Casos de uso

- Análisis de partidas: el modelo evalúa cada posición con su cabeza de valor y propone la jugada principal con la política, útil para revisar partidas propias o de estudio con una red ligera.
- Motor de ajedrez en local: desplegado con chessnet y MCTS, sirve como oponente o analizador en un portátil sin GPU dedicada, aunque en CPU chessnet-base rinde mejor según las pruebas del autor.
- Investigación en motores neuronales: al ser una comparación controlada con chessnet-base (mismo dataset y receta, distinto ancho), permite estudiar el efecto del ancho de red frente al número de épocas en el rendimiento de juego.
- Generación de datos de entrenamiento: la política y el valor pueden etiquetar posiciones para destilar o ampliar datasets de ajedrez.
- Benchmarking de infraestructura: su tamaño reducido (7,57 M de parámetros, repo de 0,1 GB) lo hace útil para probar pipelines de exportación ONNX, verificación SHA-256 y despliegue UCI.
- Enseñanza de arquitecturas AlphaZero: la combinación de torre residual, squeeze-excitation, cabezas de política y valor y búsqueda MCTS es un caso didáctico completo y reproducible.
- Integración en aplicaciones de ajedrez: mediante la exportación ONNX con batch dinámico, puede incorporarse a servicios que evalúen lotes de posiciones.

## Benchmarks y rendimiento

Predicción sobre 51.200 posiciones de partidas reservadas (subconjunto de validación, en el paso del checkpoint):

| Métrica | Valor |
|---|---:|
| Precisión top-1 / top-3 / top-5 de jugada | 54,94% / 83,21% / 91,74% |
| Top-1, blancas / negras | 54,60% / 55,28% (diferencia 0,68 puntos) |
| Top-1, apertura / medio juego / final | 54,65% / 53,78% / 57,01% |
| Precisión WDL | 57,69% |
| Pérdida de valor (entropía cruzada WDL) | 0,848 |
| Pérdida de política (entropía cruzada con suavizado) | 1,907 |

Partidas contra chessnet-base (suite completa de evaluación de base, 50 aperturas balanceadas jugadas con ambos colores, 2 x Tesla T4, chessnet 0.2.0.dev0, 27-11-2026):

| Partida | Juegos | V / T / D | Puntuación | Elo (IC 95%) |
|---|---:|---|---:|---|
| wide-best vs base, 800 playouts cada uno | 50 | 12 / 25 / 13 | 49,0% | -7 (-76 a +62) |
| wide-best vs base, 1 s por jugada cada uno (GPU) | 50 | 13 / 29 / 8 | 55,0% | +35 (-27 a +99) |
| wide-best vs base, 1 s por jugada cada uno (CPU de portátil) | 20 | 0 / 2 / 18 | 5,0% | -512 (≤ -353, cota inferior no definida) |

En la prueba en CPU de portátil (Intel Core i3-1115G4 a 3,00 GHz, una partida a la vez), wide completa unos 257 playouts en una jugada de 1 s frente a los 490 de base, por lo que en CPU el autor recomienda usar base.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 7,57 M de parámetros en fp32 los pesos ocupan aproximadamente 30 MB, más activaciones y memoria de búsqueda MCTS.
- GPU recomendadas: el autor entrenó en una Tesla T4; cualquier GPU con soporte CUDA (T4, A100, H100, RTX 4090) puede ejecutar la inferencia, aunque la búsqueda MCTS en Python puede dominar el tiempo en GPU.
- GPU de consumo: cabe holgadamente en cualquier GPU de consumo moderna (RTX 3060, RTX 4090, etc.) e incluso en iGPU.
- CPU: funciona, pero según las pruebas del autor es más lenta que chessnet-base en CPU (≈257 frente a ≈490 playouts por segundo de jugada en un i3-1115G4).
- Opciones de despliegue: chessnet (con uv; `chessnet play` y el motor UCI `chessnet-uci`), carga directa de safetensors en PyTorch y exportación ONNX con batch dinámico para otros runtimes.
- Latencia y throughput: no se publican cifras de latencia de red aislada; las pruebas de juego reportan playouts por jugada de tiempo fijo, no throughput de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| chessnet-wide | 7.572.332 | SE-ResNet política-valor, 10 bloques x 192 filtros | 19 x 8 x 8 planos | Top-1 54,94%; -7 Elo vs base a igual playouts | MIT | Hugging Face (safetensors + ONNX) |
| chessnet-base | no disponible en la información (10 bloques, 128 filtros según la card) | SE-ResNet política-valor | 19 x 8 x 8 planos, codificación 1 | Referencia de comparación; mejor en CPU (≈490 playouts/s) | MIT | Hugging Face |
| Leela Chess Zero (estilo) | no disponible | Torre residual política-valor | Entrada de planos de ajedrez | no disponible | GPL (proyecto LC0) | Código abierto |
| AlphaZero (estilo) | no disponible | ResNet política-valor + MCTS | Entrada de planos de ajedrez | no disponible | no disponible | No público |

## Limitaciones y advertencias

- Es un modelo específico de ajedrez: no procesa lenguaje natural, no soporta tool calling ni agentes, y sus "idiomas" no aplican.
- Entrenado con aprendizaje supervisado sobre partidas humanas, no con autoaprendizaje AlphaZero completo; su techo de fuerza depende de la calidad del dataset Lichess 2000+.
- El autor reporta que a igual número de playouts no hay diferencia medible frente a base (-7 Elo, IC de -76 a +62), y que en CPU es claramente peor (5% de puntuación, -512 Elo), por lo que no es la opción recomendada para CPU.
- La pérdida de política se calcula sin máscara de jugadas legales, de modo que la red puede asignar probabilidad a movimientos ilegales; la legalidad debe imponerse en la búsqueda.
- Solo se entrenó durante 2 épocas (75.144 pasos) en una T4; el checkpoint publicado es del paso 75.000.
- Riesgo de alucinación en el sentido de evaluaciones erróneas en posiciones fuera de la distribución del dataset (por ejemplo, variantes, posiciones artificiales o niveles muy superiores a 2000 Elo).
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright y verificar los SHA-256 publicados antes de desplegar.
- La integración requiere chessnet ≥ 1.1 para `download-weights --source hf`; hasta la versión 1.1.0 hay que instalar desde `main`.
- No se publican métricas de sesgo ni auditorías de robustez; al ser un modelo de dominio cerrado, los sesgos relevantes serían los del dataset de partidas humanas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikaata007/chessnet-wide
- Modelo base: https://huggingface.co/nikaata007/chessnet-base
- Dataset: https://huggingface.co/datasets/nikaata007/chessnet-lichess-2000plus
- Repositorio del proyecto chessnet: https://github.com/NikaAtanelishvili/chess-ai
- Documentación de uv: https://docs.astral.sh/uv/
