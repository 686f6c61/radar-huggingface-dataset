# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4 es una cuantizacion weight-only en NVFP4 (W4A16_NVFP4) del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs. El modelo base es un transformer hibrido de NVIDIA con arquitectura Nemotron-H, diseno MoE (30B parametros totales, 3B activos por token) y capas Mamba-2 combinadas con atencion. Esta version reduce el peso de 63,157 GB en BF16 a 19,326 GB repartidos en 5 shards, manteniendo los expertos MoE enrutados y compartidos y la mayoria de proyecciones Mamba-2 en FP4 con grupo de 16, mientras que atencion, routers, embeddings, normas y `lm_head` permanecen en BF16/FP32.

La relevancia practica es directa: permite servir un modelo MoE de 30B en una sola GPU NVIDIA H200 con vLLM 0.35.0 y `--quantization modelopt`, con una perdida de calidad medida muy baja frente al BF16 de referencia (KL media de 0,0257 y 93,20 % de acuerdo top-1 en los conjuntos evaluados). Es una opcion util para despliegues de inferencia de texto en produccion donde el ahorro de memoria y el rendimiento en hardware Blackwell/Hopper son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron-H (transformer hibrido con MoE y capas Mamba-2; `nemotron_h` en transformers) |
| Parametros totales | 30B (segun nombre del modelo base; recuento no verificado en esta ficha) |
| Parametros activos | 3B (A3B, segun nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16_NVFP4) con grupo de 16; formato ModelOpt safetensors |
| Idiomas soportados | no disponible |
| Licencia | nvidia-nemotron-open-model-license (otra) |
| Formato de pesos | safetensors (ModelOpt), 5 shards, 19,326 GB |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura Nemotron-H, que combina capas de atencion con capas Mamba-2 (SSM) y un bloque MoE con expertos enrutados y compartidos. En esta cuantizacion, los expertos MoE y la mayoria de proyecciones Mamba-2 se almacenan en FP4 con grupo de 16, mientras que las capas de atencion, los routers, los embeddings, las normas y la cabeza de salida (`lm_head`) se mantienen en BF16/FP32 para preservar la precision en los componentes mas sensibles. Los pesos se generan con ModelOpt en formato safetensors y requieren `--trust-remote-code` y `--quantization modelopt` en vLLM.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO. La model card de esta cuantizacion no detalla el proceso de entrenamiento del modelo original; solo documenta el procedimiento de cuantizacion y las metricas de fidelidad frente al BF16.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Nemotron-3 Nano, no verificadas en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat en produccion con vLLM: el modelo se sirve con `vllm serve ... --quantization modelopt --trust-remote-code --max-num-seqs 64` en una sola H200, lo que permite atender conversaciones concurrentes con un modelo MoE de 30B en 19,3 GB de pesos.
- Despliegue con restricciones de memoria en GPU Hopper/Blackwell: la cuantizacion NVFP4 reduce el peso a menos de un tercio del BF16, facilitando alojar el modelo en una unica GPU de 80 GB junto con la cache KV.
- Evaluacion de calidad de cuantizacion: los ficheros BENCHMARKS.md y accuracy-by-size.csv permiten comparar la fidelidad de NVFP4 frente a GGUF Q4_K_M y BF16 en WikiText-2, chat y texto reservado.
- Integracion en pipelines de generacion de texto existentes: al usar `transformers` y safetensors con `custom_code`, puede cargarse en entornos que ya soportan ModelOpt y vLLM 0.35.0.
- Experimentacion con arquitecturas hibridas Mamba-2 + atencion: util para investigadores que quieran medir el comportamiento de un MoE hibrido cuantizado en FP4 frente a variantes BF16.
- Despliegue en entornos con requisitos de licencia empresarial: la licencia NVIDIA Nemotron Open Model License permite su uso bajo los terminos del acuerdo de NVIDIA, adecuado para organizaciones que ya operan con modelos NVIDIA.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a la referencia BF16 en PyTorch, medidas en una NVIDIA H200:

| Cuantizacion | Precision | Tamano (GB) | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | 33+7 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 | W4A16 | 19,326 | 0,026927 | 0,020997 | 0,029219 | 0,025714 | 93,20 % | 33/33 + 7/7 |
| Stock llama.cpp Q4_K_M | GGUF | 24,515 | 0,026800 | 0,022320 | 0,033280 | 0,027467 | 93,01 % | 31/33 |

Perplejidad servida con vLLM 0.35.0 en una H200: 11,5 en WikiText-2 (BF16: 11,4) y 20,1 en texto reservado (BF16: 20,0). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 19,326 GB; el total dependera de la cache KV y de la longitud de contexto, no disponible en la informacion proporcionada.
- GPU recomendadas: NVIDIA H200 (configuracion validada en la model card con vLLM 0.35.0); hardware con soporte NVFP4 (Hopper/Blackwell) es requisito para la aceleracion nativa de FP4.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; NVFP4 requiere soporte de hardware especifico y no se documenta su ejecucion en RTX 4090 u otras consumer.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt --trust-remote-code`; llama.cpp no aplica a este formato (la comparativa con Q4_K_M es de un GGUF distinto).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs NVFP4 (este) | 30B totales / 3B activos | no disponible | ModelOpt safetensors, 19,326 GB | nvidia-nemotron-open-model-license | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | safetensors BF16, 63,157 GB | nvidia-nemotron-open-model-license | Hugging Face |
| Stock llama.cpp Q4_K_M (del mismo base) | 30B totales / 3B activos | no disponible | GGUF, 24,515 GB | nvidia-nemotron-open-model-license | referenciado en la model card |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion W4A16_NVFP4 introduce una perdida de calidad medible frente al BF16 (KL media de 0,0257 y 93,20 % de acuerdo top-1); no es identica al modelo original.
- Requiere vLLM 0.35.0 o superior, `--trust-remote-code` y `--quantization modelopt`; si se descargo el repositorio antes del 2026-12-22, es necesario actualizar `config.json` porque vLLM no carga el modelo con la version antigua.
- La aceleracion NVFP4 depende de hardware compatible (Hopper/Blackwell); el comportamiento en otras GPU no esta documentado.
- La licencia nvidia-nemotron-open-model-license es "other" y remite al acuerdo de NVIDIA; es necesario revisar sus terminos antes de uso comercial.
- El recuento de parametros de la model card no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- No hay informacion sobre sesgos, riesgo de alucinacion, idiomas soportados ni longitud de contexto; deben evaluarse antes de produccion.
- El modelo base es de tipo conversacional y generacion de texto; no se documentan capacidades multimodales.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Licencia: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/nvidia-nemotron-3-nano-30b-a3b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-NVFP4/blob/main/accuracy-by-size.csv
