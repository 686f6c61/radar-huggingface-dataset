# stanfordnlp/stanza-lt

## Resumen

Stanza-lt es el paquete de modelos de análisis lingüístico que el proyecto Stanza (Stanford NLP Group) publica para el lituano. No es un modelo generativo ni un LLM: es un conjunto de modelos especializados de etiquetado por token y análisis sintáctico (tokenización, lematización, POS tagging, morfología, dependencias y reconocimiento de entidades) entrenados dentro del pipeline de Stanza, la evolución del Universal Dependencies toolkit de Stanford.

La relevancia práctica es acotada pero clara: para cualquier pipeline de NLP en lituano que necesite análisis morfosintáctico preciso, Stanza-lt ofrece una de las implementaciones de referencia, mantenida activamente y con licencia permisiva. La versión publicada es la 1.16.0.1 y el repositorio ocupa 9,7 GB, lo que refleja que empaqueta múltiples modelos (uno por tarea) más vocabularios y embeddings, no un único checkpoint.

Se trata de un artefacto de la librería `stanza`, con pipeline `token-classification`, restringido al idioma lituano (`lt`) y distribuido bajo Apache 2.0, lo que permite uso comercial sin restricciones de atribución más allá de las habituales de la licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales recurrentes/transformer por tarea dentro del pipeline Stanza (tokenización, lematización, POS, morfología, dependencias, NER); arquitectura exacta por componente no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de etiquetado por token/frase, no ventana generativa) |
| Tipos de cuantizacion | no disponible (no se publican pesos cuantizados) |
| Idiomas soportados | lituano (lt) |
| Licencia | Apache 2.0 |
| Formato de pesos | artefactos propios de Stanza (checkpoints PyTorch y vocabularios dentro del repo de 9,7 GB); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico que encadena varios modelos neuronales: tokenizador, lematizador, etiquetador POS y de rasgos morfológicos, parser de dependencias y reconocedor de entidades nombradas. Cada componente se entrena de forma supervisada sobre corpus anotados (en el ecosistema Stanza, típicamente Universal Dependencies para sintaxis y morfología), y el paquete `stanza-lt` agrupa los checkpoints correspondientes al lituano junto con sus vocabularios y recursos auxiliares.

La model card no detalla el número de tokens de entrenamiento, la composición exacta de los datasets, ni si hubo ajuste por refuerzo. Tampoco documenta innovaciones técnicas específicas de esta versión. El repositorio se genera automáticamente mediante `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, y la versión empaquetada es la 1.16.0.1.

## Capacidades

- Tokenización de texto lituano en unidades léxicas y de frase.
- Lematización: reducción de formas flexionadas a su lema.
- Etiquetado POS (part of speech) y rasgos morfológicos (caso, género, número, persona, tiempo, etc.).
- Análisis de dependencias sintácticas (parseo de constituyentes y dependencias).
- Reconocimiento de entidades nombradas (NER) como parte del pipeline Stanza.
- Procesamiento por lotes y ejecución en CPU o GPU mediante la librería Stanza.
- Integración con el ecosistema Stanza (Python) y con el formato CoNLL-U.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje generativo.

## Casos de uso

- Análisis morfosintáctico de corpus lituanos en investigación lingüística: el pipeline produce anotaciones CoNLL-U con POS, rasgos morfológicos y dependencias, adecuadas para estudios de frecuencia, sintaxis o variación.
- Construcción de árboles de dependencias para extracción de relaciones: útil en pipelines de información estructurada sobre documentos en lituano (por ejemplo, extracción de sujeto-verbo-objeto en noticias).
- Indexación y búsqueda semántica ligera basada en lemas: la lematización permite normalizar consultas y documentos antes de indexar en un motor de búsqueda.
- Preprocesado para sistemas de traducción automática o resumen: la segmentación y el etiquetado morfológico alimentan etapas posteriores en pipelines de PLN.
- Anonimización y detección de entidades nombradas: el componente NER permite localizar nombres de personas, organizaciones y lugares en textos lituanos antes de almacenarlos o publicarlos.
- Enriquecimiento de bases de datos documentales: anotar automáticamente artículos legales o administrativos en lituano con POS y dependencias para facilitar consultas estructuradas.
- Docencia y evaluación de herramientas de PLN: comparar el rendimiento de Stanza frente a otros analizadores (spaCy, UDPipe) en lituano usando corpus anotados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de modelos de etiquetado por token y no de un LLM, el consumo es moderado y depende del componente y del tamaño de lote.
- GPU recomendadas: cualquier GPU con soporte CUDA es suficiente para acelerar el pipeline; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, previsiblemente en GPUs consumer (por ejemplo, serie RTX), aunque no se documenta VRAM exacta.
- Opciones de despliegue: librería Python `stanza` (CPU o GPU), con descarga del paquete `lt` y ejecución del pipeline; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Contexto / tarea | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-lt | Pipeline de etiquetado y análisis sintáctico | Lituano (lt) | Apache 2.0 | Tokenización, POS, morfología, dependencias, NER | Hugging Face, librería Stanza |
| spaCy (modelos `lt`) | Pipeline de PLN | Lituano | MIT (librería) | Tokenización, POS, dependencias, NER | Disponible vía spaCy |
| UDPipe (modelos UD) | Analizador morfosintáctico | Lituano | MIT / según modelo | POS, morfología, dependencias | Disponible vía UDPipe y Universal Dependencies |
| Stanza (otros idiomas) | Pipeline de PLN | Multilingüe | Apache 2.0 | Mismo conjunto de tareas | Hugging Face |

La comparación de rendimiento cuantitativo entre estos sistemas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Recurso exclusivo para lituano: no procesa otros idiomas ni mezcla de idiomas de forma fiable.
- No es un modelo generativo: no permite chat, redacción, resumen ni razonamiento; cualquier expectativa de LLM es inadecuada.
- Riesgo de errores en dominios especializados (texto jurídico, biomédico, coloquial) y en texto con ruido ortográfico o abreviaturas no estándar.
- El NER puede fallar en entidades poco frecuentes o nombres propios atípicos; conviene validar en el dominio objetivo.
- El tamaño del repositorio (9,7 GB) implica descargas y almacenamiento considerables; planificar el espacio en disco.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus de entrenamiento subyacentes si se requiere trazabilidad legal completa.
- La model card no documenta sesgos ni evaluaciones de robustez; no hay garantías publicadas sobre comportamiento en producción.
- El repo se regenera automáticamente; fijar la versión (v1.16.0.1) para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-lt
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
