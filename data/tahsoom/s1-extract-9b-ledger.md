# Tahsoom/s1-extract-9b-ledger

## Resumen

Tahsoom/s1-extract-9b-ledger es un ajuste fino (finetune) del modelo base Qwen/Qwen3.5-9B-Base, publicado por el usuario Tahsoom en Hugging Face. Se trata de un modelo multimodal de tipo image-text-to-text, es decir, acepta imagenes y texto como entrada y genera texto. El nombre del repositorio sugiere una especializacion en extraccion de datos estructurados ("extract") y contabilidad o registros ("ledger"), aunque la model card no documenta el proceso de ajuste fino ni el dataset empleado.

El modelo hereda la arquitectura de Qwen3.5-9B: un transformer causal hibrido con capas Gated DeltaNet (atencion lineal) combinadas con capas de atencion con compuerta, un FFN de dimension intermedia 12288 y un encoder de vision. Cuenta con 8.955.201.152 parametros segun los pesos en safetensors, una longitud de contexto nativa de 262.144 tokens (extensible hasta 1.010.000) y soporte declarado de 201 idiomas y dialectos en el modelo base.

Es relevante por su tamano contenido (9B) dentro de una generacion de modelos multimodales, lo que lo hace candidato a despliegue en hardware de gama alta consumer o en una sola GPU profesional. Sin embargo, el repositorio no incluye informacion sobre el ajuste fino, los datos de entrenamiento ni evaluaciones propias del modelo ajustado, por lo que su rendimiento real en tareas de extraccion o contabilidad no esta documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con vision encoder: Gated DeltaNet (atencion lineal) + Gated Attention, FFN |
| Parametros totales | 8.955.201.152 (aprox. 9B) |
| Parametros activos | no disponible (no se declara como MoE en la model card) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; compatibilidad declarada con vLLM, SGLang y KTransformers) |
| Idiomas soportados | 201 idiomas y dialectos segun el modelo base (no se documenta el subconjunto del finetune) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM, SGLang, KTransformers |

## Arquitectura y entrenamiento

La arquitectura del modelo base Qwen3.5-9B es un transformer causal hibrido con 32 capas organizadas en 8 bloques de la forma 3 x (Gated DeltaNet -> FFN) + 1 x (Gated Attention -> FFN). Las capas Gated DeltaNet emplean 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128; las capas Gated Attention usan 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. La dimension oculta es 4096, el FFN intermedio es 12288 y el embedding de tokens es 248320 (con padding). El modelo incorpora un encoder de vision con fusion temprana de tokens multimodales y fue entrenado con multi-token prediction (MTP) en varios pasos.

Segun la model card del modelo base, el entrenamiento combina pre-entrenamiento y post-entrenamiento, con aprendizaje por refuerzo escalado en entornos de agentes y una infraestructura de entrenamiento multimodal de casi el 100% de eficiencia respecto al entrenamiento solo de texto. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si el ajuste fino de Tahsoom empleo RLHF o DPO. Tampoco se documenta el proceso de ajuste fino especifico de este repositorio (dataset, hiperparametros, objetivo de entrenamiento), por lo que se desconoce que modificaciones introduce respecto al base.

## Capacidades

- Generacion de texto y razonamiento multimodal: procesa entradas de imagen y texto y genera respuestas de texto.
- Comprension visual: el encoder de vision permite tareas de image-text-to-text (descripcion, extraccion de informacion de imagenes, respuesta a preguntas visuales).
- Razonamiento y conocimiento STEM: el modelo base reporta resultados en MMLU-Pro y MMLU-Redux.
- Codigo y agentes: el modelo base declara paridad con Qwen3 en razonamiento, codigo, agentes y comprension visual.
- Soporte multilingue amplio: 201 idiomas y dialectos en el modelo base.
- Contexto largo: ventana nativa de 262.144 tokens, extensible hasta 1.010.000.
- Compatibilidad con tool calling y function calling: no documentada explicitamente en la informacion disponible.
- Modo thinking: no documentado para este finetune.
- Capacidades de audio: no disponibles.

## Casos de uso

- Extraccion de datos estructurados de documentos escaneados: el modelo puede recibir imagenes de facturas, recibos o albaranes y generar texto estructurado, aprovechando su encoder de vision y su contexto largo para procesar lotes de documentos en una sola llamada.
- Digitalizacion de libros contables y registros: con 262.144 tokens de contexto nativo, puede procesar transcripciones o imagenes de multiples paginas de un libro mayor en una unica sesion y generar resumenes o asientos.
- Atencion al cliente con soporte visual: gestion de conversaciones multi-turno donde el usuario adjunta capturas o fotos, gracias a la entrada image-text-to-text y a la ventana de contexto extendida.
- Analisis de documentos financieros multilingues: el soporte de 201 idiomas del modelo base permite procesar facturas o contratos en distintos idiomas sin cambiar de modelo.
- Asistente de codificacion en pipelines: el modelo base declara capacidades de codigo y agentes; podria integrarse en herramientas de revision o generacion de codigo, aunque el finetune no documenta mejoras especificas en esta area.
- Procesamiento por lotes de imagenes con contexto largo: la combinacion de vision y contexto de hasta 1M tokens permite ingerir catalogos o archivos completos de imagenes y texto en una sola peticion.
- Despliegue en infraestructura propia: al ser apache-2.0 y compatible con vLLM, SGLang y KTransformers, puede servirse en clusters propios sin coste de licencia.

## Benchmarks y rendimiento

Los unicos datos disponibles corresponden al modelo base Qwen3.5-9B, no al finetune de Tahsoom. Se reproducen a continuacion los valores publicados en la model card del base para las metricas disponibles:

| Benchmark | Qwen3.5-9B | Qwen3.5-4B | Qwen3-30BA3B-Thinking-2507 | Qwen3-Next-80B-A3B-Thinking | GPT-OSS-20B | GPT-OSS-120B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 82,5 | 79,1 | 80,9 | 82,7 | 74,8 | 80,8 |
| MMLU-Redux | no disponible en el extracto | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks especificos del modelo ajustado Tahsoom/s1-extract-9b-ledger en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18 GB solo para pesos (8,955 mil millones de parametros x 2 bytes), mas overhead de KV cache y activaciones; se recomienda al menos 24 GB para contexto moderado.
- Cuantizacion a 8 bits: aproximadamente 9 GB de pesos; a 4 bits: aproximadamente 4,5-5 GB de pesos, mas overhead.
- GPU recomendadas: A100 40/80 GB, H100, L40S para contexto largo o lotes grandes; RTX 4090 (24 GB) viable en BF16 con contexto moderado o en cuantizacion para contextos mayores.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) en BF16 con contexto limitado, y en GPUs de 16 GB o menos mediante cuantizacion (sujeto a soporte de la herramienta de despliegue).
- Opciones de despliegue: transformers, vLLM, SGLang, KTransformers (segun la model card del base).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tahsoom/s1-extract-9b-ledger | 8,96B | 262.144 (extensible a 1.010.000) | apache-2.0 | Finetune multimodal de Qwen3.5-9B-Base; sin benchmarks propios |
| Qwen/Qwen3.5-9B (base) | 9B | 262.144 (extensible a 1.010.000) | apache-2.0 | Modelo base; MMLU-Pro 82,5 |
| Qwen3.5-4B | 4B (aprox.) | no disponible | no disponible | Version menor de la familia; MMLU-Pro 79,1 |
| Qwen3-30BA3B-Thinking-2507 | 30B totales (3B activos, MoE) | no disponible | no disponible | MMLU-Pro 80,9 |

La comparativa se limita a los datos publicados en la model card del base; no hay informacion sobre otros finetunes especializados en extraccion de datos con los que contrastar directamente.

## Limitaciones y advertencias

- No se documenta el proceso de ajuste fino: se desconoce el dataset, el objetivo de entrenamiento y las modificaciones respecto al base, lo que impide evaluar su especializacion real en tareas de extraccion o contabilidad.
- No hay benchmarks propios del finetune; los resultados mostrados corresponden al modelo base y no garantizan el rendimiento del ajuste.
- Riesgo de alucinacion inherente a los modelos generativos, especialmente en extraccion de datos estructurados donde los errores pueden propagarse a sistemas contables.
- Sesgos: no documentados para este finetune; el modelo base puede heredar sesgos de sus datos de entrenamiento.
- Idiomas: aunque el base declara 201 idiomas, no se especifica que idiomas conserva o mejora el finetune.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte; conviene revisar la licencia del modelo base enlazada en la model card.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Para produccion en tareas contables o financieras se recomienda validacion humana y verificacion contra fuentes primarias.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tahsoom/s1-extract-9b-ledger
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
