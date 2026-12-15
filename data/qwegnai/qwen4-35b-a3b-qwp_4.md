# qwegnai/Qwen4-35B-A3B-QWP_4

## Resumen

Qwen4-35B-A3B-QWP_4 es un pack cuantizado en formato nativo QWP1 del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario qwegnai para su motor de inferencia Qwegn (v0.48.0+, verificado en v0.52.1). El modelo base es un transformer híbrido MoE de 40 capas que combina 30 capas Gated DeltaNet con gating de salida sigmoide y 10 capas de atención comprimida Key-Pool QSA, con 256 expertos enrutados (8+1 activos), Hyper-Connections de 4 ramas con `hc_lowrank=256`, MTP-1 nativo, ViT de Qwen4 y una ventana de contexto máxima de 1M tokens.

La cuantización emplea `HQ4_G64` uniforme en 583 planos (incluidos 82 stacks 3D `expert_hq4`) más 752 tensores en BF16 (norms, embeddings, routers y visión), lo que da 1.335 tensores y 20,35 GiB en `model.qwp`, junto con una tabla PLE `QNGRAM v3 VQ2_G32` de 10,90 GiB (`160.003.584 × 128`, 72 B/fila, 128 shards en `ple_layer_ids=[2]`). El total del repo es de 31,25 GiB (33.558.770.571 bytes).

Su relevancia radica en que ofrece inferencia 4-bit sin dependencias de runtime Python o C sobre Apple Silicon (M1–M6), con decodificación especulativa lossless opcional mediante DFlash-2 y soporte de prompts multimodales imagen-texto con atención dispersa QSA por encima de 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 40 capas (30 Gated DeltaNet con gating sigmoide + 10 QSA comprimida Key-Pool), Hyper-Connections de 4 ramas (`hc_lowrank=256`), MTP-1 nativo, ViT Qwen4 |
| Parametros totales | No disponible de forma explícita; el nombre indica 35B totales |
| Parametros activos | 3B (indicado por "A3B" en el nombre); 8+1 expertos activos de 256 enrutados |
| Longitud de contexto | 1M tokens máximo; QSA nativa (`compress=4`, `blockTopK=2048`) por encima de 2.048 tokens; selector `e-means-4096` por encima de 262.144 tokens |
| Tipos de cuantizacion | `HQ4_G64` uniforme (4-bit) + BF16 para norms/embeddings/routers/visión; PLE en `VQ2_G32` (`QNGRAM v3`, 72 B/fila) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (`model.qwp`, `assets/ngram.bin`), librería `qwegn` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE híbrido de 40 capas que mezcla dos mecanismos de atención secuencial: 30 capas Gated DeltaNet con gating de salida sigmoide (atención lineal recurrente) y 10 capas de QSA (atención comprimida con pool de claves). El enrutamiento MoE usa 256 expertos con 8+1 activos por token. Incluye Hyper-Connections de 4 ramas con rango bajo (`hc_lowrank=256`), una capa de embeddings posicionales PLE en `ple_layer_ids=[2]`, un módulo MTP-1 nativo para decodificación especulativa y un ViT de Qwen4 para entrada multimodal imagen-texto.

La cuantización QWP1 de este pack aplica `HQ4_G64` uniforme a 583 planos (incluidos 82 stacks 3D de expertos) y mantiene 752 tensores en BF16 (norms, embeddings, routers y visión), totalizando 1.335 tensores en 20,35 GiB. La tabla PLE se almacena aparte en formato `QNGRAM v3 VQ2_G32` (10,90 GiB, 160.003.584 filas × 128, 72 B/fila, 128 shards), con orden de router 4 y 16 cabezas. El pack soporta toggles de residencia (`--no-load-vision`, `--stream-ngrams`) y atención dispersa QSA nativa para contexto largo. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de hasta 1M tokens.
- Razonamiento explícito (etiquetas think) según los tags del modelo.
- Generación y comprensión de código (el pack companion QAT reporta 44/50 en HumanEval y 27/50 en MBPP, 71/100 en Code-100).
- Capacidades matemáticas (el drafter DFlash-2 reporta 223,4 tok/s en tareas de matemáticas).
- Visión imagen-texto mediante ViT Qwen4 (pipeline `image-text-to-text`, con flag `--load-vision`).
- Soporte de tool calling y function calling a través del servidor HTTP compatible con OpenAI, Anthropic y Ollama (`qwg serve`).
- Razonamiento agéntico multi-paso (el pack companion reporta 70/88, 79,5% en suite agentic).
- Decodificación especulativa lossless con DFlash-2 y MTP-1 (`NextN`).
- Atención dispersa QSA para contexto largo (>2.048 tokens) y selector coarse para >262.144 tokens.
- Multilingüe: no disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el pack está diseñado para ejecutarse sin dependencias Python/C en M1–M6, con 195 tok/s de decode en M5 Max y 5.067 tok/s de prefill, lo que permite chat interactivo en local con KV en q4.
- Análisis de documentos largos: la ventana de 1M tokens con QSA dispersa (`blockTopK=2048`) y selector coarse por encima de 262K permite procesar contratos, informes o codebases completos sin truncar, manteniendo throughput de 4.641 tok/s de prefill a 65K tokens.
- Atención al cliente automatizada: el servidor HTTP compatible con OpenAI/Anthropic/Ollama (`qwg serve`) permite gestionar conversaciones multi-turno con prefix cache caliente (29 ms TTFT warm frente a 1.958 ms cold) y batching (321 tok/s con B=4, 638 tok/s con B=8).
- Generación de código en pipelines de CI/CD: con tool calling y 71/100 en Code-100 (44/50 HumanEval, 27/50 MBPP) puede integrarse como generador de parches o tests en flujos automatizados, con decodificación especulativa lossless.
- Descripción y QA sobre imágenes: el ViT Qwen4 con `--load-vision` permite consultas imagen-texto en local, útil para catalogación de activos, accesibilidad o inspección visual de documentos.
- Agentes multi-paso con herramientas: el 79,5% en suite agentic y la API con 291/291 conformidad (`chat` 97/97, `responses` 94/94, `messages` 90/90) lo hacen apto para orquestación de agentes con function calling.
- Inferencia con memoria limitada: los toggles `--no-load-vision` y `--stream-ngrams` permiten omitir el ViT o transmitir la tabla PLE de 10,90 GiB desde NVMe en lugar de residirla en Metal, reduciendo el uso de UMA.

## Benchmarks y rendimiento

Los datos disponibles corresponden a mediciones del pack en Apple M5 Max (128 GB UMA, macOS 26.2+, `--kv-mode q4 --temperature 0`):

| Metrica | Resultado medido |
|---|---|
| Prefill (prompt 10.4K) | 5.067,6 tok/s mediana (5.030,9–5.188,7) |
| Prefill a 4K / 8K / 16K / 32K / 65K | 5.136 / 4.988 / 4.934 / 4.832 / 4.641 tok/s |
| Decode serial/HTTP (q4 KV, reasoning off) | 195,1 tok/s mediana (190,0–201,8) |
| Decode a 4K / 16K / 32K / 65K | 189,6 / 200,2 / 180,6 / 138,2 tok/s |
| Decode especulativo NextN MTP-1 | 304,3 tok/s (7,38 tok/step, ratio 1,71×) |
| Decode especulativo lossless DFlash-2 | 193,0 tok/s (223,4 en matemáticas, τ=2,68) |
| CLI `d=3` (SHA-256 exact) | 192,9–196,5 tok/s |
| Prefix cache caliente | 29 ms TTFT (67,5× vs 1.958 ms cold); 98 ms siguiente turno (20,3×) |
| Batching | 321,3 tok/s (B=4) / 638,7 tok/s (B=8) |
| Conformidad API | 291/291 (100%): chat 97/97, responses 94/94, messages 90/90 |
| Fidelidad | 36/36 (100%, prob 0,931) |
| Capacidad | 97,3% |
| Agentic | 70/88 (79,5%) |
| Code-100 | 71/100 (HumanEval 44/50, MBPP 27/50) |
| Live Server QA | 9/9 |

Packs companion reportados por el autor: `QAT-QWP_4` con −48,8% BF16 KL, 71/92 Core-92, 301,9 tok/s CLI y 424,3–433,0 tok/s especulativo; `QAT-QWP-Mixed` con −62,1% BF16 KL, 83,0% MMLU-Pro-100 y 94,5% EvalPlus HumanEval; drafter `DFlash2-QWP_4` de 401,73 MiB `SHVQ4_G32` con 193,0 tok/s promedio.

## Requisitos de hardware

- VRAM/UMA: el pack ocupa 31,25 GiB (20,35 GiB `model.qwp` + 10,90 GiB tabla PLE). Con `--stream-ngrams` la residencia en Metal baja al bloque del modelo, y con `--no-load-vision` se omite el ViT.
- GPU recomendadas: Apple Silicon M1–M6 con Metal; verificado en M5/M6 (Apple10 NAX), M1 (Apple7), M2 (Apple8, con `MTL_DEBUG_LAYER=1`), M3/M4/M5 Pro (`.gpr96Pro` con 0 B de stack spill). Las mediciones principales se tomaron en M5 Max con 128 GB UMA.
- Cabe en GPU consumer: sí, en Apple Silicon con memoria unificada suficiente (128 GB UMA en las pruebas; el pack requiere al menos ~32 GiB residentes más KV y overhead). No hay datos para GPUs NVIDIA consumer.
- Opciones de despliegue: motor Qwegn (`qwg run`, `qwg serve`) con servidor compatible con OpenAI, Anthropic y Ollama; decodificación especulativa con `--mtp-backend dflash2` y `--dflash-draft-pack`. No se mencionan vLLM, llama.cpp, Ollama nativo ni TGI para este formato QWP1.
- Latencia y throughput: 29 ms TTFT con prefix cache caliente, 195 tok/s decode serial, 304 tok/s especulativo MTP-1, 5.067 tok/s prefill; en M3/M4/M5 Pro se recomienda `--dflash-window 6` y en M5 Max `--mtp-drafts 7`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QWP_4 (este) | 35B totales / 3B activos (MoE) | 1M | 195 tok/s decode, 5.067 tok/s prefill en M5 Max; 71/100 Code-100 | Apache 2.0 | HF, formato QWP1 |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | 1M | No disponible en la información | Apache 2.0 | HF, pesos originales |
| qwegnai/Qwen4-35B-A3B-QAT-QWP_4 | 35B / 3B activos | 1M | 301,9 tok/s CLI, 424,3–433,0 tok/s especulativo, −48,8% BF16 KL | Apache 2.0 | HF, formato QWP1 |
| qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed | 35B / 3B activos | 1M | 83,0% MMLU-Pro-100, 94,5% HumanEval, 199 tok/s greedy | Apache 2.0 | HF, formato QWP1 |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; el pack reporta 36/36 en fidelidad (prob 0,931) y 97,3% en capacidad, pero no hay evaluación de tasas de alucinación en producción.
- Limitaciones de contexto o idioma: la ventana es de 1M tokens, pero el throughput decae con la longitud (138,2 tok/s a 65K frente a 195,1 tok/s base). Los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el pack depende del motor Qwegn (v0.48.0+, verificado en v0.52.1) y de macOS 26.2+ en Apple Silicon; no hay soporte documentado para otras plataformas.
- Caveats de producción: el formato QWP1 es propietario de Qwegn y no es compatible con vLLM, llama.cpp o TGI; la tabla PLE de 10,90 GiB requiere 128 shards o streaming desde NVMe; el modelo base es Qwen4-35B-A3B, por lo que hereda cualquier limitación de ese modelo; el pack tiene 65 descargas y 0 likes, sin validación comunitaria amplia; las mediciones son del autor y en un único chip (M5 Max).

## Enlaces

- Pack en Hugging Face: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QWP_4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio Qwegn: https://github.com/qwegnai/qwegn
- Documentación de cuantización: https://github.com/qwegnai/qwegn/blob/main/docs/quantization.md
- Pack QAT 4-bit: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Pack QAT Mixed: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Drafter DFlash-2: https://huggingface.co/qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4
