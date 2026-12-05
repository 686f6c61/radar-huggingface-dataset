# quera-education/tooka-sbert-small-mentor-questions-14050816

## Resumen

Tooka-SBERT-Small-Mentor-Questions es un modelo de embeddings de frases (sentence transformer) desarrollado por quera-education, un proyecto vinculado a la plataforma educativa iraní Quera. Se trata de un ajuste fino del modelo base PartAI/Tooka-SBERT-Small, un BERT de 122,9 millones de parámetros adaptado al persa, que se ha especializado en una tarea muy concreta: medir la similitud semántica entre preguntas y respuestas en el contexto de un sistema de mentoría educativa. El modelo transforma cada texto en un vector denso de 768 dimensiones y emplea similitud coseno para compararlos.

La relevancia de este modelo es acotada pero clara: no es un modelo generativo ni un asistente conversacional, sino un componente de recuperación y evaluación semántica. Su propósito parece ser actuar como "juez de embeddings" (embedding-judge) dentro de un pipeline educativo, probablemente para detectar duplicados, agrupar preguntas similares o verificar si una respuesta de mentor cubre conceptualmente la duda planteada. El ajuste se ha realizado sobre un conjunto de datos privado de 3.459 ejemplos de preguntas de mentoría, usando una pérdida contrastiva.

Arquitectónicamente es un transformer BERT estándar con pooling de media sobre la última capa oculta, una longitud máxima de secuencia de solo 128 tokens y salida de 768 dimensiones. Su alcance es deliberadamente limitado: un único idioma (persa) y un dominio muy específico (preguntas educativas). Cualquier uso fuera de ese contexto debe evaluarse con cautela.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT (BertModel) con pooling de media |
| Parámetros totales | 122.905.344 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia) |
| Tipos de cuantización | no disponible (repo con safetensors y ONNX; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | persa (fa) |
| Licencia | no disponible |
| Formato de pesos | safetensors, ONNX |
| Dimensión de salida | 768 |
| Función de similitud | similitud coseno |
| Modelo base | PartAI/Tooka-SBERT-Small |
| Dataset de entrenamiento | quera-education/mentor-questions (privado, 3.459 ejemplos) |
| Función de pérdida | ContrastiveLoss |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura clásica de Sentence Transformers: un encoder BERT que produce la última capa oculta (`last_hidden_state`), seguido de una capa de pooling de media que agrega las representaciones token a token en un único vector de 768 dimensiones. La configuración incluye el prompt en el pooling (`include_prompt: True`). No hay cabezal generativo, ni decodificador, ni mecanismo de atención lineal: es un encoder bidireccional puro orientado a representaciones.

El entrenamiento parte de PartAI/Tooka-SBERT-Small, ya adaptado al persa, y se ajusta con pérdida contrastiva (ContrastiveLoss) sobre el dataset privado quera-education/mentor-questions, en su revisión v1.0-14050816, con 3.459 ejemplos. La pérdida contrastiva empuja las representaciones de pares positivos (preguntas/respuestas relacionadas) a acercarse y las de pares negativos a alejarse. No se documenta en la información disponible el número total de tokens de entrenamiento, la composición detallada del dataset, ni si hubo etapas de RLHF o DPO (no aplicables en un modelo de embeddings). La model card no incluye detalles sobre hiperparámetros, épocas o estrategia de minado de negativos.

## Capacidades

- Generación de embeddings de frases en persa: convierte texto en vectores densos de 768 dimensiones.
- Similitud semántica textual: calcula similitud coseno entre pares de textos.
- Búsqueda semántica: permite indexar y recuperar textos por significado, no por coincidencia léxica.
- Minado de paráfrasis: identifica formulaciones distintas de la misma idea.
- Clustering y clasificación: agrupa o etiqueta textos a partir de sus embeddings.
- Evaluación de respuestas de mentor: el tag `embedding-judge` sugiere uso para juzgar si una respuesta cubre conceptualmente una pregunta.
- Detección de duplicados y preguntas recurrentes en foros educativos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni modo thinking.
- No tiene capacidades multimodales (solo texto), ni visión, ni audio.
- Multilingüismo: únicamente persa; no se documenta soporte para otros idiomas.

## Casos de uso

- Deduplicación de preguntas en foros de mentoría: indexar todas las preguntas históricas con sus embeddings y, al recibir una nueva, recuperar las más similares por coseno para evitar respuestas repetidas o redirigir a hilos existentes. Adecuado por su ajuste específico al dominio de preguntas educativas en persa.
- Motor de búsqueda semántica sobre FAQs: construir un índice vectorial de preguntas frecuentes y respuestas, y recuperar la entrada más relevante para la consulta del estudiante aunque use sinónimos o formulaciones distintas.
- Enrutamiento de consultas a mentores especializados: clasificar la pregunta entrante por temática (pandas, SQL, LLMs, TDD, etc.) comparando su embedding con centroides de cada área, y asignarla al mentor correspondiente.
- Evaluación automática de respuestas de mentor: comparar el embedding de la respuesta con el de la pregunta y con respuestas de referencia para puntuar cobertura conceptual, como apoyo a la revisión humana.
- Agrupación temática de dudas para análisis curricular: clusterizar miles de preguntas y detectar qué conceptos generan más confusión, informando la revisión de materiales del curso.
- Moderación y detección de contenido fuera de alcance: identificar preguntas que no encajan en ninguna categoría conocida mediante umbrales de similitud, para derivarlas a otro canal.
- Construcción de sistemas RAG educativos: usar el modelo como retriever sobre apuntes y material del curso en persa, alimentando a un LLM generativo con los fragmentos más relevantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recuperación (Recall@k, MRR, nDCG) ni comparaciones numéricas con otros modelos. Los únicos datos numéricos disponibles son los ejemplos de similitud coseno de la propia model card (por ejemplo, 0,9546 entre dos frases sobre SUM/SUMX y 0,1411 entre frases de temas distintos), que ilustran el comportamiento cualitativo pero no constituyen una evaluación formal.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32, aproximadamente 0,5 GB (122,9 M de parámetros × 4 bytes); en fp16, unos 0,25 GB; en int8, unos 0,12 GB. El cuello de botella real es el tamaño del índice vectorial, no el modelo.
- GPU recomendadas: cualquier GPU moderna sirve; una T4, L4 o RTX 3060 es más que suficiente. Para indexación masiva a gran escala, A100 o H100 aportan throughput, pero no son necesarias.
- Cabe holgadamente en GPU de consumo: RTX 3050, RTX 4060, GTX 1660 o incluso CPU para volúmenes moderados.
- Opciones de despliegue: sentence-transformers (nativo), ONNX Runtime (hay pesos ONNX en el repo), Text Embeddings Inference (TEI) de Hugging Face, y cualquier servidor compatible con la API de embeddings. También es viable en CPU con ONNX para lotes pequeños.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Con 128 tokens de contexto máximo y 122,9 M de parámetros, se espera un throughput alto en GPU (miles de frases por segundo en lote), pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tooka-sbert-small-mentor-questions | 122,9 M | 128 tokens | persa | no disponible | Ajuste de dominio sobre preguntas de mentoría |
| PartAI/Tooka-SBERT-Small (base) | ~122,9 M | no disponible | persa | no disponible | Modelo base sin ajuste de dominio |
| paraphrase-multilingual-MiniLM-L12-v2 | ~118 M | 128 tokens | multilingüe (incluye persa) | Apache 2.0 | Alternativa generalista multilingüe de Sentence Transformers |
| multilingual-e5-small | ~118 M | 512 tokens | multilingüe | MIT | Mayor contexto, requiere prefijos de tarea |

La comparación con alternativas multilingües es pertinente porque, pese a estar especializado en persa, un modelo multilingüe genérico podría cubrir el mismo caso de uso con mayor contexto (512 tokens frente a 128) y licencia clara, a costa de perder el ajuste específico al dominio educativo. No se dispone de datos de rendimiento comparativo para decidir cuál es superior en esta tarea concreta.

## Limitaciones y advertencias

- Contexto muy corto: 128 tokens. Textos más largos se truncan, lo que puede degradar la representación de preguntas o respuestas extensas.
- Un solo idioma: entrenado y evaluado solo en persa; su uso en castellano u otros idiomas no está soportado y producirá embeddings poco fiables.
- Dominio estrecho: ajustado sobre preguntas de mentoría educativa; fuera de ese ámbito su ventaja sobre el modelo base o sobre alternativas generalistas es incierta.
- Licencia no disponible: la model card comenta la línea de licencia ("Unknown") y no se declara licencia en el repo. No se debe asumir uso comercial permitido sin verificación previa con el autor.
- Dataset de entrenamiento privado: no es posible auditar la composición, los sesgos ni la calidad de los pares positivos y negativos, lo que limita la evaluación de riesgos.
- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto), pero sí existe riesgo de falsos positivos en similitud, es decir, considerar equivalentes dos textos que no lo son.
- Sesgos: no documentados; al proceder de una plataforma educativa concreta, puede reflejar sesgos de formulación, nivel o temática de esa comunidad.
- Sin métricas publicadas: no hay benchmarks que permitan estimar su calidad frente a alternativas; conviene evaluarlo con un conjunto propio antes de producción.
- Sin garantías de mantenimiento: 27 descargas y 0 likes en el momento de la consulta; es un artefacto de nicho sin comunidad amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quera-education/tooka-sbert-small-mentor-questions-14050816
- Modelo base: https://huggingface.co/PartAI/Tooka-SBERT-Small
- Dataset de entrenamiento (privado): https://huggingface.co/datasets/quera-education/mentor-questions
- Documentación de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Modelos Sentence Transformers en Hugging Face: https://huggingface.co/models?library=sentence-transformers
- Paper de referencia (Sentence-BERT): https://arxiv.org/abs/1908.10084
