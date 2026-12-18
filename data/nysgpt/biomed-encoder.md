# NYSgpt/biomed-encoder

## Resumen

NYSgpt/biomed-encoder es un modelo de embeddings de frases (sentence-transformer) especializado en recuperación densa de literatura biomédica, en concreto preprints de bioRxiv y medRxiv. Lo desarrolla el usuario NYSgpt y se construye como un ajuste fino (finetune) sobre BAAI/bge-m3, un modelo multilingüe de recuperación densa basado en la arquitectura XLM-RoBERTa. El resultado es un encoder que transforma fragmentos de texto biomédico en vectores densos aptos para búsqueda semántica, recuperación aumentada por generación (RAG) y clustering documental en el dominio científico.

El modelo cuenta con 567.754.752 parámetros, un tamaño de repositorio de 2,3 GB en formato safetensors y está etiquetado para inglés (`en`). Su relevancia radica en la especialización vertical: en lugar de usar un encoder generalista, el ajuste sobre corpus de preprints permite capturar terminología, abreviaturas y relaciones semánticas propias de la literatura biomédica, donde los modelos genéricos suelen degradar su rendimiento de recuperación.

La licencia es CC-BY-NC-4.0 y el acceso está restringido (gated), por lo que es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. Esto condiciona su uso a entornos de investigación y evaluación, con restricciones claras para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion via herramientas externas) |
| Idiomas soportados | ingles (`en`) |
| Licencia | cc-by-nc-4.0 |
| Formato de pesos | safetensors |
| Modelo base | BAAI/bge-m3 |
| Libreria | sentence-transformers |
| Pipeline | feature-extraction |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura XLM-RoBERTa heredada de BAAI/bge-m3, un encoder transformer con 567 millones de parámetros. BGE-M3 es conocido por su soporte de recuperación densa, dispersa y multi-vector, pero en este ajuste el modelo se presenta como un encoder de embeddings densos para recuperación (`dense-retrieval`), orientado a la extracción de características (`feature-extraction`).

El entrenamiento consiste en un ajuste fino sobre el modelo base BAAI/bge-m3, según indican las etiquetas `base_model:finetune:BAAI/bge-m3`. La información disponible menciona `CSHL-CPT` como etiqueta asociada al proceso de entrenamiento o al corpus utilizado, pero no se detallan el número de tokens, la composición exacta del dataset, ni si se emplearon técnicas de RLHF, DPO o aprendizaje contrastivo supervisado. Tampoco se especifican innovaciones técnicas adicionales como decodificación especulativa o atención lineal; al tratarse de un encoder de embeddings, la generación de texto no es su función principal.

## Capacidades

- Generación de embeddings densos para recuperación semántica y búsqueda de similitud.
- Especialización en literatura biomédica y preprints de bioRxiv y medRxiv.
- Recuperación densa (`dense-retrieval`) para sistemas RAG y motores de búsqueda semántica.
- Extracción de características (`feature-extraction`) compatible con la librería sentence-transformers.
- Soporte de inglés como único idioma declarado.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles según las etiquetas del Hub.
- No dispone de soporte declarado de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda semántica de preprints biomédicos: indexar artículos de bioRxiv y medRxiv como vectores y recuperar los más relevantes ante consultas en lenguaje natural, aprovechando el ajuste específico al dominio para mejorar la precisión frente a encoders generalistas.
- Sistemas RAG para investigación científica: usar el encoder como recuperador en pipelines de generación aumentada por recuperación, de modo que un LLM responda preguntas sobre literatura biomédica citando fragmentos recuperados por similitud semántica.
- Clustering y mapas temáticos de producción científica: agrupar miles de preprints por similitud de embeddings para detectar áreas emergentes, duplicados o líneas de investigación relacionadas.
- Deduplicación y detección de near-duplicates: comparar embeddings de resúmenes o fragmentos para identificar versiones casi idénticas de un mismo estudio o preprints solapados.
- Recomendación de artículos relacionados: calcular la similitud entre un documento consultado y el resto del corpus para sugerir lecturas afines en una plataforma editorial o repositorio.
- Enrutamiento de consultas en asistentes de soporte científico: clasificar y dirigir preguntas de usuarios hacia secciones concretas de un corpus biomédico mediante recuperación por embeddings.
- Evaluación de similitud semántica en tareas de NLP biomédico: emplear los embeddings como características para clasificación, regresión o análisis de similitud entre pares de textos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en precisión completa (FP32) para los 567 millones de parámetros; en FP16/BF16 alrededor de 1,1-1,2 GB, más el overhead de activaciones y batch.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en FP16; GPU de datacenter como A100, H100 o L4 para indexación a gran escala y alto throughput.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o más de VRAM, incluso con batches moderados.
- Opciones de despliegue: sentence-transformers (Python), Text Embeddings Inference (TEI), y servidores compatibles con endpoints de embeddings; también es posible exportar a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Acceso | Especializacion |
|---|---|---|---|---|---|---|
| NYSgpt/biomed-encoder | 567,75 M | no disponible | en | CC-BY-NC-4.0 | gated | Biomédico (bioRxiv/medRxiv) |
| BAAI/bge-m3 | no disponible en la informacion | no disponible | multilingüe | MIT (según el modelo base) | abierto | Recuperación densa general |
| Modelos biomédicos tipo PubMedBERT | ~110 M | 512 tokens (típico) | en | variable según versión | abierto | Biomédico general |

La comparativa se limita a los datos disponibles: el modelo base BAAI/bge-m3 es multilingüe y de propósito general, mientras que NYSgpt/biomed-encoder se especializa en inglés biomédico con acceso restringido y licencia no comercial. No se dispone de métricas de rendimiento para comparar empíricamente.

## Limitaciones y advertencias

- Licencia CC-BY-NC-4.0: prohíbe el uso comercial; cualquier aplicación en producción con fines lucrativos requiere autorización expresa.
- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face, lo que añade fricción a la integración automatizada y a pipelines de CI/CD.
- Solo inglés: no se declara soporte multilingüe, por lo que su uso con textos en castellano u otros idiomas no está garantizado.
- Especialización estrecha: el ajuste a preprints biomédicos puede degradar el rendimiento en dominios ajenos a la biomedicina.
- Riesgo de sesgo de dominio: el corpus de bioRxiv y medRxiv puede sobrerrepresentar ciertas áreas y sesgar la recuperación hacia temas sobrerrepresentados en preprints.
- Riesgo de alucinación indirecta: como encoder de recuperación, no genera texto, pero los sistemas RAG que lo usen pueden recuperar fragmentos irrelevantes si la consulta queda fuera de dominio.
- Longitud de contexto no disponible: se desconoce el límite exacto de tokens por fragmento, lo que obliga a validar el truncado en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base en las métricas habituales de recuperación (nDCG, Recall@k, MRR).

## Enlaces

- Hugging Face: https://huggingface.co/NYSgpt/biomed-encoder
- Modelo base: https://huggingface.co/BAAI/bge-m3
- Librería sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference
