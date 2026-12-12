# qwegnai/Qwen4-35B-A3B-QWP_4

## Resumen

Qwen4-35B-A3B-QWP_4 es un empaquetado nativo en formato QWP1 del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario qwegnai para su motor de inferencia Qwegn (v0.48.0+, verificado en v0.52.1) sobre Apple Silicon. El modelo base es un transformer híbrido MoE de 40 capas que combina 30 capas Gated DeltaNet con output gating sigmoide y 10 capas QSA con Key-Pool comprimido, 256 expertos enrutados con 8+1 activos, Hyper-Connections de 4 ramas con hc_lowrank=256, MTP-1 nativo, un ViT Qwen4 y una ventana de contexto máxima de 1M tokens.

Este pack concreto aplica cuantización uniforme HQ4_G64 a 583 planos (incluyendo 82 stacks 3D expert_hq4) y mantiene 752 tensores en BF16 (normas, embeddings, routers y visión), lo que da 1.335 tensores en 20,35 GiB dentro de model.qwp. A ello se suma una tabla PLE QNGRAM v3 VQ2_G32 de 10,90 GiB, para un total de 31,25 GiB. El objetivo es ejecutar el modelo de forma nativa en Apple Silicon (M1–M6) sin dependencias de runtime en Python o C.

La relevancia actual del pack reside en que demuestra la viabilidad de servir un MoE de 35B con contexto de 1M en hardware de consumo de Apple, con throughput medido de 5.067,6 tok/s en prefill y 195,1 tok/s en decode serial sobre un M5 Max de 128 GB. La licencia Apache 2.0 del modelo base se mantiene en este derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 30 capas Gated DeltaNet (sigmoid output gating) + 10 capas QSA (compressed Key-Pool), Hyper-Connections de 4 ramas (hc_lowrank=256), MTP-1 nativo, ViT Qwen4 |
| Parametros totales | 35B (aproximado, segun nomenclatura; no se detalla el recuento exacto en la informacion disponible) |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B; 8+1 expertos activos de 256 enrutados) |
| Longitud de contexto | 1.048.576 tokens (1M) maximo; QSA se activa por encima de 2.048 tokens |
| Tipos de cuantizacion | HQ4_G64 uniforme (4 bits, grupo 64) + BF16 para normas/embeddings/routers/vision + PLE VQ2_G32; KV cache en q4 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | QWP1 (model.qwp + assets/ngram.bin); libreria qwegn |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE híbrido de 40 capas que intercala 30 capas Gated DeltaNet (una variante de atención lineal con compuerta sigmoide en la salida) con 10 capas QSA (Query-Sparse Attention con Key-Pool comprimido). El enrutamiento usa 256 expertos con 8+1 activos por token, y las Hyper-Connections de 4 ramas con hc_lowrank=256 conectan las salidas entre capas. Incluye MTP-1 (multi-token prediction) nativo para decodificación especulativa y un ViT Qwen4 para entrada de imagen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base. La innovacion tecnica destacable del pack es la cuantizacion HQ4_G64 con 82 stacks 3D para los expertos y la tabla PLE QNGRAM v3 VQ2_G32 (160.003.584 filas × 128, 72 B/fila, 128 shards en ple_layer_ids=[2], router order 4, 16 heads), que sustituye parte del cómputo de embeddings por una tabla de n-gramas consultable. El motor Qwegn implementa kernels Metal 3.2 simdgroup-matrix sin spill en M1–M4 y Metal 4 NAX cooperative-tensor prefill en M5+.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento (reasoning) con modo thinking activable; el pack reporta 97,3% en pruebas de capacidad.
- Generacion de codigo: 71/100 en Code-100 (44/50 HumanEval, 27/50 MBPP) segun mediciones del autor.
- Vision: pipeline image-text-to-text con ViT Qwen4; soporta consultas sobre imagenes via --load-vision.
- Tool calling y function calling: el servidor local expone APIs compatibles con OpenAI, Anthropic y Ollama (291/291 pruebas de conformidad de API superadas).
- Razonamiento agentico multi-paso: 70/88 (79,5%) en pruebas agenticas del autor.
- Decodificacion especulativa: MTP-1 nativo y drafter lossless DFlash-2 opcional (193,0 tok/s medios, 223,4 tok/s en matematicas).
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores con Mac: el modelo se sirve via qwg serve con API compatible OpenAI y contexto de 64K–1M, permitiendo autocompletado, refactorizacion y explicacion de codigo sin salir del equipo.
- Analisis de documentos largos: con 1M tokens de contexto y QSA activo por encima de 2.048 tokens, se pueden procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada.
- Atencion al cliente automatizada: conversaciones multi-turno con cache de prefijo caliente (TTFT de 29 ms), adecuado para chat de soporte con baja latencia en M5 Max.
- Procesamiento de imagenes y documentos escaneados: el ViT Qwen4 permite extraer informacion de capturas, diagramas o formularios en flujos de digitalizacion.
- Agentes autonomos locales: el soporte de tool calling y el 79,5% en pruebas agenticas permiten orquestar tareas multi-paso (busqueda, edicion de ficheros, ejecucion de comandos) en un entorno controlado.
- Prototipado e investigacion en Apple Silicon: el pack permite evaluar un MoE de 35B con contexto de 1M sin GPU dedicada, usando memoria unificada de 48–128 GB.
- Generacion de codigo en produccion con batching: 321,3 tok/s con B=4 y 638,7 tok/s con B=8 en decode sumado, util para servicios internos de generacion.

## Benchmarks y rendimiento

Mediciones del autor sobre Apple M5 Max (128 GB UMA, macOS 26.2+, --kv-mode q4 --temperature 0):

| Metrica | Resultado |
|---|---|
| Prefill (prompt 10,4K) | 5.067,6 tok/s mediana (5.030,9–5.188,7); 5.136 @4K, 4.988 @8K, 4.934 @16K, 4.832 @32K, 4.641 @65K |
| Decode serial/HTTP (q4 KV, reasoning off) | 195,1 tok/s mediana (190,0–201,8); 189,6 @4K, 200,2 @16K, 180,6 @32K, 138,2 @65K |
| Decode especulativo NextN MTP-1 | 304,3 tok/s (7,38 tok/step, ratio 1,71×) |
| Decode especulativo DFlash-2 lossless | 193,0 tok/s (223,4 en matematicas, tau=2,68) |
| Cache de prefijo caliente | TTFT 29 ms (67,5× vs 1.958 ms en frio); 98 ms siguiente turno (20,3×) |
| Batching decode | 321,3 tok/s (B=4), 638,7 tok/s (B=8) |
| Conformidad API | 291/291 (100%): chat 97/97, responses 94/94, messages 90/90 |
| Fidelidad | 36/36 (100%), prob 0,931 |
| Capacidad | 97,3% |
| Agentico | 70/88 (79,5%) |
| Code-100 | 71/100 (44/50 HumanEval, 27/50 MBPP) |
| Live Server QA | 9/9 |

No se han publicado resultados de benchmarks estandar (MMLU, GSM8K, etc.) en la informacion disponible; los datos anteriores son mediciones internas del autor.

## Requisitos de hardware

- VRAM/memoria unificada: 48+ GB recomendados para residencia completa en GPU (31,25 GiB de modelo + tabla PLE + KV cache q4); 32+ GB con --stream-ngrams --no-load-vision.
- GPU: exclusivamente Apple Silicon M1–M6. M5+ (Apple10) habilita Metal 4 NAX cooperative-tensor prefill; M1–M4 usan kernels Metal 3.2 simdgroup-matrix sin spill.
- Cabe en hardware de consumo Apple: si, en equipos con 48 GB o mas de memoria unificada (M5 Max 128 GB verificado; M1–M6 cubiertos en v0.52.1).
- No soporta GPU NVIDIA ni CUDA: el motor Qwegn es nativo para Apple Silicon y no tiene dependencias de Python o C en runtime.
- Despliegue: motor Qwegn (qwg pull, qwg run, qwg serve) con API compatible OpenAI, Anthropic y Ollama; opcionalmente con drafter DFlash-2 para decodificacion especulativa lossless.
- Latencia y throughput: 5.067,6 tok/s prefill, 195,1 tok/s decode serial, 304,3 tok/s con MTP-1, TTFT caliente de 29 ms en M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-QWP_4 (este pack) | 35B totales / 3B activos | 1M | HQ4_G64 + BF16 + VQ2_G32 | Apache 2.0 | Apple Silicon (Qwegn) |
| Qwen4-35B-A3B-QAT-QWP_4 | 35B totales / 3B activos | 1M | 4-bit QAT (mayor fidelidad, -48,8% KL vs BF16) | Apache 2.0 | Apple Silicon (Qwegn) |
| Qwen4-35B-A3B-QAT-QWP-Mixed | 35B totales / 3B activos | 1M | Mixta QAT (-62,1% KL, 83,0% MMLU-Pro-100) | Apache 2.0 | Apple Silicon (Qwegn) |
| Qwen4-35B-A3B (base BF16) | 35B totales / 3B activos | 1M | BF16 | Apache 2.0 | Multiples (no detallado) |

Los packs QAT del mismo autor ofrecen mayor fidelidad respecto al BF16 a cambio de un formato distinto; este pack HQ4_G64 prioriza el tamano y la velocidad de decode sin QAT. No se dispone de comparacion con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con el motor Qwegn v0.48.0+; no es compatible con llama.cpp, vLLM, TGI, Ollama nativo ni GPUs NVIDIA.
- La cuantizacion HQ4_G64 sin QAT puede degradar la calidad frente al BF16 original; los packs QAT del mismo autor reportan menor divergencia KL.
- El pack ocupa 31,25 GiB y requiere 48+ GB de memoria unificada para residencia completa; en equipos de 32 GB hay que usar --stream-ngrams y --no-load-vision, con impacto en latencia.
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplican las limitaciones habituales de un modelo de 35B.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas soportados: no disponible; no se puede confirmar cobertura multilingue.
- El modelo base es Qwen4-35B-A3B, con licencia Apache 2.0, que permite uso comercial; verificar los terminos del modelo base en su repositorio.
- Las metricas de rendimiento son mediciones del autor en un M5 Max de 128 GB; el rendimiento en M1–M4 sera inferior y no se publican cifras por chip.
- El tag apple-silicon, metal-4 y la dependencia de macOS 26.2+ limitan el despliegue a versiones recientes del sistema.

## Enlaces

- Hugging Face del pack: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QWP_4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del motor Qwegn: https://github.com/qwegnai/qwegn
- Documentacion de cuantizacion Qwegn: https://github.com/qwegnai/qwegn/blob/main/docs/quantization.md
- Pack QAT 4-bit: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP_4
- Pack QAT mixto: https://huggingface.co/qwegnai/Qwen4-35B-A3B-QAT-QWP-Mixed
- Drafter DFlash-2: https://huggingface.co/qwegnai/Qwen4-35B-A3B-DFlash2-QWP_4
