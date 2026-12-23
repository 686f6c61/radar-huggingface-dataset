# Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4

## Resumen

Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 es una cuantizacion weight-only en NVFP4 (W4A16) del modelo Qwen/Qwen3-30B-A3B-Instruct-2507, publicada por Xylolabs en formato safetensors compatible con NVIDIA ModelOpt. El modelo base es un transformer MoE de Qwen con 30.000 millones de parametros totales y unos 3.000 millones activos por token, orientado a generacion de texto conversacional.

La cuantizacion reduce el peso de 61,067 GB en BF16 a 18,094 GB repartidos en 4 shards, lo que permite servir el modelo con vLLM en hardware con VRAM limitada, como una NVIDIA DGX Spark. Los expertos MoE enrutados usan FP4 con grupos de 16, mientras que atencion, routers, embeddings, normas y lm_head permanecen en BF16/FP32.

Su relevancia actual radica en que demuestra que una cuantizacion FP4 agresiva puede mantener una fidelidad alta frente al BF16 original: KL media de 0,02747 y un 93,87% de acuerdo top-1 sobre ventanas de 512 tokens, con perplejidad en WikiText-2 de 10,0 frente a 9,8 del BF16. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe) |
| Parametros totales | 30B (30.000 millones) |
| Parametros activos | 3B (3.000 millones, MoE A3B) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16), expertos MoE con FP4 en grupos de 16; atencion, routers, embeddings, normas y lm_head en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato NVIDIA ModelOpt), 4 shards, 18,094 GB |

## Arquitectura y entrenamiento

El modelo base Qwen3-30B-A3B-Instruct-2507 es un transformer con arquitectura Mixture-of-Experts: 30.000 millones de parametros totales de los cuales se activan aproximadamente 3.000 millones por token. Esta ficha corresponde a una cuantizacion posterior realizada con NVIDIA ModelOpt en formato NVFP4 weight-only (W4A16), no a un entrenamiento nuevo.

En la cuantizacion, los expertos MoE enrutados se almacenan en FP4 con escalas por grupo de 16, mientras que las capas sensibles (atencion, routers, embeddings, normas y lm_head) se mantienen en BF16/FP32 para preservar la precision. La version del 22 de diciembre de 2026 corrigio las escalas de las capas que vLLM fusiona, de modo que ahora comparten una unica escala; con los ficheros anteriores la salida en vLLM era mucho menos precisa. No se dispone de informacion sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en modo instruct.
- Razonamiento y respuesta a instrucciones complejas (modelo de la familia Qwen3 Instruct).
- Generacion de codigo y matematicas (capacidades heredadas del modelo base; no se detallan en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas no esta informado).
- Modo thinking: no disponible en la informacion proporcionada.
- Vision y audio: no soportados (pipeline text-generation, modelo de texto).
- Ejecucion eficiente: al ser MoE con 3B activos y cuantizacion FP4, el coste por token es bajo en relacion con sus 30B totales.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con hasta 32.768 tokens de contexto, suficiente para historiales largos y documentacion de soporte, con un coste de inferencia reducido gracias a sus 3B parametros activos.
- Asistentes conversacionales en produccion: al ser un modelo instruct con licencia Apache 2.0 y pesos en safetensors compatibles con vLLM, se puede desplegar como servicio de chat interno sin restricciones comerciales.
- Generacion de codigo asistida: el modelo base Qwen3 es conocido por su rendimiento en tareas de programacion; la cuantizacion NVFP4 permite servirlo en una sola GPU con VRAM moderada.
- Procesamiento de documentos largos: con 32.768 tokens de contexto se pueden resumir, extraer informacion o responder preguntas sobre contratos, informes o articulos extensos.
- Clasificacion y extraccion de informacion estructurada: el modelo puede etiquetar textos, extraer entidades o generar JSON a partir de instrucciones, integrándose en pipelines de datos.
- Despliegue en hardware de borde o estaciones de trabajo: los 18,094 GB de pesos permiten ejecutar el modelo en una NVIDIA DGX Spark o en GPUs con 24-32 GB de VRAM, algo inviable con el BF16 de 61 GB.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye metricas de KL y acuerdo top-1 frente a BF16, util para investigar el impacto de FP4 en calidad.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion NVFP4 frente al BF16 original, sobre 80 ventanas de WikiText-2, 39 de chat y 40 held-out de 512 tokens, con las escalas que aplica vLLM:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,09 GB | 0,02448 | 0,03352 | 0,02440 | 0,02747 | 93,87% | 6/7 (BF16 6/7) |

Perplejidad servida en vLLM:

| Configuracion | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 10,0 | 9,4 |
| BF16, NVIDIA DGX Spark | - | 9,8 | 9,2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; los datos anteriores miden fidelidad de la cuantizacion, no capacidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 18,094 GB en NVFP4; con overhead de KV cache y activaciones se recomienda al menos 24 GB para contexto moderado y 32 GB o mas para contexto largo (hasta 32.768 tokens).
- GPU recomendadas: NVIDIA DGX Spark (verificado por el autor con vLLM 0.35.0rc1.dev1031); GPUs con soporte de FP4 y ModelOpt como las de la generacion Blackwell y H100/A100 para el resto de capas en BF16.
- Consumo en GPU de consumidor: los 18,094 GB de pesos caben teoricamente en una RTX 4090 (24 GB) para contexto corto, pero el soporte de FP4/ModelOpt en GPU consumer no esta confirmado en la informacion disponible.
- Opciones de despliegue: vLLM con `--quantization modelopt` (comando verificado por el autor); no se confirma soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4 | 30B (3B activos) | 32.768 | NVFP4 safetensors (18,09 GB) | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-30B-A3B-Instruct-2507 (BF16) | 30B (3B activos) | no disponible en esta ficha | BF16 safetensors (61,067 GB) | Apache 2.0 | Hugging Face |
| NVFP4/Qwen3-30B-A3B-Instruct-2507-FP4 | 30B (3B activos) | no disponible | NVFP4 safetensors | no disponible | Hugging Face |

La comparativa con el BF16 muestra la ganancia de tamano (18,09 GB frente a 61,067 GB) con una perdida de calidad medida (Mean KL 0,02747, Top-1 93,87%). Frente a la version NVFP4/Qwen3-30B-A3B-Instruct-2507-FP4, la model card indica que esta ultima almacena escalas separadas en 5.720 grupos de capa que vLLM fusiona, y que sus puntuaciones reflejan lo que vLLM hace con ese fichero, no la calidad de su redondeo. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar del Qwen3-30B-A3B-Instruct-2507, hereda los sesgos del modelo base.
- Riesgo de alucinacion: presente como en cualquier LLM; la cuantizacion FP4 anade una ligera degradacion (KL media 0,02747, Top-1 93,87% frente a BF16).
- Limitaciones de contexto e idioma: el contexto maximo configurado en el ejemplo es de 32.768 tokens; no se informa de los idiomas soportados.
- Restricciones de licencia: Apache 2.0, permite uso comercial y modificaciones con atribucion; derivado de Qwen/Qwen3-30B-A3B-Instruct-2507 (commit 0d7cf23991f4).
- Caveat de produccion: la version anterior de los pesos tenia escalas incompatibles con la fusion de capas de vLLM y producia salidas mucho menos precisas; es imprescindible usar los ficheros actualizados (22 de diciembre de 2026).
- Dependencia de vLLM: el comando de ejecucion verificado requiere vLLM 0.35.0rc1.dev1031 o superior con `--quantization modelopt`; otros motores de inferencia no estan confirmados.
- Compatibilidad de hardware: el soporte NVFP4/ModelOpt esta orientado a GPUs NVIDIA recientes; el rendimiento en GPUs consumer no esta verificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-30B-A3B-Instruct-2507
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-30b-a3b-instruct-2507-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs (assets y herramientas): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de benchmarks del repo: https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/Qwen3-30B-A3B-Instruct-2507-NVFP4/blob/main/accuracy-by-size.csv
- Cuantizacion NVFP4 alternativa: https://huggingface.co/NVFP4/Qwen3-30B-A3B-Instruct-2507-FP4
