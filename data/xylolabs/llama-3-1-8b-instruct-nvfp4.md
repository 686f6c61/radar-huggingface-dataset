# Xylolabs/Llama-3.1-8B-Instruct-NVFP4

## Resumen

Llama-3.1-8B-Instruct-NVFP4 es una cuantización NVFP4 (formato de punto flotante de 4 bits con escalas de bloque, compatible con ModelOpt) de meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs. El modelo base de Meta es un transformer decoder-only denso de 8.000 millones de parámetros con 128.000 tokens de contexto; esta versión reduce el peso de los ficheros a 6,03 GB mediante 224 proyecciones lineales cuantizadas en W4A16.

El modelo resuelve un problema muy concreto de despliegue: servir un Llama 3.1 8B Instruct con calidad cercana a BF16 en GPUs de 16 GB de VRAM, donde la versión en BF16 (unos 16 GB solo de pesos) no cabe. Según la model card, la divergencia KL media frente a BF16 es de 0,03255 y la coincidencia top-1 es del 91,67 %, con una perplejidad en WikiText-2 de 11,7 frente a 11,3 en BF16 cuando se sirve en vLLM (escalas solo en pesos).

Es relevante ahora porque los formatos FP4 de NVIDIA empiezan a estar disponibles en GPUs de datacenter e incluso en equipos compactos como la DGX Spark, y este repositorio ofrece una receta de servicio verificada con vLLM (`--quantization modelopt_fp4`) junto con métricas de degradación medibles y reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso con atención por grupos (GQA), basado en Llama 3.1 |
| Parametros totales | 8.030 millones (según el modelo base Llama 3.1 8B Instruct, no desglosados en la ficha) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens en el modelo base; la card menciona 32K de caché en su ejemplo de VRAM |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos en FP4 con escalas de bloque, activaciones en 16 bits), generados con ModelOpt; etiqueta 8-bit y cuantizaciones propias en el repositorio |
| Idiomas soportados | No disponibles en la model card (heredados del modelo base Llama 3.1, sin listado explícito) |
| Licencia | Llama 3.1 Community License (incluye Acceptable Use Policy) |
| Formato de pesos | safetensors (dos shards, 6,03 GB en total) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B Instruct: transformer decoder-only denso con Grouped Query Attention, RoPE, función de activación SwiGLU y normativa RMSNorm de pre-norma. No hay innovaciones arquitectónicas propias de Xylolabs; el trabajo consiste en la conversión y cuantización de los pesos mediante NVIDIA ModelOpt, con 224 proyecciones lineales cuantizadas en NVFP4 y un fichero unificado en el que las capas que vLLM fusiona comparten una única escala.

El entrenamiento del modelo base no se detalla en la información disponible (Llama 3.1 8B Instruct se entrenó con SFT y RLHF/DRO en el proceso original de Meta, pero la card no aporta cifras de tokens ni composición del dataset). En cuanto a la cuantización, la card muestra métricas de fidelidad frente a BF16 calculadas sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas de held-out de 512 tokens, aplicando las escalas que usa vLLM. El changelog indica que el 22 de diciembre de 2026 se reemplazaron ambos shards para compartir escalas en capas fusionadas y eliminar las escalas de activación, por lo que hay que descargar de nuevo los ficheros antiguos.

## Capacidades

- Generación de texto conversacional (modelo Instruct con plantilla de chat de Llama 3)
- Razonamiento de múltiples pasos y seguimiento de instrucciones complejas
- Generación de código y explicaciones técnicas
- Capacidades matemáticas básicas y razonamiento simbólico (heredadas del modelo base)
- Tool calling y function calling, gracias al formato de herramientas incluido en Llama 3.1 Instruct
- Soporte de conversaciones multi-turno con contexto largo (hasta 128.000 tokens en el modelo base)
- Capacidades multilingües limitadas al modelo base, sin lista explícita en la card
- Compatible con `text-generation-inference` y con endpoints compatibles (etiquetas del repositorio)
- No incluye visión, audio ni modo de razonamiento separado; es un modelo de solo texto

## Casos de uso

- Atención al cliente automatizada: con hasta 128.000 tokens de contexto en el modelo base, se pueden mantener conversaciones largas con historial extenso y documentos de referencia, siempre que el despliegue reserve la caché de KV correspondiente (4,3 GB para 32K tokens según la card).
- Asistentes de código autónomos en pipelines de CI/CD: el soporte de tool calling permite al modelo invocar herramientas de compilación, lanzar pruebas o consultar repositorios desde un agente orquestado con vLLM.
- Servicio en GPUs de 16 GB de VRAM: el tamaño de 6,03 GB de pesos hace viable desplegar un asistente de 8B en tarjetas consumer de 16 GB (por ejemplo, RTX 4090 o RTX 5080) donde BF16 no cabe.
- Inferencia de borde en DGX Spark: la card reporta pruebas en DGX Spark con perplejidad de 11,6 en WikiText-2, por lo que es apta para equipos compactos de escritorio con un solo nodo.
- Resumen y análisis de documentos largos: con ventanas de 32K tokens se pueden procesar informes, contratos o transcripciones en una sola pasada, sin troceado agresivo.
- Generación de respuestas estructuradas en pipelines de datos: el prompt de herramientas de Llama 3.1 permite emitir JSON o llamadas a funciones de forma fiable para extracción de información.
- Prototipado rápido de agentes: la receta `vllm serve Xylolabs/Llama-3.1-8B-Instruct-NVFP4 --quantization modelopt_fp4` arranca con un solo comando en vLLM 0.35.0 sobre una H200, útil para pruebas de concepto antes de escalar.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente a BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6,03 GB | 0,03424 | 0,03006 | 0,03335 | 0,03255 | 91,67 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 11,7 | 13,0 |
| BF16, NVIDIA H200 | - | 11,3 | 12,7 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 11,6 | 13,0 |
| BF16, NVIDIA DGX Spark | - | 11,3 | 12,7 |

Además, la card indica que con activaciones de 4 bits en la DGX Spark la perplejidad sube a 12,2 (WikiText-2) y 13,8 (held-out). No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM estimada: la card recomienda planificar 16 GB de GPU; los pesos ocupan 6,0 GB y la caché de KV para 32K tokens añade 4,3 GB, más los buffers de vLLM.
- GPUs recomendadas por el autor: NVIDIA H200 y NVIDIA DGX Spark, ambas con métricas medidas. No se citan A100, H100 ni RTX en la card.
- Compatibilidad consumer: al requerir 16 GB de VRAM según la card, cabe en tarjetas de 16 GB o más si el soporte de NVFP4 está disponible en el runtime; el repositorio no confirma compatibilidad con GeForce.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4` (receta oficial); las etiquetas incluyen `text-generation-inference` y `endpoints_compatible`, pero no hay comando verificado para TGI ni GGUF/llama.cpp/Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.
- Otras herramientas citadas: `vllm-project/vllm` y el Model Zoo de Xylolabs con su guía de ejecución.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Llama-3.1-8B-Instruct-NVFP4 | 8,03B (denso) | 128K (base); 32K en ejemplo de VRAM | NVFP4 W4A16, safetensors (6,03 GB) | Llama 3.1 Community | Hugging Face, 761 descargas |
| meta-llama/Llama-3.1-8B-Instruct | 8,03B (denso) | 128K | BF16, safetensors (~16 GB) | Llama 3.1 Community | Hugging Face (oficial) |
| Otras cuantizaciones del mismo base (p. ej. AWQ/GPTQ INT4) | 8,03B (denso) | 128K | INT4/INT8 | Depende del publicador | Repositorios comunitarios |
| Modelos 7B-9B alternativos (Mistral 7B Instruct, Qwen2.5 7B Instruct) | ~7-8B | 32K-128K | BF16/INT4/GGUF | Apache 2.0 | Hugging Face |

La información disponible no incluye comparativas con modelos alternativos publicadas por el autor; la tabla refleja únicamente las alternativas conocidas de la misma categoría y categoría de licencia.

## Limitaciones y advertencias

- Riesgo de alucinación inherente al modelo base Llama 3.1 8B Instruct, no mitigado por la cuantización.
- Degradación medible frente a BF16: perplejidad 11,7 frente a 11,3 en WikiText-2 y coincidencia top-1 del 91,67 %, por lo que no es equivalente exacto al modelo original.
- La cuantización NVFP4 con 4 bits en activaciones (no solo pesos) empeora notablemente la perplejidad (12,2 / 13,8 en DGX Spark), según la propia card.
- Requiere soporte de NVFP4/ModelOpt en el runtime: el autor solo valida vLLM 0.35.0 con `--quantization modelopt_fp4`; otros runners (llama.cpp, Ollama, TGI no verificado) pueden no funcionar.
- La card no lista idiomas soportados explícitamente; el comportamiento multilingüe se hereda del base y puede degradarse más que en BF16.
- La licencia Llama 3.1 Community impone condiciones comerciales (límite de usuarios mensuales para algunos usos y política de uso aceptable en `USE_POLICY.md`); no es Apache ni MIT.
- Los shards se reemplazaron el 2026-12-22 (escalas compartidas en capas fusionadas, sin escalas de activación): descargas anteriores quedan obsoletas y hay que rehacerlas.
- El repositorio tiene 0 me gusta y 761 descargas, con autor no verificado por la comunidad; conviene validar la calidad en el propio caso de uso antes de producción.
- La arquitectura y el entrenamiento no están documentados en la ficha del repositorio; cualquier dato sobre tokens de entrenamiento o dataset del base es externo a esta información.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs citado en la card: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
