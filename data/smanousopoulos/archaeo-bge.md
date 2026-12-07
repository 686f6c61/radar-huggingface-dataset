# smanousopoulos/archaeo-bge

## Resumen

Archaeo-BGE es un modelo de recuperación densa (dense retrieval) adaptado al dominio de la arqueología, desarrollado por Stelios Manousopoulos y James Herbst en la American School of Classical Studies at Athens (ASCSA). Se trata de un fine-tuning supervisado del codificador `BAAI/bge-large-en-v1.5` orientado a la búsqueda semántica sobre descripciones de objetos y registros arqueológicos, incluyendo consultas que implican relaciones tipológicas, cronológicas, funcionales y contextuales implícitas.

El modelo resuelve el problema de la brecha terminológica entre las consultas en lenguaje natural y el vocabulario especializado de la documentación arqueológica: un bi-encoder denso que proyecta consultas y documentos en un espacio vectorial de 1.024 dimensiones, con similitud coseno y una longitud máxima de secuencia de 512 tokens. Al ser un bi-encoder, permite precalcular los embeddings de los documentos e indexarlos, lo que habilita recuperación eficiente sobre catálogos de gran tamaño.

Es relevante ahora porque acompaña a una publicación de investigación sobre búsqueda semántica en datos arqueológicos y porque ejemplifica la adaptación de dominio de encoders BERT de gran tamaño sobre corpus científicos especializados, un patrón cada vez más habitual para sistemas RAG en humanidades digitales. El modelo es monolingüe (inglés) y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder denso basado en BERT (fine-tuning de `BAAI/bge-large-en-v1.5`) |
| Parametros totales | 335.141.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud maxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos safetensors en el repo; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |
| Dimensiones del embedding | 1.024 |
| Funcion de similitud | Similitud coseno |
| Objetivo de entrenamiento | Multiple Negatives Ranking Loss (MNRL) |
| Tamano del repositorio | 10,7 GB |

## Arquitectura y entrenamiento

Archaeo-BGE es un bi-encoder denso: codifica consultas y documentos de forma independiente en vectores de 1.024 dimensiones, de modo que los embeddings de los documentos pueden precalcularse e indexarse para recuperación eficiente. Parte del encoder `BAAI/bge-large-en-v1.5` y se adapta mediante fine-tuning contrastivo supervisado con Multiple Negatives Ranking Loss (MNRL).

El entrenamiento se realizó en dos etapas consecutivas: primero con pares consulta-pasaje derivados de informes arqueológicos y publicaciones académicas (8.413 pares), para exponer al modelo al lenguaje arqueológico especializado y a sus relaciones conceptuales; después con pares consulta-documento derivados de los registros de la base de datos de las Excavaciones de Corinto (4.268 pares), dirigidos a relaciones implícitas entre terminología arqueológica especializada y conceptos cronológicos, tipológicos y funcionales más amplios. En total, 12.681 pares. Los pares se generaron con Mistral 7B Instruct v0.3 y se sometieron a curación manual posterior. El material de entrenamiento es documentación arqueológica en inglés asociada a las Excavaciones de Corinto del ASCSA; los pares derivados de publicaciones académicas con derechos de autor quedan excluidos de la publicación pública.

## Capacidades

- Recuperación semántica de descripciones arqueológicas a partir de consultas en lenguaje natural.
- Manejo de relaciones implícitas tipológicas, cronológicas, funcionales y contextuales (por ejemplo, consultas genéricas como "vaso para beber prehistórico" frente a descripciones técnicas como "kylix del Heládico Tardío").
- Generación de embeddings de frases y pasajes normalizados para búsqueda por similitud coseno.
- Precalculo e indexación de embeddings de documentos para recuperación a gran escala.
- Recuperación de primer nivel en sistemas de búsqueda multi-etapa.
- Recuperación para generación aumentada por recuperación (RAG) en investigación arqueológica.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido; es exclusivamente un encoder de recuperación.

## Casos de uso

- Búsqueda semántica en catálogos de museos y bases de datos de excavación: se indexan previamente los embeddings de las fichas de objetos y se consulta con lenguaje natural; el modelo es adecuado porque ha sido ajustado sobre registros reales de excavación y vocabulario cerámico y numismático.
- Descubrimiento conceptual de evidencia arqueológica: permite localizar objetos por función o contexto ("recipiente para servir vino") aunque la ficha use terminología tipológica específica ("kantharos"), gracias a la etapa de entrenamiento con pares de la base de datos de Corinto.
- Recuperación de primer nivel en sistemas multi-etapa: se usa como retriever inicial para reducir un corpus amplio a un conjunto candidato que luego se reordena con un cross-encoder; su naturaleza de bi-encoder permite precalcular índices y mantener baja la latencia.
- RAG para investigación arqueológica: los pasajes recuperados se inyectan como contexto en un modelo generativo para responder preguntas sobre conjuntos documentales, con la ventaja de que el retriever está adaptado al dominio y reduce el ruido terminológico.
- Asistencia a la catalogación: dado un texto descriptivo nuevo, recuperar fichas similares ya catalogadas para sugerir tipologías, cronologías o paralelos, apoyando la asignación manual por parte de especialistas.
- Búsqueda en archivos de informes de excavación: indexar informes y publicaciones en acceso abierto y permitir consultas transversales por período, material o función, aprovechando la ventana de 512 tokens para pasajes de informe.
- Exploración de colecciones para humanidades digitales: construir interfaces de descubrimiento sobre corpus arqueológicos en inglés donde el usuario no conoce la terminología técnica exacta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (nDCG, Recall@k, MRR) ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3-1,4 GB en fp32 para los 335 millones de parámetros; en fp16 alrededor de 0,7 GB. El repositorio ocupa 10,7 GB, probablemente por incluir múltiples artefactos de entrenamiento además de los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para inferencia en fp16; A100, H100 o L4 para indexación por lotes a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: `sentence-transformers` (referencia), Text Embeddings Inference (TEI) —el modelo está marcado como compatible con endpoints—, y exportación a ONNX para servir en CPU.
- Latencia y throughput estimados: no disponible en la información proporcionada; al ser un encoder BERT-large con secuencias de hasta 512 tokens, el coste por lote es moderado y el cuello de botella habitual es la indexación inicial del corpus.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Archaeo-BGE | 335 M | 512 tokens | 1.024 | Arqueologia (ingles) | Apache 2.0 | Hugging Face |
| BAAI/bge-large-en-v1.5 | 335 M | 512 tokens | 1.024 | General (ingles) | MIT | Hugging Face |
| BAAI/bge-base-en-v1.5 | 109 M | 512 tokens | 768 | General (ingles) | MIT | Hugging Face |
| Modelos de recuperación arqueológica especializados | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación relevante es frente a su modelo base: Archaeo-BGE conserva la arquitectura y dimensionalidad de `bge-large-en-v1.5` pero sustituye el entrenamiento general por un ajuste contrastivo sobre 12.681 pares arqueológicos, a costa de perder generalidad fuera del dominio. No se dispone de métricas publicadas que cuantifiquen la mejora frente al modelo base.

## Limitaciones y advertencias

- El ajuste se realizó únicamente con documentación arqueológica en inglés asociada a las Excavaciones de Corinto; su eficacia en otras colecciones, regiones geográficas e idiomas está por establecer.
- Las consultas con negación o con múltiples restricciones semánticas pueden seguir siendo problemáticas.
- La similitud semántica no garantiza que se cumplan todos los requisitos de la consulta; las puntuaciones no deben interpretarse como probabilidades de relevancia.
- El modelo no resuelve la incertidumbre inherente a la documentación o interpretación arqueológica; los documentos recuperados deben examinarse en su contexto por especialistas.
- Riesgo de alucinación: no aplica directamente al ser un encoder, pero en pipelines RAG los pasajes recuperados condicionan la respuesta del generador y pueden introducir errores si la recuperación es deficiente.
- Sesgos conocidos: no documentados en la información disponible; cabe esperar el sesgo del corpus de entrenamiento (una única excavación, sesgo hacia la cerámica y numismática griega y romana).
- Licencia Apache 2.0 permite uso comercial del modelo, pero los textos arqueológicos de terceros y los datasets asociados mantienen sus propias licencias y restricciones de copyright.
- Los pares de entrenamiento derivados de publicaciones con derechos de autor no se publican, lo que limita la reproducibilidad completa del ajuste.
- El modelo es monolingüe en inglés; no debe esperarse un rendimiento fiable en consultas en castellano u otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smanousopoulos/archaeo-bge
- Repositorio GitHub (código, datos de entrenamiento y materiales de investigación): https://github.com/smanousopoulos/archaeo-retrieval
- Archivo de investigación Zenodo: https://doi.org/10.5281/zenodo.23670935
- Modelo base: https://huggingface.co/BAAI/bge-large-en-v1.5
