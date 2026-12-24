# Xylolabs/MiniCPM5-1B-NVFP4

## Resumen

MiniCPM5-1B-NVFP4 es una cuantización en formato NVFP4 (W4A16) del modelo openbmb/MiniCPM5-1B, publicada por Xylolabs. El modelo base es un transformer decoder-only tipo llama de 1.000 millones de parámetros aproximados (el dato exacto de parámetros no está verificada en la ficha), pensado para generación de texto conversacional y despliegue en entornos con recursos limitados. La cuantización se ha realizado con ModelOpt en grupos de 16 pesos y con proyecciones fusionadas que comparten escalas FP4 globales en vLLM.

El problema que resuelve es reducir el peso en disco hasta 1,18 GB (repositorio de 1,2 GB) manteniendo una fidelidad alta frente al original en BF16: una divergencia KL media de 0,05182 y un 87,97% de acuerdo top-1 sobre bloques de 512 tokens de WikiText-2, chat y datos held-out. Es relevante porque permite servir un modelo de 1B con vLLM en una única GPU NVIDIA DGX Spark con `--max-model-len 32768`, algo útil para prototipos de agentes y chatbots en hardware de borde con aceleradores Blackwell.

La licencia es Apache 2.0, heredada de la revisión fijada del modelo upstream, y el formato de pesos es safetensors con cuantización NVFP4 compatible con transformers y con text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia llama según tags; detalles exactos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se debe inferir del tamaño de pesos) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 32768 tokens (valor usado en el ejemplo de `vllm serve` con `--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (4 bits en pesos, 16 bits en activaciones), grupos de 16 pesos, escalas FP4 globales compartidas en proyecciones fusionadas por vLLM |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantización ModelOpt NVFP4) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint openbmb/MiniCPM5-1B en la revisión `ac83f813ba7d`, no un entrenamiento nuevo. La arquitectura subyacente es un transformer decoder-only de la familia llama, según las etiquetas del repositorio; la model card no detalla número de capas, dimensión oculta, número de cabezas ni composición del dataset de entrenamiento del modelo base, por lo que esos datos figuran como no disponibles.

La innovación técnica de esta ficha está en el proceso de cuantización: se aplica ModelOpt NVFP4 con cuantización basada en observación/GPTQ (OBS/GPTQ) en grupos de 16 pesos, y las proyecciones que vLLM fusiona comparten sus escalas FP4 globales. Se publican métricas de fidelidad frente a BF16 sobre 80 bloques de WikiText-2, 40 de chat y 40 held-out de 512 tokens (posiciones 256 a 510 de cada bloque). No hay información sobre RLHF, DPO ni fases de alineamiento en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional en inglés y otros idiomas no especificados (idiomas no disponibles en la ficha).
- Razonamiento y respuesta multi-turno, según la etiqueta `conversational` del repositorio.
- Servido con vLLM mediante la cuantización `modelopt_fp4`, con contexto configurable hasta 32768 tokens.
- Compatibilidad con transformers y text-generation-inference (endpoints compatibles según tags).
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Chatbot de atención al cliente en hardware de borde: con 1,18 GB de pesos y 32768 tokens de contexto, el modelo cabe en una DGX Spark o en una GPU consumer con suficiente VRAM y puede gestionar conversaciones multi-turno locales sin depender de la nube.
- Asistente de código en IDE con presupuesto de memoria reducido: la cuantización W4A16 reduce el peso a una sexta parte del BF16, permitiendo cargar el modelo junto a otras herramientas en una única GPU.
- Clasificación y etiquetado de texto por lotes: el modelo puede procesar lotes de documentos en pipelines offline con vLLM, donde el rendimiento por vatio importa más que la precisión absoluta.
- Prototipado de agentes conversacionales: el contexto de 32k tokens permite incluir historiales largos, instrucciones de sistema extensas y resultados de herramientas en el prompt.
- Evaluación de cuantizaciones: el repositorio publica métricas de KL y perplejidad frente a BF16 en H200 y DGX Spark, lo que lo convierte en un caso de referencia para estudiar el impacto de NVFP4 en modelos de 1B.
- Despliegue en entornos con aceleradores Blackwell: el formato NVFP4 está optimizado para las unidades tensor de cuarta generación de NVIDIA, por lo que es adecuado para servir en DGX Spark o GPUs de la serie B200/RTX 50.

## Benchmarks y rendimiento

Métricas de fidelidad de la cuantización frente a BF16 (bloques de 512 tokens, posiciones 256-510):

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamano en disco | 1.18 GB |
| WikiText-2 KL | 0.04909 |
| Chat KL | 0.05673 |
| Held-out KL | 0.04963 |
| Mean KL | 0.05182 |
| Top-1 agreement | 87.97% |

Perplejidad servida en vLLM (solo pesos redondeados):

| Configuracion | Hardware | WikiText-2 perplexity | Held-out perplexity |
|---|---|---:|---:|
| Xylolabs NVFP4 (W4A16) | NVIDIA H200 | 39.6 | 31.8 |
| BF16 | NVIDIA H200 | 39.0 | 30.7 |
| Xylolabs NVFP4 (W4A16) | NVIDIA DGX Spark | 39.6 | 31.8 |
| BF16 | NVIDIA DGX Spark | 39.0 | 30.7 |
| NVFP4 con activaciones 4 bits | NVIDIA DGX Spark | 44.2 | 36.1 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB para los pesos NVFP4 (1,18 GB) más la caché KV para 32768 tokens y overhead de ejecución; la cifra exacta depende de la arquitectura del modelo base, no disponible.
- GPU recomendadas: NVIDIA H200 y NVIDIA DGX Spark (validadas en la model card); cualquier GPU NVIDIA con soporte de FP4 (Blackwell) o que implemente la cuantización `modelopt_fp4` en vLLM.
- GPU consumer: cabe en GPUs consumer con más de 4 GB de VRAM si se usa una ruta de ejecución compatible con NVFP4; en GPUs sin soporte FP4 sería necesario recurrir a otro formato de cuantización (no se ofrece en este repositorio).
- Opciones de despliegue: vLLM (`vllm serve Xylolabs/MiniCPM5-1B-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`, probado en vLLM 0.35.0rc1.dev499), transformers y text-generation-inference.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/MiniCPM5-1B-NVFP4 | No disponible (base 1B) | 32768 | Apache 2.0 | Hugging Face, vLLM, transformers, TGI |
| openbmb/MiniCPM5-1B (BF16) | 1B (aprox.) | No disponible | Apache 2.0 | Hugging Face |
| Otras cuantizaciones NVFP4 de modelos 1B | No disponible | No disponible | Variable | No disponible |

No se han podido identificar en la información proporcionada alternativas concretas de la misma categoría con datos verificables; los datos de rendimiento de MiniCPM5-1B en BF16 se limitan a las perplejidades de la tabla anterior.

## Limitaciones y advertencias

- Al tratarse de una cuantización W4A16, la fidelidad frente a BF16 no es total: 87,97% de acuerdo top-1 y una divergencia KL media de 0,05182; en tareas sensibles a precisión pueden aparecer degradaciones.
- El uso de activaciones de 4 bits (además de pesos de 4 bits) reduce significativamente la calidad (perplejidad 44,2/36,1 frente a 39,6/31,8); la model card recomienda el modo weights-only.
- Riesgo de alucinación inherente a un modelo de 1B: no se han publicado benchmarks de razonamiento o fidelidad factual en la información disponible.
- Idiomas soportados no disponibles: no se debe asumir un comportamiento multilingüe sin evaluación previa.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la model card indica que la licencia proviene de la revisión fijada del modelo upstream; conviene verificar las notas legales del repositorio.
- El recuento de parámetros del repositorio no está verificado y no debe usarse para estimar el tamaño del modelo original.
- Requiere vLLM con soporte de `modelopt_fp4` (probado en 0.35.0rc1.dev499) o transformers con dicha cuantización; en versiones antiguas puede no cargar.
- No se dispone de información sobre sesgos, datos de entrenamiento ni evaluación de seguridad del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-1B
- Revisión del modelo base: https://huggingface.co/openbmb/MiniCPM5-1B/tree/ac83f813ba7da263c51a9f3ec37c2072597e54af
- Model card upstream: https://huggingface.co/openbmb/MiniCPM5-1B/blob/ac83f813ba7da263c51a9f3ec37c2072597e54af/README.md
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/minicpm5-1b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio del proceso de cuantización (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Métricas en bruto: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/MiniCPM5-1B-NVFP4/blob/main/accuracy-by-size.csv
