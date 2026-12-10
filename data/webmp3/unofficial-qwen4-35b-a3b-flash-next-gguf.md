# webmp3/Unofficial-Qwen4-35B-A3B-Flash-Next-GGUF

## Resumen

Unofficial-Qwen4-35B-A3B-Flash-Next es una edicion hibrida de la comunidad, publicada por el usuario webmp3, sobre el modelo base Qwen/Qwen4-35B-A3B. No es un lanzamiento oficial del equipo Qwen: se trata de un derivado que injerta en la arquitectura qwen4exp una tabla de busqueda N-gram de 320 millones de filas (base de 20 millones) procedente de Qwen/Qwen3.8-Flash-Next, el doble de grande que la tabla nativa de 10 millones de filas del modelo original. El objetivo declarado es mantener el presupuesto de aproximadamente 3.000 millones de parametros activos por token mientras se iguala la perplejidad del baseline oficial Qwen4-35B-A3B-UD-Q4_K_XL.

El modelo se distribuye exclusivamente en formato GGUF, con una cuantizacion mixta Q4_K_XL de tipo Unsloth Dynamic, y requiere descargar dos shards que deben usarse conjuntamente. El primero contiene el tronco MoE de 40 capas y el segundo aloja unicamente la tabla N-gram por capa (per_layer_token_embd.weight), de 23,04 GB en IQ4_NL. La relevancia actual reside en que demuestra una via poco habitual para ampliar memoria lexica (bigramas y trigramas hasheados) sin incrementar el coste de computo activo por token, algo interesante para despliegues en hardware de gama alta de consumo.

La ficha se basa exclusivamente en la model card y los metadatos publicados en Hugging Face; muchos datos tecnicos (composicion del dataset, numero de tokens de entrenamiento, benchmarks estandar) no estan disponibles y se indican como tal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Per-Layer N-Gram Embeddings (PLE) y hyper-connections (arquitectura qwen4exp) |
| Parametros totales | 76.856.428.416 (dato safetensors del modelo base) |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_XL (mixta Unsloth Dynamic: Q5_K, Q4_K, Q6_K, Q8_0, IQ4_NL, F32/BF16) e IQ4_NL para la tabla N-gram |
| Idiomas soportados | en, de, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (dos shards + mmproj-F16.gguf para vision) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura qwen4exp, un transformer con mezcla de expertos (MoE) de 40 capas que incorpora Per-Layer N-Gram Embeddings (PLE): una memoria lexica de bigramas y trigramas hasheados que se inyecta directamente en la capa 1 mediante per_layer_token_embd.weight, sin coste adicional de computo activo por token. La modificacion principal consiste en sustituir la tabla nativa de 10 millones de bases (160.000.768 filas, 11,52 GB en IQ4_NL) por la tabla de 320 millones de filas (base de 20 millones, 320.001.536 filas, 23,04 GB) procedente de Qwen/Qwen3.8-Flash-Next, con 160 dimensiones por cabeza y 2560 dimensiones totales.

La tabla se proyecto por cabeza (16 x 160 a 128) para encajar en la interfaz PLE de 128 dimensiones de Qwen4, con inicializacion mediante calibracion Ridge + SVD y refinamiento conjunto end-to-end (w_svd, blk.1.ple_*, hyper-connections, expertos compartidos en las 40 capas y capas de atencion completa). El entrenamiento se realizo con destilacion KL + CE sobre Modal H200, incluyendo cuantizacion consciente con straight-through IQ4_NL. El tokenizer fija tokenizer.ggml.pre = "qwen35" para que llama.cpp (b12973+) cargue ambos shards sin necesidad de --override-kv. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset.

## Capacidades

- Generacion de texto conversacional en ingles, aleman y chino.
- Razonamiento y respuesta multi-turno heredados del modelo base Qwen4-35B-A3B.
- Entrada de imagen y video mediante el proyector de vision mmproj-F16.gguf (sin cambios respecto al upstream).
- Memoria lexica ampliada por N-gram: la tabla de 320 millones de filas aporta cobertura de bigramas y trigramas hasheados sin incrementar los parametros activos.
- Compatibilidad con llama.cpp moderno (b12973+) en builds Vulkan, CUDA y CPU.
- Soporte de carga por shards con lazy mode para la tabla N-gram desde disco o RAM.
- Tool calling y function calling: no confirmado en la informacion disponible.
- Modo de razonamiento explicito (thinking mode): no confirmado en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas en la informacion disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con GPU de 32 o 48 GB: el modelo cabe en VRAM (22,74 GiB de pesos) con unos 9,3 GiB de margen para cache KV, lo que permite servir conversaciones de contexto largo en local sin depender de la nube.
- Inferencia en hardware unificado de 64 GB (Strix Halo, Apple Silicon): la tabla N-gram puede mantenerse en RAM del sistema o transmitirse desde NVMe con --lazy-mode auto, habilitando ejecucion en equipos compactos de sobremesa.
- Procesamiento de documentos en aleman e ingles: la tabla N-gram ampliada mejora la perplejidad en DE/EN (1,8345 frente a 1,8484 del baseline), lo que resulta util en tareas de modelado de lenguaje y generacion sobre corpus bilingues.
- Analisis de imagenes y video: gracias al proyector mmproj-F16.gguf se puede usar en pipelines de descripcion de contenido visual o extraccion de informacion, manteniendo el mismo comportamiento que el modelo base.
- Prototipado de asistentes conversacionales multilingues (en, de, zh): el modelo mantiene el presupuesto de ~3B activos, lo que reduce el coste de computo por token frente a un modelo denso de 76B.
- Experimentacion en investigacion sobre arquitecturas hibridas N-gram + MoE: sirve como referencia reproducible para estudiar el efecto de ampliar la tabla PLE sin tocar los parametros activos.
- Evaluacion comparativa de cuantizaciones GGUF: la mezcla Q4_K_XL y la separacion en dos shards permiten medir el impacto de IQ4_NL en la tabla N-gram frente a otras configuraciones.

## Benchmarks y rendimiento

Los unicos datos publicados son mediciones de perplejidad con llama-perplexity (b13032 CUDA, held-out DE/EN, c=512, 12 chunks):

| Variante | Shard 1 | Shard 2 | Perplejidad DE/EN |
|---|---:|---:|---|
| Qwen4-35B-A3B-UD-Q4_K_XL (referencia) | 24,72 GB | 11,52 GB | 1,8484 +/- 0,05304 |
| Local Adapter v1 (SVD-128 + Ridge, sin destilar) | 24,72 GB | 23,04 GB | 2,3352 +/- 0,07915 |
| Local Adapter v2 (destilado, segun model card) | 24,72 GB | 23,04 GB | 1,8345 +/- 0,04700 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 22,74 GiB para los pesos en GPU con -ngl 99; el resto (tabla N-gram de 23,04 GB y token embedding de 0,29 GB) puede residir en SSD o RAM del sistema.
- GPU de 32 o 48 GB (A100 40/80 GB, RTX A6000, L40S, H100): encaje completo en VRAM con ~9,3 GiB libres para cache KV (algo menos, ~8,4 GiB, con mmproj).
- GPU de 24 GB (RTX 3090, RTX 4090): solo quedan ~1,26 GiB libres; requiere contexto corto y --no-mmproj-offload, o descargar entre 4 y 8 capas MoE a RAM con --n-cpu-moe 4 a 8.
- GPU de 16 GB: requiere offloading parcial de capas MoE a CPU mediante --n-cpu-moe N (no probado en tarjetas de 16 GB segun el autor).
- Memoria unificada de 64 GB (Strix Halo, Apple Silicon): opcion valida manteniendo la tabla N-gram en RAM o en NVMe.
- Despliegue: llama.cpp b12973+ (builds CUDA, Vulkan y CPU); no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Almacenamiento: ambos shards suman 47,76 GB; se recomienda NVMe rapido para el lazy mode de la tabla N-gram.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Perplejidad DE/EN | Licencia | Formato |
|---|---|---|---|---|---|---|
| Unofficial-Qwen4-35B-A3B-Flash-Next (este) | 76,86B | ~3B | no disponible | 1,8345 | apache-2.0 | GGUF |
| Qwen4-35B-A3B (oficial, UD-Q4_K_XL) | 76,86B | ~3B | no disponible | 1,8484 | apache-2.0 | GGUF |
| Unofficial-Qwen4-25B-A3B (webmp3) | no disponible | ~3B | no disponible | no disponible | apache-2.0 | GGUF |
| Unofficial-Qwen4-19B-A3B (webmp3) | no disponible | ~3B | no disponible | no disponible | apache-2.0 | GGUF |

Las ediciones compactas 25B y 19B del mismo autor se citan como hermanas en la model card, pero no se aportan sus especificaciones completas.

## Limitaciones y advertencias

- Modelo no oficial: no cuenta con el respaldo del equipo Qwen ni garantias de soporte o actualizaciones.
- La tabla N-gram de 23,04 GB no es intercambiable con los shards de 11,52 GB del upstream ni con borradores locales v1/v2; mezclar archivos produce resultados incorrectos.
- Es obligatorio descargar ambos shards del mismo repositorio; usar solo el primero degrada el modelo.
- Idiomas limitados a en, de, zh; no se declara soporte de espanol.
- La perplejidad se midio solo en DE/EN con c=512 y 12 chunks; no hay evidencia de rendimiento en otras tareas.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- En GPUs de 24 GB el modelo queda practicamente sin margen para cache KV, lo que limita el contexto efectivo.
- El lazy mode depende de la velocidad del SSD; con NVMe lento puede aumentar la latencia de forma notable.
- La licencia apache-2.0 permite uso comercial, pero el caracter no oficial y la ausencia de benchmarks estandar desaconsejan su uso en produccion sin evaluacion propia.
- El soporte de tool calling y agentes no esta confirmado, por lo que no deberia asumirse en pipelines automatizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/webmp3/Unofficial-Qwen4-35B-A3B-Flash-Next-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fuente de la tabla N-gram: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Edicion compacta 25B: https://huggingface.co/webmp3/Unofficial-Qwen4-25B-A3B-GGUF
- Edicion compacta 19B: https://huggingface.co/webmp3/Unofficial-Qwen4-19B-A3B-GGUF
