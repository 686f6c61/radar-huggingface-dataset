# scilons/SciLaD-M-custom

## Resumen
SciLaD-M-custom es un encoder RoBERTa-base preentrenado desde cero sobre la parte en inglés del corpus SciLaD, una colección de publicaciones científicas de acceso abierto. Lo desarrolla el usuario scilons y lo publica en Hugging Face bajo licencia Apache 2.0. Se trata de un modelo de 124,7 millones de parámetros totales (según los metadatos del Hub; la model card menciona ~110M para la arquitectura RoBERTa-base) pensado como alternativa específica de dominio a RoBERTa y SciBERT para tareas de procesamiento del lenguaje científico.

La diferencia principal frente a otros encoders científicos es que tanto los pesos como el tokenizador se aprenden a partir de SciLaD, lo que produce un vocabulario adaptado a la escritura científica. El modelo se ofrece como reemplazo directo para ajuste fino (fine-tuning) en tareas de NLP científico y como modelo de relleno de máscaras (fill-mask). Su relevancia actual radica en que el corpus de entrenamiento (10,99 millones de publicaciones, 68,7 miles de millones de tokens) y el pipeline de construcción son completamente abiertos, lo que facilita la reproducibilidad y la adaptación a otros dominios.

La longitud de contexto no está declarada de forma explícita en la información disponible; al tratarse de RoBERTa-base, los valores típicos estarían en torno a 512 tokens, pero no se confirma en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder RoBERTa-base (12 capas) |
| Parametros totales | 124.698.201 (metadatos Hub); ~110M segun model card |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no declarada; típica de RoBERTa-base) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion via transformadores) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PyTorch); tamano del repo 2,5 GB |

## Arquitectura y entrenamiento
El modelo es un encoder RoBERTa-base con objetivo de modelado de lenguaje enmascarado (MLM). A diferencia de SciBERT o RoBERTa, en los que solo se ajustan los pesos sobre un tokenizador existente, SciLaD-M-custom entrena desde cero tanto el tokenizador BPE como los pesos. La model card indica que el tokenizador BPE se aprende del corpus SciLaD, generando un vocabulario específico para el dominio científico. Existe un modelo hermano, SciLaD-M-roberta, que reutiliza el tokenizador original de RoBERTa.

El preentrenamiento se realizó sobre la división en texto plano limpio en inglés de SciLaD, publicada como scilons/SciLaD-all-text-v1: 10,99 millones de publicaciones científicas, 68,7 miles de millones de tokens, con una media de ~6 mil tokens por documento. Los datos se obtuvieron mediante un pipeline completamente abierto: instantánea de Unpaywall (14 de junio de 2023), PDFs convertidos a TEI XML con Grobid; arXiv (LaTeX a TEI XML con LaTeXML); PMC/PLOS (JATS XML a TEI XML con Pub2TEI). Se aplicó filtrado de idioma con fastText ponderado (umbral ≥ 0,8 para inglés), heurísticas de calidad de Gopher y eliminación de duplicados cercanos con MinHash (5-gramas, 112 funciones hash, umbral Jaccard del 75 %) mediante Datatrove. No se menciona RLHF ni DPO, lo cual es coherente con un modelo encoder.

## Capacidades
- Relleno de máscaras (masked language modeling) en texto científico en inglés.
- Generación de embeddings contextuales para recuperación, búsqueda semántica o agrupamiento de documentos científicos.
- Ajuste fino para reconocimiento de entidades nombradas (NER) en dominios biomédicos e informática.
- Extracción de PICO (población, intervención, comparación, resultado) en textos clínicos.
- Clasificación de relaciones entre entidades y clasificación de intención de citación.
- Clasificación de área de investigación de artículos.
- Análisis de dependencias sintácticas sobre texto biomédico.
- Soporte de fine-tuning con cabeceras estándar de transformers: AutoModelForTokenClassification, AutoModelForSequenceClassification, AutoModelForMaskedLM.
- No es un modelo generativo; no soporta instrucciones ni generación de texto libre.
- No soporta tool calling ni uso como agente.
- Idiomas: únicamente inglés.

## Casos de uso
- Extracción de entidades biomédicas de artículos: aplicar fine-tuning con AutoModelForTokenClassification sobre datasets como BC5CDR o JNLPBA; el modelo ha declarado F1 de 97,2 y 93,89 respectivamente en sus benchmarks.
- Búsqueda semántica en repositorios de papers: usar los embeddings contextuales del encoder para indexar y recuperar documentos científicos por similitud vectorial, aprovechando que el tokenizador está adaptado a terminología técnica.
- Clasificación de intención de citación en revisiones sistemáticas: ajustar una cabeza de clasificación sobre el corpus SciCite (F1 macro declarado de 83,96) para etiquetar citas por contexto y uso.
- Extracción de PICO en literatura clínica: ajuste fino sobre EBM-NLP (F1 macro declarado de 77,66) para estructurar ensayos y estudios observacionales.
- Clasificación de relaciones químicas en textos farmacológicos: adaptar sobre ChemProt (F1 micro declarado de 83,83) para detectar relaciones entre compuestos y entidades biológicas.
- Agrupamiento temático de publicaciones: generar embeddings de títulos y resúmenes para agrupar trabajos por área de investigación (MAG, F1 macro declarado de 73,01).
- Análisis de dependencias en dominios biomédicos: usar como encoder base para parsers sobre GENIA (LAS 53,33, UAS 57,88), aunque con margen de mejora.

## Benchmarks y rendimiento
Los resultados declarados por el autor en la model-index de la model card son los siguientes. No se han publicado comparaciones con otros modelos en la información disponible.

| Tarea | Conjunto de datos | Metrica | Valor |
|---|---|---|---|
| NER | BC5CDR | F1 (macro) | 97,20 |
| NER | JNLPBA | F1 (macro) | 93,89 |
| NER | NCBI-disease | F1 (macro) | 91,48 |
| NER | SciERC | F1 (macro) | 41,03 |
| Extraccion PICO | EBM-NLP | F1 (macro) | 77,66 |
| Clasificacion de relaciones | ChemProt | F1 (micro) | 83,83 |
| Clasificacion de relaciones | SciERC | F1 (macro) | 81,23 |
| Clasificacion de intencion de citacion | ACL-ARC | F1 (macro) | 64,46 |
| Clasificacion de campo | MAG | F1 (macro) | 73,01 |
| Clasificacion de intencion de citacion | SciCite | F1 (macro) | 83,96 |
| Analisis de dependencias | GENIA | LAS / UAS | 53,33 / 57,88 |

## Requisitos de hardware
- VRAM estimada para inferencia: ~0,5 GB en precisión completa (124,7 M de parámetros en fp32) o ~0,25 GB en fp16/bf16; con activaciones y batch pequeño, en torno a 1-2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM, incluidas RTX 3060, RTX 4090, T4, A100 o H100. Es un modelo muy ligero y no requiere aceleradores de gran tamaño.
- Cabe en GPUs de consumo: sí, en prácticamente cualquier GPU consumer razonable y también en CPU para inferencia puntual.
- Opciones de despliegue: transformers con PyTorch, pipelines de Hugging Face, vLLM no está orientado a modelos MLM, llama.cpp y Ollama no son aptos para un encoder de este tipo. Para serving de embeddings o fill-mask conviene usar transformers o Text Embeddings Inference si se exporta como encoder.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares
No se dispone de tablas comparativas oficiales en la información recibida. A continuación se presentan las alternativas reconocidas por la model card y sus características conocidas fuera del material de referencia; los valores concretos de cada comparación con SciLaD-M-custom no están disponibles en la información proporcionada.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SciLaD-M-custom | 124,7 M | No disponible | Apache 2.0 | Hugging Face (scilons) |
| SciLaD-M-roberta | ~125 M | No disponible | No disponible | Hugging Face (scilons) |
| RoBERTa-base | ~125 M | 512 | MIT | Hugging Face (Facebook AI) |
| SciBERT | ~110 M | 512 | Apache 2.0 | Hugging Face (allenai) |
| SciLaD-M-roberta | No disponible | No disponible | No disponible | Hugging Face (scilons) |

La ventaja diferencial de SciLaD-M-custom frente a SciBERT y RoBERTa-base es su tokenizador específico para escritura científica, pero no se aportan datos comparativos de benchmarks en la información disponible.

## Limitaciones y advertencias
- Solo soporta inglés; no debe usarse con textos en castellano u otros idiomas.
- No es un modelo generativo: no responde a instrucciones ni genera texto libre. Su uso fuera de fine-tuning, embeddings o fill-mask no es el previsto.
- Los benchmarks declarados no están verificados (verified: false en la model-index). Deben considerarse resultados autoinformados por el autor.
- Algunos resultados son notablemente bajos (p. ej., SciERC NER con F1 de 41,03 y GENIA LAS/UAS por debajo de 60), lo que sugiere tareas aún no resueltas o falta de ajuste específico.
- Riesgo de alucinación en fill-mask: las predicciones de tokens enmascarados no están garantizadas semánticamente y requieren validación.
- Uso clínico o diagnóstico: la model card excluye explícitamente usos de alta criticidad clínica sin validación adicional.
- Licencia Apache 2.0 permite uso comercial, pero el usuario debe revisar la procedencia y licencia de los datos de entrenamiento (publicaciones de acceso abierto de Unpaywall, arXiv, PMC y PLOS), así como los datasets de fine-tuning que utilice.
- No se detallan sesgos concretos del modelo, aunque al entrenarse sobre literatura científica en inglés hereda sesgos de la literatura publicada en ese idioma.
- La actualización del repo es posterior a la model card (actualizado en diciembre de 2026), pero no se indica si hubo cambios de pesos; conviene revisar la revisión del repositorio antes de producción.

## Enlaces
- Hugging Face: https://huggingface.co/scilons/SciLaD-M-custom
- Modelo hermano: https://huggingface.co/scilons/SciLaD-M-roberta
- Dataset de entrenamiento: https://huggingface.co/datasets/scilons/SciLaD-all-text-v1
- Paper SciLaD: https://arxiv.org/abs/2512.11192
- Referencia Gopher: https://arxiv.org/abs/2112.11446
- Repositorio Grobid: https://github.com/kermitt2/grobid
- Repositorio Datatrove: https://github.com/huggingface/datatrove
