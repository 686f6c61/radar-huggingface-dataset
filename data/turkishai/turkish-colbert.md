# turkishai/turkish-colbert

## Resumen

Turkish-ColBERT es un modelo de recuperación de pasajes en turco basado en la arquitectura ColBERT (late interaction o interacción tardía), desarrollado originalmente por el equipo YTU COSMOS de la Universidad Técnica de Yıldız y distribuido en este repositorio como espejo por la comunidad Turkish AI. Se obtiene mediante fine-tuning del modelo Cosmos Turkish Base BERT sobre 500.000 tripletas (consulta, pasaje positivo, pasaje negativo) extraídas de una versión traducida al turco del dataset MS MARCO.

El modelo resuelve el problema de la búsqueda semántica y el ranking de pasajes en turco, un idioma con menos recursos que el inglés en el ecosistema de recuperación de información. A diferencia de los modelos bi-encoder clásicos que producen un único vector por texto, ColBERT genera una matriz de embeddings por token y calcula la puntuación mediante MaxSim, lo que mejora la precisión en la recuperación a costa de un mayor almacenamiento.

Con 110,8 millones de parámetros y un tamaño de repositorio de 0,4 GB, es un modelo ligero y desplegable en hardware modesto, relevante para pipelines RAG en turco y para sistemas de búsqueda documental que necesiten buena precisión sin recurrir a modelos multilingües de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder) con cabeza ColBERT de interacción tardía multi-vector |
| Parametros totales | 110.813.952 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo BERT base; la model card no declara el máximo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no declarada por el autor) |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | ytu-ce-cosmos/turkish-base-bert-uncased |
| Dimension de embedding por token | 256 (según el ejemplo de la model card: forma (32, 256)) |
| Libreria | sentence-transformers (>= 6.0.0, MultiVectorEncoder) |
| Pipeline | sentence-similarity / passage-retrieval |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ColBERT: un encoder BERT base que proyecta cada token de la consulta y del documento a un vector de 256 dimensiones, y una puntuación de relevancia calculada mediante MaxSim (para cada token de la consulta se toma el máximo de similitud coseno con los tokens del documento y se suman). Esta interacción tardía combina la eficiencia de la búsqueda vectorial con la precisión de los modelos cross-encoder.

El entrenamiento consistió en fine-tuning supervisado sobre 500.000 tripletas (query, positive passage, negative passage) procedentes de una traducción al turco de MS MARCO (`parsak/msmarco-tr`). No se documenta en la información disponible el uso de RLHF, DPO ni otras fases de alineación. El modelo base es `ytu-ce-cosmos/turkish-base-bert-uncased`, un BERT base entrenado para turco por el mismo equipo.

Una particularidad técnica importante: el modelo se entrenó con texto en minúsculas y requiere convertir manualmente la entrada con `text.replace("I", "ı").lower()` para gestionar correctamente la i sin punto del turco, debido a un problema conocido del tokenizador de transformers.

## Capacidades

- Recuperación de pasajes (passage retrieval) en turco mediante puntuación MaxSim de interacción tardía.
- Similitud semántica entre consultas y documentos en turco.
- Generación de embeddings multi-vector por token (no un único vector por texto).
- Integración con Sentence Transformers mediante `MultiVectorEncoder` (versión >= 6.0.0).
- Integración con RAGatouille para indexación y búsqueda de documentos.
- Compatible con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al turco; no se declaran otros idiomas.

## Casos de uso

- Búsqueda documental en turco: indexar un corpus de documentos turcos con RAGatouille y recuperar los pasajes más relevantes para consultas de usuario, aprovechando la puntuación MaxSim para mayor precisión que un bi-encoder.
- Pipelines RAG en turco: usar el modelo como retriever en un sistema de generación aumentada por recuperación, alimentando un LLM generativo con los pasajes recuperados de una base documental turca.
- Atención al cliente con base de conocimiento: recuperar artículos de ayuda o FAQ en turco relevantes para la consulta del usuario antes de generar una respuesta.
- Búsqueda jurídica o administrativa: localizar fragmentos de normativa o expedientes en turco a partir de consultas en lenguaje natural.
- Búsqueda académica: recuperar pasajes de artículos científicos en turco, escenario para el que se evaluó el modelo con el dataset Scifact-tr.
- Sistemas de preguntas y respuestas extractivas: combinar el retriever con un modelo de lectura para localizar y extraer la respuesta a preguntas factuales en turco.
- Indexación de documentación interna: construir un buscador semántico sobre manuales, wikis o documentación técnica en turco para uso interno de una organización.

## Benchmarks y rendimiento

Resultados publicados en la model card del modelo original:

| Dataset | R@1 | R@5 | R@10 | MRR@10 |
|---|---|---|---|---|
| Scifact-tr | 48,38 | 67,85 | 75,52 | 56,88 |
| WikiRAG-TR | 31,21 | 75,63 | 79,63 | 49,08 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos de recuperación en turco.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 110,8 millones de parámetros y un repositorio de 0,4 GB en safetensors; en fp32 ocupa aproximadamente 0,45 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100, H100 y también en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en prácticamente todas las GPU consumer actuales.
- Opciones de despliegue: sentence-transformers (MultiVectorEncoder), RAGatouille, text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Hay que considerar que el almacenamiento de embeddings multi-vector (una matriz por documento) es mayor que en un bi-encoder, lo que incrementa el coste de índice y de búsqueda.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de rendimiento de modelos comparables de recuperación en turco (como bi-encoders multilingües tipo multilingual-e5 o paraphrase-multilingual-MiniLM) que permitan una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| turkish-colbert | 110,8 M | no disponible | ColBERT multi-vector | MIT | Hugging Face (espejo de ytu-ce-cosmos/turkish-colbert) |
| Modelos bi-encoder multilingües | no disponible | no disponible | bi-encoder | variable | Hugging Face |

## Limitaciones y advertencias

- Requiere convertir manualmente el texto a minúsculas con `text.replace("I", "ı").lower()` antes de la inferencia; omitir este paso degrada los resultados por un problema conocido del tokenizador.
- Solo soporta turco; no está entrenado ni evaluado para otros idiomas.
- No es un modelo generativo: no puede responder preguntas ni generar texto, solo puntuar relevancia entre consultas y pasajes.
- Riesgo de alucinación no aplica directamente al ser un retriever, pero sí puede recuperar pasajes irrelevantes si la consulta está fuera de dominio.
- El almacenamiento de embeddings multi-vector es más costoso en memoria y disco que el de un bi-encoder, lo que afecta a la escalabilidad de índices grandes.
- La licencia MIT permite uso comercial sin restricciones, pero se recomienda citar el repositorio original ytu-ce-cosmos/turkish-colbert.
- Este repositorio es un espejo mantenido por la comunidad Turkish AI; los derechos y la atribución corresponden a los autores originales.
- No se documentan sesgos específicos ni evaluaciones de robustez fuera de los dos datasets de la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkishai/turkish-colbert
- Repositorio original: https://huggingface.co/ytu-ce-cosmos/turkish-colbert
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-base-bert-uncased
- Dataset MS MARCO turco: https://huggingface.co/datasets/parsak/msmarco-tr
- Dataset Scifact-tr: https://huggingface.co/datasets/AbdulkaderSaoud/scifact-tr
- Dataset WikiRAG-TR: https://huggingface.co/datasets/Metin/WikiRAG-TR
- Paper de ColBERT: https://doi.org/10.48550/arXiv.2112.01488
- Paper de los modelos BERT turcos: https://arxiv.org/abs/2307.14134
- Issue del tokenizador de transformers: https://github.com/huggingface/transformers/issues/6680
- Sentence Transformers: https://www.sbert.net/
- RAGatouille: https://github.com/AnswerDotAI/RAGatouille
