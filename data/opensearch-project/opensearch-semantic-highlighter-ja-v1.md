# opensearch-project/opensearch-semantic-highlighter-ja-v1

## Resumen

`opensearch-semantic-highlighter-ja-v1` es un clasificador de frases en japonés desarrollado por el proyecto OpenSearch. Recibe un documento en japonés y una consulta, y devuelve una puntuación binaria (probabilidad) para cada frase del documento indicando su relevancia respecto a la consulta. Es la contraparte en japonés del modelo `opensearch-project/opensearch-semantic-highlighter-v1`, que solo cubre inglés.

El modelo parte de `sbintuitions/modernbert-ja-130m` (arquitectura ModernBERT, aproximadamente 132 millones de parámetros) y se ha ajustado con todos sus pesos más una cabeza de clasificación de frases. Su objetivo es alimentar la función de resaltado semántico de OpenSearch, mostrando al usuario las frases que responden a su consulta en lugar de resaltar solo coincidencias de palabras clave.

Su relevancia actual radica en dos casos: mejorar la experiencia de búsqueda en documentos largos (manuales, FAQ, fichas de producto) y actuar como filtro previo en pipelines de RAG, seleccionando únicamente las frases relevantes de los documentos recuperados antes de pasarlas a un modelo de lenguaje, lo que reduce el ruido en el contexto. La licencia es Apache 2.0 y los pesos están en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con cabeza de clasificación de frases (`ModernBertTaggerForSentenceExtraction`) |
| Parametros totales | 132.141.570 (según metadatos del Hub) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible de forma explícita; la evaluación usa ventanas de 512 tokens con stride de 128 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con código Python personalizado, `custom_code` / `auto_map`) |

## Arquitectura y entrenamiento

El modelo se basa en `sbintuitions/modernbert-ja-130m`, un encoder ModernBERT en japonés de unos 132 millones de parámetros. Sobre esa base se añade una cabeza de clasificación de frases: la clase `ModernBertTaggerForSentenceExtraction` (definida en `modeling_highlighter.py`) agrupa los estados ocultos de los tokens de cada frase, calcula la media de esas representaciones y clasifica cada frase con una capa lineal, produciendo una probabilidad de relevancia por frase. La segmentación de frases en la evaluación se realizó con GiNZA, y el procesamiento de documentos largos se hace mediante ventanas de 512 tokens con solapamiento (stride de 128).

El ajuste fino se realizó sobre datos públicos de respuesta a preguntas en japonés construidos a partir de artículos de Wikipedia. El conjunto incluye preguntas cuyas respuestas abarcan varias frases y preguntas sin respuesta en el documento. Parte de los datos (los rangos de frases respuesta y una traducción al japonés de datos en inglés) son sintéticos, generados con un modelo de pesos abiertos con licencia Apache 2.0. No se mencionan en la información disponible detalles sobre RLHF, DPO ni fases de alineamiento adicionales.

## Capacidades

- Clasificación por frase de la relevancia de cada frase de un documento japonés frente a una consulta, devolviendo una probabilidad por frase.
- Resaltado semántico de resultados de búsqueda mediante la función de semantic highlighting de OpenSearch.
- Manejo de preguntas con respuesta en varias frases y de preguntas sin respuesta en el documento (para las que el modelo no resalta ninguna frase).
- Procesamiento de documentos largos mediante ventanas de 512 tokens con solapamiento.
- Integración con la librería `transformers` (pipeline `text-classification`) y con Text Embeddings Inference (`text-embeddings-inference` en los tags).
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.
- Uso principal en modo pregunta-consulta; para consultas que no son preguntas (listas de palabras clave, descripciones de problemas) el rendimiento baja.

## Casos de uso

- Resaltado semántico en resultados de búsqueda de OpenSearch: integrar el modelo en el plugin de búsqueda para resaltar, en lugar de las palabras coincidentes, las frases que realmente responden a la consulta del usuario en documentos japoneses.
- Soporte al cliente basado en FAQ: indexar bases de conocimiento en japonés y mostrar al cliente la frase exacta que contesta su pregunta sobre políticas de devolución, plazos o garantías, reduciendo la lectura de respuestas extensas.
- Pre-filtrado en pipelines de RAG en japonés: tras recuperar varios documentos, ejecutar el modelo para conservar solo las frases con probabilidad alta y enviar únicamente ese subconjunto al modelo generador, disminuyendo tokens de contexto y ruido.
- Manuales técnicos y documentación de producto: localizar en guías extensas la frase que indica el procedimiento o el valor solicitado (por ejemplo, tiempos de cocción o pasos de configuración) y resaltarla en la interfaz.
- Búsqueda interna empresarial sobre políticas y normativas en japonés: destacar el artículo o cláusula concreta que responde a la consulta de un empleado sin obligarle a leer el documento completo.
- Evaluación y moderación de calidad de datos de QA: usar las probabilidades por frase para construir o revisar conjuntos de datos de preguntas y respuestas, detectando documentos donde ninguna frase supera el umbral.
- Ajuste de umbral en producción: calibrar el umbral (por ejemplo 0.5 o inferior) según el equilibrio deseado entre cobertura de frases relevantes y falsos positivos, especialmente con consultas que no son preguntas.

## Benchmarks y rendimiento

Evaluación propia del modelo: F1 micro a nivel de frase, con segmentación de frases mediante GiNZA y ventanas de 512 tokens con stride de 128.

| Conjunto de evaluacion | F1 |
|---|---|
| Traducción al japonés del split de validación de MultiSpanQA (1.956 ejemplos) | 0,650 |
| JSQuAD, split de validación (4.442 ejemplos, no usado en entrenamiento) | 0,782 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con unos 132 millones de parámetros en fp32, los pesos ocupan aproximadamente 0,5 GB (tamaño del repositorio), por lo que con la activación y el batching puede caber holgadamente en una GPU de consumo típica.
- GPU recomendadas: no hay recomendaciones publicadas en la información disponible; por tamaño, el modelo puede ejecutarse en GPUs de consumo como RTX 4090/3090/4080 e incluso en GPUs con menos VRAM, además de en A100, H100 o L4 para alto rendimiento.
- Cabe en GPU de consumo: sí, por el tamaño del modelo (aproximadamente 0,5 GB de pesos), aunque no se especifican requisitos mínimos.
- Opciones de despliegue: `transformers` (con `transformers>=5`, `torch` y `ja-ginza` para la segmentación), Text Embeddings Inference (según los tags `text-embeddings-inference` y `endpoints_compatible`) e integración en el motor OpenSearch.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Idioma | Licencia | Rendimiento |
|---|---|---|---|---|---|
| opensearch-semantic-highlighter-ja-v1 | 132 M | Ventanas de 512 tokens en evaluación | Japonés | Apache 2.0 | F1 0,650 (MultiSpanQA JA) y 0,782 (JSQuAD) |
| opensearch-project/opensearch-semantic-highlighter-v1 | no disponible | no disponible | Inglés | no disponible | no disponible |
| sbintuitions/modernbert-ja-130m (modelo base) | ~130 M | no disponible | Japonés | MIT | No es un clasificador de frases; no comparable directamente |

No se dispone de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo funciona mejor cuando la consulta es una pregunta. Con consultas que no son preguntas (listas de palabras clave, descripción de un problema), la frase relevante suele quedar por debajo del umbral de 0,5 y no se resalta nada; en esos casos se recomienda bajar el umbral.
- El umbral es sensible: bajarlo aumenta la cobertura pero incrementa los falsos positivos; subirlo hace lo contrario. Debe calibrarse según documentos y consultas.
- El modelo solo cubre japonés; no está entrenado para otros idiomas.
- Parte de los datos de entrenamiento son sintéticos (traducción al japonés de datos en inglés y rangos de frases respuesta generados con un modelo Apache 2.0), lo que puede introducir sesgos o artefactos de la distribución sintética.
- La salida es una probabilidad por frase; no genera texto ni respuestas, por lo que no debe usarse como generador.
- La evaluación se limita a dos conjuntos (MultiSpanQA JA y JSQuAD); no hay datos de evaluación publicados sobre otros dominios o distribuciones.
- No se han publicado datos sobre sesgos, toxicidad, tasa de alucinación (no aplica como generador) ni comportamiento en documentos fuera de Wikipedia.
- Restricciones de licencia: Apache 2.0 (uso comercial permitido, con atribución y avisos correspondientes); el modelo base tiene licencia MIT.
- El código personalizado (`custom_code` / `auto_map` en `config.json`) requiere cargar `modeling_highlighter.py` y confiar en el código del repositorio; hay que revisarlo antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/opensearch-project/opensearch-semantic-highlighter-ja-v1
- Contraparte en inglés: https://huggingface.co/opensearch-project/opensearch-semantic-highlighter-v1
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Dataset JSQuAD: https://huggingface.co/datasets/sbintuitions/JSQuAD
- Sitio de OpenSearch: https://opensearch.org/
- Descargas de OpenSearch: https://opensearch.org/downloads/
- Documentación de OpenSearch: https://docs.opensearch.org/latest/
- Entrada de Wikipedia sobre OpenSearch: https://en.wikipedia.org/wiki/OpenSearch_(software)
- Introducción a OpenSearch: https://docs.opensearch.org/latest/getting-started/intro/
