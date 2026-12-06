# Osam-2025/quantosimo-curriculum-embeddings-v1

## Resumen

QuantOsimo Curriculum Embeddings v1 es un modelo de embeddings de frases obtenido mediante fine-tuning de sentence-transformers/all-MiniLM-L6-v2, desarrollado por Osam-2025 (autor: Samuel Osagiede). Su proposito es generar representaciones vectoriales de 384 dimensiones para fragmentos de texto del curriculo educativo del Reino Unido (especificaciones de AQA, Pearson Edexcel y OCR, desde KS2 hasta KS5, en asignaturas de matematicas y ciencias). Resuelve el problema de la recuperacion semantica de contenido curricular dentro del sistema QuantOsimo.

El modelo mantiene la arquitectura BERT ligera del modelo base, con 22,7 millones de parametros y una longitud maxima de secuencia de 256 tokens. Se distribuye con un export ONNX cuantizado a int8 que permite inferencia sin PyTorch mediante onnxruntime, lo que reduce el coste de servicio. La salida es un vector de 384 dimensiones con normalizacion L2 y pooling medio, directamente compatible con pgvector(384).

Es relevante como ejemplo de fine-tuning de bajo coste sobre un corpus muy especifico y de tamano reducido (1.077 tripletas), pero conviene subrayar que el propio autor advierte que el modelo no mejora de forma clara la recuperacion frente a una linea base de hashing. Su interes es mas metodologico y de despliegue que de rendimiento bruto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (base: all-MiniLM-L6-v2) |
| Parametros totales | 22.713.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | int8 dinamica (QInt8, per-channel, opset 17) en el export ONNX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX (onnx/model_int8_a.onnx), tokenizer.json |
| Dimension del embedding | 384 |
| Pooling | Media sobre attention_mask, normalizacion L2 |
| Libreria | sentence-transformers |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo parte de all-MiniLM-L6-v2, un encoder transformer de 6 capas y 384 dimensiones de salida, y se afina con la perdida MultipleNegativesRankingLoss sobre 1.077 tripletas (ancla, positivo, negativo) construidas a partir de 1.714 fragmentos de especificaciones curriculares. La particion es de 970 tripletas de entrenamiento y 107 de evaluacion (mezcladas, semilla 42). Se entrenaron 3 epocas con tamano de lote 4 y tasa de aprendizaje 5e-5.

No se menciona uso de RLHF ni DPO. La innovacion practica es el export ONNX cuantizado a int8 con cuantizacion dinamica de onnxruntime, que mantiene una similitud coseno media de 0,992 (minima de 0,980) respecto a los embeddings del modelo PyTorch original. El grafo ONNX emite last_hidden_state y el pooling y la normalizacion deben aplicarse segun embedding_config.json. Los resultados int8 pueden variar ligeramente segun la composicion del lote.

## Capacidades

- Generacion de embeddings de frases de 384 dimensiones para similitud semantica y extraccion de caracteristicas.
- Recuperacion semantica de fragmentos de especificaciones curriculares del Reino Unido (matematicas y ciencias, KS2 a KS5).
- Compatibilidad con text-embeddings-inference y endpoints compatibles, segun las etiquetas del repositorio.
- Inferencia sin PyTorch mediante onnxruntime con el export int8.
- Integracion directa con pgvector(384) por la dimensionalidad y la normalizacion L2.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo exclusivamente de embeddings.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Busqueda semantica en una base de conocimiento curricular: indexar fragmentos de especificaciones en pgvector(384) y recuperar los mas proximos a una consulta de estudiante o tutor, aprovechando la normalizacion L2 para usar similitud coseno directa.
- Construccion de un indice RAG sobre documentacion educativa: usar el modelo como encoder de recuperacion en un pipeline que alimente a un LLM generador con fragmentos relevantes del curriculo.
- Deduplicacion y agrupacion de fragmentos de especificaciones: calcular embeddings de los 1.714 fragmentos y agrupar por similitud para detectar contenido repetido o boilerplate administrativo.
- Clasificacion tematica ligera: usar los embeddings como caracteristicas de entrada para un clasificador que etiquete fragmentos por asignatura, nivel (KS2-KS5) o concepto del grafo de conocimiento.
- Despliegue de bajo coste en produccion: servir el modelo int8 con onnxruntime o text-embeddings-inference en CPU, sin dependencia de PyTorch, para entornos con recursos limitados.
- Linea base para evaluacion de recuperacion: emplear el modelo como referencia al comparar nuevas estrategias de embedding en el dominio curricular, dado que el autor documenta una comparacion frente a un embedding de hashing.
- Prototipado rapido de asistentes de estudio: integrar la busqueda semantica de conceptos curriculares en una interfaz de preguntas y respuestas sobre temario de matematicas y ciencias.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card.

Precision de tripletas (TripletEvaluator, 107 tripletas de evaluacion):

| Modelo | Precision coseno |
|---|---|
| Base all-MiniLM-L6-v2 | 0,93 (0,9252) |
| Fine-tuned | 0,99 (0,9907) |

Comparacion de recuperacion (15 de noviembre de 2026, 24 consultas de matematicas, top 3 fragmentos):

| Configuracion | P@3 | hit@1 | MRR | Resultados vacios |
|---|---|---|---|---|
| Pipeline de produccion, json-hash-384 | 0,236 | 0,208 | 0,312 | 1/24 |
| Pipeline de produccion, este modelo | 0,264 | 0,250 | 0,326 | 2/24 |
| Coseno directo, json-hash-384 | 0,264 | 0,250 | 0,319 | 0/24 |
| Coseno directo, este modelo | 0,250 | 0,250 | 0,361 | 0/24 |

El autor advierte que la precision de tripletas es en distribucion y no mide la recuperacion real, y que las diferencias en la comparacion de recuperacion quedan dentro de aproximadamente una consulta sobre 24. No se evaluo la recuperacion en ciencias.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32; el export int8 ocupa una fraccion de los 0,1 GB del repositorio.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; tambien funciona en CPU, que es el escenario previsto con onnxruntime.
- Cabe en cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU y dispositivos de borde.
- Opciones de despliegue: onnxruntime (export int8 incluido), sentence-transformers con PyTorch, text-embeddings-inference y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Licencia | Notas |
|---|---|---|---|---|---|
| QuantOsimo Curriculum Embeddings v1 | 22,7 M | 256 tokens | 384 | Apache 2.0 | Fine-tuned para curriculo UK; sin mejora clara de recuperacion |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | 384 | Apache 2.0 | Modelo base, proposito general, ampliamente usado |
| json-hash-384 (linea base del autor) | no disponible | no disponible | 384 | no disponible | Embedding de hashing bag-of-words; rendimiento comparable en la prueba del autor |

No se dispone de datos de benchmarks comparativos con otros modelos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- El texto de entrenamiento proviene de documentos de especificaciones; muchos fragmentos son boilerplate administrativo, de copyright o portada, y parte de ese texto esta en los datos de entrenamiento.
- La precision de tripletas es en distribucion y dice poco sobre la recuperacion con consultas reales de estudiantes o tutores.
- La prueba de recuperacion es muy pequena (24 consultas de matematicas) y no se evaluo ciencias.
- El modelo no mejora de forma clara la recuperacion frente al embedding de hashing; el autor lo advierte explicitamente.
- Cobertura limitada a especificaciones del Reino Unido y unicamente en ingles.
- Ventana de contexto de 256 tokens, insuficiente para documentos largos sin troceado previo.
- Los resultados int8 pueden variar ligeramente segun la composicion del lote; al comparar sistemas, conviene embeber los textos compartidos una sola vez.
- Riesgo de sesgo y alucinacion: no documentado en la informacion proporcionada, aunque al ser un modelo de embeddings el riesgo de alucinacion se traslada al sistema que lo consume.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Osam-2025/quantosimo-curriculum-embeddings-v1
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
