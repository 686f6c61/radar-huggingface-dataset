# Xylolabs/Llama-3.1-8B-NVFP4

## Resumen

Llama-3.1-8B-NVFP4 es una version cuantizada a NVFP4 del checkpoint meta-llama/Llama-3.1-8B, publicada por Xylolabs (identificador d04e592bb4). El modelo original es un transformer autoregresivo de 8.000 millones de parametros desarrollado por Meta, con 128.000 tokens de contexto y entrenado sobre mas de 15 billones de tokens de texto multilingue y codigo. Esta variante reduce el peso de los pesos a unos 6,03 GB y se sirve en vLLM con el backend `modelopt_fp4`, manteniendo una fidelidad del 91,25% en top-1 frente al original en BF16.

El problema que resuelve es el despliegue eficiente del 8B en hardware con memoria unificada o GPUs de 16 GB: una ventana de 32K consume 4,3 GB de cache KV y los pesos ocupan 6,0 GB, lo que permite levantar el modelo completo en una NVIDIA DGX Spark. El autor lo valida con una guia de "slowstart" y un comando de vLLM concreto, y documenta la degradacion de perplejidad frente a BF16.

Su relevancia para desarrollo e investigacion es practica: un modelo de la familia Llama 3.1 con licencia comunitaria, formato de pesos safetensors, compatible con text-generation-inference y con endpoints de Hugging Face, verificado el 2026-12-28. La cuantizacion aplica solo a los pesos (W4A16), lo que evita el coste de calibracion de activaciones y simplifica los pipelines de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (Llama 3.1) con Grouped-Query Attention |
| Parametros totales | 8B (segun model card de Meta; recuento de parametros sin verificar en la ficha de HF) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; la guia de vLLM del autor usa `--max-model-len 32768` |
| Tipos de cuantizacion | NVFP4, W4A16 (pesos de 4 bits, activaciones de 16 bits); etiquetado tambien como 8-bit y modelopt en los tags |
| Idiomas soportados | Ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes (modelo base); autores declaran "no disponible" en el campo de idiomas |
| Licencia | Llama 3.1 Community License (con USE_POLICY.md) |
| Formato de pesos | Safetensors (`modelopt_fp4` para vLLM); tamano de repo 6,0 GB |

## Arquitectura y entrenamiento

El checkpoint base es Llama 3.1 8B, un transformer decoder-only con Grouped-Query Attention y 128.000 tokens de contexto. Segun la model card de Meta, fue entrenado con 15T+ tokens de una mezcla de datos publicos online, con recorte de conocimiento en diciembre de 2023, publicacion el 23 de julio de 2024 y alineamiento posterior mediante SFT y RLHF. El modelo es estatico y esta disponible en tamano 8B, 70B y 405B.

Xylolabs cuantiza los pesos a NVFP4 con quantization destinada a vLLM (`modelopt_fp4`), redondeando solo los pesos y compartiendo una escala unica en las capas que vLLM fusiona; los archivos no incluyen escalas de activacion. La revision del 2026-12-23 reemplazo los pesos, por lo que descargas anteriores no son equivalentes. En activaciones de 4 bits adicionales la perplejidad empeora (10,7 y 12,2 frente a 10,1 y 11,5 con W4A16).

## Capacidades

- Generacion de texto y conversacion multilingue en los ocho idiomas soportados por el modelo base.
- Generacion de codigo y texto tecnico, heredado de Llama 3.1 8B instruct.
- Razonamiento de varios pasos y capacidad de agente en instrucciones al estilo Llama 3.1.
- Soporte de tool calling y function calling segun el formato de Llama 3.1.
- Ventana de contexto extendida de 128K en el base; la receta de servido recomendada limita a 32K por memoria.
- Compatible con Text Generation Inference y con endpoints de HF (`endpoints_compatible`).
- Capacidad multimodal: no, solo texto (entrada y salida).
- Modo de pensamiento explicito con etiquetas think: no disponible en la informacion.

## Casos de uso

- Atencion al cliente automatizada: conversaciones multi-turno en espanol o ingles usando hasta 32K tokens de contexto en vLLM, con la ventaja de caber en una GPU de 16 GB.
- Generacion de codigo asistida en portatiles y estaciones con GPU consumer: el modelo puede servir en una DGX Spark o GPU equivalente, integrandose via API OpenAI de vLLM en plugins de IDE.
- Procesado de documentos largos: informes de hasta decenas de miles de tokens con resumen y extraccion estructurada, gracias a la ventana extendida del base.
- RAG en produccion: indexado y consulta con tool calling, empleando las escalas de precaucion del autor para no degradar la precision frente a BF16.
- Agentes internos con function calling: tareas encadenadas como consulta a base de datos, ejecucion de scripts y verificacion, con coste de VRAM reducido por la cuantizacion a 4 bits.
- Evaluacion y prototipado de investigacion: comparativa de calidad con KW divergence y top-1 frente a BF16 sobre WikiText-2, chat y ventanas held-out, disponible en el repo (`BENCHMARKS.md`, `accuracy-by-size.csv`).
- Despliegue en edge o entornos de memoria unificada: inferencia local en DGX Spark o nodos con memoria compartida CPU-GPU, usando `--gpu-memory-utilization 0.8`.

## Benchmarks y rendimiento

Divergencia KL y acuerdo top-1 con BF16 sobre 80 ventanas WikiText-2, 38 ventanas de chat y 40 ventanas held-out de 512 tokens, usando las escalas de pesos que aplica vLLM:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,03 GB | 0,04148 | 0,02723 | 0,03472 | 0,03447 | 91,25% |

Perplejidad con pesos redondeados en NVIDIA DGX Spark:

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | solo pesos | 10,1 | 11,5 |
| BF16 | - | 9,7 | 11,2 |

Con activaciones de 4 bits ademas de los pesos, la perplejidad en la DGX Spark sube a 10,7 y 12,2. No se publican resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: los pesos ocupan 6,0 GB y la cache para un contexto de 32K necesita 4,3 GB; con los buffers de vLLM se recomienda planificar 16 GB.
- GPU recomendadas: una NVIDIA DGX Spark (memoria compartida CPU-GPU) es el entorno validado por el autor; en GPU con memoria dedicada se puede omitir `--gpu-memory-utilization`.
- GPU consumer: cabe en 16 GB; no se detallan modelos concretos de RTX.
- Despliegue: `vllm serve Xylolabs/Llama-3.1-8B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`, probado con vLLM 0.35.0rc1.dev1031; compatible con Text Generation Inference y endpoints de HF. No se documenta soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad frente a BF16 | Licencia | Formato |
|---|---:|---:|---|---|---|
| Xylolabs Llama-3.1-8B-NVFP4 | 8B | 32K en receta (128K en base) | Media KL 0,03447; top-1 91,25% | Llama 3.1 Community | Safetensors NVFP4 |
| meta-llama/Llama-3.1-8B (BF16) | 8B | 128K | Referencia; perplejidad 9,7 y 11,2 | Llama 3.1 Community | Safetensors |
| Llama-3.1-8B en cuantizacion 8-bit (mencionada por tags) | 8B | 128K | No disponible en la informacion | Llama 3.1 Community | No disponible |

## Limitaciones y advertencias

- La cuantizacion introduce degradacion: la perplejidad pasa de 9,7 a 10,1 en WikiText-2 y de 11,2 a 11,5 en held-out; en tareas sensibles a precision conviene validar frente a BF16.
- No incluye escalas de activacion; los archivos corresponden a la revision del 2026-12-23 y descargas anteriores deben repetirse.
- La receta validada limita el contexto a 32K, por debajo de los 128K del modelo base.
- Licencia Llama 3.1 Community: requiere cumplir la USE_POLICY.md de Meta y las condiciones de uso comercial del licenciante; revisar antes de produccion.
- Sesgos y alucinaciones: heredados del modelo base, sin evaluacion especifica publicada para esta cuantizacion.
- Repositorio con 368 descargas y 0 likes; soporte y mantenimiento por Xylolabs no estan detallados en la informacion disponible.
- El tag `8-bit` y el tag `nvfp4` coexisten; el autor precisa que el redondeo es solo de pesos (W4A16).

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-NVFP4
- Guia Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Licencia Llama 3.1: https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/LICENSE
- Documentacion Llama 3: https://github.com/meta-llama/llama3
- Benchmarks: https://huggingface.co/Xylolabs/Llama-3.1-8B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/Llama-3.1-8B-NVFP4/blob/main/accuracy-by-size.csv
- Paper referenciado en los tags: arxiv:2204.05149
