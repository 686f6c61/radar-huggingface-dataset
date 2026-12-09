# SHIPAI-IKIM/miracle-english

## Resumen

miracle-english es un modelo de embeddings de frases (sentence-transformers) especializado en dominio médico y clínico en inglés, desarrollado por SHIPAI-IKIM. Se construye mediante fine-tuning del modelo multilingüe intfloat/multilingual-e5-large, un transformer encoder basado en arquitectura XLM-RoBERTa con 559.890.432 parámetros. Su propósito es generar representaciones vectoriales densas de textos clínicos para tareas de similitud semántica, recuperación de información y extracción de características.

El modelo se publica bajo licencia MIT, pero con acceso restringido (gated) en Hugging Face, lo que exige aceptar condiciones antes de su descarga. A fecha de la información disponible no registra descargas ni likes, lo que sugiere un lanzamiento muy reciente o de circulación limitada.

Su relevancia radica en la especialización vertical: los embeddings genéricos rinden peor en terminología médica, abreviaturas clínicas y jerga de historiales, y un modelo afinado sobre corpus clínico en inglés puede mejorar la recuperación semántica en sistemas de búsqueda documental sanitaria, deduplicación de registros o clustering de notas clínicas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa, base de intfloat/multilingual-e5-large) |
| Parámetros totales | 559.890.432 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-large, un encoder XLM-RoBERTa de 24 capas y dimensión oculta 1024, entrenado originalmente con objetivos de contrastive learning sobre pares de textos multilingües. Sobre esa base, SHIPAI-IKIM aplica un fine-tuning orientado a similitud de frases en dominio médico y clínico en inglés, empleando la librería sentence-transformers.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición exacta del dataset clínico, ni si se aplicaron técnicas de minería de negativos duros, destilación o ajuste con DPO. Tampoco se documentan innovaciones técnicas adicionales más allá del propio fine-tuning sobre el modelo base.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica (pipeline sentence-similarity).
- Extracción de características (feature-extraction) para uso como encoder en pipelines posteriores.
- Recuperación densa de información (dense retrieval) en corpus clínicos en inglés.
- Clustering y deduplicación de documentos médicos por similitud vectorial.
- Búsqueda semántica sobre notas clínicas, guías y literatura biomédica en inglés.
- Compatibilidad con text-embeddings-inference y endpoints compatibles de Hugging Face.
- Soporte de tool calling: no disponible (no es un modelo generativo).
- Soporte de agentes y razonamiento multi-paso: no aplica.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Búsqueda semántica en historiales clínicos: indexar notas y recuperar casos similares por significado, no por coincidencia léxica, aprovechando el ajuste sobre terminología médica en inglés.
- Deduplicación de registros de pacientes: calcular similitud coseno entre embeddings para detectar notas o fichas duplicadas en bases de datos sanitarias.
- Clustering de motivos de consulta: agrupar miles de entradas de texto libre en categorías clínicas para analítica poblacional.
- Sistemas RAG sobre guías clínicas: usar el modelo como retriever en un pipeline de recuperación aumentada que alimente a un LLM generativo con fragmentos de protocolos médicos.
- Clasificación de documentos por similitud a prototipos: comparar cada documento con embeddings de referencia de especialidades para etiquetado automático.
- Detección de near-duplicates en literatura biomédica: filtrar abstracts o artículos casi idénticos antes de un proceso de revisión sistemática.
- Enrutamiento de consultas en atención al cliente sanitaria: mapear la consulta del usuario al departamento o protocolo más cercano semánticamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 2,2 GB solo para pesos (559,9 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- VRAM estimada en fp16/bf16: aproximadamente 1,1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; A100, H100 o L4 para despliegues de alto throughput por lotes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores, incluso en fp32.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, Hugging Face Inference Endpoints, vLLM (soporte de embeddings), integración en pipelines con FAISS o Qdrant.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| miracle-english | 559,9 M | no disponible | en | MIT | Restringido (gated) |
| intfloat/multilingual-e5-large | 559,9 M | 512 tokens (modelo base) | multilingüe | MIT | Abierto |
| BAAI/bge-large-en-v1.5 | 335 M | 512 tokens | en | MIT | Abierto |
| sentence-transformers/all-mpnet-base-v2 | 109 M | 384 tokens | en | Apache 2.0 | Abierto |

La ventaja diferencial de miracle-english frente a estos modelos genéricos es su especialización en dominio clínico en inglés; a cambio, pierde la cobertura multilingüe del modelo base y su acceso está restringido.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que puede complicar la automatización de descargas en CI/CD.
- Solo inglés: no cubre otros idiomas pese a derivar de un modelo multilingüe.
- No es un modelo generativo: no produce texto, solo vectores; no admite tool calling ni razonamiento.
- Riesgo de sesgos clínicos: si el corpus de fine-tuning está sesgado hacia una población o subespecialidad, los embeddings pueden infrarepresentar otras.
- Riesgo de degradación fuera de dominio: su rendimiento en textos no médicos puede ser inferior al del modelo base.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base, lo que dificulta justificar su adopción en producción.
- Longitud de contexto no documentada: conviene validar el truncado real antes de indexar documentos largos.
- Uso clínico: no debe emplearse como único criterio en decisiones médicas; requiere supervisión humana y validación regulatoria.

## Enlaces

- Hugging Face: https://huggingface.co/SHIPAI-IKIM/miracle-english
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Librería sentence-transformers: https://www.sbert.net/
- text-embeddings-inference: https://github.com/huggingface/text-embeddings-inference
