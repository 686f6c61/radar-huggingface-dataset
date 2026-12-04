# SusanHill/zils-mini-nx1

## Resumen

zils-mini-nx1 es un ajuste fino mediante LoRA del modelo zackyalgiffari/nexus-decision-4b, que a su vez es un fine-tune de Qwen/Qwen3.5-4B. Lo desarrolla el usuario SusanHill y está orientado a tareas de decisión: clasificación, razonamiento de sentido común, análisis de sentimiento, inferencia de lenguaje natural y enrutamiento de consultas. El modelo hereda la arquitectura transformer densa de la familia Qwen3.5 y cuenta con 4.539.265.536 parámetros totales, según los pesos en safetensors del repositorio.

El modelo se distribuye bajo licencia Apache-2.0 y el repositorio ocupa 9,1 GB, lo que sugiere pesos en precisión completa (probablemente bfloat16 o float32) para un modelo de aproximadamente 4,5 mil millones de parámetros. La model card describe el entrenamiento sobre "public train-split decision items", es decir, conjuntos de datos públicos de tareas de clasificación y razonamiento, incluyendo tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), tareas de artes (emoción, ironía, sarcasmo, sentimiento), lenguaje (MNLI, ANLI, RTE, STS-B) y recuperación (20 Newsgroups, Banking77, QNLI, CLINC).

Es relevante por su especialización: en lugar de ser un modelo generalista, está afinado para producir decisiones estructuradas y clasificaciones sobre dominios concretos, lo que lo hace útil como componente de enrutamiento o clasificación dentro de pipelines de agentes. La información pública disponible es escasa (19 descargas, 0 likes, sin pipeline declarado ni idiomas especificados), por lo que muchos datos técnicos deben considerarse no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (herencia de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (custom_code) |

## Arquitectura y entrenamiento

El modelo es un fine-tune LoRA sobre zackyalgiffari/nexus-decision-4b, que a su vez deriva de Qwen/Qwen3.5-4B. Por tanto, la arquitectura subyacente es la de un transformer denso de la familia Qwen3.5 con aproximadamente 4,5 mil millones de parámetros. El repositorio incluye código personalizado (tag `custom_code`), lo que implica que la carga del modelo requiere confiar en implementaciones del autor y no únicamente en la clase estándar de transformers.

El entrenamiento se realizó sobre conjuntos de datos públicos de "train-split" orientados a decisiones, abarcando tool calling (Glaive), razonamiento (SIQA, PIQA, CSQA, GSM8K, BIG-bench), tareas afectivas y pragmáticas (emoción, ironía, sarcasmo, sentimiento), inferencia de lenguaje natural (MNLI, ANLI, RTE, STS-B) y clasificación/recuperación (20 Newsgroups, Banking77, QNLI, CLINC). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO. La model card no detalla innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento de sentido común sobre tareas tipo SIQA, PIQA y CSQA.
- Clasificación y decisión estructurada en dominios de lenguaje natural (MNLI, ANLI, RTE, STS-B).
- Análisis de sentimiento, emoción, ironía y sarcasmo.
- Tool calling / function calling, entrenado con datos de Glaive.
- Enrutamiento y clasificación de consultas en dominios de recuperación (Banking77, CLINC, QNLI, 20 Newsgroups).
- Razonamiento matemático básico (GSM8K) y tareas de BIG-bench.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Modo de razonamiento extendido (thinking): no disponible en la información.

## Casos de uso

- Enrutamiento de consultas en atención al cliente: el modelo puede clasificar tickets entrantes en categorías de dominio (por ejemplo, las 77 intenciones de Banking77) y derivarlos al flujo adecuado, aprovechando su entrenamiento específico en clasificación de intenciones.
- Clasificación de sentimiento y emoción en reseñas: útil para priorizar quejas o detectar sarcasmo e ironía en comentarios de usuarios, gracias al ajuste sobre datasets afectivos.
- Componente de decisión en agentes: puede actuar como "router" que decide qué herramienta invocar en un pipeline de tool calling, dado su entrenamiento con Glaive.
- Inferencia de lenguaje natural para validación de respuestas: permite comprobar si una premisa implica una hipótesis (MNLI/ANLI/RTE) en sistemas de verificación de hechos o QA.
- Filtrado y categorización de documentos: clasificación de noticias o textos en categorías temáticas (20 Newsgroups) para pipelines de ingestión y etiquetado.
- Razonamiento de sentido común en asistentes: resolución de preguntas cotidianas (PIQA, SIQA, CSQA) en bots de soporte o educativos.
- Preprocesado en pipelines de datos: etiquetado automático de grandes volúmenes de texto antes de un entrenamiento posterior o de un análisis.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 9 GB solo para pesos, más overhead de activaciones y caché KV (estimación orientativa, no confirmada por el autor).
- VRAM estimada en cuantización de 8 bits: alrededor de 4,5-5 GB; en 4 bits: alrededor de 2,5-3 GB (estimaciones teóricas, no hay cuantizaciones publicadas).
- GPU recomendadas: A100 o H100 para producción en precisión completa; RTX 4090 (24 GB) para inferencia en bf16 con margen; RTX 3090/4080 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más usando cuantización; en 24 GB en bf16.
- Opciones de despliegue: al requerir `custom_code`, la carga vía vLLM, TGI o llama.cpp no está garantizada sin adaptación; transformers con `trust_remote_code=True` es la vía más directa. Ollama/llama.cpp requerirían conversión a GGUF no publicada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| zils-mini-nx1 | 4,54 B | No disponible | Apache-2.0 | Hugging Face (19 descargas) |
| zackyalgiffari/nexus-decision-4b (base) | ~4 B (no confirmado) | No disponible | Apache-2.0 (según card) | Hugging Face |
| Qwen/Qwen3.5-4B (raíz) | ~4 B | No disponible | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Información pública muy escasa: sin pipeline declarado, sin idiomas especificados, sin benchmarks y con solo 19 descargas, lo que dificulta evaluar su calidad real.
- Riesgo de alucinación inherente a los modelos de 4 B parámetros, especialmente en tareas de razonamiento abierto y matemáticas.
- El ajuste está sesgado hacia las tareas de decisión del dataset de entrenamiento; su rendimiento en generación libre puede degradarse respecto al modelo base.
- Requiere `trust_remote_code=True` por el tag `custom_code`, lo que implica ejecutar código del autor y revisar su procedencia antes de usarlo en producción.
- No hay cuantizaciones oficiales (GGUF, AWQ, GPTQ) publicadas, lo que limita el despliegue en entornos con poca VRAM.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base y de los datasets de entrenamiento (algunos como Glaive o BIG-bench tienen condiciones propias).
- Sin información sobre sesgos demográficos o culturales; no se han publicado evaluaciones de seguridad.
- La fecha de creación (2026-12-01) y la ausencia de documentación adicional sugieren un proyecto experimental, no un modelo listo para producción sin validación propia.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-mini-nx1
- Modelo base: https://huggingface.co/zackyalgiffari/nexus-decision-4b
- Modelo raíz: https://huggingface.co/Qwen/Qwen3.5-4B
