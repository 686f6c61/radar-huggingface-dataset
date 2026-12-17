# schukka271/splade-v2-distill-ft

## Resumen

`splade-v2-distill-ft` es un modelo de recuperación dispersa aprendida (SPLADE) desarrollado por Saumil Harsha Chukka (usuario `schukka271`) como parte de un proyecto final de la asignatura COMS 4705. Se trata de un fine-tuning del modelo `opensearch-project/opensearch-neural-sparse-encoding-v2-distill` sobre pares (solicitud, dispositivo predicado citado) extraídos de resúmenes públicos de solicitudes 510(k) de la FDA. Su tarea concreta es, dada la descripción de un nuevo dispositivo médico, ordenar resúmenes 510(k) anteriores que podrían citarse como predicados regulatorios.

El modelo se basa en una arquitectura DistilBERT (66,9 millones de parámetros totales) y genera representaciones dispersas de tipo SPLADE, lo que permite indexar y recuperar documentos mediante índices invertidos clásicos, en lugar de requerir búsqueda vectorial densa. La longitud de contexto está limitada a los primeros 512 tokens del documento, lo que condiciona su aplicación a resúmenes truncados.

Su relevancia es acotada pero específica: demuestra la aplicación de recuperación neuronal dispersa a un dominio regulatorio altamente técnico (dispositivos médicos y cumplimiento 510(k)), con una licencia permisiva Apache 2.0 y un tamaño de repositorio de 0,3 GB que facilita su despliegue en infraestructura modesta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (base: opensearch-neural-sparse-encoding-v2-distill) |
| Parametros totales | 66.985.530 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (primeros 512 tokens según la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización no especificada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder DistilBERT afinado para producir representaciones dispersas mediante la técnica SPLADE (Sparse Lexical and Expansion). A diferencia de un retriever denso, la salida es un vector disperso sobre el vocabulario, lo que permite usar índices invertidos y combinar la expansión léxica aprendida con la recuperación clásica por términos. El modelo base es `opensearch-project/opensearch-neural-sparse-encoding-v2-distill`, de la familia de modelos de codificación neuronal dispersa de OpenSearch.

El entrenamiento se realizó con pares (solicitud, predicado citado) procedentes de resúmenes públicos 510(k) aprobados entre 2010 y 2023. La selección de modelo se hizo sobre el conjunto de 2024 (dev) y la evaluación sobre 2025-2026 (test). La función de pérdida es InfoNCE con negativos en lote y un negativo duro TF-IDF por par, enmascaramiento de falsos negativos y una penalización de dispersión FLOPS. Se entrenó durante 3 épocas, conservando la época 3, y se usaron únicamente los primeros 512 tokens de cada documento.

## Capacidades

- Recuperación dispersa aprendida (SPLADE) para búsqueda léxica expandida sobre documentos técnicos.
- Ranking de resúmenes 510(k) candidatos a ser citados como predicados regulatorios.
- Generación de representaciones dispersas compatibles con índices invertidos y motores de búsqueda como OpenSearch.
- Extracción de características (pipeline `feature-extraction`) mediante la librería `sentence-transformers`.
- Compatibilidad con `text-embeddings-inference` y endpoints.
- Soporte monolingüe en inglés.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes.

## Casos de uso

- Búsqueda de predicados regulatorios 510(k): dado el resumen de un nuevo dispositivo (nombre, indicaciones de uso, descripción), el modelo ordena resúmenes anteriores susceptibles de ser citados como predicados, acelerando la preparación de la solicitud ante la FDA.
- Asistencia a consultoras regulatorias: integrado en un pipeline de revisión documental para identificar precedentes regulatorios relevantes antes de redactar una presentación 510(k).
- Indexación y recuperación en OpenSearch: al producir vectores dispersos, el modelo puede desplegarse directamente sobre índices invertidos de OpenSearch, aprovechando la infraestructura existente de búsqueda léxica.
- Análisis de equivalencia de dispositivos: comparación de descripciones de dispositivos para localizar familias tecnológicas similares en el histórico de aprobaciones 2010-2023.
- Construcción de un sistema de recomendación de predicados en un portal interno de cumplimiento, con filtrado por fecha, clase de dispositivo o área terapéutica.
- Investigación académica en recuperación de información biomédica: el modelo y su pipeline sirven como referencia reproducible para experimentos de SPLADE en dominios regulados.
- Auditoría de decisiones regulatorias: recuperación de los predicados citados en solicitudes pasadas para analizar patrones de citación entre fabricantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a las Tablas 1-2 del informe del proyecto (`docs/paper/final/report.pdf` en el repositorio), pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa (modelo de 67 millones de parámetros, ~0,3 GB de pesos); menos de 0,5 GB en cuantización de 8 bits.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia aceptable para recuperación por lotes. Cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es sobrada.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: `sentence-transformers`, `text-embeddings-inference`, integración con OpenSearch (índices dispersos), y exportación a ONNX si se requiere.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado el tamaño (DistilBERT de 6 capas), se espera inferencia en decenas de milisegundos por documento en CPU moderna, pero no hay cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo de recuperación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| splade-v2-distill-ft | 66,9 M | 512 tokens | Dispersa (SPLADE) | Apache 2.0 | Hugging Face |
| opensearch-neural-sparse-encoding-v2-distill | No disponible | No disponible | Dispersa (SPLADE) | Apache 2.0 | Hugging Face |
| Modelos densos tipo all-MiniLM-L6-v2 | ~22 M | 256-512 tokens | Densa | Apache 2.0 | Hugging Face |
| BM25 clásico | No aplica | No aplica | Léxica | No aplica | Estándar |

La comparativa con modelos densos no es directa: los retrievers densos producen vectores de baja dimensionalidad que requieren índices vectoriales (FAISS, HNSW), mientras que este modelo produce vectores dispersos sobre el vocabulario, compatibles con índices invertidos. Frente a BM25, la ventaja es la expansión léxica aprendida; la desventaja, el coste de inferencia neuronal. No se dispone de resultados de benchmarks que permitan comparar rendimiento cuantitativo.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no soporta otros idiomas.
- Contexto limitado a 512 tokens: los resúmenes 510(k) más largos se truncan, lo que puede perder información relevante de las secciones finales.
- Dominio muy restringido (dispositivos médicos y 510(k)); su rendimiento fuera de ese dominio no está caracterizado.
- Riesgo de alucinación léxica: SPLADE expande términos del vocabulario y puede introducir términos no presentes en el documento original, lo que en contextos regulatorios exige revisión humana.
- Modelo de proyecto académico con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de mantenimiento continuado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (resúmenes públicos de la FDA) deben verificarse para cumplir con las condiciones de uso de dichos datos.
- No se han publicado métricas de evaluación en la información disponible; la selección de época y configuración se describe en el informe del repositorio, no en la model card.
- El pipeline de carga exacto requiere leer `design.json` / `train_config.json` del repositorio; una carga genérica con `sentence-transformers` puede no reproducir los resultados del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schukka271/splade-v2-distill-ft
- Modelo base: https://huggingface.co/opensearch-project/opensearch-neural-sparse-encoding-v2-distill
- Repositorio del proyecto: https://github.com/schukka28/predicate-data-pipeline
- Informe del proyecto: `docs/paper/final/report.pdf` (dentro del repositorio anterior)
- Archivos del modelo sin pesos: `models/splade-v2-distill-ft/` (dentro del repositorio anterior)
