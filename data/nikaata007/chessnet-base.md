# nikaata007/chessnet-base

## Resumen

chessnet-base es la red de política y valor del motor de ajedrez chessnet, una implementación de estilo AlphaZero desarrollada por Nika Atanelishvili. A diferencia del AlphaZero original, que aprende mediante self-play, esta red se entrenó con aprendizaje supervisado sobre 77.107.653 posiciones extraídas de 979.935 partidas de Lichess entre jugadores con ELO 2000 o superior. El modelo devuelve, para una posición dada, una distribución de probabilidad sobre 4.672 movimientos posibles (la política) y las probabilidades de victoria, tablas y derrota para el bando que mueve (el valor).

La arquitectura es una SE-ResNet de tipo policy-value, con un tronco de 10 bloques residuales de 128 filtros y atención squeeze-excitation, inspirada en la torre residual de Leela Chess Zero. Con solo 3,5 millones de parámetros, el modelo es extremadamente compacto, lo que lo hace viable para inferencia en CPU, navegador y dispositivos con recursos limitados. La red sola predice el movimiento jugado por un jugador de 2000+ ELO el 54,7% de las veces; combinada con 800 playouts de búsqueda MCTS (PUCT), alcanza una calificación de 2557 en la escala UCI_Elo limitada de Stockfish.

El modelo se publica bajo licencia MIT junto con exportaciones a ONNX (fp32 y fp16), lo que facilita su integración en aplicaciones web y motores de ajedrez. Es relevante para quienes investigan motores de ajedrez ligeros, aprendizaje supervisado frente a self-play, y despliegue de redes neuronales de juego en entornos de bajos recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SE-ResNet policy-value (tipo Leela Chess Zero), 10 bloques residuales de 128 filtros |
| Parámetros totales | 3.531.788 (según safetensors); 3.526.092 según la model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 19×8×8 planos) |
| Tipos de cuantización | fp32 (safetensors, ONNX) y fp16 (ONNX); no se documentan otras |
| Idiomas soportados | no disponible (modelo específico de ajedrez, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (state dict de PyTorch), ONNX (fp32 y fp16) |

## Arquitectura y entrenamiento

La red recibe 19 planos de 8×8 desde la perspectiva del bando que mueve (con espejado del tablero cuando mueven las negras). Los planos 0-5 codifican las piezas del jugador que mueve, los 6-11 las del oponente, los 12-15 los derechos de enroque, el 16 la casilla de captura al paso, el 17 el reloj de medios movimientos dividido entre 100 y el 18 es una constante de unos. El tronco aplica una convolución 3×3 de 19 a 128 canales seguida de 10 bloques residuales con convolución-BN-ReLU-convolución-BN, squeeze-excitation (ratio 4: 128→32→256) y conexión residual. La cabeza de política produce 73 tipos de movimiento por cada una de las 64 casillas de origen (4.672 logits en total), y la cabeza de valor genera 3 logits (victoria, tablas, derrota) mediante convolución 1×1, capa densa 2.048→128 y capa final 128→3.

El entrenamiento fue supervisado sobre partidas humanas: la política aprende el movimiento jugado con entropía cruzada y suavizado de etiquetas de 0,05, y el valor aprende el resultado de la partida para el bando que mueve. La pérdida total es la entropía cruzada de política más 0,5 veces la de valor, sin máscara de movimientos legales. Se usó AdamW con tasa de aprendizaje máxima de 0,001, calentamiento lineal de 2.000 pasos y decaimiento coseno hasta 0,01× del pico en el paso 187.860, weight decay de 0,0001 en pesos de convolución y lineales, batch de 2.048 posiciones, 5 épocas completas y recorte de norma global de 5. El entrenamiento se ejecutó con precisión mixta fp16 (AMP con GradScaler) y torch.compile sobre una única GPU T4 de Kaggle, con un tiempo de pared de 10,08 horas.

## Capacidades

- Evaluación de posiciones de ajedrez: devuelve probabilidades de victoria, tablas y derrota para el bando que mueve.
- Predicción de movimientos: genera una distribución sobre 4.672 movimientos codificados (73 tipos × 64 casillas de origen).
- Integración con búsqueda MCTS (PUCT): la política guía la exploración y el valor evalúa las posiciones alcanzadas sin necesidad de jugar partidas completas.
- Predicción del movimiento humano: acierta el movimiento jugado por jugadores de 2000+ ELO el 54,7% de las veces sin búsqueda.
- Juego a nivel de club fuerte con búsqueda: 2557 en la escala UCI_Elo limitada de Stockfish con 800 playouts por movimiento.
- Exportación a ONNX con tamaño de batch dinámico, apta para inferencia en servidor y en navegador (fp16, 7,3 MB).
- No soporta tool calling, agentes, multilingüismo ni otras capacidades de propósito general; es un modelo específico de ajedrez.

## Casos de uso

- Motor de ajedrez ligero para aplicaciones de escritorio: la red de 3,5 millones de parámetros puede ejecutarse en CPU con ONNX Runtime, permitiendo un motor integrado sin GPU dedicada.
- Análisis de partidas en navegador: la exportación fp16 de 7,3 MB se carga en una aplicación web y evalúa posiciones en el cliente, con una coincidencia del 99,94% en el mejor movimiento respecto a fp32.
- Entrenamiento de jugadores: el modelo proporciona evaluaciones de valor (victoria/tablas/derrota) y distribuciones de política que pueden usarse para señalar errores y alternativas en posiciones concretas.
- Investigación en aprendizaje supervisado frente a self-play: sirve como referencia para comparar el rendimiento de una red entrenada con partidas humanas frente a AlphaZero y Leela Chess Zero.
- Generación de datasets de ajedrez etiquetados: la política y el valor pueden anotar posiciones con probabilidades de movimiento y resultado, útiles para entrenar modelos posteriores o para filtrar datos.
- Componente de un pipeline de MCTS en producción: integrado en el motor chessnet, la red actúa como evaluador en la búsqueda PUCT con 800 playouts, adecuado para servicios de análisis de ajedrez con latencia moderada.
- Comparación de arquitecturas: junto con chessnet-wide (misma datos y cómputo, mayor anchura), permite estudiar el efecto de la anchura en el rendimiento de redes policy-value.

## Benchmarks y rendimiento

| Métrica | Resultado |
|---|---|
| Precisión de predicción del movimiento humano (sin búsqueda) | 54,7% sobre posiciones de validación |
| Calificación UCI_Elo de Stockfish (800 playouts/movimiento) | 2557 |
| Coincidencia fp16 vs fp32 (mejor movimiento) | 99,94% de las posiciones de validación |
| Diferencia media de valor fp16 vs fp32 | 0,0006 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo no es de propósito general.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en fp32 y aproximadamente 50 MB en fp16, dado el tamaño del modelo (3,5 millones de parámetros).
- GPU recomendadas: cualquier GPU con soporte CUDA, incluida una T4, RTX 3060 o superior; el modelo cabe holgadamente en cualquier GPU consumer.
- Cabe en CPU: sí, con ONNX Runtime o PyTorch en CPU, gracias al reducido número de parámetros.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1 GB de VRAM, e incluso en iGPU.
- Opciones de despliegue: ONNX Runtime (recomendado para producción y navegador), PyTorch nativo, y el motor chessnet que integra la red con MCTS.
- Latencia y throughput estimados: no disponibles de forma explícita; el entrenamiento usó una T4 durante 10,08 horas para 187.860 pasos con batch de 2.048, lo que sugiere una inferencia muy rápida por posición.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chessnet-base | 3,53 M | 19×8×8 planos | 54,7% acierto humano; 2557 UCI_Elo con 800 playouts | MIT | Hugging Face, GitHub |
| chessnet-wide | no disponible | misma entrada | no disponible (la model card compara ambos) | MIT | Hugging Face |
| Leela Chess Zero (redes pequeñas) | variable (millones) | planos de tablero | superior con búsqueda extensa | GPL/otros según red | lczero.org |
| AlphaZero (referencia) | decenas de millones | planos de tablero | superior con self-play y gran cómputo | no pública | no disponible |

La comparación con Leela Chess Zero y AlphaZero es cualitativa: chessnet-base es órdenes de magnitud más pequeño y se entrenó con supervisión, no con self-play, por lo que su rendimiento absoluto es inferior, pero su coste de despliegue es mucho menor.

## Limitaciones y advertencias

- El modelo es específico de ajedrez; no procesa lenguaje natural ni admite otras tareas.
- La calificación de 2557 en UCI_Elo es una escala limitada de Stockfish y no equivale a una calificación humana; la model card advierte explícitamente sobre esta interpretación.
- El entrenamiento supervisado sobre partidas humanas puede heredar sesgos de los jugadores de Lichess 2000+, como preferencias por ciertas aperturas o estilos de juego.
- Riesgo de alucinación en el sentido de movimientos ilegales: la red no aplica máscara de movimientos legales en la pérdida, por lo que la política puede asignar probabilidad a movimientos ilegales; el motor debe filtrarlos.
- La ventana de entrada es fija (19×8×8); no hay contexto variable ni memoria de posiciones anteriores.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte; la model card no documenta sesgos específicos más allá de los derivados de los datos.
- El rendimiento con búsqueda depende de la implementación de MCTS y del número de playouts; los resultados de 2557 corresponden a 800 playouts por movimiento.

## Enlaces

- Hugging Face: https://huggingface.co/nikaata007/chessnet-base
- Modelo wide: https://huggingface.co/nikaata007/chessnet-wide
- Dataset: https://huggingface.co/datasets/nikaata007/chessnet-lichess-2000plus
- Repositorio GitHub: https://github.com/NikaAtanelishvili/chess-ai
- Documentación de rendimiento web: https://github.com/NikaAtanelishvili/chess-ai/blob/main/docs/WEB_PERF.md
- Implementación de codificación: https://github.com/NikaAtanelishvili/chess-ai/tree/main/src/chessnet/encoding
- Base de datos Lichess: https://database.lichess.org
