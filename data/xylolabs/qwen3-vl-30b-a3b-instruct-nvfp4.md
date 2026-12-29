# Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4

## Resumen

Qwen3-VL-30B-A3B-Instruct-NVFP4 es una distribucion cuantizada en formato NVFP4 (W4A16) del modelo multimodal Qwen3-VL-30B-A3B-Instruct, publicado por Xylolabs. El modelo original, desarrollado por Qwen (Alibaba), es un modelo de lenguaje y vision de arquitectura Mixture-of-Experts (MoE) con 30.000 millones de parametros totales y 3.000 millones de parametros activos por token, disenado para tareas de image-text-to-text, razonamiento visual y comprension multimodal.

La aportacion de esta version es la cuantizacion NVFP4 mediante la libreria compressed-tensors, que reduce el peso del modelo a 19,17 GB frente al modelo en BF16. Esto permite desplegar un modelo MoE multimodal de 30B en una unica GPU NVIDIA H200 con vLLM 0.35.0, manteniendo una divergencia KL media de 0,0275 y una tasa de acuerdo Top-1 del 93,7% respecto al modelo original en BF16.

La relevancia actual radica en que combina la eficiencia de un MoE (solo 3B parametros activos por token) con una cuantizacion de 4 bits que hace viable la inferencia de un modelo multimodal de gran tamano en hardware de una sola GPU, sin sacrificar de forma significativa la fidelidad respecto al modelo de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-VL MoE (qwen3_vl_moe), transformer con mezcla de expertos |
| Parametros totales | 30B (segun el nombre del modelo base) |
| Parametros activos | 3B (segun el nombre del modelo base) |
| Longitud de contexto | hasta 32.768 tokens en la configuracion de ejemplo de vLLM |
| Tipos de cuantizacion | NVFP4 (W4A16), formato compressed-tensors; etiquetado como 8-bit en los tags del repositorio |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado con compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es Qwen3-VL-30B-A3B-Instruct, un modelo de vision-lenguaje de arquitectura MoE con 30.000 millones de parametros totales y 3.000 millones activos por token. La arquitectura qwen3_vl_moe combina un codificador visual con un transformer de lenguaje de tipo mezcla de expertos, lo que permite procesar entradas de imagen y texto y generar respuestas de texto. El modelo esta orientado a instrucciones (variante Instruct).

Esta version concreta no ha sido reentrenada: es una cuantizacion del modelo base realizada por Xylolabs. La cuantizacion emplea el formato NVFP4 con esquema W4A16 (pesos a 4 bits, activaciones a 16 bits) implementado mediante compressed-tensors, con escalas compartidas en las capas que vLLM fusiona. El repositorio ocupa 19,2 GB, con cuatro shards de pesos. Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y comprension de imagenes (pipeline image-text-to-text).
- Razonamiento multimodal: el modelo base Qwen3-VL esta disenado para tareas de vision-lenguaje.
- Conversacion multi-turno (etiqueta conversational en el repositorio).
- Capacidades de razonamiento y codigo heredadas del modelo base Qwen3-VL (no detalladas en la informacion disponible).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Soporte de tool calling y agentes: no detallado en la informacion disponible.
- Modo de razonamiento extendido (thinking): no detallado en la informacion disponible.

## Casos de uso

- Atencion al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imagenes adjuntas (capturas, fotos de productos) gracias a su pipeline image-text-to-text y a una ventana de hasta 32.768 tokens configurable en vLLM.
- Analisis de documentos e imagenes en produccion: al ser un modelo de vision-lenguaje cuantizado a 19,17 GB, permite desplegar extraccion de informacion de facturas, formularios o capturas en una unica GPU H200 sin necesidad de clústeres multi-GPU.
- Asistentes de codigo con contexto visual: el modelo base Qwen3-VL soporta razonamiento sobre diagramas y capturas de interfaz; esta version cuantizada permite ejecutarlo en infraestructura de una sola GPU para revision de codigo asistida con imagenes.
- Prototipado e investigacion en vision-lenguaje: la reduccion a 19,17 GB facilita experimentar con un MoE multimodal de 30B en entornos academicos o de laboratorio con una GPU de 32 GB o superior.
- Integracion en pipelines de vLLM: el formato compressed-tensors es compatible directamente con vLLM 0.35.0 mediante el flag `--quantization compressed-tensors`, lo que simplifica el despliegue en infraestructura existente de serving.
- Evaluacion de tecnicas de cuantizacion: el repositorio publica metricas de divergencia KL y acuerdo Top-1 frente a BF16, lo que lo convierte en un caso de referencia para estudiar el impacto de NVFP4 en modelos MoE multimodales.
- Despliegue en entornos con restricciones de memoria: con 19,2 GB de pesos y 3,2 GB de cache para 32K de contexto, el modelo cabe en GPUs de 32 GB, ampliando el acceso frente al modelo en BF16.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente al modelo en BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Metrica | Valor |
|---|---|
| Tamano | 19,17 GB |
| WikiText-2 KL | 0,0305 |
| Chat KL | 0,0281 |
| Held-out KL | 0,0240 |
| Mean KL | 0,0275 |
| Top-1 | 93,7% |

Menor KL indica mayor cercania al modelo BF16; Top-1 es la frecuencia con la que ambos modelos eligen el mismo token. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 19,2 GB de pesos mas 3,2 GB de cache para un contexto de 32K; con los buffers de vLLM, planificar una GPU de 32 GB.
- GPU recomendadas: NVIDIA H200 (el autor indica que una H200 es suficiente con vLLM 0.35.0); cualquier GPU NVIDIA con soporte NVFP4 y al menos 32 GB de VRAM.
- Cabe en GPU consumer: no disponible en la informacion proporcionada; el requisito de 32 GB y el soporte NVFP4 apuntan a GPUs de datacenter.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization compressed-tensors --max-model-len 32768`. Otras opciones (llama.cpp, Ollama, TGI) no estan confirmadas para este formato NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4 | 30B totales / 3B activos | hasta 32K (config. vLLM) | NVFP4 (W4A16), 19,17 GB | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-VL-30B-A3B-Instruct (BF16) | 30B totales / 3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (otros publicadores) | 30B totales / 3B activos | no disponible | diversas (ver BENCHMARKS.md del repo) | Apache 2.0 | Hugging Face |

La comparativa detallada con otros publicadores de cuantizaciones del mismo modelo base se encuentra en el archivo BENCHMARKS.md del repositorio, no incluido en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; hereda los sesgos del modelo base Qwen3-VL-30B-A3B-Instruct.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion introduce una divergencia media KL de 0,0275 respecto a BF16, lo que implica pequenas diferencias en la distribucion de tokens.
- Limitaciones de contexto o idioma: el contexto maximo documentado en el ejemplo de despliegue es de 32.768 tokens; los idiomas soportados no estan disponibles.
- Restricciones de licencia: Apache 2.0, permite uso comercial con las obligaciones de la licencia (ver LICENSE y NOTICE del repositorio).
- Caveat de produccion: el changelog indica que el 2026-12-23 se reemplazaron los cuatro shards de pesos porque las capas que vLLM fusiona comparten una escala; si se descargo una version anterior, hay que volver a descargarla.
- El formato NVFP4 requiere hardware NVIDIA compatible y vLLM 0.35.0 con soporte compressed-tensors; no esta confirmado su funcionamiento en otros motores de inferencia.
- El repositorio tiene un recuento de parametros sin verificar; no debe inferirse el tamano real de pesos ni la VRAM a partir de ese dato.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-30B-A3B-Instruct
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/qwen3-vl-30b-a3b-instruct-nvfp4/
- Repositorio de la libreria de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-VL-30B-A3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
