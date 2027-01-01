# SupraLabs/SupraChess

## Resumen

SupraChess es una familia de tres modelos neuronales pequeños para ajedrez (50k, 1M y 5M parámetros) desarrollada por SupraLabs y entrenada desde cero sobre evaluaciones de posiciones de Lichess. El objetivo es ofrecer un motor de ajedrez neuronal ligero que pueda ejecutarse en cualquier CPU moderna (x86-64 con AVX2, x86 SSE2 o arm64) o en una NPU Ascend, sin necesidad de GPU dedicada.

Los tres modelos comparten la arquitectura PawnNet2, un transformer de 64 tokens (una casilla por token) con sesgo de atención global (GAB), cabeza de política 64x64 (4096 jugadas) y cabeza de valor como distribución de 64 bins. El motor UCI incluido implementa búsqueda PUCT MCTS con batched leaf evaluation, y el cálculo del motor coincide exactamente con el forward de PyTorch (paridad verificada).

El modelo de 5M alcanza ~3416 Elo con 4096 nodos de búsqueda según ajuste de máxima verosimilitud contra los niveles `UCI_Elo` de Stockfish 19, mientras que el de 1M llega a 3214 y el de 50k a ~2250 extrapolado. Es relevante ahora porque demuestra que un modelo de 4,8M de parámetros entrenado con 600M de position-passes sobre datos de Lichess puede competir con motores clásicos en hardware de consumo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer PawnNet2 (64 tokens, atención con GAB, SwiGLU MLP, pre-RMSNorm) |
| Parámetros totales | 4.839.048 (5M); 1.006.152 (1M); 49.182 (50k) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (una casilla por token) |
| Tipos de cuantización | No disponible (pesos en fp32/bf16 según forward; el motor usa binarios propios `.bin`) |
| Idiomas soportados | No aplica (modelo específico de ajedrez; no procesa lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors / PyTorch (`.pt`); binarios `.bin` para el motor UCI |

## Arquitectura y entrenamiento

**Arquitectura PawnNet2.** Entrada de 64 tokens (una por casilla, con el tablero invertido para negras). Cada token combina embeddings de pieza (13), casilla (64), enroque (16), columna al paso (9), halfmove (12) y fullmove (20); los cuatro últimos se suman a todos los tokens. Cada bloque aplica pre-RMSNorm, QKV sin sesgo, RMS-norm por cabeza sobre Q y K, scaled dot-product attention con sesgo GAB, proyección de salida con residual, RMSNorm, SwiGLU MLP con multiplicador 2,0 y residual. El GAB (global attention bias) agrega las features del tablero a 64x4 = 256, pasa por Linear-GELU-LayerNorm-Linear-GELU-LayerNorm, plantillas por cabeza y un Linear compartido que genera la rejilla de bias (64x64 en 1M y 5M; 8x8 upsampled x8 en 50k). La cabeza de política produce logits 64x64 from->to (4096) mediante producto de q y k de política escalado por sqrt(policy_dim). La cabeza de valor produce una distribución de 64 bins; la probabilidad de victoria del lado al mover es la esperanza sobre los centros (i+0.5)/64.

**Entrenamiento.** Datos: `Lichess/chess-position-evaluations`, 20 shards con 1.003.347.246 filas que se reducen a 415.007.461 posiciones únicas tras agregación top-5 con temperatura tau=0,02. Objetivo de valor: distribución de 64 bins de la evaluación de Lichess. Receta: batch 8.192 posiciones/step (4096 x 2 ranks DDP), Muon (lr 0,02) para matrices 2D y AdamW (lr 3e-3) para el resto, warmup de 500 steps, decaimiento lineal en el último 25% (1M, 5M) o 50% (50k), bf16 con pesos maestros fp32, entrenado en Ascend 910C (2 dies, `torch_npu`). El 50k realizó 73.242 steps y 600M position-passes en ~95 min a 105,1k pos/s; el 5M hizo los mismos 73.242 steps en ~8,2 h a 20,2k pos/s; el 1M son dos ejecuciones consecutivas hasta el step 141.000.

## Capacidades

- Evaluación de posiciones de ajedrez con distribución de valor de 64 bins (probabilidad de victoria del lado al mover).
- Predicción de jugada mediante logits de política 64x64 (4096 jugadas from->to).
- Búsqueda PUCT MCTS con batched leaf evaluation (hasta 16 posiciones por llamada de red con virtual loss), reutilización del árbol entre jugadas y detección de mate.
- Protocolo UCI completo: `uci`, `isready`, `position`, `go nodes/movetime/wtime/btime/winc/binc/infinite`, `stop`, `quit`, con líneas `info` con nodes, time, nps, score cp y pv.
- Ejecución en CPU x86-64 (AVX2/FMA), x86 SSE2 de 32 bits y arm64, además de NPU Ascend 910C con `--npu` (requiere runtime embebido con CPython y `torch_npu`).
- Inferencia desde Python con PyTorch puro (CPU, CUDA o Ascend NPU) con las funciones `load_model`, `encode_fen` y `win_probability`.
- Paridad numérica verificada entre el motor UCI y el forward de PyTorch (p. ej. probabilidad de victoria inicial 0,5430 en 1M, 0,5301 en 5M y 0,5073 en 50k).
- No procesa lenguaje natural; no tiene capacidades de chat, código, visión ni audio.

## Casos de uso

- Motor de ajedrez embebido en aplicaciones de escritorio: el binario de 5M (4,8M parámetros, repo de 0,1 GB) cabe junto al ejecutable y se selecciona con `--model 5m`, ofreciendo ~3416 Elo a 4096 nodos sin GPU.
- Análisis de partidas en portátiles sin GPU: tanto el motor como el modo PyTorch funcionan en CPU, lo que permite evaluar posiciones y obtener probabilidad de victoria con `win_probability` sobre modelos de 50k a 5M.
- Bots de Lichess o similares con presupuesto de cómputo: búsqueda PUCT MCTS con gestión de tiempo (`wtime/45 + 0,75·inc`), adaptable a distintos niveles de fuerza según el modelo elegido.
- Investigación sobre entrenamiento de transformers pequeños en ajedrez: el pipeline incluye encode de FEN, arquitectura documentada y checkpoints de tres escalas (50k, 1M, 5M) con validación sobre 50.000 posiciones reservadas.
- Integración en pipelines de análisis estadístico de posiciones: el head de valor como distribución de 64 bins permite extraer incertidumbre y no solo una escalar de evaluación.
- Pruebas de portabilidad y rendimiento en arm64 (Linux aarch64) o en NPU Ascend 910C mediante el flag `--npu` y el runtime embebido.
- Docencia sobre búsqueda y redes neuronales en juegos: la paridad motor/PyTorch permite comparar búsqueda MCTS y predicción directa (searchless, 1 nodo) con la misma red.

## Benchmarks y rendimiento

### Escalera de nodos (Elo estimado con ajuste de máxima verosimilitud contra Stockfish 19, `UCI_Elo` 1320-3190, SF a 50 ms/movimiento, 200 partidas por nivel a 1 nodo y 104 en el resto)

| nodes | 50k | 1M | 5M |
|---:|---:|---:|---:|
| 1 (searchless) | 1383 | 2084 | 2429 |
| 16 | 1432 | 2446 | 2613 |
| 64 | 1650 | 2675 | 2838 |
| 256 | 1945 | 2930 | 3125 |
| 1024 | 2111 | 3053 | 3224 |
| 4096 | ~2250* | 3214 | 3416 |

\* extrapolado (+~70 Elo por duplicación desde 1024; no medido).

### Métricas de validación (50.000 posiciones reservadas; top-1 = argmax de la política completa de 4096)

| Métrica | 50k | 1M | 5M |
|---|---:|---:|---:|
| Val top-1 acc | 39,31% | 55,83% | 61,73% |
| Val policy CE | 2,2875 | 1,6080 | 1,4306 |
| Val value CE | 2,8161 | 2,1389 | 1,8987 |

### Arquitectura comparada dentro de la familia

| | 50k | 1M | 5M |
|---|---:|---:|---:|
| Parameters | 49.182 | 1.006.152 | 4.839.048 |
| dim | 44 | 128 | 256 |
| layers | 2 | 5 | 7 |
| heads (head dim) | 4 (11) | 4 (32) | 8 (32) |
| GAB hidden / templates / bias grid | 4 / 1 / 8x8 | 32 / 16 / 64x64 | 32 / 16 / 64x64 |
| value_dim / value_hidden | 2 / 8 | 8 / 64 | 8 / 64 |
| policy_dim | 4 | 32 | 32 |

## Requisitos de hardware

- VRAM estimada: 4,8M de parámetros (5M) en fp32 son ~19 MB de pesos, holgadamente por debajo de 1 GB de VRAM; el entrenamiento mencionado usó Ascend 910C (2 dies, bf16 con pesos maestros fp32) con batch 8.192, pero no se publican requisitos exactos de VRAM de entrenamiento.
- GPU recomendadas: no es necesario GPU; el motor UCI está pensado para CPU. Para el modo PyTorch se soportan CPU, CUDA y Ascend NPU (`torch_npu`), pero no se indican GPU concretas.
- Cabe en cualquier GPU de consumo (e incluso en CPU sin GPU); el binario sacrifica memoria por velocidad de búsqueda, no por tamaño de modelo.
- Despliegue: binario UCI independiente (`SupraChess.exe` para Windows x86-64 AVX2/FMA, `SupraChess_x86_32.exe` con SSE2, `SupraChess` para Linux aarch64); la opción `--npu` requiere el runtime embebido con CPython y `torch_npu`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este dominio).
- Latencia y throughput: no se publican nps ni latencias por jugada del motor; el entrenamiento reporta 105,1k pos/s (50k) y 20,2k pos/s (5M) en Ascend 910C, cifras de entrenamiento, no de inferencia. El motor permite fijar presupuesto por `go movetime` o `go nodes`.

## Comparativa con modelos similares

| Modelo | Parámetros | Motor / búsqueda | Elo aprox. | Licencia | Notas |
|---|---:|---|---:|---|---|
| SupraChess 5M | 4,8M | PUCT MCTS propio + UCI | ~3416 (4096 nodos) | Apache-2.0 | CPU-first, PyTorch + binarios propios |
| SupraChess 1M | 1,0M | PUCT MCTS propio + UCI | ~3214 (4096 nodos) | Apache-2.0 | Misma familia PawnNet2 |
| SupraChess 50k | 49k | PUCT MCTS propio + UCI | ~2250 extrapolado (4096 nodos) | Apache-2.0 | Diseñado para velocidad |
| Modelos neuronales de ajedrez externos (Leela Chess Zero, Maia, etc.) | No disponible en la información proporcionada | No disponible | No disponible | No disponible | No hay datos en la información proporcionada para una comparación numérica fiable |

No se dispone en la información proporcionada de cifras comparativas con motores clásicos o redes neuronales externas más allá de las anclas de Stockfish 19 (`UCI_Elo` 1320-3190) utilizadas en el ajuste de Elo.

## Limitaciones y advertencias

- Dominio exclusivo: el modelo solo entiende ajedrez; no procesa lenguaje natural, código ni visión.
- Riesgo de alucinación en el sentido de jugadas erróneas: en modo searchless (1 nodo) el 5M alcanza 2429 Elo y el 50k 1383; para fuerza alta es imprescindible usar búsqueda (4096 nodos o más).
- Datos de entrenamiento derivados de Lichess: posibles sesgos hacia estilos y aperturas frecuentes en esa plataforma; el valor objetivo es la evaluación de Lichess, no Stockfish.
- El Elo del 50k a 4096 nodos es una extrapolación declarada, no una medición.
- La validación usa 50.000 posiciones reservadas del final del corpus, lo que no excluye solapamiento temporal con posiciones de estilos similares.
- La licencia Apache-2.0 permite uso comercial y modificación, pero conviene revisar las condiciones de uso de `Lichess/chess-position-evaluations` como dataset de origen para redistribuciones de datos derivados.
- El binario `SupraChess.exe` requiere AVX2/FMA en Windows x86-64; en equipos más antiguos debe usarse el build de 32 bits con SSE2, con rendimiento presumiblemente menor (no se publica nps en ninguno de los builds).
- La ejecución en NPU Ascend requiere un runtime específico embebido (CPython + `torch_npu`), no es un despliegue estándar.
- No se publican benchmarks de latencia ni throughput de inferencia, lo que complica dimensionar despliegues en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SupraLabs/SupraChess
- Dataset de entrenamiento: `Lichess/chess-position-evaluations` (referenciado en la model card; sin URL directa en la información proporcionada)
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios de código o demos.
