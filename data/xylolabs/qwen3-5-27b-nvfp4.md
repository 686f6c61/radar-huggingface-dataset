# Xylolabs/Qwen3.5-27B-NVFP4

## Resumen

Xylolabs/Qwen3.5-27B-NVFP4 es una cuantizacion en NVFP4 (formato FP4 de NVIDIA, W4A16 con grupos de 16) del modelo multimodal Qwen/Qwen3.5-27B, publicada por Xylolabs. El checkpoint se ha generado con ModelOpt aplicando OBS/GPTQ sobre las 64 capas del decodificador de texto, dejando en BF16/FP32 los embeddings, el `lm_head`, las normas de atencion lineal, los pesos de vision (`model.visual.*`) y los pesos MTP nativos. El resultado ocupa 20,559 GB en 5 shards, frente al checkpoint BF16 original.

El modelo conserva la tarea image-text-to-text del modelo base (entrada de imagen y texto, salida de texto) y esta pensado para despliegues con requisitos estrictos de memoria y ancho de banda en hardware NVIDIA Blackwell. La relevancia practica es alta porque permite servir un modelo de 27B con cuantizacion de 4 bits nativa en lugar de recurrir a INT8 o a formatos GGUF de menor fidelidad.

Advertencia importante: la propia model card indica que esta build puede perder bastante precision en vLLM y SGLang porque algunas capas se guardaron con escalas separadas que esos motores fusionan; hasta que se publique una build corregida, recomienda usar el checkpoint original Qwen/Qwen3.5-27B o los ficheros GGUF de Xylolabs.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + vision) con atencion lineal y MTP nativo; derivada de Qwen3.5-27B |
| Parametros totales | 27B (segun el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt, group-16 FP4 E2M1, W4A16) en las 64 capas del decodificador de texto; embeddings, `lm_head`, normas de atencion lineal, `A_log`, vision y MTP en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (5 shards, 20,559 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo base Qwen/Qwen3.5-27B (revision `81a287ca484a5e71148f5beb7f367bb5286d70f9`). La cuantizacion se ha realizado con ModelOpt usando OBS/GPTQ sobre las 64 capas del decodificador de texto, con grupos de 16 y esquema W4A16 (pesos en FP4 E2M1, activaciones en 16 bits). Se han mantenido en BF16/FP32 las partes sensibles: embeddings, `lm_head`, normas de atencion lineal, parametro `A_log`, la torre de vision (`model.visual.*`) y los pesos MTP nativos (`mtp.*`).

No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens, ni si hubo fases de RLHF o DPO. Tampoco se detalla la innovacion concreta de la atencion lineal ni del MTP mas alla de su presencia en el checkpoint.

## Capacidades

- Generacion de texto y razonamiento conversacional (pipeline `image-text-to-text`, tag `conversational`).
- Comprension de imagenes combinada con texto (entrada multimodal).
- Capacidades de codigo y matematicas heredadas del modelo base Qwen3.5-27B (no se detallan en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento con etiquetas think: no disponible en la informacion proporcionada.
- Pesos MTP nativos conservados en BF16/FP32, lo que permite decodificacion especulativa si el motor la soporta.

## Casos de uso

- Despliegue de un modelo multimodal de 27B en GPUs NVIDIA Blackwell con VRAM limitada: el formato NVFP4 reduce el peso a 20,559 GB, lo que permite cargar el modelo en una unica GPU de 24-32 GB con margen para el KV cache, algo inviable con el checkpoint BF16.
- Asistentes conversacionales con entrada de imagen: el pipeline image-text-to-text permite construir chatbots que reciben capturas, documentos escaneados o fotos y responden en texto, aprovechando la torre de vision intacta en BF16.
- Procesamiento de documentos con OCR semantico: extraccion de informacion estructurada a partir de imagenes de facturas, formularios o tickets, usando el modelo como extractor multimodal en un pipeline por lotes.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas KL y top-1 frente a BF16 en WikiText-2, chat y held-out, lo que lo convierte en una referencia util para medir el impacto de NVFP4 en un modelo de 27B.
- Prototipado en entornos con presupuesto de memoria ajustado: investigadores que necesitan validar un modelo de 27B multimodal en una sola GPU pueden usar esta build en PyTorch/transformers (W4A16) antes de escalar al checkpoint BF16.
- Generacion de codigo asistida con contexto visual: escenarios donde se pasa una captura de un error o un diagrama y se pide codigo o explicacion, siempre que el modelo base tenga esa capacidad (no documentada en la model card).
- Inferencia con decodificacion especulativa: los pesos MTP nativos conservados permiten acelerar la generacion en motores que soporten MTP, reduciendo la latencia por token.

## Benchmarks y rendimiento

Medidas publicadas por el autor en NVIDIA H200 (PyTorch, `transformers 5.27.0`, W4A16) frente a BF16:

| Quant | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 20,559 GB | 0,019129 | 94,94% | 0,013103 | 95,97% | 0,022427 | 94,67% | 39/40 |

El `answer check` es de 39/40 frente a BF16. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 20,559 GB solo de pesos en NVFP4; con KV cache y overhead de runtime, el consumo real sera superior (no se detalla en la model card).
- GPU recomendadas: NVIDIA H200 (usada por el autor para las mediciones) y GPUs Blackwell con soporte nativo de NVFP4; el formato FP4 E2M1 requiere hardware compatible.
- Cabe en consumer GPU: no hay datos especificos; por tamano de pesos (20,559 GB) cabria en GPUs de 24 GB o mas, pero el soporte NVFP4 en consumer depende de la generacion (Blackwell).
- Opciones de despliegue: transformers (PyTorch, W4A16) es la via documentada y validada por el autor. vLLM y SGLang estan advertidos explicitamente como problematicos en esta build por fusion de escalas. No se mencionan llama.cpp, Ollama ni TGI; el autor ofrece ficheros GGUF separados en Xylolabs/Qwen3.5-27B-GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-27B-NVFP4 | 27B | no disponible | NVFP4 W4A16 (20,559 GB) | apache-2.0 | Hugging Face, 5 shards safetensors |
| Qwen/Qwen3.5-27B (original) | 27B | no disponible | BF16 | apache-2.0 | Hugging Face |
| Xylolabs/Qwen3.5-27B-GGUF | 27B | no disponible | GGUF (no se detalla) | apache-2.0 (presumible) | Hugging Face |

No se dispone de datos de benchmarks comparativos frente a otras cuantizaciones (INT8, AWQ, GPTQ) en la informacion proporcionada.

## Limitaciones y advertencias

- La model card advierte que esta build puede perder bastante precision en vLLM y SGLang porque algunas capas se guardaron con escalas separadas que esos motores fusionan; hasta que se publique una build corregida, recomienda usar el checkpoint original o los GGUF.
- El formato NVFP4 depende de hardware NVIDIA compatible (Blackwell); en GPUs sin soporte nativo el rendimiento puede degradarse o no ser ejecutable.
- Sesgos conocidos: no disponibles en la informacion proporcionada; heredados del modelo base Qwen3.5-27B.
- Riesgo de alucinacion: no cuantificado en la model card; aplica el del modelo base.
- Limitaciones de contexto e idioma: no disponibles.
- Restricciones de licencia: apache-2.0, permisiva para uso comercial, pero se debe respetar el NOTICE y la licencia del checkpoint upstream.
- Caveat de produccion: las metricas de fidelidad (KL ~0,013-0,022, top-1 ~94,7-96%) se midieron en H200 con transformers; el comportamiento en otros motores no esta garantizado y el propio autor lo desaconseja en vLLM/SGLang.
- El recuento de parametros no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- GGUF alternativo: https://huggingface.co/Xylolabs/Qwen3.5-27B-GGUF
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/blob/main/accuracy-by-size.csv
- Grafica de KL medio: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1: https://huggingface.co/Xylolabs/Qwen3.5-27B-NVFP4/resolve/main/accuracy-top1-dark.png
