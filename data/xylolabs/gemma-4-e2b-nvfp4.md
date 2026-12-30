# Xylolabs/gemma-4-E2B-NVFP4

## Resumen

Xylolabs/gemma-4-E2B-NVFP4 es una cuantización NVFP4 del modelo multimodal google/gemma-4-E2B, publicada por Xylolabs. Se trata de un checkpoint en formato ModelOpt NVFP4 (W4A16): únicamente los pesos están en 4 bits, mientras que las activaciones permanecen en BF16. El proceso de cuantización se realizó con OBS/GPTQ agrupando los pesos en grupos de 16, y mantiene en BF16 las proyecciones de atención, los pesos de visión y el proyector.

El modelo resuelve el problema de desplegar un modelo de la familia Gemma 4 en GPUs con poca memoria: el checkpoint ocupa 8,0 GB (frente a los ~16 GB que requeriría el BF16 original, según el tamaño del repositorio informado), de modo que entra en una GPU de 12 GB con caché para 32K de contexto. La cuantización está calibrada para preservar la fidelidad respecto al BF16: la divergencia KL media se reduce de 0,06614 en el baseline RTN a 0,02563, con una coincidencia top-1 del 92,60 %.

Es relevante ahora porque permite ejecutar Gemma 4 E2B con pesos de 4 bits en vLLM 0.34.0 y en hardware consumer/NVIDIA con capacidad FP4, con una caída de perplexidad mínima (12,8 frente a 12,5 en WikiText-2). Los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Gemma 4) con visión y proyector; pesos cuantizados NVFP4 (W4A16), proyecciones de atención y visión/proyector en BF16 |
| Parametros totales | no disponible (el conteo de parámetros del repositorio no está verificado) |
| Parametros activos | no disponible (solo si es MoE; no confirmado) |
| Longitud de contexto | 32.768 tokens (`--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 (W4A16) con OBS/GPTQ en grupos de 16 pesos; activaciones en BF16; visión, proyector y atención en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (sharded, 3 archivos) |
| Tamaño del repo | 8,0 GB |
| Modelo base | google/gemma-4-E2B (revisión 433813a66963) |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B, un transformer multimodal de la familia Gemma 4 con capacidades de image-text-to-text (visión). Esta ficha corresponde a un checkpoint derivado, no reentrenado: se ha aplicado cuantización post-entrenamiento NVFP4 con el método OBS/GPTQ en grupos de 16 pesos, usando Format ModelOpt. Las proyecciones de atención, los pesos de la torre de visión y el proyector se conservan en BF16 para no degradar las capacidades multimodales.

No se han publicado en la información disponible datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO). El checkpoint base está fijado a la revisión 433813a669639fd7eaa83155828e9000ed357d53 del repositorio de Google, y la licencia resultante es la del upstream (apache-2.0).

La innovación técnica del checkpoint es la combinación de cuantización de pesos a 4 bits con activaciones en BF16 y una calibración OBS/GPTQ que reduce sustancialmente la divergencia KL frente a un baseline RTN. El 28 de diciembre de 2026, el archivo `model-00003-of-00003.safetensors` fue reemplazado por una versión más precisa; los otros dos archivos no cambiaron.

## Capacidades

- Generación de texto multilingüe: no se especifican los idiomas soportados.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento de cadena de pensamiento y generación de código y matemáticas (capacidades heredadas del modelo base Gemma 4).
- Soporte de tool calling y function calling (heredado del modelo base).
- Uso en agentes y razonamiento multi-paso, con ventana de contexto de 32.768 tokens.
- Despliegue "endpoints_compatible" en vLLM con `--quantization modelopt_fp4`.
- Ejecución en vLLM 0.34.0 en NVIDIA DGX Spark (con `--gpu-memory-utilization 0.15`).
- Sin capacidades de audio documentadas.

## Casos de uso

- Atención al cliente automatizada: con 32.768 tokens de contexto, el modelo gestiona conversaciones multi-turno largas y sigue el hilo de consultas prolongadas; su tamaño de 8 GB permite desplegarlo en una única GPU de 12 GB.
- Análisis de documentos con imágenes (facturas, capturas, formularios): la torre de visión y el proyector se mantienen en BF16, por lo que la extracción image-text-to-text no se degrada por la cuantización.
- Generación de código asistida en entornos de desarrollo: el modelo hereda tool calling y puede integrarse en pipelines de CI/CD o asistentes de IDE que delegan tareas de código con ventana amplia.
- Agentes de razonamiento multi-paso: al soportar 32K de contexto y function calling, se puede usar como motor de un agente que mantenga estado de herramientas y razonamiento intermedio en memoria de contexto.
- Clasificación y etiquetado de texto masivo con despliegue económico: la coincidencia top-1 del 92,60 % respecto a BF16 permite usar la versión NVFP4 en tareas de clasificación a gran escala sin cambiar la infraestructura.
- Prototipado y pruebas en hardware consumer: el checkpoint cabe en una GPU NVIDIA de 12 GB, lo que permite experimentar localmente con un modelo multimodal de Gemma 4 sin clúster.
- Inferencia en DGX Spark o modelos de borde con FP4: la cuantización NVFP4 está optimizada para aceleración de hardware NVIDIA con soporte FP4, con un caché de 0,2 GB para 32K de contexto.

## Benchmarks y rendimiento

Métricas de fidelidad frente a BF16, medidas en PyTorch en una NVIDIA DGX Spark sobre 80 bloques de WikiText-2, 40 de chat y 40 held-out de 512 tokens, todos empezando con etiqueta bos:

| Cuantizacion | Tamaño | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---|---|---|---|---|---|
| Xylolabs NVFP4 (W4A16) | 7,97 GB | 0,02542 | 0,02178 | 0,02967 | 0,02563 | 92,60 % |
| RTN baseline (W4A16) | 7,97 GB | 0,06722 | 0,06080 | 0,07040 | 0,06614 | 88,80 % |

Perplejidad en vLLM 0.34.0 sobre NVIDIA DGX Spark:

| Variante | WikiText-2 perplexity | Held-out perplexity |
|---|---|---|
| Xylolabs NVFP4 | 12,8 | 12,2 |
| BF16 | 12,5 | 11,9 |

No se han publicado en la información disponible resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- Pesos: 8,0 GB en disco/memoria.
- Caché KV para 32K de contexto: 0,2 GB.
- VRAM total recomendada: 12 GB, incluyendo los buffers de vLLM.
- GPU recomendadas: NVIDIA DGX Spark (validado, vLLM 0.34.0) y GPUs NVIDIA con soporte nativo FP4 (Blackwell y superiores para aceleración NVFP4 real; A100/H100/RTX 4090 pueden ejecutar el checkpoint, pero sin aceleración FP4 nativa).
- Cabe en GPUs consumer de 12 GB o superiores (por ejemplo, RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB); en DGX Spark se recomienda `--gpu-memory-utilization 0.15`.
- Despliegue: `vllm serve Xylolabs/gemma-4-E2B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`. No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-NVFP4 | no verificado | 32.768 | NVFP4 W4A16 (safetensors, 8 GB) | apache-2.0 | Hugging Face |
| google/gemma-4-E2B (BF16) | no disponible | no disponible | BF16 (~16 GB) | apache-2.0 | Hugging Face |
| RTN baseline W4A16 (grupo de 16) | no disponible | 32.768 | NVFP4 W4A16 RTN (7,97 GB) | apache-2.0 | Referencia del benchmark |

No se dispone de información sobre otros modelos comparables en la documentación aportada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de precisión: la perplejidad en WikiText-2 sube de 12,5 a 12,8 y la coincidencia top-1 con BF16 es del 92,60 %, con un 7,4 % de tokens que difieren de la referencia.
- Los idiomas soportados no están documentados; conviene validar casos de uso en castellano antes de producción.
- El checkpoint está calibrado para vLLM (`modelopt_fp4`); otros motores (llama.cpp, Ollama, TGI) no están soportados explícitamente.
- La aceleración NVFP4 requiere hardware NVIDIA con soporte FP4; en GPUs sin FP4 el kernel cae a emulación o a un backend alternativo con menor rendimiento.
- Los sesgos del modelo base Gemma 4 no están documentados en esta ficha; persisten al ser una cuantización, no un reentrenamiento.
- Riesgo de alucinación inherente al modelo base; no se ha evaluado con benchmarks estándar en esta versión cuantizada.
- El archivo `model-00003-of-00003.safetensors` fue actualizado el 28-12-2026; si se descargó antes de esa fecha, es recomendable volver a descargarlo.
- Uso comercial permitido bajo apache-2.0, pero debe verificarse la licencia y los avisos del upstream fijado en la revisión 433813a66963.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Revisión upstream fijada: https://huggingface.co/google/gemma-4-E2B/tree/433813a669639fd7eaa83155828e9000ed357d53
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/gemma-4-e2b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantización Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks crudos: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precisión por tamaño: https://huggingface.co/Xylolabs/gemma-4-E2B-NVFP4/blob/main/accuracy-by-size.csv
