# phongvt/uit-embedding-ft

## Resumen

`phongvt/uit-embedding-ft` es un modelo de embeddings de frases (sentence transformer) obtenido mediante ajuste fino supervisado de `AITeamVN/Vietnamese_Embedding`, que a su vez se basa en la arquitectura XLM-RoBERTa. Lo publica el usuario `phongvt` en Hugging Face y está orientado a tareas de similitud semántica y recuperación de información sobre textos en vietnamita, en particular documentación normativa universitaria (reglamentos de exámenes, trabajos de fin de grado, formación en idiomas).

El modelo tiene 567.754.752 parámetros (aproximadamente 568 M, coherente con el tamaño *base* de XLM-RoBERTa) y un repositorio de 2,3 GB en formato safetensors. Se entrenó con un conjunto de 981 ejemplos y funciones de pérdida `CachedMultipleNegativesRankingLoss` y `MultipleNegativesRankingLoss`, técnicas habituales de contrastive learning para embeddings densos. Su relevancia radica en que ofrece un encoder multilingüe ajustado a un dominio muy concreto (normativa académica vietnamita), útil para sistemas RAG y búsqueda semántica en ese idioma. No hay información pública sobre licencia ni idiomas declarados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 567.754.752 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (XLM-RoBERTa base admite hasta 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los ejemplos de la model card están en vietnamita) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity / feature-extraction |
| Modelo base | AITeamVN/Vietnamese_Embedding |
| Dimension de embedding | no disponible |
| Tamano del repositorio | 2,3 GB |
| Dataset de entrenamiento | 981 ejemplos |
| Funciones de perdida | CachedMultipleNegativesRankingLoss, MultipleNegativesRankingLoss |

## Arquitectura y entrenamiento

El modelo es un encoder denso basado en XLM-RoBERTa (familia de transformers encoder-only multilingüe de 568 M de parámetros) heredado de `AITeamVN/Vietnamese_Embedding`. Se ha ajustado con la librería `sentence-transformers` usando un dataset de 981 pares/ejemplos y dos funciones de pérdida de la familia de ranking contrastivo: `MultipleNegativesRankingLoss` y `CachedMultipleNegativesRankingLoss`. Estas pérdidas entrenan el modelo para que las representaciones de pares positivos (consulta-documento relevante) queden próximas en el espacio de embeddings y las de negativos se alejen, lo que es el esquema estándar para modelos de recuperación densa.

La model card incluye ejemplos de *widget* con consultas en vietnamita coloquial (por ejemplo, preguntas de estudiantes sobre reglamentos de exámenes y trabajos de fin de grado) emparejadas con fragmentos de documentos normativos, lo que sugiere que el ajuste fino se orientó a un corpus de normativa universitaria. No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF/DPO (no aplicables habitualmente en encoders de embeddings). Tampoco se documenta ninguna innovación técnica adicional más allá del ajuste con pérdidas contrastivas.

## Capacidades

- Generación de embeddings densos de frases y párrafos para similitud semántica y recuperación de información.
- Búsqueda semántica sobre corpus documentales en vietnamita (ejemplos de la model card sobre normativa universitaria).
- Extracción de características (*feature-extraction*) a partir de texto.
- Recuperación de información (*information retrieval*) con ranking por similitud coseno.
- Soporte multilingüe potencial heredado de XLM-RoBERTa, aunque no está declarado en los metadatos.
- No es un modelo generativo: no produce texto, no hace *tool calling*, no soporta agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (*thinking*), visión ni audio.

## Casos de uso

- Búsqueda semántica en portales de normativa universitaria: indexar reglamentos, resoluciones y guías docentes en vietnamita y recuperar los artículos relevantes ante consultas de estudiantes formuladas en lenguaje coloquial, como ilustran los ejemplos de la model card.
- Sistemas RAG (Retrieval-Augmented Generation) para asistentes académicos: usar el modelo como retriever para localizar fragmentos normativos antes de pasarlos a un LLM generador que redacte la respuesta.
- Atención al cliente o soporte interno de una institución educativa: clasificar y enrutar consultas entrantes hacia la sección o documento correspondiente mediante similitud coseno con un banco de preguntas frecuentes.
- Deduplicación y agrupación de documentos: calcular embeddings de artículos o cláusulas para detectar duplicados o contenidos solapados entre distintos reglamentos.
- Recomendación de contenido académico: sugerir documentos o secciones relacionadas a partir de la consulta o del texto que está leyendo el usuario.
- Evaluación de calidad de recuperación en pipelines de búsqueda: emplear el modelo como encoder de referencia para medir precision@k y recall@k en un corpus propio.
- Clasificación zero-shot por similitud: asignar etiquetas a fragmentos de texto comparando su embedding con descripciones textuales de cada categoría.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (tarea *information retrieval*, conjunto de validación `val`, métricas coseno, no verificadas):

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,5909 |
| Cosine Accuracy@3 | 0,8636 |
| Cosine Accuracy@5 | 0,9205 |
| Cosine Precision@1 | 0,5909 |
| Cosine Precision@3 | 0,2879 |
| Cosine Precision@5 | 0,1841 |
| Cosine Recall@1 | 0,5909 |
| Cosine Recall@3 | 0,8636 |
| Cosine Recall@5 | 0,9205 |
| Cosine NDCG@10 | 0,7809 |
| Cosine MRR@10 | 0,7268 |
| Cosine MAP@10 | 0,7268 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,3 GB solo para pesos (568 M de parámetros × 4 bytes), más overhead de activaciones y tokenizador.
- En fp16/bf16: aproximadamente 1,1-1,2 GB de pesos, más overhead; cabe holgadamente en GPUs consumer.
- En cuantización int8: aproximadamente 0,6 GB de pesos; en int4 (si se genera con herramientas externas): alrededor de 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 o H100 son suficientes. Para cargas de producción con alto throughput, A100/H100 o L4 resultan adecuadas.
- Cabe en GPU consumer (GTX 1660 6 GB, RTX 3050 8 GB, RTX 4060 8 GB, etc.) sin problemas en fp16.
- Opciones de despliegue: `sentence-transformers` (Python), Text Embeddings Inference (TEI, etiqueta `text-embeddings-inference` presente en el repo), FastAPI con `transformers`, y exportación a ONNX u otros formatos mediante herramientas de sentence-transformers. No se ha publicado GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un encoder de 568 M en una GPU moderna se espera del orden de milisegundos por lote pequeño, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| phongvt/uit-embedding-ft | 567.754.752 | no disponible | no disponible | Ajuste fino de AITeamVN/Vietnamese_Embedding sobre 981 ejemplos |
| AITeamVN/Vietnamese_Embedding | no disponible en esta ficha | no disponible | no disponible | Modelo base del que deriva este ajuste |
| XLM-RoBERTa base (FacebookAI/xlm-roberta-base) | ~278 M | 512 tokens | MIT (según el modelo original de XLM-R) | Encoder multilingüe genérico, no ajustado a vietnamita ni a dominio académico |
| Otros sentence-transformers multilingües (p. ej. paraphrase-multilingual-MiniLM) | ~118 M | 128-512 tokens | Apache 2.0 en la mayoría | Menores en tamaño, sin ajuste específico al dominio vietnamita |

No se dispone de comparativas publicadas por el autor frente a otros modelos de embeddings en vietnamita, ni de resultados de benchmarks que permitan establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de desplegarlo en producción.
- Idiomas no declarados en los metadatos: aunque el modelo base es multilingüe y los ejemplos son en vietnamita, no hay confirmación oficial de cobertura lingüística.
- Entrenado con solo 981 ejemplos, lo que sugiere un ajuste muy específico de dominio; el rendimiento fuera del corpus normativo universitario vietnamita puede degradarse.
- Riesgo de sobreajuste al dominio y de sesgo hacia el vocabulario y estilo de los documentos de entrenamiento.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); deben interpretarse con cautela.
- No es un modelo generativo: no puede responder preguntas ni razonar; solo produce embeddings, por lo que requiere un LLM adicional en pipelines RAG.
- Longitud máxima de contexto no documentada; si hereda la de XLM-RoBERTa base, se limita a 512 tokens, lo que puede truncar documentos largos.
- No hay información sobre sesgos demográficos, culturales o lingüísticos del modelo.
- La dimensión del vector de embedding no está declarada en la información disponible; debe consultarse en la configuración del repositorio.
- Repositorio con 0 descargas y 0 *likes* en el momento de la consulta: no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/phongvt/uit-embedding-ft
- Modelo base: https://huggingface.co/AITeamVN/Vietnamese_Embedding (referenciado en los metadatos)
- Paper XLM-RoBERTa (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de referencia citado (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
- Paper de referencia citado (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
- Librería sentence-transformers: https://www.sbert.net/
- Text Embeddings Inference (TEI): https://github.com/huggingface/text-embeddings-inference
