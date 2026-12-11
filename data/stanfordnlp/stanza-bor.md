# stanfordnlp/stanza-bor

## Resumen

Stanza-bor es el paquete de modelos lingüísticos de Stanza para el bororo (código ISO 639-3 `bor`), una lengua macrogé del tronco otopamé hablada por el pueblo bororo en el estado de Mato Grosso (Brasil). Lo desarrolla el grupo Stanford NLP dentro del proyecto Stanza, una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades sobre texto en bruto. El modelo se publica como un pipeline de `token-classification` empaquetado en la librería Stanza, no como un modelo de lenguaje generativo.

La relevancia de este artefacto es doble. Por un lado, extiende el procesamiento del lenguaje natural a una lengua de bajos recursos con muy poca presencia en herramientas computacionales. Por otro, forma parte de la versión 1.16.0 del ecosistema Stanza, lo que garantiza compatibilidad con el resto de pipelines y con las interfaces de Python del proyecto. El repositorio ocupa 0,2 GB y se distribuye bajo licencia Apache 2.0, lo que permite su uso comercial sin restricciones adicionales.

Conviene subrayar que no se trata de un modelo de parámetros masivos ni de un transformer generativo: es un conjunto de modelos especializados (tokenizador, etiquetador morfosintáctico, lematizador, parser de dependencias y reconocedor de entidades, según lo que el paquete incluya) entrenados específicamente para el bororo. La información pública disponible no detalla qué componentes concretos incluye este paquete ni sus métricas de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stanza de tokenización y etiquetado (modelos neuronales por componente); arquitectura interna por componente no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato nativo de Stanza) |
| Idiomas soportados | bororo (`bor`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos nativos de Stanza (`.pt`), empaquetados en el repositorio de Hugging Face; no se distribuye en safetensors ni GGUF |
| Version del modelo | 1.16.0 (tag `v1.16.0`) |
| Tamano del repositorio | 0,2 GB |
| Libreria | stanza |
| Tarea declarada | token-classification |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura de pipeline en la que cada etapa (segmentación de frases y palabras, etiquetado POS, lematización, análisis de dependencias y NER) se implementa con redes neuronales recurrentes y capas condicionales aleatorias (CRF) sobre representaciones de palabras y caracteres. El paquete `stanza-bor` instancia ese pipeline para el bororo con los modelos entrenados para esa lengua. No se dispone de información pública sobre el número de parámetros de cada componente, la composición del corpus de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de ajuste fino adicionales.

La model card indica únicamente que el paquete se generó automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, con fecha de actualización de diciembre de 2026. No se documentan innovaciones técnicas específicas para esta lengua, ni datos de evaluación intrínseca, ni comparaciones con otros sistemas. Cualquier afirmación sobre calidad o cobertura gramatical del modelo para el bororo carecería de respaldo en la información disponible.

## Capacidades

- Análisis lingüístico de texto en bororo dentro del pipeline Stanza: segmentación en frases y palabras, etiquetado de categorías gramaticales, lematización, análisis de dependencias y reconocimiento de entidades, en la medida en que el paquete incluya esos componentes (no detallado en la información disponible).
- Procesamiento por lotes de documentos mediante la API de Stanza en Python.
- Integración con el resto de utilidades del ecosistema Stanza (visualización de árboles de dependencias, exportación a CoNLL-U).
- No es un modelo generativo: no produce texto, no razona, no escribe código ni resuelve problemas matemáticos.
- No soporta tool calling ni function calling.
- No implementa agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al bororo; no cubre otras lenguas.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Documentación lingüística de campo: investigadores que transcriben y anotan corpus orales de bororo pueden pasar el texto por el pipeline para obtener automáticamente segmentación, lemas y etiquetas POS, reduciendo el trabajo manual de anotación previa a la revisión experta.
- Construcción de corpus anotados: el modelo permite generar anotaciones preliminares en formato CoNLL-U que después se corrigen manualmente, acelerando la creación de treebanks para una lengua con pocos recursos.
- Enseñanza y revitalización lingüística: herramientas educativas para hablantes y aprendices de bororo que necesiten analizar la estructura gramatical de frases, identificar categorías de palabras o consultar lemas.
- Búsqueda y recuperación de información en bororo: indexación de documentos en esta lengua con normalización léxica y lematización, útil para archivos etnográficos y colecciones digitales.
- Preservación digital en archivos y museos: procesamiento de materiales escritos en bororo para su catalogación, con extracción de entidades (nombres propios, topónimos) que faciliten la descripción archivística.
- Investigación tipológica comparada: análisis morfosintáctico automatizado de muestras de bororo para estudios comparativos con otras lenguas del tronco macrogé, siempre con validación humana de los resultados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio completo ocupa 0,2 GB, por lo que cabe holgadamente en cualquier GPU de consumo y en la mayoría de entornos de CPU.
- Inferencia viable en CPU para volúmenes moderados de texto; Stanza está optimizado para ejecución en CPU además de GPU.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 no aportan ventajas significativas frente a opciones más modestas para este tamaño de modelo.
- Despliegue mediante la librería `stanza` de Python (instalación con `pip install stanza` y descarga del paquete `bor`); no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Lengua | Tipo | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-bor | bororo | Pipeline Stanza (token-classification) | Apache 2.0 | no disponible | Hugging Face, librería stanza |
| stanfordnlp/stanza-<otras lenguas> | otras lenguas | Pipeline Stanza | Apache 2.0 | no disponible | Hugging Face, librería stanza |
| spaCy (modelos por lengua) | principalmente lenguas europeas | Pipeline NLP | MIT | no disponible | Repositorio de spaCy |

No se conocen en la información disponible alternativas específicas para el bororo con las que comparar parámetros, contexto o rendimiento. La comparación con otros paquetes de Stanza o con spaCy es únicamente cualitativa: Stanza cubre un catálogo más amplio de lenguas de bajos recursos, mientras que spaCy ofrece un ecosistema más orientado a producción en lenguas mayoritarias.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones; cualquier uso que requiera generación está fuera de su alcance.
- La cobertura y la calidad del análisis para el bororo no están documentadas públicamente; los resultados deben validarse con hablantes nativos o lingüistas antes de usarse en investigación publicable.
- Riesgo de errores de anotación en textos con ortografía no normalizada, variantes dialectales o préstamos del portugués, frecuentes en contextos de contacto lingüístico.
- El corpus de entrenamiento y su composición son desconocidos, por lo que no se puede evaluar el sesgo de dominio (por ejemplo, predominio de textos bíblicos o etnográficos).
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero no hay garantías del autor sobre el rendimiento.
- El paquete se genera automáticamente; la model card no incluye documentación lingüística específica ni métricas de evaluación.
- No apto para despliegue en servidores de inferencia de modelos generativos (vLLM, TGI, Ollama); requiere la librería Stanza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-bor
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
