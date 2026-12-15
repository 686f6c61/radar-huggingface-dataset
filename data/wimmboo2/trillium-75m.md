# Wimmboo2/trillium-75m

## Resumen

Trillium-75M es un motor de ajedrez neuronal de estilo Lc0 (Leela Chess Zero) con arquitectura Chessformer, desarrollado por el usuario Wimmboo2 y publicado bajo licencia MIT. Se trata de un transformer encoder de 77,2 millones de parametros entrenado desde cero sobre datos de auto-juego de Leela Chess Zero (chunks `test80` V6) durante 130.000 pasos, lo que equivale a aproximadamente 266 millones de posiciones procesadas. No es un modelo de lenguaje: su unico dominio es el ajedrez, con representacion de tablero de 112 planos y salida de politica sobre 1.858 movimientos legales.

El modelo combina una backbone de 15 capas transformer con sesgo de atencion dinamico Smolgen, cabeza de politica from-to, cabeza de valor WDL de tres clases y una cabeza auxiliar de movimientos restantes (MLH). Se evalua con MCTS PUCT por lotes en una unica GPU Tesla T4 y alcanza 3.157 ± 66 Elo frente a Stockfish 19 con `UCI_Elo 3190` en escala CCRL Blitz, ademas de barrer 16W-2D-0L a Stockfish 19 en enfrentamientos con igual numero de nodos.

Su relevancia radica en que demuestra que un modelo de 77M de parametros, entrenable en GPUs de consumo y Colab, puede competir con motores clasicos de alto nivel cuando se le dota de una busqueda MCTS adecuada. El repositorio incluye pesos de inferencia FP32, checkpoint reanudable, codigo de motor web y un notebook de Colab para ejecutarlo en T4 gratuita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder estilo Chessformer (Lc0), 15 capas, `d_model=768`, 24 cabezas (`head_dim=32`), SwiGLU (`ffn_dim=1152`), RMSNorm, sesgo de atencion Smolgen |
| Parametros totales | 77.180.844 (~77,2M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en el sentido de LLM; la entrada es un tensor `(B, 64, 112)` con 8 plies de historial de tablero mas planos de enroque, turno, regla-50 y constantes |
| Tipos de cuantizacion | No disponible (pesos publicados en FP32; el autor usa FP16-AMP en inferencia) |
| Idiomas soportados | No aplica (modelo de ajedrez, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | PyTorch `.pt` (`trillium_75m_final.pt`, 294,5 MB, FP32 para inferencia; `ckpt_latest.pt`, 883,5 MB, checkpoint completo reanudable) |

## Arquitectura y entrenamiento

La entrada es un tensor `(B, 64, 112)` que codifica 8 plies de historial de tablero junto con planos de enroque, lado al que le toca mover, regla de 50 movimientos y planos constantes, siguiendo el formato clasico `input_format == 1` de Lc0. El stem de entrada es una proyeccion `Linear(112 -> 768)` con embeddings posicionales aprendidos por casilla, gating multiplicativo y aditivo, y RMSNorm. La backbone son 15 capas de transformer encoder con `d_model=768`, 24 cabezas de dimension 32, SwiGLU con `ffn_dim=1152` y RMSNorm. La atencion incorpora un sesgo dinamico por posicion de tipo Smolgen, de forma `(B, 24, 64, 64)`, aplicado mediante `F.scaled_dot_product_attention`. Las cabezas son: politica from-to por producto escalar `(64 x 64)` con offsets de promocion reunidos a los 1.858 movimientos exactos de Lc0; valor en tres clases `[Win, Draw, Loss]`; y una cabeza auxiliar de movimientos restantes (MLH) que predice `plies_left / 100.0`.

El entrenamiento usa los chunks oficiales `test80` V6 de Leela Chess Zero (`input_format == 1`), con un buffer de mezcla circular de 500.000 posiciones y un 10% de dropout de historial FEN (poniendo a cero los plies 1..7 para que las evaluaciones con FEN aislado sigan siendo precisas). La perdida es multi-tarea: `1.0 * masked_policy_kl_ce` sobre las distribuciones suaves de politica MCTS, `1.2 * wdl_ce` sobre objetivos WDL mezclados (70% `best_q`/`best_d` de busqueda y 30% resultado de partida) y `0.05 * mlh_huber`. La optimizacion emplea pesos maestros FP32 con AMP en `bfloat16`, AdamW fusionado (LR pico `1e-3`, warmup lineal de 2.000 pasos, decaimiento coseno hasta `1e-5`, weight decay `1e-4`, grad norm clip `1.0`) y tamano de lote 2.048 con acumulacion de gradiente `512 x 4`. Se completaron 130.000 pasos (~266M posiciones): los pasos 0-66.767 en Colab Pro A100 40GB (~4.340 pos/s) y los pasos 66.767-130.000 en Vast.ai RTX 5070 Ti (~2.175 pos/s). En validacion retenida del paso 130.000: precision top-1 de politica 58,06%, cross-entropy WDL 0,5964 y perdida de entrenamiento 1,0392 (`pol=0.2985`, `wdl=0.6108`, `mlh=0.1545`).

## Capacidades

- Evaluacion de posiciones de ajedrez en formato FEN o tablero con historial de 8 plies, produciendo politica sobre 1.858 movimientos legales y valor WDL.
- Generacion de movimientos mediante MCTS PUCT por lotes sobre las salidas de politica y valor del modelo.
- Prediccion de movimientos restantes esperados (MLH), util para gestion de reloj y reglas de 50 movimientos.
- Integracion con protocolo UCI a traves del motor `TrilliumMCTSEngine` del repositorio `trillium-web`.
- Ejecucion con FP16-AMP automatico en GPU T4 y pesos FP32 en CPU.
- No dispone de capacidades de lenguaje, vision, audio, tool calling ni razonamiento multilingue; su unico dominio es el ajedrez.

## Casos de uso

- Analisis de partidas en aplicaciones web: el motor `trillium-web` expone el modelo via UCI y permite evaluar posiciones y sugerir jugadas en un frontend de analisis, con la ventaja de que los pesos FP32 ocupan 294,5 MB y caben en cualquier servidor modesto.
- Entrenamiento y estudio de ajedrez en entornos educativos: al ser MIT y de 77M de parametros, se puede desplegar en una T4 gratuita de Colab para que estudiantes experimenten con evaluacion de posiciones y busqueda MCTS sin coste de licencia.
- Investigacion en RL para juegos: el checkpoint `ckpt_latest.pt` incluye estado de AdamW, scheduler y cursor de datos, lo que permite reanudar el entrenamiento o hacer fine-tuning sobre nuevos chunks de Lc0 para estudiar tecnicas de auto-juego.
- Benchmarking de motores neuronales: con 3.157 ± 66 Elo frente a Stockfish 19 `UCI_Elo 3190` y 16W-2D-0L en igualdad de nodos, sirve como referencia reproducible para comparar arquitecturas Chessformer o variantes de MCTS en hardware de consumo.
- Bot de ajedrez para partidas casuales en linea: con presupuestos de 400 nodos ya supera a Stockfish 19 en `UCI_Elo 2200` y `2600` (100% en ambos), por lo que puede configurarse con niveles de fuerza ajustables mediante el numero de nodos.
- Prototipado de motores UCI en produccion: el codigo `backend/engine/mcts_uci.py` y el notebook de Colab permiten levantar un backend UCI en minutos, integrable en pipelines de analisis de partidas o en servicios de revision de aperturas.
- Evaluacion de tecnicas de codificacion de tablero: al estar entrenado especificamente con `input_format == 1` y `canonical=False`, es un banco de pruebas para validar implementaciones de codificacion 112-planos y mapeo de politica a movimientos con enroque tipo king-captures-rook.

## Benchmarks y rendimiento

| Prueba | Partidas | W | D | L | Puntuacion | Diferencia Elo | NPS (T4) |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1 nodo vs 1 nodo (SF19) | 6 | 5 | 1 | 0 | 91,7% | +354 | 38 |
| 100 nodos vs 100 nodos (SF19) | 6 | 5 | 1 | 0 | 91,7% | +354 | 650 |
| 800 nodos vs 800 nodos (SF19) | 6 | 6 | 0 | 0 | 100,0% | +559 | 742 |
| Total igualdad de nodos | 18 | 16 | 2 | 0 | 94,4% | — | — |

| Rival | Presupuesto Trillium | Partidas | W | D | L | Puntuacion | Elo implicado |
|---|---:|---:|---:|---:|---:|---:|---:|
| SF19 `UCI_Elo=2200` (0,10 s) | 400 nodos | 6 | 6 | 0 | 0 | 100,0% | > 2.759 |
| SF19 `UCI_Elo=2600` (0,10 s) | 400 nodos | 6 | 6 | 0 | 0 | 100,0% | > 3.159 |
| SF19 `UCI_Elo=3000` (0,10 s) | 400 nodos | 6 | 0 | 5 | 1 | 41,7% | 2.946 ± 110 |
| SF19 `UCI_Elo=3000` (0,25 s) | 1.600 nodos | 10 | 6 | 4 | 0 | 80,0% | 3.226 ± 188 |
| SF19 `UCI_Elo=3190` (0,25 s, tope) | 1.600 nodos | 10 | 0 | 9 | 1 | 45,0% | 3.157 ± 66 |

Frente a Stockfish 19 sin restricciones (`1,0 s` vs `1,0 s`, ~3.792 CCRL Blitz en 1 CPU), Trillium-75M (~849 nps en Python sobre T4) obtuvo 0W-1D-7L, con un empate de 115 plies en la Italiana y resistencia de 179 plies en la Defensa Francesa. Validacion retenida en el paso 130.000: precision top-1 de politica 58,06%, cross-entropy WDL 0,5964.

## Requisitos de hardware

- Inferencia en CPU: los pesos FP32 (`trillium_75m_final.pt`, 294,5 MB) caben en memoria RAM de cualquier equipo moderno; la latencia dependera del presupuesto de nodos MCTS.
- Inferencia en GPU: el autor evalua en una unica NVIDIA Tesla T4 con FP16-AMP y `batch_size=32`, alcanzando ~880 nps con 1.600 nodos por jugada y ~849 nps en modo Python.
- GPU de consumo: por tamano (77M de parametros, ~295 MB en FP32) cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); no se publican mediciones especificas en estas tarjetas.
- GPU de datacenter: entrenamiento realizado en A100 40GB (~4.340 pos/s) y RTX 5070 Ti (~2.175 pos/s); inferencia validada en T4.
- Despliegue: el repositorio `trillium-web` proporciona `TrilliumMCTSEngine` con interfaz UCI y un notebook de Colab para backend en T4 gratuita. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Throughput de entrenamiento: ~4.340 pos/s en A100 40GB y ~2.175 pos/s en RTX 5070 Ti con lote 2.048.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Trillium-75M | 77,2M | Tensor `(B, 64, 112)`, 8 plies de historial | 3.157 ± 66 Elo vs SF19 `UCI_Elo 3190`; 94,4% en igualdad de nodos | MIT | Hugging Face + GitHub `trillium-web` |
| Leela Chess Zero (redes grandes, p. ej. BT4) | Cientos de millones a miles de millones | Codificacion 112 planos, historial variable | Referencia de maxima fuerza en la categoria | GPL-3.0 (codigo) / pesos con terminos propios | lc0 releases |
| Stockfish 19 (motor clasico) | No aplica (motor heuristico + NNUE) | No aplica | ~3.792 CCRL Blitz en 1 CPU sin restricciones | GPL-3.0 | stockfishchess.org |
| Maia Chess (redes de nivel humano) | Decenas de millones | Codificacion tipo Lc0 | Modelado de nivel humano, no maxima fuerza | MIT / GPL segun variante | maia chess repos |

La comparativa con redes concretas de Lc0 y Maia no se detalla en la informacion disponible; los datos de parametros y rendimiento de esas alternativas no estan publicados en la model card de Trillium-75M.

## Limitaciones y advertencias

- Sesgos: al entrenarse exclusivamente con datos de auto-juego de Lc0 `test80`, el estilo de juego y las distribuciones de politica heredan los sesgos de esa fuente; no se documenta analisis de sesgo.
- Alucinacion: en el contexto de ajedrez, el riesgo se traduce en evaluaciones erroneas o movimientos suboptimos; la precision top-1 de politica en validacion es del 58,06%, por lo que la calidad depende criticamente de la busqueda MCTS.
- Contexto: la entrada esta fija a 8 plies de historial; el modelo no maneja partidas completas ni contextos largos, y las evaluaciones con FEN aislado dependen del dropout de historial aplicado durante el entrenamiento.
- Idioma: no aplica; el modelo no procesa texto ni lenguaje natural.
- Licencia: MIT, sin restricciones conocidas para uso comercial; el codigo del motor en `trillium-web` no tiene licencia declarada en la informacion disponible.
- Caveats de produccion: es obligatorio usar `canonical=False` (`transform=0`) al codificar tableros y `canonical_castling=True` (indices de enroque king-captures-rook) al leer los logits de politica; ignorar estas convenciones produce evaluaciones incorrectas. El rendimiento en igualdad de nodos (94,4%) no se traslada a igualdad de tiempo frente a Stockfish sin restricciones (0W-1D-7L), donde la eficiencia de busqueda del motor clasico domina.
- Los resultados se midieron en una unica T4 con MCTS PUCT en Python por lotes; el throughput (~880 nps) es bajo comparado con motores C++ y puede limitar el uso en entornos de tiempo real.
- No se han publicado datos de cuantizacion ni de despliegue en formatos distintos de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/Wimmboo2/trillium-75m
- Repositorio del motor y aplicacion web: https://github.com/Wimmboo2/trillium-web
- Notebook de Colab para backend en T4: https://colab.research.google.com/github/Wimmboo2/trillium-web/blob/main/deploy/trillium_colab_gpu_backend.ipynb
- Leela Chess Zero (fuente de datos de entrenamiento): https://lczero.org
- Stockfish (rival de referencia): https://stockfishchess.org
