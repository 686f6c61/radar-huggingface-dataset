# Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4 es una cuantizacion weight-only en NVFP4 (W4A16) del modelo Qwen3-Coder-30B-A3B-Instruct de Qwen, orientada a despliegue en GPUs NVIDIA con soporte de FP4 nativo. El modelo original es un transformer MoE (mezcla de expertos) de 30.000 millones de parametros totales y aproximadamente 3.000 millones de parametros activos por token, especializado en generacion de codigo y tareas de agente.

La relevancia de esta version radica en la reduccion de tamano: pasa de 61,067 GB en BF16 a 18,094 GB repartidos en 4 shards de safetensors, lo que permite servir el modelo en hardware de memoria limitada como una NVIDIA DGX Spark. Los expertos MoE enrutados usan FP4 con grupos de 16, mientras que la atencion, los routers, los embeddings, las normalizaciones y la cabeza lm_head se mantienen en BF16/FP32.

La cuantizacion se distribuye en formato safetensors de NVIDIA ModelOpt y se sirve con vLLM, con una perdida de calidad medida mediante KL divergence frente a BF16. La licencia Apache 2.0 se mantiene respecto al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_moe), cuantizacion weight-only W4A16_NVFP4 |
| Parametros totales | 30B (base Qwen3-Coder-30B-A3B-Instruct) |
| Parametros activos | 3B (MoE, dato de la denominacion del modelo base) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de vLLM usa --max-model-len 32768) |
| Tipos de cuantizacion | NVFP4 weight-only (W4A16), expertos en FP4 grupo 16; atencion, routers, embeddings, normas y lm_head en BF16/FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (NVIDIA ModelOpt), 4 shards, 18,094 GB |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer con arquitectura de mezcla de expertos (qwen3_moe) especializado en codigo. Esta version no altera la arquitectura: aplica una cuantizacion weight-only en NVFP4 (4 bits para pesos, activaciones en 16 bits) unicamente sobre los expertos MoE enrutados, con escalas compartidas por grupos de 16. El resto de componentes criticos (atencion, routers, embeddings, normalizaciones y lm_head) permanece en BF16/FP32 para preservar la precision en las partes sensibles del modelo.

La cuantizacion se ha realizado con NVIDIA ModelOpt y se distribuye en safetensors. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset ni fases de RLHF o DPO del modelo base. La model card indica una actualizacion el 2026-12-23 que reemplazo los pesos, compartiendo una unica escala entre las capas que vLLM fusiona.

## Capacidades

- Generacion de texto y codigo en modo conversacional e instructivo.
- Razonamiento multi-paso, adecuado para tareas de agente y encadenamiento de acciones.
- Soporte esperado de tool calling / function calling, heredado del modelo base Qwen3-Coder instruct (no detallado en la informacion proporcionada).
- Capacidad de funcionar como modelo de codigo dentro de pipelines de agentes; la model card incluye un flujo de inicio rapido pensado para agentes de codigo.
- Multilingue: no se especifican idiomas en la informacion proporcionada.
- Capacidades especiales: ninguna anunciada en la model card ademas de la cuantizacion NVFP4 para servido en vLLM.

## Casos de uso

- Asistente de programacion en IDE: el modelo puede completar y refactorizar codigo dentro de un editor usando la API de vLLM, aprovechando la cuantizacion para reducir la huella de memoria en GPUs de gama alta con soporte FP4.
- Agentes autonomos de desarrollo: la combinacion de modelo instruct + tool calling permite encadenar lecturas de repositorio, ejecucion de comandos y edicion, con el peso reducido (18 GB) facilitando su despliegue junto a otros componentes.
- Servicio de generacion de codigo en produccion: sirviendo con vLLM y cuantizacion modelopt (`--quantization modelopt`), permite atender peticiones de generacion de codigo con un throughput aceptable en un nodo NVIDIA DGX Spark.
- Evaluacion y prototipado en harbor de memoria limitada: al reducir el peso a 18 GB, es posible cargar y ejecutar el modelo en hardware consumer de gama alta o en estaciones con memoria compartida CPU/GPU.
- Migracion de codigo entre lenguajes o frameworks: el modelo base Qwen3-Coder esta entrenado para tareas de codigo; con contexto de hasta 32k tokens (segun el ejemplo de vLLM) se pueden procesar ficheros completos.
- Automatizacion de revision de codigo en CI: el modelo puede analizar diffs y proponer correcciones, integrarse como paso de un pipeline y ejecutarse en GPUs con NVFP4 para reducir el coste por inferencia.

## Benchmarks y rendimiento

Los datos disponibles son metricas de cuantizacion frente a BF16, no benchmarks estandar de codigo:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Media KL | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 18,09 GB | 0,03263 | 0,03499 | 0,03222 | 0,03328 | 93,16 % | 6/7 (BF16 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 14,3 | 11,9 |
| BF16, NVIDIA DGX Spark | - | 13,9 | 11,8 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para esta version cuantizada.

## Requisitos de hardware

- Peso total: 18,094 GB en safetensors, repartido en 4 shards.
- VRAM estimada: debe reservarse memoria adicional para KV cache y activaciones; el ejemplo de la model card usa `--gpu-memory-utilization 0.8` en una NVIDIA DGX Spark.
- GPU recomendadas: NVIDIA DGX Spark (memoria compartida CPU/GPU) segun la model card; se requiere soporte de NVFP4/ModelOpt en vLLM.
- Cabe en GPU consumer con NVFP4? No se indica en la informacion proporcionada; la tarjeta no lista GPU consumer compatibles.
- Despliegue: vLLM con `--quantization modelopt` (la model card cita vLLM 0.35.0rc1.dev1031). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

Comando de ejemplo de la model card:

```bash
vllm serve Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4 --quantization modelopt --max-model-len 32768 --gpu-memory-utilization 0.8
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4 | 30B totales / 3B activos (MoE) | 32k en ejemplo de vLLM | Perplejidad 14,3 WikiText-2, 11,9 held-out (NVFP4) | Apache-2.0 | Hugging Face, formatos safetensors ModelOpt |
| Qwen/Qwen3-Coder-30B-A3B-Instruct (BF16) | 30B totales / 3B activos (MoE) | No disponible | Perplejidad 13,9 WikiText-2, 11,8 held-out (BF16) | Apache-2.0 | Hugging Face, safetensors |
| Otras cuantizaciones de Qwen3-Coder-30B-A3B-Instruct | 30B totales | No disponible | No disponible | Apache-2.0 | No disponible |

No se han facilitado datos de modelos comparables alternativos; la tabla recoge unicamente las variantes mencionadas en la informacion disponible.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de calidad: media de KL 0,03328 frente a BF16 y acuerdo top-1 del 93,16 %.
- La perplejidad en WikiText-2 pasa de 13,9 a 14,3 y en held-out de 11,8 a 11,9, lo que supone un impacto modesto pero no nulo.
- El modelo solo esta disponible en formato safetensors de NVIDIA ModelOpt y requiere vLLM con soporte de cuantizacion modelopt; no se mencionan formatos GGUF ni llama.cpp.
- La licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen3-Coder-30B-A3B-Instruct y deben respetarse el NOTICE, LICENSE y MANIFEST del repositorio.
- La model card no detalla sesgos, idiomas ni limitaciones de contexto; la longitud de contexto real no esta confirmada en la informacion proporcionada.
- El reparto de memoria en DGX Spark (CPU/GPU) es especifico de esa plataforma; en GPUs con memoria dedicada el comportamiento puede diferir y no se detalla throughput ni latencia.
- No se han publicado resultados de benchmarks estandar de codigo para esta version cuantizada, por lo que la evaluacion comparativa frente a otras cuantizaciones no es posible con los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-coder-30b-a3b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-Coder-30B-A3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
