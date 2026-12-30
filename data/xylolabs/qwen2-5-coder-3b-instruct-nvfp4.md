# Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4

## Resumen

Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4 es una cuantizacion en formato NVFP4 (W4A16) del modelo Qwen/Qwen2.5-Coder-3B-Instruct, publicada por Xylolabs el 13 de diciembre de 2026 y actualizada el 28 de diciembre de 2026. Se trata de un modelo de 3.000 millones de parametros orientado a generacion de codigo y conversacion, redistribuido con pesos cuantizados a 4 bits para reducir el espacio en disco a 2,18 GB en un unico shard de safetensors.

El problema que resuelve es el despliegue de un modelo de codigo de 3B en GPUs con poca memoria: la cuantizacion NVFP4 generada con ModelOpt (W4A16) mantiene las capas de normalizacion y los pesos de embed_tokens/lm_head en BF16, y segun la model card alcanza una divergencia KL media de 0,01989 frente a la version BF16 en ventanas de 512 tokens, con un 92,86 % de acuerdo top-1. La ventana de contexto que documenta el autor en el comando de arranque es de 32.768 tokens.

Es relevante porque ofrece una via sencilla de servir un modelo de codigo pequeno en hardware modesto (el autor indica planificar para una GPU de 8 GB) mediante vLLM con el backend modelopt_fp4, y porque los pesos cuantizados son compatibles con transformers y text-generation-inference segun las etiquetas del repositorio. La licencia es la Qwen Research License, restringida a uso no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2.5 (Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el modelo base es de 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (valor usado en el comando de arranque de vLLM) |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt), con embed_tokens/lm_head ligados y layer norms en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Qwen Research License (uso no comercial), etiquetada como "other" / "qwen-research" |
| Formato de pesos | safetensors (1 shard, 2,18 GB) |
| Tamano del repositorio | 2,2 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del modelo base Qwen/Qwen2.5-Coder-3B-Instruct (revision 488639f1ff808d1d3d0ba301aef8c11461451ec5). Conserva la arquitectura transformer de Qwen2.5 y sustituye los pesos lineales por pesos NVFP4 cuantizados con ModelOpt en el esquema W4A16, manteniendo las layer norms y los embeddings/lm_head en precision BF16. Los pesos cuantizados ocupan 2,184 GB en un unico archivo safetensors.

No se publica informacion sobre el entrenamiento del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La model card indica que la cuantizacion se genero con ModelOpt y que las capas que vLLM fusiona comparten una unica escala; existe un changelog que documenta un reemplazo de model.safetensors el 23 de diciembre de 2026 por este motivo. Se remite a la model card original de Qwen2.5-Coder-3B-Instruct para el detalle del entrenamiento.

## Capacidades

- Generacion de texto y codigo en un modelo de 3B con ventana de contexto de 32K tokens segun el comando de arranque.
- Modo conversacional (etiqueta "conversational" en el repositorio y base Instruct).
- Compatibilidad con transformers, text-generation-inference y vLLM con backend modelopt_fp4.
- Compatibilidad con inferencia mediante el comando `vllm serve ... --quantization modelopt_fp4 --max-model-len 32768`.
- Etiquetas del repositorio indican uso orientado a codigo y a tareas de generacion de texto en general.
- No se documentan capacidades de vision, audio, tool calling, function calling ni modo de razonamiento explicito en la informacion proporcionada.

## Casos de uso

- Autocompletado y generacion de codigo en un IDE o asistente local: un modelo de 3B cuantizado a NVFP4 cabe en 2,2 GB de pesos y puede servirse en una GPU de 8 GB con vLLM, por lo que es adecuado como asistente local para completar funciones o generar fragmentos en un editor.
- Servicio de texto-a-codigo en un endpoint propio compatible con la API de OpenAI: con vLLM y `--quantization modelopt_fp4` se puede levantar un servidor HTTP local para integraciones de chat y generacion de codigo.
- Relleno y refactorizacion acotados de funciones: el modo Instruct permite dar instrucciones en lenguaje natural sobre un fragmento de codigo y recibir una version reescrita, util en tareas de formateo o traduccion entre lenguajes.
- Resumen y documentacion de codigo: servir el modelo para generar docstrings o comentarios explicativos sobre archivos que quepan en la ventana de 32K tokens.
- Prototipado de pipelines de codigo en entornos de investigacion: al ser la licencia Qwen Research License no comercial, encaja en proyectos academicos o de evaluacion interna sin explotacion comercial.
- Despliegue en hardware tipo DGX Spark o GPU de 8 GB: la model card indica que el comando de arranque se ha probado en una NVIDIA DGX Spark con vLLM 0.35.0rc1.dev499, por lo que es candidato para entornos con memoria compartida CPU/GPU o GPUs de gama baja.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye cifras de divergencia KL y perplejidad para comparar la cuantizacion NVFP4 frente al modelo BF16 en ventanas de 512 tokens, util como referencia para decidir el impacto de la cuantizacion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de la cuantizacion frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K). Los datos disponibles son:

| Metrica | Valor |
|---|---|
| Tamano de pesos NVFP4 | 2,18 GB |
| WikiText-2 KL | 0,02020 |
| Chat KL | 0,01972 |
| Held-out KL | 0,01975 |
| Mean KL | 0,01989 |
| Top-1 agreement | 92,86 % |

| Modelo servido en vLLM | Redondeado | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---|---|---|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 16,3 | 16,7 |
| BF16, NVIDIA DGX Spark | - | 15,9 | 16,5 |

Las ventanas de evaluacion fueron 80 de WikiText-2, 39 de chat y 40 held-out de 512 tokens, segun la model card. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Peso de los pesos NVFP4: 2,18 GB en un unico safetensors; el repositorio ocupa 2,2 GB.
- Cache estimada para un contexto de 32K: 1,2 GB segun la model card.
- Memoria recomendada por el autor: planificar una GPU de 8 GB, ya que hay que sumar los buffers de vLLM a los 2,2 GB de pesos y 1,2 GB de cache.
- GPU probada: NVIDIA DGX Spark, con vLLM 0.35.0rc1.dev499.
- Opcion de despliegue: vLLM con `--quantization modelopt_fp4`, `--max-model-len 32768` y opcionalmente `--gpu-memory-utilization 0.8`.
- Compatibilidad: etiquetado para transformers y text-generation-inference, ademas de vLLM.
- Latencia y throughput: no disponibles.
- Cabe en GPUs de consumo con al menos 8 GB de VRAM (el propio autor recomienda 8 GB), pero no se enumeran modelos concretos adicionales en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de comparativa con otros modelos cuantizados o del mismo tamano en la informacion proporcionada. La unica referencia es el modelo base BF16 Qwen/Qwen2.5-Coder-3B-Instruct, frente al que se miden las metricas de KL y perplejidad de la tabla anterior.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-Coder-3B-Instruct-NVFP4 | Base 3B; no verificado | 32.768 tokens (segun comando de arranque) | KL medio 0,01989; top-1 92,86 % frente a BF16 | Qwen Research License (no comercial) | Hugging Face, transformers, vLLM |
| Qwen/Qwen2.5-Coder-3B-Instruct (BF16) | 3B | No disponible en la informacion | Perplejidad WikiText-2 15,9; held-out 16,5 en DGX Spark | Qwen Research License | Hugging Face |
| Alternativas cuantizadas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia Qwen Research License: restringida a uso no comercial. Cualquier uso en producto o servicio comercial requiere verificar la licencia con Qwen. La model card incluye un archivo NOTICE con mas detalle.
- La model card esta etiquetada con license:other y license_name:qwen-research, lo que puede complicar el cumplimiento en entornos corporativos.
- La cuantizacion introduce degradacion: la perplejidad en WikiText-2 pasa de 15,9 (BF16) a 16,3 (NVFP4) y el acuerdo top-1 es del 92,86 %, por lo que hay una divergencia de alrededor del 7 % respecto a la version de referencia.
- Existe un changelog: el 23 de diciembre de 2026 se reemplazo `model.safetensors` para que las capas que vLLM fusiona compartan escala. Descargas anteriores pueden no ser compatibles con el comando de arranque actual.
- No hay informacion de idiomas soportados ni de sesgos conocidos en la informacion proporcionada.
- Riesgo de alucinacion no cuantificado en la informacion disponible; como modelo de 3B orientado a codigo, conviene validar el codigo generado antes de usarlo en produccion.
- El comando de arranque de ejemplo se ha validado en una NVIDIA DGX Spark con una version concreta de vLLM (0.35.0rc1.dev499); otras versiones o GPUs pueden necesitar ajustes.
- No se documentan capacidades de tool calling, agentes, vision ni modo de razonamiento; no se deben asumir.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-coder-3b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- Grafico de KL media: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/resolve/main/accuracy-mean-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/Qwen2.5-Coder-3B-Instruct-NVFP4/resolve/main/accuracy-top1-dark.png
