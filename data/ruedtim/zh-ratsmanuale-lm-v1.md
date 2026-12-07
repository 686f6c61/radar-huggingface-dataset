# ruedtim/zh-ratsmanuale-lm-v1

## Resumen

zh-ratsmanuale-lm-v1 es un modelo de lenguaje enmascarado (masked language modelling) desarrollado por Tim Rüdiger para el Staatsarchiv des Kantons Zürich (Archivo Estatal del Cantón de Zúrich). Se trata de un ajuste fino por preentrenamiento adicional del modelo hmBERT (`dbmdz/bert-base-historic-multilingual-cased`) sobre el corpus de los Ratsmanuale zuriqueses (actas del consejo municipal, StAZH B II), que abarcan el periodo 1484-1798. El objetivo es mejorar la representación del alto alemán histórico empleado en estos documentos manuscritos y servir de base para tareas de procesamiento del lenguaje natural sobre fondos archivísticos, en particular el reconocimiento de entidades nombradas.

El modelo resuelve el problema de la baja cobertura léxica y ortográfica de los modelos BERT modernos sobre textos históricos alemanes con grafías variables, abreviaturas y transcripciones automáticas imperfectas. Con 110.650.880 parámetros y una arquitectura BERT base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención), el modelo se distribuye en formato safetensors con licencia MIT y un tamaño de repositorio de 0,4 GB.

Su relevancia actual radica en que demuestra una mejora medible en la tarea downstream de NER sobre el corpus: el preentrenamiento adicional elevó el F1 de 0,743 a 0,778, con mejora en las tres clases de entidades. Es, por tanto, un recurso especializado y reproducible para proyectos de humanidades digitales y archivística histórica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder bidireccional) |
| Parámetros totales | 110.650.880 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (hmBERT base, típicamente 512 subtokens; no confirmado en la información) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | de (alemán histórico) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | dbmdz/bert-base-historic-multilingual-cased (hmBERT) |
| Tarea | fill-mask |
| Tamaño del repositorio | 0,4 GB |
| Librería | transformers |

## Arquitectura y entrenamiento

El modelo parte de hmBERT, un BERT base multilingüe histórico desarrollado por dbmdz, y aplica un preentrenamiento adicional con objetivo de masked language modelling sobre 54.562 páginas de texto completo de los Ratsmanuale zuriqueses. Las transcripciones provienen de Transkribus y corresponden a las actas del consejo de 1484 a 1798; el corpus se deduplicó y se separaron los volúmenes de entrenamiento del dataset `staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii` de los volúmenes de validación y test, que se mantuvieron aparte. La mayor parte de los textos son transcripciones automáticas, parcialmente corregidas.

Los hiperparámetros del preentrenamiento adicional fueron: 3 épocas, bloques de 256 subtokens, tasa de aprendizaje 3e-5, tamaño de lote 32, probabilidad de enmascaramiento 0,15 y semilla 42. El entrenamiento requirió aproximadamente 5 horas en un Apple M2 Max usando el backend MPS. No se menciona el uso de RLHF, DPO ni innovaciones arquitectónicas adicionales; se trata de un ajuste estándar de MLM sobre el modelo base.

## Capacidades

- Relleno de máscaras (fill-mask) en alemán histórico: predice subtokens enmascarados en fragmentos de texto de los siglos XV a XVIII.
- Representación contextual de alto alemán histórico con grafías y formas léxicas de la época.
- Base para ajuste fino en tareas downstream, demostrado en reconocimiento de entidades nombradas (NER).
- Soporte de la librería transformers mediante `pipeline("fill-mask", ...)`.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidad multilingüe heredada del modelo base hmBERT, aunque la model card declara únicamente `de` como idioma.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Reconocimiento de entidades nombradas en actas históricas: sirve como base para el modelo `ruedtim/zh-ratsmanuale-ner-v1`, que alcanza un F1 de 0,778 sobre el corpus; se usaría como encoder preentrenado y ajuste fino con capas de clasificación token a token.
- Búsqueda y recuperación documental en archivos históricos: las representaciones contextuales permiten indexar y comparar fragmentos de actas con grafías variables, facilitando la búsqueda por similitud semántica sobre fondos digitalizados.
- Normalización y corrección de transcripciones Transkribus: el modelo puede emplearse para puntuar o proponer correcciones de palabras mal transcritas mediante fill-mask sobre pasajes dudosos.
- Enriquecimiento de metadatos archivísticos: clasificación de fragmentos por tipo documental o extracción de nombres de personas y lugares para generar índices onomásticos y toponímicos.
- Investigación en humanidades digitales: análisis de vocabulario y evolución léxica del alto alemán zuriqués entre 1484 y 1798 mediante representaciones y predicciones del modelo.
- Punto de partida para otros corpus históricos alemanes: el modelo puede servir como inicialización para preentrenamiento adicional sobre colecciones similares (protocolos, crónicas, registros municipales) con pocos recursos computacionales, dado el bajo coste de entrenamiento observado (5 horas en M2 Max).
- Docencia y prototipado: ejemplos de fill-mask sobre frases históricas para demostrar el funcionamiento de modelos enmascarados en contextos de archival science.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es la mejora en la tarea NER derivada del preentrenamiento adicional:

| Tarea | Modelo base hmBERT | zh-ratsmanuale-lm-v1 | Mejora |
|---|---|---|---|
| NER (F1) | 0,743 | 0,778 | +0,035 |

La model card indica que las tres clases de entidades mejoraron, pero no se proporcionan valores por clase ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo fill-mask especializado.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 para los 110,65 M de parámetros; menos de 0,3 GB en fp16. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU para inferencia puntual. Cualquier GPU consumer (GTX 1060 en adelante, RTX 3060, RTX 4090) es suficiente.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en iGPU.
- Opciones de despliegue: transformers (pipeline fill-mask), y por compatibilidad con BERT estándar, exportación a ONNX o GGUF mediante herramientas de conversión (no documentado por el autor); vLLM y TGI no están orientados a modelos fill-mask.
- Latencia y throughput: no disponibles. El entrenamiento se realizó en un Apple M2 Max (MPS) en unas 5 horas para 3 épocas, lo que da una idea del bajo coste computacional del modelo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zh-ratsmanuale-lm-v1 | 110,65 M | no disponible | de (histórico) | fill-mask | MIT | Hugging Face |
| dbmdz/bert-base-historic-multilingual-cased (hmBERT) | ~110 M (BERT base) | no disponible | multilingüe histórico | fill-mask | MIT | Hugging Face |
| dbmdz/bert-base-german-cased | ~110 M | no disponible | de | fill-mask | MIT | Hugging Face |
| ruedtim/zh-ratsmanuale-ner-v1 | ~110 M (derivado) | no disponible | de (histórico) | NER | no disponible | Hugging Face |

La comparativa se limita a modelos de la misma familia y tamaño, ya que no se han publicado datos de benchmarks que permitan una comparación cuantitativa con alternativas. La ventaja diferencial de este modelo frente a hmBERT y bert-base-german-cased es su especialización en el corpus zuriqués, con la mejora de F1 en NER documentada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre actas del consejo de Zúrich (1484-1798); su rendimiento fuera de ese dominio o periodo es incierto.
- La mayor parte del corpus de entrenamiento son transcripciones automáticas de Transkribus, parcialmente corregidas, lo que puede introducir errores sistemáticos en las representaciones aprendidas.
- Solo se declara el idioma `de`; aunque el modelo base es multilingüe histórico, no se garantiza un buen rendimiento en otras lenguas.
- Es un modelo fill-mask, no un modelo generativo: no produce texto libre ni mantiene conversaciones; no dispone de tool calling ni capacidades de agente.
- Riesgo de alucinación en el sentido de predicciones plausibles pero históricamente incorrectas al rellenar máscaras; los resultados deben validarse contra las fuentes originales.
- No se han publicado evaluaciones de sesgos; al tratarse de documentos históricos, las representaciones pueden reflejar sesgos de la época.
- Licencia MIT, que permite uso comercial, pero los pesos derivan de hmBERT (MIT), por lo que se deben respetar las condiciones de ambos.
- El contexto máximo no está documentado en la model card; se asume el de BERT base, pero conviene verificarlo antes de usarlo con secuencias largas.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/zh-ratsmanuale-lm-v1
- Modelo base hmBERT: https://huggingface.co/dbmdz/bert-base-historic-multilingual-cased
- Modelo NER derivado: https://huggingface.co/ruedtim/zh-ratsmanuale-ner-v1
- Dataset de transcripciones: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii
- Contacto del autor: tim.ruediger@zh.ch
