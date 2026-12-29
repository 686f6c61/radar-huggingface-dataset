# Xylolabs/gemma-4-26B-A4B-it-NVFP4

## Resumen

Xylolabs/gemma-4-26B-A4B-it-NVFP4 es una cuantizacion en NVFP4 del modelo instruido multimodal google/gemma-4-26B-A4B-it, publicada por Xylolabs (repositorio XylolabsInc/tensix-bfp-gptq) y orientada a su despliegue en vLLM. El modelo base es un Gemma 4 de 26.000 millones de parametros con mezcla de expertos (A4B indica 4.000 millones de parametros activos) y pipeline image-text-to-text, es decir, admite entrada conjunta de imagen y texto. La cuantizacion NVFP4 reduce el repo a 17,2 GB (17,14 GB de pesos segun la model card), lo que permite servirlo en una GPU de 32 GB como una NVIDIA DGX Spark.

La relevancia practica esta en la fidelidad respecto al modelo en BF16: Xylolabs reporta un KL de 0,0256 sobre las respuestas BF16 (Top-1 del 96,6 %) frente a 0,0279 de la version NVFP4 de NVIDIA, con un tamano menor (17,14 GB frente a 18,79 GB). Es decir, se ofrece como una alternativa de cuantizacion mas pequena y algo mas fiel, con soporte explicito de compressed-tensors en vLLM y licencia Apache 2.0. El modelo se publica el 13 de diciembre de 2026 y se actualiza el 28 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE), segun el modelo base Gemma 4; detalles completos no disponibles en la model card |
| Parametros totales | 26B en el modelo base (nombre "26B"); 14.386.943.566 parametros en los metadatos del Hub para esta version cuantizada |
| Parametros activos | 4B (sufijo A4B del modelo base) |
| Longitud de contexto | 32.768 tokens (valor recomendado en el quickstart con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (4 bits de punto flotante) con `compressed-tensors`; el MLP denso usa FP8 |
| Idiomas soportados | no disponible de forma oficial; la evaluacion propia incluye respuestas en ingles y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards), 8-bit segun tags del Hub, libreria transformers |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del checkpoint google/gemma-4-26B-A4B-it. La arquitectura subyacente es la de Gemma 4 en configuracion MoE: 26B parametros totales, 4B activos por token y soporte multimodal de entrada imagen+texto. Xylolabs aplica una cuantizacion NVFP4 sobre los pesos del modelo, manteniendo el MLP denso en FP8 y recalibrando los expertos con el token de inicio del modelo en la revision del 25 de diciembre de 2026. No se describe en la informacion disponible el proceso de entrenamiento del modelo base (numero de tokens, composicion del dataset ni si hubo RLHF/DPO).

La innovacion tecnica destacable es la propia cuantizacion: segun la model card, el pipeline de Xylolabs logra un KL de 0,0256 sobre las respuestas BF16 con 17,14 GB de pesos, frente a 0,0279 de la version NVFP4 de NVIDIA con 18,79 GB. Se reportan tambien Top-1 y KL desglosados por tipo de texto en la evaluacion (respuestas en ingles, respuestas en coreano, WikiText-2 y texto held-out). No se mencionan tecnicas como decodificacion especulativa ni atencion lineal.

## Capacidades

- Generacion de texto conversacional y de instrucciones en formato chat, heredada del modelo instruct.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`), orientada a preguntas y respuestas sobre imagenes.
- Capacidades de razonamiento y codigo propias del modelo base (no desglosadas en la model card).
- Multilingue: la evaluacion reporta resultados especificos en ingles y coreano; la lista oficial de idiomas soportados no esta disponible.
- Compatibilidad con endpoints (tag `endpoints_compatible` del Hub).
- Soporte de tool calling, function calling, agentes y modo thinking: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Despliegue en una unica NVIDIA DGX Spark: la combinacion de 17,14 GB de pesos NVFP4, 1,6 GB de cache para 32K de contexto y los buffers de vLLM encaja en 32 GB, lo que permite servir el modelo localmente sin GPUs de datacenter.
- Asistente multimodal sobre documentos escaneados: con contexto de 32.768 tokens y entrada imagen-texto, es adecuado para responder preguntas sobre capturas, facturas o paginas renderizadas.
- Generacion de codigo en entornos con presupuesto de memoria ajustado: al ocupar 17,14 GB en NVFP4 y mantener el 96,6 % de Top-1 respecto a BF16, es una opcion para inferencia de codigo en una GPU de 32 GB.
- Clasificacion y resumen de contenido en ingles y coreano: la model card reporta KL especifico por idioma (0,0257 en ingles y 0,0255 en coreano), lo que respalda estos escenarios en entornos bilingues.
- Servicio conversacional de baja latencia con vLLM: el quickstart documenta `--max-num-batched-tokens 4096` y `--gpu-memory-utilization 0.8`, parametros orientados a batching continuo en produccion.
- Evaluacion comparativa de cuantizaciones: el modelo incluye graficas y tablas de KL y Top-1 frente a BF16, utiles como referencia para decidir entre NVFP4 de Xylolabs, NVFP4 de NVIDIA u otras alternativas antes de un despliegue.

## Benchmarks y rendimiento

La model card publica una evaluacion de fidelidad frente a BF16 (KL, menor es mejor; Top-1, mayor es mejor). Los textos evaluados son respuestas originales del modelo en ingles y coreano, WikiText-2 y texto held-out.

| Conjunto | KL | Top-1 |
|---|---:|---:|
| Todas las respuestas | 0,0256 | 96,6 % |
| Respuestas en ingles | 0,0257 | 96,6 % |
| Respuestas en coreano | 0,0255 | 96,6 % |
| WikiText-2 | 0,0469 | 93,4 % |
| Held-out | 0,0336 | 94,5 % |

Comparacion reportada con la cuantizacion NVFP4 de NVIDIA (referencia de la model card): 0,0279 KL y 18,79 GB frente a 0,0256 KL y 17,14 GB de esta version. Antes de la recalibracion de los expertos el KL era 0,0351. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,14 GB de pesos NVFP4; la cache para un contexto de 32K ocupa 1,6 GB. Con los buffers de vLLM la model card recomienda planificar una GPU de 32 GB.
- GPU validada: una NVIDIA DGX Spark con vLLM 0.35.0rc1.dev1031.
- GPU de uso general: no consta validacion especifica en A100, H100 o RTX 4090 en la informacion disponible. NVFP4 es un formato nativo de las arquitecturas Blackwell de NVIDIA, por lo que su soporte fuera de esa generacion no esta confirmado.
- Opciones de despliegue: vLLM con `--quantization compressed-tensors`; no se documentan llama.cpp, Ollama ni TGI. La libreria declarada es transformers.
- Latencia y throughput: no disponibles; solo se documenta el parametro `--gpu-memory-utilization 0.8` como obligatorio en DGX Spark y opcional en GPU con memoria dedicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-it-NVFP4 | 26B (4B activos) | 32.768 | NVFP4, compressed-tensors | 17,14 GB | Apache 2.0 |
| NVFP4 de NVIDIA sobre el mismo base | 26B (4B activos) | no disponible | NVFP4 | 18,79 GB | no disponible en la ficha |
| google/gemma-4-26B-A4B-it (BF16) | 26B (4B activos) | no disponible | safetensors BF16 | no disponible | no disponible en la ficha |

Unica cifra comparativa publicada: KL de 0,0256 frente a 0,0279 del NVFP4 de NVIDIA; no hay datos de benchmarks de tareas para comparar con otros modelos de la categoria.

## Limitaciones y advertencias

- Las cifras de fidelidad son autoinformadas por Xylolabs y miden la divergencia respecto al modelo BF16, no la calidad absoluta de la tarea.
- La model card advierte de que el repo cambio el 25 de diciembre de 2026 (ambos shards sustituidos): descargas anteriores a esa fecha deben repetirse.
- NVFP4 requiere hardware compatible; el despliegue solo se ha validado en una DGX Spark con una version concreta de vLLM (0.35.0rc1.dev1031).
- La lista oficial de idiomas no esta disponible; la evaluacion solo cubre ingles y coreano, y el rendimiento en otros idiomas es incierto.
- Riesgo de alucinacion y sesgos heredados del modelo base Gemma 4 no documentados en esta cuantizacion.
- Licencia Apache 2.0 en el repo de la cuantizacion, pero las condiciones del modelo base google/gemma-4-26B-A4B-it deben verificarse aparte antes de uso comercial.
- El archivo NOTICE y la licencia del repo deben revisarse para los terminos de redistribucion y los avisos de terceros.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Guia de despliegue en el Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-26b-a4b-it-nvfp4/
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md del repo: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-NVFP4/blob/main/LICENSE
