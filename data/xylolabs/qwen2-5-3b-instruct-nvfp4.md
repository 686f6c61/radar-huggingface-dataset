# Xylolabs/Qwen2.5-3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-3B-Instruct-NVFP4 es una version cuantizada a NVFP4 (4 bits en peso, activaciones en 16 bits) del modelo Qwen2.5-3B-Instruct de Alibaba Qwen. Desarrollada por Xylolabs mediante ModelOpt, comprime el modelo base a 2,18 GB en un unico shard manteniendo los layer norms y los `embed_tokens`/`lm_head` (con pesos atados) en BF16. Su proposito es permitir la ejecucion del Qwen2.5-3B Instruct en GPUs con soporte nativo de FP4 (Blackwell), como la NVIDIA DGX Spark, con una perdida de precision medida muy contenida.

El modelo resuelve el problema de desplegar un asistente conversacional de 3.000 millones de parametros con contexto de 32.768 tokens en hardware de memoria limitada y con aceleracion FP4, algo relevante a medida que se popularizan GPUs con tensor cores de cuarta generacion de NVIDIA. La cuantizacion W4A16 NVFP4 combina pesos de 4 bits con escalas por bloque y activaciones en BF16, lo que reduce el peso a 2,18 GB frente a los ~6 GB del BF16 original.

La relevancia actual radica en que es un checkpoint recien actualizado (23 de diciembre de 2026, con reemplazo de `model.safetensors` para alinear escalas compartidas en vLLM) y en que incluye metricas detalladas de divergencia KL frente al BF16 original, un nivel de rigor poco comun en quants comunitarios. Su licencia Qwen Research impide el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decodificador (Qwen2.5), cuantizado NVFP4 W4A16 |
| Parametros totales | ~3.000 millones (modelo base Qwen2.5-3B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (configurado via `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (pesos 4 bits, activaciones 16 bits), ModelOpt; escalas compartidas en capas fusionadas por vLLM; embeddings y layer norms en BF16 |
| Idiomas soportados | no disponibles (no declarados en la model card) |
| Licencia | Qwen Research License (uso no comercial unicamente) |
| Formato de pesos | safetensors (1 shard, 2,18 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion posterior al entrenamiento del modelo Qwen2.5-3B-Instruct de Alibaba, una arquitectura Transformer decodificadora de 3.000 millones de parametros con RoPE, GQA y ventana de contexto nativa que en esta version se sirve con 32.768 tokens. La cuantizacion se ha realizado con NVIDIA ModelOpt en modo `W4A16_NVFP4`: los pesos de las capas lineales se almacenan en FP4 con escalas por bloque, mientras que las activaciones se mantienen en 16 bits. Los `embed_tokens` y `lm_head` estan atados y permanecen en BF16, igual que los layer norms, para limitar la degradacion.

No se dispone de informacion sobre el proceso de entrenamiento original del modelo base en la model card (numero de tokens, composicion del dataset, RLHF/DPO); esos datos corresponden a la model card upstream de Qwen/Qwen2.5-3B-Instruct, no incluidos en la informacion proporcionada. La innovacion tecnica del checkpoint es la cuantizacion NVFP4 y la verificacion numerica: el autor publica divergencia KL y acuerdo top-1 frente al BF16 con las escalas que aplica vLLM, y en la revision del 23 de diciembre de 2026 se alinearon las escalas de las capas que vLLM fusiona en un unico `model.safetensors`.

## Capacidades

- Generacion de texto conversacional multirronda e instrucciones generales, heredadas del Qwen2.5-3B-Instruct.
- Razonamiento, resolucion de problemas y matematicas a escala de modelo de 3.000 millones.
- Generacion y edicion de codigo en multiples lenguajes, con soporte de instrucciones estructuradas.
- Tool calling / function calling y plantillas de chat propias de Qwen2.5-Instruct.
- Capacidades multilingues del modelo base (idiomas concretos no declarados en esta model card).
- Despliegue compatible con vLLM (`--quantization modelopt_fp4`) y con Text Generation Inference (`text-generation-inference`, tag `endpoints_compatible`).
- No se han declarado capacidades de vision, audio o modo de razonamiento extendido (etiquetas think) para esta version cuantizada.

## Casos de uso

- Asistencia conversacional de contexto largo en GPU Blackwell: con 32.768 tokens de ventana y 2,18 GB de pesos, se pueden mantener conversaciones de varias decenas de turnos o procesar documentos largos en una sola pasada, algo util en entornos DGX Spark u otras GPUs con memoria compartida CPU-GPU.
- Prototipado local de agentes con function calling: el modelo soporta tool calling y puede encadenar llamadas a herramientas para tareas de automatizacion (reservas, consultas a APIs, integracion en flujos MCP) en una GPU de 16-24 GB.
- Generacion de codigo en pipelines internos: el checkpoint puede servir de asistente de autocompletado y revision de codigo en entornos sin requisito comercial, integrándose con APIs OpenAI-compatibles de vLLM.
- Analisis de documentos extensos: con la ventana de 32.768 tokens se pueden resumir contratos, extraer entidades o responder preguntas sobre informes sin trocear el input.
- Evaluacion de cuantizacion e investigacion: el autor publica respuestas a 7 preguntas (5/7 frente a 6/7 del BF16) y metricas de KL por ventana de 512 tokens, lo que lo convierte en un banco de pruebas para estudiar la perdida de fidelidad de NVFP4 frente a BF16.
- Chatbot interno de atencion al desarrollador en empresas/instituciones: al ser uso no comercial, encaja en I+D, docencia o demostraciones fuera de productos comerciales.
- Demos de bajo coste de memoria: para ejecutar un instruct de 3B en un entorno compartido con poca GPU-VRAM, frente a los ~6 GB en BF16.

## Benchmarks y rendimiento

Metricas de fidelidad frente al BF16 sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas held-out de 512 tokens, con las escalas que aplica vLLM:

| Metrica | Valor |
|---|---:|
| Tamano del checkpoint | 2,18 GB |
| WikiText-2 KL | 0,03435 |
| Chat KL | 0,08575 |
| Held-out KL | 0,03055 |
| Mean KL | 0,05021 |
| Acuerdo top-1 | 90,98% |
| Respuestas correctas | 5/7 (BF16: 6/7) |

Perplejidad servida en vLLM (NVIDIA DGX Spark):

| Configuracion | WikiText-2 | Held-out |
|---|---:|---:|
| Xylolabs NVFP4 | 13,4 | 11,3 |
| BF16 | 13,1 | 11,2 |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 2,18 GB; sumando cache KV para 32.768 tokens y margen de activaciones, el consumo tipico sera de aproximadamente 4-6 GB con `--max-model-len 32768`. Con contextos cortos puede bajar a 3-4 GB.
- GPU recomendadas: NVIDIA DGX Spark (Blackwell, escenario probado por el autor con vLLM 0.35.0rc1.dev499); GPUs con soporte nativo FP4 de la generacion Blackwell (GB200, B100/B200 o equivalentes) son las que aprovechan la aceleracion real; en otras GPUs el kernel puede no estar disponible.
- Cabe en GPU de consumo: si, en GPUs NVIDIA de 8 GB o mas (RTX 3060/4060/4070/4090) siempre que el runtime soporte NVFP4; el autor solo verifica ejecucion en DGX Spark, por lo que la compatibilidad comercial no esta garantizada.
- Opciones de despliegue: vLLM (`--quantization modelopt_fp4`, probado), Text Generation Inference (compatible por tag `endpoints_compatible`), transformers (por `library_name: transformers`, con kernels NVFP4); llama.cpp/Ollama no estan documentados para este formato.
- Latencia y throughput: no disponibles en la model card; solo se indica que el checkpoint es W4A16 NVFP4 optimizado para el backend FP4 de vLLM. La opcion `--gpu-memory-utilization 0.8` se usa en DGX Spark porque CPU y GPU comparten memoria alli.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-NVFP4 | ~3B | 32.768 | NVFP4 W4A16 (2,18 GB) | Qwen Research (no comercial) | HF, 622 descargas, actualizado 2026-12-27 |
| Qwen/Qwen2.5-3B-Instruct (BF16) | ~3B | 32.768 (en la version base) | BF16 (~6 GB) | Qwen Research | HF oficial |
| Qwen2.5-3B-Instruct en GGUF (llama.cpp) | ~3B | no disponible | Q4_0/Q4_K_M (~2 GB) | Qwen Research | multiples repos comunitarios |
| Otras cuantizaciones del mismo modelo (AWQ/GPTQ) | ~3B | 32.768 | W4A16 INT4 | segun repo | segun repo |

Comparado con la version BF16, NVFP4 reduce el peso un 60-65% (~6 GB a 2,18 GB) con 90,98% de acuerdo top-1 y Mean KL de 0,050; frente a cuantizaciones GGUF Q4_K_M el tamano es similar, pero NVFP4 requiere GPU Blackwell y vLLM para aprovecharse, mientras que GGUF es portable a CPU y GPUs NVIDIA/AMD sin tensor cores FP4. No se dispone de comparativas publicadas frente a AWQ/GPTQ de este mismo modelo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: heredados de Qwen2.5-3B-Instruct; no hay analisis de sesgos en la model card.
- Riesgo de alucinacion: propio de un modelo de 3.000 millones; la cuantizacion introduce una divergencia media KL de 0,050, con un peor caso en chat (KL 0,08575) frente a WikiText-2 (0,03435), por lo que conviene validar respuestas en produccion.
- Contexto e idioma: la ventana configurada es de 32.768 tokens, pero no se declaran idiomas soportados en esta version; para uso multilingue hay que verificar el comportamiento real.
- Licencia restrictiva: Qwen Research License, uso no comercial unicamente (ver `LICENSE` y `NOTICE`). No puede integrarse en productos comerciales sin licencia adicional.
- Compatibilidad de runtime: el checkpoint solo se ha probado con vLLM `modelopt_fp4` en DGX Spark (vLLM 0.35.0rc1.dev499); en otras GPUs sin soporte NVFP4 o en versiones de vLLM sin `--quantization modelopt_fp4` puede no cargar.
- Versionado: el 23 de diciembre de 2026 se reemplazo `model.safetensors` para compartir escala entre las capas que vLLM fusiona; descargas antiguas deben actualizarse por incompatibilidad de escalas.
- Parametros sin verificar: el recuento de parametros de la tarjeta no esta verificado; no debe inferirse VRAM a partir de el.
- Advertencia de despliegue: en DGX Spark se recomienda `--gpu-memory-utilization 0.8` porque la CPU comparte memoria; sin esto puede producir OOM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Guia de ejecucion en el Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen2.5-3b-instruct-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio de assets de Xylolabs (referenciado en la cabecera): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Grafica de KL medio: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafica de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/resolve/main/accuracy-top1-dark.png
