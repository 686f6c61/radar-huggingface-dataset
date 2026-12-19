# Synchopate/Qwen4-35B-A3B-MaxQ-GGUF

## Resumen

Synchopate/Qwen4-35B-A3B-MaxQ-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen4-35B-A3B, un modelo de lenguaje multimodal de tipo Mixture of Experts con 35B parametros en el backbone de texto y 3B parametros activos por token. El autor, Synchopate, publica una linea de ficheros orientada a inferencia en CPU ("CPU-first") que incluye variantes de un solo fichero AllInOne (de 16,23 a 45,74 GiB) y troncos modulares con tablas Engram separadas, ademas de proyectores de vision mmproj.

El modelo base incorpora tablas de lookup Engram de 20,5B parametros y modulos de vision y prediccion multi-token (MTP), sumando 56,8B parametros en los safetensors originales. La propuesta de esta quantizacion es ofrecer un equilibrio entre velocidad, calidad y consumo de RAM en estaciones de trabajo de 16, 24, 32 y 64 GB, con soporte para llama.cpp estandar, Ollama, LM Studio y el runtime propio llama-modchip.

La relevancia actual radica en que 14 de los 16 ficheros GGUF son 100% compatibles con llama.cpp estandar (b12981+), mientras que los 2 restantes usan un tipo de tensor personalizado (VQ3_64) que exige llama-modchip v4.2.0. La licencia Apache 2.0 permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con backbone transformer de 40 capas, tablas Engram de lookup, modulo de vision y Multi-Token Prediction (MTP) |
| Parametros totales | 35B en el backbone de texto; 56,8B en los safetensors originales (incluyendo 20,5B de tablas Engram y vision/MTP) |
| Parametros activos | 3B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el autor mide RAM a 10K y 32K de contexto) |
| Tipos de cuantizacion | Q8-Smart, MaxQ-32GB, MaxQ-16GB, MaxQ-24GB, MXFP4, SignedQ2_0, VQ3_64 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (single-file AllInOne y modular con `--ple`) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts con 35B parametros totales y 3B activos por token, distribuidos en 40 capas de tronco principales. Ademas del backbone de texto, incorpora tablas Engram (lookup tables) que suman 20,5B parametros, un modulo de vision para procesamiento multimodal y un modulo de Multi-Token Prediction (MTP) en el bloque `blk.40` que permite decodificacion especulativa.

La actualizacion oficial del 7 de diciembre de Alibaba introduce pesos MTP revisados en `blk.40` (commit `Qwen/Qwen4-35B-A3B@e45bb9529f2e`) que elevan la aceptacion del borrador especulativo en los tokens 2 y 3, con una mejora reportada del 15-22% en velocidad de decodificacion especulativa. Esta actualizacion deja sin cambios las 40 capas del tronco principal y la calidad de salida. Los ficheros pre-7 de diciembre pueden parchearse in situ con el script `MTP/update_mtp_dec07.py` sin redescargar el modelo completo. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens o tecnicas de alineacion (RLHF/DPO) en la documentacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en el backbone MoE de 35B parametros (3B activos por token).
- Procesamiento multimodal de vision mediante proyectores `mmproj-Qwen4-35B-A3B-{BF16,F16}.gguf`.
- Decodificacion especulativa con Multi-Token Prediction (MTP) en `blk.40`, con tipos de spec `routecrack2` y `draft-mtp`.
- Inferencia en CPU con kernels AVX-512, AVX2 y NEON mediante llama-modchip v4.2.0.
- Aceleracion de LM-head con `SF1Bit` y soporte de `--sparse-relu2` en llama-modchip.
- Cache MoE en RAM de CPU sin GPU (0-GPU CPU-RAM MoE Cache) y pooling de RAM multi-nodo.
- Compatibilidad con llama.cpp estandar (b12981+), Ollama, LM Studio, CUDA, Metal y Vulkan para 14 de los 16 ficheros.
- Soporte de `SealKV` nativo en CPU dentro de llama-modchip.
- No se documenta explicitamente soporte de tool calling, function calling ni agentes multi-paso en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo de 16 GB: el fichero `MaxQ-16GB-AllInOne` (16,23 GiB) permite ejecutar el modelo en Mac mini M4 de 16 GB, portatiles de 16 GB o GPU de 12 GB o superior, con un pico de 13,36-14,31 GiB de RAM a 10K de contexto.
- Servidores de 32 GB con calidad cercana a Q4: `MaxQ-32GB-AllInOne` (25,05 GiB) ofrece 83,00% en MMLU-300 y 6,1797 WT2 PPL en un solo fichero, adecuado para despliegues en maquinas de 32 GB sin necesidad de flag `--ple`.
- Workstations de 64 GB para maxima calidad: `Q8-Smart-AllInOne` (45,74 GiB) alcanza 85,33% en MMLU-300 y 6,0275 WT2 PPL, con un pico de 38,49 GiB de RAM, pensado para entornos donde la precision prima sobre el consumo.
- Procesamiento de imagenes en local: el proyector `mmproj-Qwen4-35B-A3B-{BF16,F16}.gguf` habilita tareas de vision junto con el tronco, util en pipelines de analisis documental o descripcion de imagenes sin salida a la nube.
- Despliegue en Ollama o LM Studio: los tres ficheros AllInOne son drop-in en estas herramientas sin necesidad de configurar `--ple`, lo que simplifica la integracion en flujos de trabajo de desarrolladores que no quieren gestionar shards.
- Aceleracion con llama-modchip en CPU: el runtime propio desbloquea kernels AVX-512/AVX2/NEON, decodificacion especulativa RouteCrack 2.0 y cache MoE en RAM, con velocidades medidas de 17,06 a 31,52 tok/s en Zen 5 para un solo usuario.
- Decodificacion especulativa con MTP: los pesos MTP actualizados del 7 de diciembre permiten usar `--spec-type routecrack2 --spec-draft-n-max 3` o `--spec-type draft-mtp --spec-draft-n-max 3` para acelerar la generacion en un 15-22%.
- Pooling de RAM multi-nodo: en llama-modchip v4.2.0 se puede distribuir el modelo entre varios nodos para servir modelos que no caben en una sola maquina.

## Benchmarks y rendimiento

| Metrica | Q8-Smart-AllInOne | MaxQ-32GB-AllInOne | MaxQ-16GB-AllInOne |
|---|---|---|---|
| WT2 PPL | 6,0275 | 6,1797 | No disponible |
| MMLU-300 | 256/300 (85,33%) | 249/300 (83,00%) | No disponible |
| Blind | 213/250 | No disponible | No disponible |
| Pico RAM (32K contexto) | 38,49 GiB | No disponible | 13,36-14,31 GiB (10K) |
| Tamano en disco | 45,74 GiB | 25,05 GiB | 16,23 GiB |

Velocidad medida por el autor en CPU Zen 5: 17,06 a 31,52 tok/s para un solo usuario. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: pico de 13,36-14,31 GiB de RAM a 10K de contexto para `MaxQ-16GB-AllInOne`; 38,49 GiB a 32K de contexto para `Q8-Smart-AllInOne`. Los hosts recomendados son de 16, 24, 32 y 64 GB.
- GPU recomendadas: no se especifican modelos concretos; el autor indica compatibilidad con CUDA, Metal y Vulkan, y que los ficheros AllInOne funcionan en GPU de 12 GB o superior.
- Cabe en GPU consumer: si, en GPU de 12 GB o superior para los ficheros compactos; los ficheros de 32 y 64 GB requieren RAM de sistema o GPU de mayor capacidad.
- Opciones de despliegue: llama.cpp estandar (b12981+), Ollama, LM Studio, llama-modchip v4.2.0 (v3.3.0+ minimo) para los ficheros VQ3_64 y para aceleracion en CPU, CUDA, Metal y Vulkan.
- Latencia y throughput estimados: 17,06 a 31,52 tok/s en CPU Zen 5 para un solo usuario con llama-modchip; el resto de combinaciones no se documenta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synchopate Qwen4-35B-A3B MaxQ-GGUF | 35B (3B activos), 56,8B con Engram | No disponible | MMLU-300 83-85,33% segun variante | Apache 2.0 | Hugging Face, GGUF |
| Unsloth UD-Q4_K_XL (Qwen4-35B-A3B) | 35B (3B activos) | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF |
| Unsloth UD-IQ2_XXS (Qwen4-35B-A3B) | 35B (3B activos) | No disponible | No disponible | Apache 2.0 | Hugging Face, GGUF |
| Qwen/Qwen4-35B-A3B (original) | 56,8B (35B MoE, 3B activos) | No disponible | No disponible | Apache 2.0 | Hugging Face, safetensors |

El autor compara sus ficheros con las cuantizaciones de Unsloth: `MaxQ-32GB-AllInOne` es 11,36 GB mas pequeno que `UD-Q4_K_XL` con MTP, y `MaxQ-16GB-AllInOne` es 5,57 GB mas pequeno que `UD-IQ2_XXS` sin MTP (7,57 GB con MTP). No se dispone de datos de rendimiento de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros `MaxQ-24GB` y `engram-VQ3_64` usan el tipo de tensor personalizado `GGML_TYPE_VQ3_64 = 45` y requieren llama-modchip v4.2.0; no funcionan en llama.cpp estandar, Ollama ni LM Studio.
- Los troncos modulares con `--ple` requieren pasar el fichero Engram mediante `--ple <engram>` en `llama-server` o `llama-cli`; no funcionan con `ollama run` ni LM Studio.
- Las variantes compactas de 16 GB sacrifican calidad frente a `Q8-Smart` (mayor KLD de cuantizacion), segun indica el autor.
- `AllInOne-16GB` (16,23 GiB) requiere 24 GB de RAM en el host, a pesar de su nombre.
- El contexto mas alto escala el consumo de RAM por la cache KV; los picos medidos solo cubren 10K y 32K.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni limitaciones de contexto del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el runtime llama-modchip tambien es Apache 2.0 y los ficheros VQ3_64 dependen de el.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama-modchip: https://github.com/synchopate/llama-modchip
- Release llama-modchip v4.2.0: https://github.com/synchopate/llama-modchip/releases/tag/v4.2.0
- Script de actualizacion MTP: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF/resolve/main/MTP/update_mtp_dec07.py
