# Xylolabs/Qwen3.8-27B-NVFP4

## Resumen
Qwen3.8-27B-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal Qwen/Qwen3.8-27B, publicada por Xylolabs. El objetivo es reducir el peso en disco y en memoria de un modelo de 27.000 millones de parametros hasta 20,6 GB, manteniendo una alta fidelidad respecto al original en BF16. La cuantizacion emplea el esquema NVFP4 de NVIDIA (FP4 E2M1 con escalas de grupo de 16 elementos) aplicado con el metodo OBS/GPTQ, y se distribuye en formato safetensors compatible con la libreria transformers y con vLLM.

El modelo base es un modelo de la familia Qwen 3.8 con capacidad de entrada de imagen y texto (pipeline image-text-to-text), pensado para tareas conversacionales, razonamiento y comprension multimodal. Esta variante cuantizada es relevante porque permite ejecutar un modelo de 27.000 millones de parametros en una unica GPU de 32 GB, incluyendo una ventana de contexto de 32.768 tokens, algo que en BF16 requeriria aproximadamente el doble de memoria.

La publicacion incluye metricas de fidelidad frente a BF16 (divergencia KL y acuerdo top-1 sobre WikiText-2, conversacion y ventanas held-out), lo que facilita evaluar si la perdida de precision es aceptable antes de desplegarlo. La licencia apache-2.0 y la compatibilidad con vLLM 0.35.0rc1.dev1031 lo hacen directamente utilizable en entornos de produccion con GPU NVIDIA Blackwell o DGX Spark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base de la familia Qwen 3.8, multimodal image-text-to-text) |
| Parametros totales | No disponible (el identificador del modelo indica 27B; el recuento de parametros no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 32.768 tokens (configuracion de ejemplo en vLLM; requiere 2,1 GB de cache KV) |
| Tipos de cuantizacion | NVFP4 (FP4 E2M1, escalas de grupo de 16 elementos), W4A16 y W4A4; metodo OBS/GPTQ de ModelOpt |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6 shards, 20,6 GB totales) |

## Arquitectura y entrenamiento
La arquitectura subyacente corresponde al modelo base Qwen/Qwen3.8-27B, del que esta publicacion es una conversion cuantizada; la informacion disponible no detalla la arquitectura interna (tipo de transformer, atencion, capas, etc.). El pipeline declarado es image-text-to-text, por lo que el modelo procesa imagenes y texto como entrada. No se especifican datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo fases de RLHF o DPO en la informacion proporcionada.

La innovacion tecnica de esta publicacion es la cuantizacion NVFP4: pesos en FP4 con formato E2M1 y escalas compartidas por grupos de 16 elementos, aplicada mediante el metodo OBS/GPTQ de ModelOpt. Se ofrecen dos variantes, W4A16 (pesos en 4 bits, activaciones en 16 bits) y W4A4 (pesos y activaciones en 4 bits), con la variante W4A16 sirviendose por defecto en vLLM con la flag `--quantization modelopt_fp4`. El proceso de cuantizacion fue validado frente al modelo en BF16 midiendo la divergencia KL y el acuerdo top-1 en tres conjuntos de evaluacion: 80 ventanas de WikiText-2, 39 ventanas de conversacion y 40 ventanas held-out de 512 tokens, aplicando las mismas escalas que utiliza vLLM.

## Capacidades
- Generacion de texto y razonamiento conversacional, en el marco del modelo base Qwen/Qwen3.8-27B.
- Comprension de imagen junto con texto (pipeline image-text-to-text).
- Conversacion multi-turno con contexto de hasta 32.768 tokens.
- Soporte de cuantizacion NVFP4 en inferencia con vLLM mediante `--quantization modelopt_fp4`.
- Compatibilidad con la libreria transformers y con endpoints compatibles (tag `endpoints_compatible`).
- Capacidad de ejecucion en una unica GPU de 32 GB o en NVIDIA DGX Spark.
- No se documentan en la informacion disponible capacidades especificas de tool calling, agentes, modo thinking, audio o razonamiento multi-paso.

## Casos de uso
- Inferencia multilingue y conversacional en una sola GPU: el modelo mantiene el comportamiento del Qwen3.8-27B base con un peso de 20,6 GB, permitiendo alojar conversaciones multi-turno con hasta 32K tokens de contexto en GPUs de 32 GB sin recurrir a paralelismo de tensor.
- Analisis de imagenes y documentos escaneados: al ser un modelo image-text-to-text, puede recibir imagenes junto con texto adicional para tareas de extraccion o descripcion dentro del contexto de 32K tokens.
- Servicio en DGX Spark o estaciones con GPU compartida: la memoria reducida (20,6 GB de pesos + 2,1 GB de cache para 32K) cabe en el presupuesto de memoria de un DGX Spark con configuracion `--gpu-memory-utilization 0.8`, dejando margen para el sistema.
- Evaluacion de cuantizacion en pipelines propios: la publicacion proporciona la divergencia KL y el acuerdo top-1 frente a BF16 en tres dominios (WikiText-2, chat, held-out), lo que permite decidir si la calidad es suficiente antes de migrar un despliegue desde BF16.
- Despliegue de agentes de programacion via vLLM: la model card incluye un prompt listo para configurar un agente que ejecute el modelo en vLLM, util para pruebas automatizadas de integracion de nuevos modelos.
- Prototipado de aplicaciones multimodales en RTX PRO o GPUs de 32 GB: el formato safetensors permite cargar el modelo con transformers para experiments locales, y la cuantizacion W4A4 o W4A16 reduce requisitos de memoria respecto al BF16 original.

## Benchmarks y rendimiento

Fidelidad frente al modelo en BF16 (evaluacion con las escalas que aplica vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 20,59 GB | 0,01907 | 0,05525 | 0,03056 | 0,03496 | 93,65% |
| Xylolabs NVFP4 (W4A4) | 20,59 GB | 0,04870 | 0,09967 | 0,07346 | 0,07394 | 90,15% |

Perplejidad en DGX Spark con vLLM:

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | pesos y activaciones | 9,8 | 12,8 |
| BF16, NVIDIA DGX Spark | - | 9,5 | 12,4 |

No se proporcionan resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM para pesos: 20,6 GB (6 shards en safetensors).
- VRAM para cache KV con contexto de 32K: 2,1 GB.
- Presupuesto recomendado: GPU de 32 GB, ya que los buffers de vLLM se suman a los pesos y a la cache.
- GPU recomendadas: NVIDIA DGX Spark (verificado en la model card con vLLM 0.35.0rc1.dev1031); cualquier GPU NVIDIA con soporte para NVFP4 y 32 GB de memoria.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4 --max-model-len 32768 --gpu-memory-utilization 0.8`; transformers para carga directa en desarrollo; no se documentan opciones para llama.cpp u Ollama, al no existir version GGUF de esta cuantizacion en la informacion proporcionada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia |
|---|---|---:|---|---:|---|
| Xylolabs/Qwen3.8-27B-NVFP4 | 27B (base, no verificado) | 32.768 | NVFP4 W4A16 / W4A4 | 20,6 GB | apache-2.0 |
| Qwen/Qwen3.8-27B (BF16) | 27B (base, no verificado) | 32.768 | BF16 | No disponible | apache-2.0 |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion introduce degradacion medible: la variante W4A16 presenta un top-1 de 93,65% y una KL media de 0,03496 frente a BF16; la variante W4A4 empeora a 90,15% de top-1 y 0,07394 de KL media, por lo que W4A4 debe usarse solo si la perdida de precision es aceptable.
- Los ficheros se actualizaron el 2026-12-23: los shards 1 a 5 de 6 fueron reemplazados y la configuracion corregida. Las descargas anteriores a esa fecha estan obsoletas y deben repetirse.
- No se documentan los idiomas soportados ni sesgos conocidos en la informacion disponible.
- No se documentan capacidades de tool calling, modo thinking o razonamiento de agentes, por lo que no deben asumirse en produccion sin evaluacion previa.
- El recuento de parametros no esta verificado y no debe usarse para estimar un tamano distinto de pesos o requisitos de VRAM a partir del identificador 27B.
- Para ejecutar con vLLM se requiere una version con soporte de `modelopt_fp4` (probado con 0.35.0rc1.dev1031) y una GPU NVIDIA compatible con NVFP4; en GPUs sin ese formato la cuantizacion no es utilizable directamente.
- La licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el modelo base recae en los terminos de Qwen/Qwen3.8-27B.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Guia de despliegue en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.8-27b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de assets/herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalle de benchmarks: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3.8-27B-NVFP4/blob/main/accuracy-by-size.csv
