# nikaata007/chessnet-base

## Resumen

chessnet-base es la red de política y valor del motor de ajedrez chessnet, un motor de estilo AlphaZero desarrollado por NikaAtanelishvili (usuario nikaata007). A diferencia de AlphaZero, no aprendió mediante autojuego, sino por aprendizaje supervisado a partir de 77.107.653 posiciones extraídas de 979.935 partidas de Lichess entre jugadores con una puntuación de 2000 o superior. El modelo devuelve, dada una posición, una distribución de probabilidad sobre 4.672 movimientos posibles (la política) y las probabilidades de victoria, tablas y derrota para el bando al que le toca mover (el valor).

Se trata de una red neuronal convolucional de tipo SE-ResNet con 3.531.788 parámetros, un tamaño muy reducido que la hace apta para ejecutarse en navegador mediante WebGPU o WebAssembly. La búsqueda Monte Carlo tree search con PUCT combina la política (que guía la exploración) y el valor (que evalúa las posiciones alcanzadas) para seleccionar jugadas. La red por sí sola predice el movimiento jugado por un humano de 2000+ el 54,7% de las veces; con 800 simulaciones de búsqueda por jugada alcanza una calificación de 2557 en la escala UCI_Elo de fuerza limitada de Stockfish.

El modelo se publica con licencia MIT, incluye pesos en safetensors y exportaciones ONNX en fp32 y fp16, y se distribuye junto a la versión 1.0.0 (y 1.1.0) del motor chessnet. Es relevante para quienes investigan motores de ajedrez ligeros, aprendizaje supervisado sobre partidas humanas y despliegue de redes de juego en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SE-ResNet de politica y valor (torre residual estilo Leela Chess Zero) |
| Parametros totales | 3.531.788 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de 19 x 8 x 8 planos de tablero) |
| Tipos de cuantizacion | fp32 (ONNX), fp16 (ONNX); safetensors en precision de entrenamiento |
| Idiomas soportados | no disponible (modelo especifico de ajedrez, sin lenguaje natural) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

La red es una SE-ResNet de política y valor. El tronco aplica una convolución 3x3 sobre los 19 planos de entrada para producir 128 canales, seguida de 10 bloques residuales de 128 filtros con la secuencia conv-BN-ReLU-conv-BN, squeeze-excitation (ratio 4: pooling global promedio, 128 → 32 con ReLU → 256, con una mitad para escala sigmoide por canal y otra para sesgo), conexión residual y ReLU. La cabeza de política usa una convolución 3x3 (128 → 128), BN, ReLU y una convolución 1x1 (128 → 73), generando 73 x 8 x 8 = 4.672 logits de movimiento. La cabeza de valor usa una convolución 1x1 (128 → 32), BN, ReLU, una capa totalmente conectada 2.048 → 128, ReLU y 128 → 3 logits (victoria, tablas, derrota para el bando al que le toca mover).

La entrada son 19 planos de 8x8 desde la perspectiva del bando al que le toca mover; si mueven las negras, el tablero se refleja primero. Los planos 0-5 codifican las piezas del que mueve, 6-11 las del oponente, 12-15 los derechos de enroque, 16 la casilla de captura al paso (solo si es legal), 17 el reloj de medio movimiento dividido por 100 y recortado a 1, y 18 es un plano de unos. La política sigue el esquema de 73 tipos de movimiento de AlphaZero sobre cada una de las 64 casillas de origen, aplanado por planos: índice = plano x 64 + casilla de origen.

El entrenamiento fue supervisado sobre partidas humanas: la política aprende el movimiento jugado (entropía cruzada con suavizado de etiquetas de 0,05) y el valor aprende el resultado de la partida para el bando al que le toca mover (entropía cruzada win/draw/loss). La pérdida es la entropía cruzada de política más 0,5 veces la de valor, sin máscara de movimientos legales. Se usó AdamW (β1 = 0,9, β2 = 0,999, ε = 1e-08), tasa de aprendizaje máxima de 0,001 con calentamiento lineal de 2.000 pasos y decaimiento coseno hasta 0,01 veces el pico en el paso 187.860, weight decay de 0,0001 en pesos de convolución y lineal, tamaño de lote de 2.048 posiciones, 5 épocas (187.860 pasos completados), recorte de gradiente de norma global 5, precisión fp16 con AMP y GradScaler, torch.compile y semilla 0. Se entrenó en una única GPU T4 de Kaggle.

## Capacidades

- Evaluación de posiciones de ajedrez: devuelve probabilidades de victoria, tablas y derrota para el bando al que le toca mover.
- Predicción de movimientos: genera una distribución sobre 4.672 movimientos posibles (política).
- Integración con búsqueda MCTS con PUCT: la política guía la exploración y el valor evalúa las hojas del árbol.
- Juego autónomo de ajedrez con búsqueda configurable (por ejemplo, 800 simulaciones por jugada).
- Exportación ONNX con tamaño de lote dinámico, apta para despliegue en servidor o en navegador.
- Ejecución en navegador mediante WebGPU o WebAssembly, con red fp16 de 7,3 MB.
- No soporta tool calling, agentes, razonamiento multi-paso general ni capacidades multilingües; su dominio es exclusivamente el ajedrez.

## Casos de uso

- Motor de ajedrez en navegador: la exportación fp16 de 7,3 MB permite ejecutar la red y la búsqueda en el dispositivo del usuario mediante WebGPU o WebAssembly, sin servidor ni backend, como demuestra la demo oficial.
- Análisis de partidas y posiciones: integrado en una herramienta de análisis, el modelo evalúa posiciones y sugiere jugadas; la política acelera la búsqueda MCTS y el valor aporta una estimación del resultado sin necesidad de jugar hasta el final.
- Entrenamiento de motores ligeros: sirve como red base o inicialización para experimentos de aprendizaje por refuerzo o supervisado, dado su reducido tamaño y su licencia MIT.
- Aplicaciones educativas de ajedrez: un motor de 3,5 millones de parámetros puede desplegarse en hardware modesto para ejercicios de táctica y análisis guiado.
- Investigación en aprendizaje supervisado sobre partidas humanas: el modelo y su dataset (nikaata007/chessnet-lichess-2000plus) permiten reproducir y comparar con enfoques de autojuego.
- Despliegue en servidores de bajo coste: la inferencia en ONNX fp32 o fp16 con tamaño de lote dinámico permite servir evaluaciones de posición en CPU o GPU modesta.
- Benchmarking de motores de ajedrez: la calificación UCI_Elo de 2557 con 800 simulaciones por jugada sirve como referencia para comparar variantes de red y de búsqueda.

## Benchmarks y rendimiento

| Metrica | Resultado |
|---|---|
| Precision de la politica sola (movimiento jugado por humano 2000+) | 54,7% |
| Fuerza con 800 simulaciones de busqueda por jugada (escala UCI_Elo de Stockfish) | 2557 |
| Coincidencia de mejor movimiento fp16 vs fp32 (posiciones de validacion) | 99,94% |
| Diferencia media de valor fp16 vs fp32 | 0,0006 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser aplicables a un modelo de ajedrez.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 y aproximadamente 0,5 GB en fp16, dado el tamano de 3,5 millones de parametros y los 7,3 MB del archivo fp16.
- GPU recomendadas: cualquier GPU moderna; el entrenamiento se hizo en una T4, y la inferencia funciona en GPU de consumo y en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090, etc.) y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (fp32 o fp16), PyTorch con safetensors, WebGPU o WebAssembly en navegador; la libreria chessnet y el motor del repositorio GitHub.
- Latencia y throughput: no disponibles de forma numerica; la model card remite a docs/WEB_PERF.md para el rendimiento en navegador.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Fuerza | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chessnet-base | 3.531.788 | SE-ResNet supervisado (Lichess 2000+) | 2557 UCI_Elo con 800 simulaciones | MIT | Hugging Face, ONNX, navegador |
| chessnet-wide | no disponible en la informacion | Red mas ancha, mismos datos y mismo computo | no disponible | MIT | Hugging Face |
| Leela Chess Zero (redes pequenas) | variable (millones a decenas de millones) | ResNet entrenada por autojuego | variable segun red y busqueda | GPL o similar segun componente | Descargas publicas de Lc0 |
| AlphaZero (referencia) | no disponible | ResNet con autojuego y MCTS | no disponible | no disponible | No publico |

La model card indica que chessnet-wide es una red mas ancha entrenada con los mismos datos para igual computo y que su tarjeta compara ambas; los datos concretos de esa comparacion no estan en la informacion proporcionada. No se dispone de cifras de rendimiento de Lc0 o AlphaZero en esta informacion, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- La calificacion de 2557 en la escala UCI_Elo de fuerza limitada de Stockfish no es una calificacion humana; no debe interpretarse como equivalente a un jugador de ese nivel.
- El modelo se entreno solo con partidas de jugadores de 2000+ de Lichess, lo que puede introducir sesgos hacia el estilo y las aperturas de ese conjunto.
- Al ser una red de politica y valor, no juega por si sola sin busqueda; su calidad depende de la configuracion de MCTS y del numero de simulaciones.
- La politica se entrena sin mascara de movimientos legales, por lo que puede asignar probabilidad a movimientos ilegales; el motor debe filtrarlos.
- La red fp16 puede diferir de fp32 en un 0,06% de las posiciones de validacion y en 0,0006 de valor medio; en GPUs sin sombreadores de media precision la aplicacion usa fp32.
- No tiene capacidades de lenguaje natural, vision ni audio; no es un modelo de proposito general.
- Licencia MIT: permite uso comercial y modificacion, pero se recomienda conservar el aviso de copyright y verificar las dependencias del motor (python-chess y otras) por si tuvieran licencias distintas.
- No se han publicado datos de sesgos, robustez ante posiciones atipicas ni comportamiento fuera de la distribucion de Lichess 2000+.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nikaata007/chessnet-base
- Version ancha: https://huggingface.co/nikaata007/chessnet-wide
- Dataset: https://huggingface.co/datasets/nikaata007/chessnet-lichess-2000plus
- Repositorio GitHub del motor: https://github.com/NikaAtanelishvili/chess-ai
- Implementacion de codificacion: https://github.com/NikaAtanelishvili/chess-ai/tree/main/src/chessnet/encoding
- Documentacion de rendimiento web: https://github.com/NikaAtanelishvili/chess-ai/blob/main/docs/WEB_PERF.md
- Demo en navegador: https://nikaata007-chessnet.static.hf.space/
