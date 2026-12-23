# Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4

## Resumen

Qwen2.5-VL-7B-Instruct-NVFP4 es una cuantizacion NVFP4 (formato de 4 bits en punto flotante de NVIDIA) del modelo multimodal Qwen/Qwen2.5-VL-7B-Instruct, generada por Xylolabs mediante la libreria ModelOpt. El modelo base, desarrollado por Alibaba Qwen, es un transformer multimodal de 7.000 millones de parametros que procesa imagen y texto para tareas de image-text-to-text, con soporte de razonamiento visual, comprension de documentos, video y agentes.

La cuantizacion NVFP4 reduce el peso del repositorio a 7,2 GB, cuantizando las 196 proyecciones del decodificador de lenguaje en NVFP4 con tamano de grupo 16, mientras que los 390 tensores del codificador de vision, los sesgos de atencion, los embeddings, las normas y el `lm_head` permanecen en BF16. El objetivo es desplegar el modelo en vLLM, TensorRT-LLM y CUDA con menor huella de memoria y mayor throughput en GPUs NVIDIA con soporte FP4.

Es relevante ahora porque permite ejecutar un modelo multimodal de 7B en GPUs de consumo con cuantizacion de 4 bits, aunque el propio autor advierte de que esta build puede perder bastante precision en vLLM por un problema de escalas fusionadas en algunas capas, y recomienda usar el modelo original hasta que publique una build corregida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL): decodificador de lenguaje + codificador de vision |
| Parametros totales | 7B (modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (W4A16) con group size 16; resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria modelopt) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-VL-7B-Instruct es un transformer multimodal compuesto por un codificador de vision y un decodificador de lenguaje. En esta build de Xylolabs, las 196 proyecciones del decodificador de lenguaje se cuantizan en NVFP4 con tamano de grupo 16, mientras que los 390 tensores del codificador de vision, los sesgos de atencion, los embeddings de tokens, las normas y el `lm_head` se mantienen en BF16. La cuantizacion se realizo con ModelOpt en modo W4A16_NVFP4, pensada para vLLM, TensorRT-LLM y CUDA.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. La model card menciona una ablacion W4A4 y una metodologia completa en BENCHMARKS.md, pero no se incluyen detalles de entrenamiento del modelo original.

## Capacidades

- Generacion de texto y respuestas conversacionales multi-turno (pipeline image-text-to-text).
- Comprension de imagenes y documentos: el modelo base Qwen2.5-VL esta disenado para tareas visuales, aunque esta build cuantizada mantiene el codificador de vision en BF16.
- Razonamiento visual y extraccion de informacion de imagenes (capacidad heredada del modelo base).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta build; el modelo base Qwen2.5-VL-Instruct lo soporta, pero no se detalla aqui.
- Capacidades de agente y razonamiento multi-paso: heredadas del modelo base, no verificadas en esta cuantizacion.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo multimodal de 7B en GPUs NVIDIA con soporte FP4: la cuantizacion reduce el peso a 7,2 GB, lo que permite ejecutar el modelo en vLLM o TensorRT-LLM con menor consumo de VRAM que la version BF16.
- Procesamiento de documentos e imagenes en produccion: el codificador de vision se mantiene en BF16, por lo que las tareas de comprension visual conservan la precision del modelo base, siempre que se use una build corregida.
- Prototipado de asistentes multimodales en entornos con VRAM limitada: al caber en GPUs de consumo con cuantizacion de 4 bits, permite experimentar con Qwen2.5-VL sin acceso a GPUs de datacenter.
- Evaluacion de cuantizacion NVFP4 para pipelines de inferencia: la model card incluye metricas de divergencia KL y acuerdo top-1 que permiten comparar la perdida de precision frente al modelo BF16.
- Integracion en servidores de inferencia con vLLM: el formato esta pensado para vLLM, TensorRT-LLM y CUDA, lo que facilita su inclusion en infraestructura existente de serving.
- Benchmarking de cuantizacion en GPUs H200: la model card reporta mediciones realizadas en NVIDIA H200 con referencia PyTorch BF16, util para validar el impacto de NVFP4 en cargas de trabajo reales.

## Benchmarks y rendimiento

La model card incluye una tabla de precision medida en NVIDIA H200 (referencia PyTorch BF16) sobre WikiText-2, chat y texto reservado:

| Modo | Tamano | Wiki KL | Chat KL | Held KL | Mean KL | Top-1 | Ans33 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 7.204 GB | 0.016453 | 0.015801 | 0.014168 | 0.015474 | 94.46% | 27/33 |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K para esta cuantizacion. La model card advierte ademas de que esta build puede perder bastante precision en vLLM por un problema de escalas fusionadas en algunas capas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 7,2 GB en NVFP4; con overhead de activaciones y KV cache, la VRAM necesaria sera superior, pero no se proporciona una cifra concreta.
- GPU recomendadas: NVIDIA H200 (usada para las mediciones de precision), y GPUs NVIDIA con soporte FP4 para aprovechar la cuantizacion NVFP4.
- Compatibilidad con GPU de consumo: el tamano de 7,2 GB sugiere que puede caber en GPUs de consumo con suficiente VRAM, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: vLLM, TensorRT-LLM y CUDA (segun la model card).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4 | 7B | no disponible | NVFP4 (W4A16) | Apache 2.0 | Hugging Face, 157 descargas |
| Qwen/Qwen2.5-VL-7B-Instruct | 7B | no disponible | BF16 | Apache 2.0 | Hugging Face (modelo base) |

No se dispone en la informacion proporcionada de otros modelos comparables de la misma categoria con datos verificables. El autor recomienda usar el modelo base Qwen/Qwen2.5-VL-7B-Instruct mientras no se publique una build corregida.

## Limitaciones y advertencias

- La model card advierte explicitamente de que esta build puede perder bastante precision en vLLM porque algunas capas se guardaron con escalas separadas que vLLM fusiona; el autor recomienda usar el modelo original hasta publicar una build corregida.
- Riesgo de alucinacion: no se reportan datos especificos para esta cuantizacion; el modelo base Qwen2.5-VL-7B-Instruct puede alucinar en tareas visuales y de texto.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0, compatible con uso comercial, igual que el modelo base.
- Caveat para produccion: la cuantizacion NVFP4 requiere GPUs NVIDIA con soporte FP4 y los frameworks indicados (vLLM, TensorRT-LLM, CUDA); el problema de escalas en vLLM hace que no sea recomendable para produccion hasta que se corrija.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-VL-7B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
