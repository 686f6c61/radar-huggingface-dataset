# Singaraj/sante-embed-v2

## Resumen

sante-embed-v2 es un modelo de embeddings de texto orientado a recuperación, reranking y agrupamiento (clustering) en el dominio médico, publicado por el autor Singaraj B en Hugging Face. Se distribuye como adaptadores LoRA sobre una arquitectura base de tipo transformer (no se indica explícitamente el modelo base en la información disponible) y se integra con la librería `sentence-transformers` mediante PEFT.

El modelo se posiciona como número 1 por Borda count en el leaderboard MTEB(Medical, v1) a fecha de 15 de diciembre de 2026, con una puntuación media (Task) de 69,82. Está afinado con un objetivo contrastivo (InfoNCE con negativos en batch y negativos duros) sobre datos del dominio médico, lo que lo hace relevante para pipelines de búsqueda semántica y RAG en aplicaciones clínicas y científicas.

El repositorio ocupa 0,9 GB, se publica bajo licencia Apache-2.0 y su uso principal es la similitud de frases (`sentence-similarity`). Las consultas aceptan una instrucción de tarea de una línea como prefijo, mientras que los documentos se codifican sin instrucción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con adaptadores LoRA fusionados (modelo base no especificado) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; uso recomendado en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo se construye mediante ajuste fino con eficiencia de parámetros (PEFT) usando LoRA y un objetivo contrastivo InfoNCE con negativos en batch y negativos duros. Se entrenaron adaptadores específicos por dominio de forma separada y posteriormente se fusionaron en un único conjunto de pesos. El entrenamiento se ejecutó en una sola GPU NVIDIA L40S en CloudRift, dentro de su programa AI Builder Grant.

Los datos de entrenamiento son un ajuste fino in-domain que, según la model card, solapa con las fuentes de varias tareas de MTEB declaradas en el registro del modelo: CMedQAv2-reranking, CmedqaRetrieval, MedicalQARetrieval, MedrxivClusteringP2P.v2, MedrxivClusteringS2S.v2, NFCorpus, SciFact y TRECCOVID. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset más allá de esta declaración.

## Capacidades

- Generación de embeddings de texto para similitud semántica y recuperación de pasajes.
- Recuperación (retrieval) con instrucción de tarea en la consulta: `Instruct: <tarea>\nQuery:`.
- Reranking de candidatos recuperados.
- Clustering de documentos (P2P y S2S, según las tareas MTEB declaradas).
- Soporte de búsqueda semántica bilingüe o multilingüe: no confirmado (idiomas no disponibles).
- Integración con `sentence-transformers` y `peft`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en literatura médica: indexar artículos de PubMed, medRxiv o guías clínicas como embeddings y recuperar los pasajes más relevantes para una pregunta clínica usando la instrucción de tarea en la consulta.
- RAG sobre historiales clínicos y protocolos: construir un pipeline de recuperación aumentada donde el modelo actúa como retriever antes de un LLM generador, aprovechando su afinado en dominios médicos.
- Reranking de resultados de motores de búsqueda: reordenar los candidatos devueltos por BM25 o un retriever inicial según la similitud semántica con la consulta.
- Clustering de documentos científicos: agrupar abstracts o informes médicos por temática usando los embeddings como entrada a algoritmos de clustering (k-means, HDBSCAN).
- Sistemas de preguntas y respuestas biomédicas: emparejar preguntas de pacientes o profesionales con respuestas candidatas en bases de conocimiento (CMedQAv2, MedicalQA).
- Deduplicación y detección de contenido duplicado en corpus médicos: calcular similitud entre documentos para eliminar redundancias en datasets de entrenamiento o bases documentales.
- Búsqueda de evidencia para revisión sistemática: localizar pasajes que respalden o refuten una hipótesis clínica en corpus como TREC-COVID o SciFact.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| MTEB(Medical, v1) — Mean (Task) | 69,82 |
| MTEB(Medical, v1) — ranking | #1 por Borda count (a 2026-12-15) |

No se han publicado resultados desglosados por tarea ni comparativas numéricas con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,9 GB en safetensors y el uso recomendado es bfloat16, por lo que la inferencia cabe holgadamente en GPUs consumer de 8-16 GB.
- GPU recomendadas: NVIDIA L40S (usada en entrenamiento); para inferencia son suficientes GPUs consumer como RTX 3060/4070/4090.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con al menos 8 GB de VRAM.
- Opciones de despliegue: `sentence-transformers` con `peft`; también es posible servir los embeddings mediante frameworks compatibles con modelos de sentence-transformers (por ejemplo, TEI o vLLM con soporte de embeddings, aunque no se documenta explícitamente).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sante-embed-v2 | no disponible | no disponible | MTEB(Medical, v1) Mean 69,82 (#1) | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El ajuste fino es in-domain y solapa con las fuentes de varias tareas de MTEB(Medical, v1) declaradas en el registro del modelo; el rendimiento en el leaderboard puede estar parcialmente inflado por esa superposición y no reflejar generalización a datos externos.
- No se especifica el modelo base ni el número de parámetros, lo que dificulta evaluar su coste computacional y su comportamiento fuera del dominio médico.
- No se documentan los idiomas soportados; no se puede asumir un rendimiento multilingüe.
- No se documenta la longitud máxima de contexto; los textos largos pueden requerir truncado.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero la calidad de la recuperación depende de la distribución de los datos de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento subyacentes (CMedQAv2, medRxiv, TREC-COVID, SciFact, NFCorpus) por si imponen restricciones adicionales.
- No hay información sobre sesgos ni sobre evaluación en poblaciones o dominios clínicos no representados en el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Singaraj/sante-embed-v2
- Leaderboard MTEB(Medical, v1): https://mteb-leaderboard.hf.space/benchmark/MTEB-Medical-v1
- CloudRift: https://cloudrift.ai
