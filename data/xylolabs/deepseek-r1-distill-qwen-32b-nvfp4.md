# Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4

## Resumen

DeepSeek-R1-Distill-Qwen-32B-NVFP4 es una version cuantizada en formato NVFP4 (W4A16) del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-32B, publicada por Xylolabs. Se trata de un modelo de generacion de texto basado en la arquitectura Qwen2 de 32.000 millones de parametros, destilado a partir de DeepSeek-R1 y pensado para tareas de razonamiento, matematicas y codigo.

La cuantizacion NVFP4 reduce el peso del modelo a unos 20,67 GB repartidos en cinco shards, manteniendo en BF16 las capas `embed_tokens`, `lm_head` y las normalizaciones de capa. Segun la model card, conserva un 94,62 % de coincidencia top-1 con respecto al modelo BF16 original, con una divergencia KL media de 0,01664 sobre ventanas de 512 tokens.

Su relevancia actual radica en que permite desplegar un modelo de 32B con ventana de contexto de 32K en GPUs de 48 GB (incluidas plataformas integradas como NVIDIA DGX Spark), usando vLLM con el backend de cuantizacion `modelopt_fp4`. Publicado bajo licencia MIT, faciliita el uso comercial y la integracion en pipelines de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (derivado de DeepSeek-R1-Distill-Qwen-32B) |
| Parametros totales | 32B (nominal del modelo base; el recuento no se ha verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado en vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt); pesos cuantizados en 4 bits, activaciones en 16 bits; `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (5 shards, 20,67 GB en el repositorio) |

## Arquitectura y entrenamiento

El modelo base, DeepSeek-R1-Distill-Qwen-32B, es un transformer denso de la familia Qwen2 que ha sido destilado a partir de DeepSeek-R1 sobre decadas de trazas de razonamiento del modelo mayor. Esta version concreta no altera la arquitectura: aplica una cuantizacion post-entrenamiento NVFP4 mediante ModelOpt, etiquetada como W4A16. Las cinco shards de pesos ocupan 20,67 GB y se sirven en vLLM con el flag `--quantization modelopt_fp4`.

En cuanto a la fidelidad numerica de la cuantizacion, la model card reporta 80 ventanas de WikiText-2, 39 de chat y 40 de conjunto reservado, todas de 512 tokens. Los resultados son: KL de 0,02286 en WikiText-2, 0,01456 en chat, 0,01250 en held-out, con una KL media de 0,01664 y un 94,62 % de acuerdo top-1 con BF16. Las perplexidades servidas en vLLM sobre NVIDIA DGX Spark son 7,8 (WikiText-2) y 10,9 (held-out) para la version NVFP4, frente a 7,2 y 10,9 del BF16. No se detalla en la informacion disponible el regimen de entrenamiento (RLHF, DPO u otros) aplicado al modelo base.

## Capacidades

- Generacion de texto con razonamiento en cadena: el modelo base es un distill de DeepSeek-R1, por lo que emplea etiquetas think para separar el razonamiento interno de la respuesta visible.
- Resolucion de problemas matematicos y logicos con pasos intermedios explicitos.
- Generacion y depuracion de codigo en multiples lenguajes.
- Conversaciones multi-turno: la model card la etiqueta como `conversational`.
- Ventana de contexto de hasta 32.768 tokens.
- Integracion con vLLM con el backend `modelopt_fp4` y con `text-generation-inference` (segun tags).
- Soporte de agentes: la model card propone instrucciones directas para agentes de codigo que despliegan el modelo en vLLM.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Modalidades adicionales (vision, audio): no disponible.
- Cobertura multilingue: no disponible.

## Casos de uso

- Razonamiento matematico asistido: el modelo genera cadenas de pensamiento intermedio; util en asistencia educativa o generacion automatica de soluciones paso a paso para problemas de algebra y calculo.
- Generacion de codigo en pipelines de desarrollo: al estar cuantizado a ~20 GB, cabe en una GPU de 48 GB y puede servirse en produccion con vLLM para autocompletado, revisiones y explicaciones de codigo.
- Agentes de codigo autonomos: la model card ofrece un prompt de arranque pensado para agentes que despliegan el modelo en vLLM y consumen la API de chat completions con contexto de 32K, suficiente para repositorios medianos.
- Analisis de documentos largos: la ventana de 32.768 tokens permite procesar informes, contratos o transcripciones de 25.000-30.000 palabras en una sola pasada, con reasoning interno antes de responder.
- Sistemas conversacionales tecnicos: soporte a desarrolladores que consultan APIs o documentacion tecnica, aprovechando la etiqueta `conversational` y el contexto extendido para mantener historiales largos.
- Procesos batch en DGX Spark o GPUs integradas: al caber en 48 GB con pesos de 20,7 GB y cache de 8,6 GB para 32K, es una opcion para servidores on-prem con GPUs compartidas como el chip Grace-Hopper de la DGX Spark.
- Evaluacion de pipelines de agentes en investigacion: el modelo sirve como baseline cuantizado comparable al BF16, con metricas KL y top-1 publicadas y reproducibles.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks como MMLU, HumanEval o GSM8K. Los datos publicados son metricas de fidelidad de cuantizacion frente al BF16:

| Metrica | NVFP4 (W4A16) | BF16 |
|---|---:|---:|
| KL WikiText-2 (80 ventanas de 512 tokens) | 0,02286 | referencia |
| KL Chat (39 ventanas) | 0,01456 | referencia |
| KL Held-out (40 ventanas) | 0,01250 | referencia |
| KL media | 0,01664 | referencia |
| Top-1 agreement con BF16 | 94,62 % | 100 % |
| Perplexidad WikiText-2 (vLLM, DGX Spark) | 7,8 | 7,2 |
| Perplexidad Held-out (vLLM, DGX Spark) | 10,9 | 10,9 |
| Tamano en disco | 20,67 GB | no disponible en la card |

## Requisitos de hardware

- Pesos: 20,67 GB (cinco shards safetensors).
- Cache KV para 32.768 tokens: 8,6 GB, segun la model card.
- VRAM recomendada: 48 GB, contando buffers de vLLM. Con `--gpu-memory-utilization 0.8` en DGX Spark se deja memoria a la CPU compartida.
- GPUs compatibles sugeridas: NVIDIA DGX Spark (plataforma probada por el autor), A100 40/80 GB, H100, L40S de 48 GB. GPUs consumer como RTX 4090 (24 GB) no caben con 32K de contexto en esta version; en cuantizaciones GGUF/Q4 adicionales del modelo base seria posible, aunque no forma parte de este repositorio.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4`), con soporte de `text-generation-inference` segun tags; Ollama y llama.cpp no estan declarados, dado que el formato NVFP4 requiere GPUs Blackwell o drivers compatibles con FP4.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs DeepSeek-R1-Distill-Qwen-32B-NVFP4 (este) | 32B (nominal) | 32K | NVFP4 W4A16, safetensors, 20,67 GB | MIT | Hugging Face |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B (BF16) | 32B | 32K (con configuracion) | BF16 safetensors, ~65 GB | MIT | Hugging Face |
| Qwen2.5-32B-Instruct | 32B | 32K | BF16 safetensors | Apache 2.0 | Hugging Face |
| DeepSeek-R1-Distill-Llama-70B | 70B | 32K (con configuracion) | BF16 safetensors | MIT | Hugging Face |

La version BF16 del mismo modelo ofrece mayor fidelidad numerica pero exige ~65 GB de pesos, mientras que esta NVFP4 reduce a 20,67 GB el espacio con una perdida de perplexidad acotada en WikiText-2 y nula en held-out, segun cifras del autor. El resto de modelos de la comparativa son alternativas conocidas, no benchmarks medidos por el autor en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 requiere GPUs con soporte de FP4 (por ejemplo, arquitectura Blackwell o DGX Spark). En GPUs Ampere o Hopper sin ese soporte, el modelo no es directamente desplegable en vLLM con el backend `modelopt_fp4`.
- La fidelidad frente al BF16 original no es total: 94,62 % de acuerdo top-1 y divergencia KL media de 0,01664. En tareas sensibles a precision (matematicas exactas, codigo con numeros criticos) puede haber diferencias frente a la version BF16.
- El modelo base puede alucinar hechos y generar cadenas de razonamiento incoherentes en dominios especializados; la destilacion de R1 no elimina ese riesgo.
- Idiomas soportados: no hay informacion explicita en la model card; viniendo de Qwen2.5, el soporte multilingue del base es amplio, pero el autor no lo certifica.
- Licencia MIT declarada por el autor; el uso comercial esta permitido, aunque conviene revisar el NOTICE y el LICENSE incluidos en el repositorio.
- El 2026-12-23 se reemplazaron los cinco shards de pesos porque capas que vLLM fusiona comparten ahora una escala; descargas anteriores pueden producir resultados distintos.
- Las metricas de fidelidad provienen del autor y no se han replicado de forma independiente; el modelo tiene 828 descargas y 0 likes en el momento de redactar la ficha.
- No hay resultados publicados de MMLU, HumanEval, GSM8K ni benchmarks similares en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Benchmark detallado: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/BENCHMARKS.md
- CSV de accuracy por tamano: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/accuracy-by-size.csv
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-r1-distill-qwen-32b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Imagen de KL medio: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Imagen de top-1 agreement: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/resolve/main/accuracy-top1-dark.png
