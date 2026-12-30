# Xylolabs/Qwen2.5-32B-Instruct-NVFP4

## Resumen

Qwen2.5-32B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 (4 bits) de Qwen2.5-32B-Instruct, publicada por Xylolabs. El modelo base es un transformer decoder-only denso de 32.800 millones de parametros desarrollado por Alibaba Qwen, y esta version reduce el peso en disco de los pesos a 20,67 GB repartidos en 5 shards, manteniendo `embed_tokens`, `lm_head` y las capas de normalizacion en BF16.

La cuantizacion se ha realizado con ModelOpt en el esquema `W4A16_NVFP4` (pesos a 4 bits FP4 con activaciones en 16 bits), pensada para GPU Blackwell con soporte de tensor cores FP4 y para servidores con memoria compartida CPU/GPU como el NVIDIA DGX Spark. El autor reporta una divergencia KL media de 0,03923 frente al modelo BF16 y un acuerdo top-1 del 93,34% sobre ventanas de 512 tokens.

Es relevante ahora porque permite servir un modelo de 32B con contexto de 32K en una GPU de 48 GB —los pesos ocupan 20,7 GB y la cache de un contexto de 32K unos 8,6 GB—, un perfil que con BF16 exigiria bastante mas memoria. El modelo se distribuye con licencia Apache 2.0, igual que el modelo base original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5), cuantizado a NVFP4 |
| Parametros totales | 32,8 B (modelo base Qwen2.5-32B-Instruct) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens (valor configurado en el ejemplo de vLLM; el modelo base soporta contexto nativo de 131.072 tokens segun la documentacion de Qwen2.5, aunque no se indica en la informacion disponible) |
| Tipos de cuantizacion | NVFP4 `W4A16_NVFP4` (pesos FP4, activaciones BF16); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponible (el modelo base Qwen2.5 es multilingue, pero la ficha no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (5 shards, 20,67 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del checkpoint Qwen/Qwen2.5-32B-Instruct (revision `5ede1c97bbab6ce5cda5812749b4c0bdf79b18dd`). La arquitectura subyacente es un transformer decoder-only denso con atencion con GQA y RoPE, la arquitectura estandar de la familia Qwen2.5-Instruct. No se ha modificado la topologia: unicamente se han recuantizado los pesos linealizados a NVFP4 con ModelOpt.

La cuantizacion es de tipo peso-a-4-bits y activacion-a-16-bits (`W4A16_NVFP4`). Las capas de embedding, el `lm_head` y las normalizaciones se mantienen en BF16 para preservar estabilidad numerica. En la actualizacion del 23 de diciembre de 2026 se reemplazaron los cinco shards para que las capas que vLLM fusiona compartan una unica escala, lo que afecta a la reproducibilidad de resultados si se usan ficheros antiguos. No se dispone de informacion sobre el dataset de entrenamiento del modelo base en esta ficha (deberia consultarse la model card original de Qwen).

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla de chat de Qwen2.5.
- Razonamiento y matematicas, heredadas del modelo base Qwen2.5-32B-Instruct (que se entreno con refuerzo sobre tareas de codigo y matematica).
- Generacion de codigo y tareas de programacion.
- Soporte multilingue heredado de Qwen2.5 (idiomas exactos no disponibles en la informacion).
- Compatibilidad con `text-generation-inference` y endpoints compatibles (segun los tags del repo).
- No se reportan capacidades de vision, audio, tool calling ni modo "thinking" en la informacion proporcionada.

## Casos de uso

- Servicio de chat de produccion en una sola GPU de 48 GB: con 20,7 GB de pesos y 8,6 GB de cache para 32K de contexto, cabe holgadamente en una L40S/RTX 6000 Ada o A6000 con margen para buffers de vLLM.
- Asistente de codigo self-hosted: el modelo base Qwen2.5-32B-Instruct es fuerte en generacion de codigo; la version NVFP4 permite servir un 32B a coste de hardware reducido en equipos con GPU Blackwell o DGX Spark.
- Procesado por lotes de documentos largos (hasta 32K tokens) en un unico servidor vLLM con `--max-model-len 32768`, ideal para resumen, extraccion de entidades o clasificacion de contratos.
- Prototipado en DGX Spark: el autor validacion el arranque con `vllm serve ... --quantization modelopt_fp4` en una unica unidad DGX Spark usando `--gpu-memory-utilization 0.8` para compartir memoria con la CPU.
- Despliegue en entornos con requisitos de huella de memoria: frente a BF16 (aprox. 60+ GB de pesos) reduce a un tercio la memoria de pesos, lo que encaja en maquinas con 48 GB.
- Evaluacion comparativa de cuantizacion: el repo incluye metricas de divergencia KL y acuerdo top-1 frente a BF16 sobre WikiText-2 y datos de chat, util para decidir si la perdida de precision es aceptable en una tarea concreta antes de pasar a produccion.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente al modelo BF16 (no hay resultados de MMLU, HumanEval o GSM8K en la informacion disponible):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 20,67 GB | 0,05132 | 0,05074 | 0,01564 | 0,03923 | 93,34% |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 (DGX Spark) | solo pesos | 5,0 | 8,3 |
| BF16 (DGX Spark) | - | 4,6 | 8,3 |

## Requisitos de hardware

- Pesos: 20,7 GB (5 shards safetensors).
- Cache KV estimada para 32K de contexto: 8,6 GB segun el autor.
- VRAM recomendada total: 48 GB (pesos + cache + buffers de vLLM).
- GPU compatibles: NVIDIA DGX Spark (validada por el autor), GPUs Blackwell con soporte FP4 y, en general, cualquier GPU con >= 48 GB si vLLM ejecuta el camino NVFP4. No se confirma soporte en consumer (RTX 4090) en la informacion disponible.
- Backend: vLLM 0.35.0rc1.dev1031 con `--quantization modelopt_fp4`; tambien se menciona compatibilidad con `text-generation-inference` en los tags.
- Comando de referencia: `vllm serve Xylolabs/Qwen2.5-32B-Instruct-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen2.5-32B-Instruct-NVFP4 | 32,8 B | 32K configurado (131K base) | NVFP4 W4A16, 20,67 GB | Apache 2.0 | Objetivo GPU Blackwell / DGX Spark |
| Qwen/Qwen2.5-32B-Instruct (BF16) | 32,8 B | 131K | BF16, ~65 GB | Apache 2.0 | Necesita >=2x A100 80GB o una GPU grande |
| Otras cuantizaciones de Qwen2.5-32B (AWQ, GPTQ, GGUF) | 32,8 B | 32K-131K | INT4/INT8/GGUF | Apache 2.0 | No comparadas en la informacion disponible |

El autor menciona que el repo incluye datos de "accuracy-by-size.csv" con otras cuantizaciones, pero no se reproducen los resultados aqui por no estar en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce perdida respecto a BF16: KL media de 0,03923 y acuerdo top-1 del 93,34% sobre ventanas de 512 tokens; la perplejidad en WikiText-2 sube de 4,6 a 5,0.
- Requiere vLLM con soporte `modelopt_fp4` y GPUs con capacidad FP4; no es portable a runtimes que no implementen NVFP4.
- `embed_tokens`, `lm_head` y layer norms permanecen en BF16, por lo que no se puede reducir aun mas el peso si se usan kernels puramente FP4.
- Se recomienda redescargar los pesos si se tiene una copia anterior al 23-12-2026: los shards previos no comparten escalas entre capas fusionadas en vLLM.
- El modelo base Qwen2.5-32B-Instruct puede alucinar hechos y tiene sesgos heredados del dataset (no se detallan en la informacion disponible).
- Idiomas soportados no documentados en esta ficha; consultar la card de Qwen2.5 para detalles multilingues.
- Licencia Apache 2.0 permite uso comercial; sigue las condiciones de redistribucion del fichero NOTICE.
- El modelo es solo de texto: no soporta vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-32B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-32b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repo de cuantizacion Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` y `accuracy-by-size.csv` en el repositorio de Hugging Face.
