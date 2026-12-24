# Wimmboo2/trillium-75m

## Resumen

Trillium-75M es un motor de ajedrez neuronal de 77,2 millones de parametros, desarrollado por el usuario Wimmboo2 y publicado en Hugging Face bajo licencia MIT. Sigue el diseno de las redes de Leela Chess Zero (Lc0) con arquitectura Chessformer: un transformer encoder de 15 capas con atencion sesgada por Smolgen que produce tres cabezas (politica sobre 1.858 movimientos legales, valor en tres clases win/draw/loss y prediccion de movimientos restantes).

El modelo se entrena desde cero sobre datos de auto-juego de Leela Chess Zero (chunks `test80` V6) durante 130.000 pasos, aproximadamente 266 millones de posiciones, y se integra en un motor con busqueda PUCT MCTS en Python. Segun el autor, alcanza 3.157 ± 66 Elo frente a Stockfish 19 con `UCI_Elo=3190` en una Tesla T4, lo que resulta notable porque su ventana de contexto es fija (8 plies de historia) y no dispone de generacion de lenguaje.

Su relevancia actual es sobre todo experimental: demuestra que un transformer de ~77M de parametros entrenado con presupuesto modesto (Colab Pro A100 + RTX 5070 Ti) puede jugar a nivel de motor de elite cuando se combina con MCTS, y ofrece pesos abiertos en FP32, un repositorio con backend web y una guia de despliegue en Colab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Chessformer) de 15 capas, d_model=768, 24 cabezas (head_dim=32), SwiGLU (ffn_dim=1152), RMSNorm, sesgo de atencion Smolgen |
| Parametros totales | 77.180.844 (~77,2M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Fija de 8 plies de historia del tablero (entrada `(B, 64, 112)`); no es una ventana de texto |
| Tipos de cuantizacion | FP32 (pesos de inferencia); el autor menciona FP16 AMP / BF16 en inferencia y entrenamiento; no se listan otros formatos cuantizados |
| Idiomas soportados | No disponible (el modelo no procesa texto) |
| Licencia | MIT |
| Formato de pesos | `trillium_75m_final.pt` (PyTorch, 294,5 MB) y `ckpt_latest.pt` (checkpoint reanudable, 883,5 MB) |

## Arquitectura y entrenamiento

La entrada representa el tablero como `(B, 64, 112)`: 8 plies de historia, enroque, turno, regla 50 y planos constantes, con un tallo `Linear(112 -> 768)` mas embeddings posicionales por casilla, gating multiplicativo/aditivo y RMSNorm. El backbone son 15 capas de transformer encoder con sesgo de atencion dinamico Smolgen de forma `(B, 24, 64, 64)` implementado sobre `F.scaled_dot_product_attention`. La cabeza de politica usa un producto escalar from-to `(64 x 64)` con offsets de promocion para cubrir los 1.858 movimientos del espacio de Lc0; la cabeza de valor emite tres logits [Win, Draw, Loss] y la MLH predice `plies_left / 100.0`.

El entrenamiento parte de cero sobre chunks oficiales `test80` V6 (`input_format == 1`) de Leela Chess Zero, con buffer de mezcla de 500.000 posiciones y 10 % de FEN history dropout para que la evaluacion de FEN aislado siga funcionando. La perdida multicabecera combina `1.0 * masked_policy_kl_ce` sobre la politica MCTS suave, `1.2 * wdl_ce` sobre objetivos mezclados (70 % busqueda `best_q`/`best_d` y 30 % resultado de partida) y `0.05 * mlh_huber`. Optimizacion con AdamW fusionado, LR pico 1e-3 con calentamiento lineal de 2.000 pasos y decaimiento coseno a 1e-5, weight decay 1e-4, grad norm clip 1.0 y batch 2.048 con acumulacion `512 x 4`, en precision FP32 maestro + bfloat16 AMP. Se ejecutaron 130.000 pasos (~266M posiciones) entre Colab Pro A100 40GB (pasos 0–66.767, ~4.340 pos/s) y RTX 5070 Ti (pasos 66.767–130.000, ~2.175 pos/s). Validacion final: Top-1 de politica 58,06 %, entropia cruzada WDL 0,5964, perdida total 1,0392.

## Capacidades

- Evaluacion de posiciones de ajedrez en tres salidas: politica sobre 1.858 movimientos, valor WDL y movimientos restantes (MLH).
- Juego completo combinado con busqueda PUCT MCTS en Python (batched, batch_size 32).
- Inferencia sobre FEN aislado gracias al FEN history dropout aplicado durante el entrenamiento.
- Compatibilidad con el formato de entrada `input_format == 1` de Lc0 (codificacion clasica de 112 planos).
- No dispone de generacion de texto, codigo, matematicas, vision ni tool calling; es exclusivamente un evaluador de tablero.
- No dispone de etiquetas think, modo agente ni capacidades multilingues (no procesa lenguaje).

## Casos de uso

- Ajedrez por terminal o GUI UCI: envuelto en el backend del repo `trillium-web`, el motor puede responder a posiciones y jugar partidas completas contra humanos o engines, con presupuesto configurable de nodos MCTS.
- Analisis de partidas: usando la cabeza de politica y el valor WDL se pueden anotar jugadas con probabilidad de eleccion, evaluacion WDL y estimacion de plies restantes, util en herramientas de estudio.
- Demostracion educativa de MCTS sobre redes neuronales: el proyecto incluye notebook de despliegue en Colab (T4 gratuita) para ejecutar partidas controladas y observar la busqueda.
- Benchmarking de hardware: el modelo sirve como carga de referencia para comparar nps entre GPU (T4, A100 40GB, RTX 5070 Ti) y CPUs, dado que el autor publica cifras (entre ~38 y ~880 nps en T4 segun el presupuesto de nodos).
- Generacion de datos sinteticos de entrenamiento: la politica y el valor pueden usarse para filtrar o etiquetar posiciones en pipelines de aprendizaje de otros modelos de ajedrez, reduciendo la dependencia de Stockfish en fases iniciales.
- Investigacion sobre sesgos de atencion tablero-casilla: la implementacion de Smolgen es reutilizable como plantilla para modelos de tablero 8x8 y analizar como se distribuye la atencion entre casillas.

## Benchmarks y rendimiento

| Prueba | Partidas | W / D / L | Puntuacion | Elo implicado |
|---|---|---|---|---|
| Igual a igual, 1 nodo | 6 | 5 / 1 / 0 | 91,7 % | +354 |
| Igual a igual, 100 nodos | 6 | 5 / 1 / 0 | 91,7 % | +354 |
| Igual a igual, 800 nodos | 6 | 6 / 0 / 0 | 100,0 % | +559 |
| Total igual a igual | 18 | 16 / 2 / 0 | 94,4 % | — |
| SF19 `UCI_Elo=2200` (0,10 s), 400 nodos | 6 | 6 / 0 / 0 | 100,0 % | >2.759 |
| SF19 `UCI_Elo=2600` (0,10 s), 400 nodos | 6 | 6 / 0 / 0 | 100,0 % | >3.159 |
| SF19 `UCI_Elo=3000` (0,10 s), 400 nodos | 6 | 0 / 5 / 1 | 41,7 % | 2.946 ± 110 |
| SF19 `UCI_Elo=3000` (0,25 s), 1.600 nodos | 10 | 6 / 4 / 0 | 80,0 % | 3.226 ± 188 |
| SF19 `UCI_Elo=3190` (0,25 s), 1.600 nodos | 10 | 0 / 9 / 1 | 45,0 % | 3.157 ± 66 |
| SF19 sin restricciones (1,0 s vs 1,0 s) | 8 | 0 / 1 / 7 | 6,25 % | No disponible |

Todas las partidas se jugaron con aperturas estandar (Ruy Lopez, Italiano, Najdorf, Francesa, Caro-Kann) alternando colores, en una Tesla T4 con FP16 AMP y batch 32. Frente a Stockfish 19 sin restricciones (aprox. 3.792 CCRL Blitz en una CPU) el resultado es 0-1-7, con un tablas de 115 plies en la Italiana y resistencia de 179 plies en la Francesa. Validacion en el conjunto held-out del paso 130.000: Top-1 de politica 58,06 %, WDL CE 0,5964, perdida total 1,0392.

## Requisitos de hardware

- Pesos de inferencia en FP32: 294,5 MB en disco, unos 309 MB de VRAM/carga (77,2M parametros x 4 bytes), holgado incluso en GPUs integradas con soporte PyTorch.
- Checkpoint reanudable: 883,5 MB (incluye optimizador AdamW y scheduler), solo necesario para entrenar.
- Entrenamiento: el autor lo ejecuto en Colab Pro A100 40GB (~4.340 pos/s) y RTX 5070 Ti (~2.175 pos/s) con batch 2.048 y AMP bfloat16; una RTX 4090 o A100 40GB son opciones razonables, no hay cifras publicadas para otras GPU.
- Inferencia: Tesla T4 con FP16 AMP es la referencia (38 nps a 1 nodo, 650 nps a 100 nodos, 742 nps a 800 nodos, ~849 nps en partidas sin restriccion). No se indica que quepa o no en GPUs consumer sin CUDA completa; al ser un modelo de ~300 MB es viable en RTX 3060 o superior, aunque no se publican nps para esas tarjetas.
- Despliegue: repositorio `trillium-web` con backend Python (PyTorch, python-chess, numpy, huggingface_hub) y notebook de Colab; no se menciona compatibilidad con vLLM, llama.cpp, Ollama, TGI ni formatos GGUF/ONNX.
- Latencia: no disponible en ms; el autor solo publica nps. La latencia efectiva depende del numero de nodos PUCT y del ancho de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada / contexto | Elo publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trillium-75M | 77,2M | 8 plies (112 planos) | 3.157 ± 66 en T4 con 1.600 nodos | MIT | Pesos abiertos en Hugging Face |
| Redes Lc0 (T80) | 50-100M segun red | Misma representacion 112 planos | Variable segun red y tiempo | GPL-3.0 (Lc0) | Pesos abiertos en Lichess/Google Drive |
| Stockfish 19 | No aplica (alpha-beta) | Posicion actual, no red neuronal | ~3.792 CCRL Blitz en 1 CPU | GPL-3.0 | Codigo fuente abierto |
| Leela Zero (sin red T80) | No disponible | 112 planos | No disponible | GPL-3.0 | Pesos abiertos |

La comparativa directa en Elo solo es posible con Lc0, porque Trillium reutiliza el formato de entrada y el espacio de movimientos de Lc0; frente a Stockfish 19, la diferencia es de arquitectura (red + MCTS frente a alpha-beta con evaluacion propia). No hay cifras de Trillium contra redes Lc0 publicadas en la informacion disponible.

## Limitaciones y advertencias

- Riesgo de alucinacion expresado en errores de evaluacion de posiciones: al ser un evaluador de tablero, no hay texto, pero si puede asignar probabilidad alta a jugadas debiles en posiciones fuera de distribucion; la validacion held-out muestra Top-1 de politica 58,06 %, lo que implica un 42 % de coincidencias no top-1.
- Ventana de contexto fija de 8 plies: no maneja historia larga de partida, repeticion triple de forma directa ni dependencias de partida; la codificacion `input_format == 1` de Lc0 limita cualquier extension sin reentrenar.
- Dependencia fuerte del presupuesto de busqueda: a 1 nodo y 400 nodos el Elo es mucho menor que a 1.600 nodos (2.946 frente a 3.157 en la escala del autor); no se publican curvas mas alla de 1.600 nodos.
- Rendimiento pobre contra Stockfish 19 sin restricciones (0-1-7), por lo que no compite con motores alpha-beta de tiempo real en CPU; el autor lo atribuye en parte al cuello de botella de los ~850 nps en Python sobre T4.
- Sin soporte declarado de CUDA batching optimizado, TensorRT ni formatos cuantizados industriales; solo PyTorch FP32/AMP, lo que limita el despliegue en produccion de baja latencia.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias de calidad ni soporte; el repo de Hugging Face tiene 0 descargas y 0 likes y el modelo se publico en diciembre de 2026, por lo que el ecosistema de usuarios es minimo.
- Idiomas no aplicables; no hay utilidad fuera del ajedrez ni de tableros que sigan la representacion Lc0.
- Dependencia de la codificacion exacta: hay que usar `canonical=False` (`transform=0`) y `canonical_castling=True` al leer la politica; una configuracion incorrecta invalida las jugadas y los resultados eno.

## Enlaces

- Hugging Face: https://huggingface.co/Wimmboo2/trillium-75m
- Repositorio del motor y backend web: https://github.com/Wimmboo2/trillium-web
- Notebook de Colab (T4 gratuita): https://colab.research.google.com/github/Wimmboo2/trillium-web/blob/main/deploy/trillium_colab_gpu_backend.ipynb
- Pesos de inferencia: https://huggingface.co/Wimmboo2/trillium-75m/blob/main/trillium_75m_final.pt
- Checkpoint reanudable: https://huggingface.co/Wimmboo2/trillium-75m/blob/main/ckpt_latest.pt
- Log de entrenamiento: https://huggingface.co/Wimmboo2/trillium-75m/blob/main/train.log
