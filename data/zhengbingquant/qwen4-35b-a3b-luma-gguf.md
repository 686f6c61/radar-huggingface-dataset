# zhengbingquant/Qwen4-35B-A3B-Luma-GGUF

## Resumen

Qwen4-35B-A3B-Luma-GGUF es una cuantizacion GGUF de precision mixta "quirurgica" del modelo Qwen4-35B-A3B (arquitectura `qwen4exp`), publicada por el usuario zhengbingquant. No es un modelo entrenado desde cero, sino una conversion optimizada del BF16 original de Qwen, calibrada con importance matrix (imatrix) y con asignacion de precision por tensor, pensada para ejecutar un modelo MoE de 35.9B parametros nucleo (8 activos) mas una tabla Engram de 20.5B parametros en GPUs de consumo de solo 6 GB de VRAM combinadas con 30-32 GB de RAM.

El objetivo declarado es preservar la fidelidad del modelo original en tareas de codigo y razonamiento local, manteniendo en BF16/F32 las matrices de control pequenas (gates de decaimiento recurrente, proyecciones KV de Qwen Sparse Attention, indexer disperso, cabeza MTP y Hyper-Connections) y aplicando Q8_0 al backbone denso, Q6_K a embeddings y expertos seleccionados, y Q5_K/Q6_K al resto de expertos MoE. La tabla Engram se empaqueta como tercer shard en Q8_0 y se carga via mmap perezoso desde NVMe, sin ocupar VRAM.

El resultado son tres shards GGUF con un total de 56.38B parametros a 6.67 bits por peso (46.97 GB en disco), con licencia Apache-2.0 heredada del modelo base. Es relevante para quien quiera desplegar un modelo de razonamiento y codigo de escala 35B-A3B en hardware modesto sin renunciar a la precision del logit final ni a la estabilidad del enrutamiento MoE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 30 capas Gated DeltaNet (linear attention) + 10 capas Qwen Sparse Attention (QSA), 41 bloques, MoE con 256 expertos enrutados (8 activos + 1 compartido), 4-stream Hyper-Connections, cabeza MTP especulativa integrada (blk.40), tabla Engram por capa |
| Parametros totales | 56.38B (35.90B nucleo + 20.48B Engram) |
| Parametros activos | 8 expertos enrutados + 1 compartido por token (no se especifica el total activo exacto) |
| Longitud de contexto | No disponible en la informacion proporcionada (el KV cache documentado usa 32K tokens) |
| Tipos de cuantizacion | Receta mixta Luma-Q4_K_XL: F32 (336 tensores de control), BF16 (81 tensores), Q8_0 (backbone denso, LM head, tabla Engram), Q6_K (embeddings, expertos en capas profundas/outlier), Q5_K/Q6_K (resto de expertos MoE); media de 6.67 bpw |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF dividido en 3 shards (llama.cpp b13023, commit 7258196bf) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura hibrida de 41 bloques que combina 30 capas de atencion lineal Gated DeltaNet con 10 capas de Qwen Sparse Attention (QSA), cada una con 2 cabezas KV, lo que reduce el KV cache por token 3.2 veces respecto a Qwen3.8-27B. Incorpora 4-stream Hyper-Connections, una capa MTP integrada para decodificacion especulativa y una tabla Engram por capa de 20.5B parametros (lookup `per_layer_token_embd.weight`, 128 x 160,003,584). El bloque MoE contiene 256 expertos enrutados con 8 activos mas uno compartido.

Esta publicacion no entrena el modelo: parte del GGUF BF16 de Qwen y aplica una receta de cuantizacion de 150 reglas (`recipes/luma_q4_k_xl_v2.txt`) calibrada con `imatrix_unsloth.gguf_file`. La innovacion tecnica esta en la asignacion por tensor: los 81 tensores de control recurrentes/atencion/indexer/MTP/HC (151.0 MiB en BF16) se mantienen sin perdida para evitar deriva recurrente y colapso de enrutamiento; los 336 tensores de routers, convoluciones 1D y normas van en F32 (44.4 MiB). El autor no documenta datos de entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) mas alla de la atribucion a Qwen.

## Capacidades

- Generacion de texto y razonamiento multi-paso, orientado por el autor a codigo y tareas de razonamiento local.
- Decodificacion especulativa nativa mediante la cabeza MTP integrada (blk.40), que acelera la generacion.
- Eficiencia de contexto largo gracias a las capas de atencion lineal DeltaNet y al KV cache reducido de QSA.
- Capacidades multilingues: ingles, chino y otros idiomas (etiqueta `multilingual`).
- Tabla Engram de 20.5B parametros que actua como memoria de lookup por capa, cargada bajo demanda via mmap.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles en este modelo (pipeline text-generation).
- Modo thinking explicito: no documentado en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local: el modelo esta calibrado y evaluado con una suite ejecutable de 20 tareas de codigo (17/20 resueltas), lo que lo hace adecuado para autocompletado, refactorizacion y generacion de tests en un portatil con GPU de 6 GB.
- Razonamiento sobre repositorios con contexto largo: las 30 capas DeltaNet y el KV cache reducido de QSA permiten mantener conversaciones o analisis de codigo extensos dentro de los 32K tokens documentados en el KV cache.
- Despliegue en estaciones de trabajo modestas: con 6 GB de VRAM y 30-32 GB de RAM se obtienen 46.5 tok/s de decodificacion y 362.6 tok/s de prefill, suficiente para asistentes interactivos.
- Procesamiento por lotes en CPU+GPU hibrido: el cache dinamico de expertos MoE (`--moe-cache-mib 1344 --moe-cache-cpu-share 0.95`) permite ejecutar tareas de generacion por lotes sin swap.
- Evaluacion de fidelidad de cuantizaciones: la receta reproducible y los checksums SHA-256 lo convierten en referencia para comparar KLD frente a BF16 en arquitecturas MoE hibridas.
- Sustitucion de APIs en entornos con requisitos de privacidad: al ejecutarse integramente en local con licencia Apache-2.0, permite procesar codigo propietario sin enviar datos a terceros.
- Investigacion sobre atencion lineal y MoE: util para estudiar el comportamiento de DeltaNet, QSA y enrutamiento de 256 expertos bajo cuantizacion agresiva.

## Benchmarks y rendimiento

| Metrica | Luma-Q4_K_XL | Q4_K_M-imatrix (referencia) | BF16 original |
|---|---|---|---|
| Mean KLD vs BF16 | 0.04000 | 0.09039 | 0 (referencia) |
| Reduccion de KLD | 55.7% | — | — |
| Suite de codigo (20 tareas) | 17/20 (85.0%) | No disponible | No disponible |
| WikiText-2 PPL (held-out) | 7.8673 | No disponible | 7.8689 |
| RMSE tabla Engram | 0.0053 (Q8_0) | 14.3x mayor con IQ4_NL | — |
| Decodificacion (RTX 4050 6 GB) | 46.5 tok/s | No disponible | No disponible |
| Prefill (RTX 4050 6 GB) | 362.6 tok/s | No disponible | No disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~2.8 GiB para los 41 bloques no-expertos + ~374 MiB para KV cache q8_0 de 32K + cache GPU de expertos MoE de 1344 MiB; en total cabe en 6 GB.
- RAM: 30-32 GB recomendados; la tabla Engram se mapea de forma perezosa desde NVMe (solo 4-8 KB por token con `--lazy-mode auto`), sin VRAM y con RAM activa despreciable.
- Almacenamiento: 46.97 GB (43.74 GiB) para los tres shards GGUF.
- GPU verificada: RTX 4050 Laptop 6 GB (46.5 tok/s decode, 362.6 tok/s prefill, 0 MiB swap). GPUs mayores (RTX 4090, A100, H100) no estan documentadas pero deberian escalar el cache de expertos en VRAM.
- Cabe en GPU de consumo: si, en GPUs de 6 GB o mas con el reparto CPU/GPU documentado.
- Opciones de despliegue: llama.cpp b13023 o superior (`llama-server`, `llama-cli`); no se documenta soporte para vLLM, TGI u Ollama.
- Flags clave: `--moe-cache-mib 1344 --moe-cache-cpu-share 0.95 --lazy-mode auto`; pasar el shard `00001-of-00003` como entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Luma (este) | 56.38B totales (35.90B nucleo + 20.48B Engram), 8 activos | No disponible (KV cache 32K) | Apache-2.0 | GGUF 3 shards | Cuantizacion mixta calibrada, KLD 0.04000 |
| Qwen/Qwen4-35B-A3B (BF16) | 56.38B totales | No disponible | Apache-2.0 | BF16 | Modelo base de referencia, PPL 7.8689 |
| unsloth/Qwen4-35B-A3B-GGUF | 56.38B totales | No disponible | Apache-2.0 | GGUF | Conversion BF16 y fuente del imatrix de calibracion |
| Qwen3.8-27B-Luma-GGUF | 27B (aproximado) | No disponible | No disponible | GGUF | Repo hermano del mismo autor; KV cache 3.2x mayor por token que Qwen4 |

No se dispone de datos de benchmarks comparativos frente a otras familias (Llama, DeepSeek) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado: aunque el KLD es bajo (0.04000), no es identico al BF16; tareas sensibles a precision numerica pueden degradarse.
- La tabla Engram requiere almacenamiento NVMe rapido; en discos lentos el mmap perezoso puede introducir latencia impredecible.
- El modelo base es experimental (`qwen4exp`); su comportamiento y estabilidad pueden cambiar en versiones posteriores.
- Riesgo de alucinacion no cuantificado en la informacion disponible; aplican los sesgos del modelo base Qwen, no documentados aqui.
- Idiomas: soporte principal en ingles y chino; el rendimiento en castellano no esta verificado.
- Licencia Apache-2.0 permite uso comercial, pero se debe mantener la atribucion a Qwen y a unsloth segun la model card.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de los checksums ni de los benchmarks del autor.
- No se documenta soporte para vLLM, TGI u Ollama; el despliegue esta atado a llama.cpp b13023 o superior.
- La suite de codigo de 20 tareas es propia del autor; no es un benchmark estandar y no es directamente comparable con HumanEval o SWE-bench.

## Enlaces

- Hugging Face: https://huggingface.co/zhengbingquant/Qwen4-35B-A3B-Luma-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversion BF16 y fuente del imatrix: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Estudio Qwen4-35B-A3B: https://github.com/zhengbingquant/local-desktop-assistant/blob/main/docs/qwen4-study.md
- Repositorio Luma Harness: https://github.com/zhengbingquant/local-desktop-assistant
- Repo hermano Qwen3.8-27B: https://huggingface.co/zhengbingquant/Qwen3.8-27B-Luma-GGUF
