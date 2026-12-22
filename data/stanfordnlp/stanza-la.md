# stanfordnlp/stanza-la

## Resumen

Stanza para latin (código de idioma `la`) es el paquete de modelos de procesamiento del lenguaje natural que el grupo Stanford NLP publica dentro del proyecto Stanza, una colección de herramientas para el análisis lingüístico de texto en bruto. El repositorio `stanfordnlp/stanza-la` agrupa los modelos entrenados para latin que cubren la cadena de anotación completa: tokenización, análisis morfológico (lemma y rasgos), etiquetado de partes de la oración, análisis de dependencias y reconocimiento de entidades nombradas. La etiqueta de pipeline de Hugging Face es `token-classification`, aunque el paquete contiene varios componentes en lugar de un único clasificador.

El modelo se distribuye bajo licencia Apache 2.0 y se consume mediante la librería `stanza`, no mediante `transformers`. La versión etiquetada en el repositorio es v1.16.0, con una actualización registrada el 20 de diciembre de 2026. El repositorio ocupa 8,6 GB, un tamaño que refleja el conjunto completo de pesos y recursos auxiliares (diccionarios, embeddings y modelos de cada componente) y no un único fichero de parámetros.

Su relevancia es práctica: para latin clásico y medieval no abundan los pipelines lingüísticos mantenidos y con anotación morfosintáctica completa, y Stanza ofrece una cadena reproducible, instalable con un comando y con salida en formato CoNLL-U, lo que facilita su integración en corpus digitales, proyectos de humanidades digitales y pipelines de anotación masiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cadena de modelos neuronales de Stanza: tokenizador, etiquetadores de secuencia y parser de dependencias; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | latin (`la`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible en la informacion proporcionada (paquete de la libreria `stanza`, distribuido en el repositorio de Hugging Face) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni los datos de entrenamiento. Lo que sí indica es que se trata de un paquete Stanza versionado (v1.16.0) generado automáticamente con el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y que el objetivo declarado del proyecto es cubrir el análisis lingüístico desde texto bruto hasta análisis sintáctico y reconocimiento de entidades.

Por el tipo de tareas que declara el pipeline (`token-classification`) y por el tamaño del repositorio (8,6 GB), el paquete incluye varios componentes entrenados de forma independiente para latin: segmentación de oraciones y tokens, etiquetado morfosintáctico con lematización, análisis de dependencias y reconocimiento de entidades. No hay información disponible sobre el número de tokens de entrenamiento, la composición del corpus, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas como decodificación especulativa o atención lineal. Tampoco se detalla si el entrenamiento empleó treebanks del proyecto Universal Dependencies, aunque es el formato de salida habitual de Stanza.

## Capacidades

- Segmentación de texto en oraciones y tokens para latin.
- Análisis morfológico: lematización y asignación de rasgos morfológicos (caso, número, género, tiempo, modo, persona).
- Etiquetado de partes de la oración (POS tagging) con conjuntos de etiquetas compatibles con Universal Dependencies.
- Análisis de dependencias sintácticas (dependency parsing), con salida en formato CoNLL-U.
- Reconocimiento de entidades nombradas, en la medida en que el paquete de latin incluya el componente correspondiente (no detallado en la model card).
- Procesamiento por lotes de documentos largos mediante la API de Stanza.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni modo de razonamiento extendido: es un pipeline de anotación lingüística, no un modelo generativo.
- Capacidad multilingüe: no; el paquete está entrenado únicamente para latin.

## Casos de uso

- Anotación de corpus de latin clásico: procesar textos de autores como Cicerón, Virgilio o Tácito con la API de Stanza para obtener lemas, rasgos morfológicos y árboles de dependencias en CoNLL-U, listos para su carga en bases de datos de corpus o en herramientas como ANNIS.
- Humanidades digitales y filología: construir índices de formas, concordancias y estudios de frecuencia léxica sobre ediciones digitales, aprovechando la lematización para agrupar variantes flexivas de una misma palabra.
- Búsqueda lingüística en bibliotecas digitales: enriquecer catálogos de textos latinos con metadatos sintácticos que permitan consultas del tipo "todos los ablativos absolutos" o "complementos directos de un verbo dado".
- Enseñanza de latin asistida: generar análisis gramaticales automáticos de frases de ejercicios para que un profesor o un sistema de tutoría los use como punto de partida en la corrección.
- Preprocesamiento para modelos de traducción o etiquetado posteriores: usar la segmentación y el análisis de dependencias como etapa previa a un sistema de traducción automática de latin o a un clasificador de textos por género y época.
- Detección de entidades en textos históricos: localizar nombres propios de personas, lugares y obras en crónicas latinas medievales para alimentar índices onomásticos, siempre que el componente NER esté disponible para latin.
- Análisis diacrónico: comparar la distribución de estructuras sintácticas entre autores o siglos procesando lotes de textos con la misma versión del paquete (v1.16.0), lo que garantiza comparabilidad entre ejecuciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall ni F1 para ninguna de las tareas (POS, lematización, dependencias o NER), ni comparaciones con otros analizadores de latin.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 8,6 GB en disco, pero ese tamaño incluye todos los recursos del paquete y no equivale a la memoria necesaria en tiempo de ejecución; la model card no desglosa el consumo por componente.
- GPU recomendadas: no disponible. Stanza puede ejecutarse en CPU y en GPU; la model card no especifica modelos de GPU probados ni requisitos mínimos.
- Cabe en GPU de consumo: no hay datos oficiales. Dado que la inferencia de un pipeline de etiquetado de secuencias y parsing suele ser ligera en comparación con modelos generativos, es razonable esperar que funcione en GPUs de consumo, pero no hay cifras publicadas que lo confirmen.
- Opciones de despliegue: la vía oficial es la librería `stanza` (instalación con `pip install stanza` y descarga del paquete de latin mediante `stanza.download('la')`). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de pipeline.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-la (v1.16.0) | Pipeline de anotación lingüística (tokenización, morfología, dependencias, NER) | Latin | no disponible | Apache 2.0 | Hugging Face y librería `stanza` |
| LatinCy (spaCy para latin) | Pipeline de anotación lingüística sobre spaCy | Latin | no disponible | no disponible en la informacion proporcionada | Paquete de spaCy |
| UDPipe (modelos de Universal Dependencies) | Pipeline de tokenización, etiquetado y parsing | Múltiples, con modelos para latin | no disponible | no disponible en la informacion proporcionada | Repositorio de UDPipe y Universal Dependencies |
| CLTK (Classical Language Toolkit) | Conjunto de herramientas NLP para lenguas clásicas | Latin, griego antiguo y otras | no disponible | no disponible en la informacion proporcionada | Librería de Python |

La comparación se limita a categorías y disponibilidad: no hay datos de rendimiento publicados en la información proporcionada que permitan contrastar métricas entre estas alternativas.

## Limitaciones y advertencias

- No hay métricas publicadas: sin datos de F1 o precisión no es posible estimar la calidad del análisis en latin clásico frente a latin medieval o tardío, ni en textos con ortografía normalizada frente a ediciones diplomáticas.
- Dominio de entrenamiento desconocido: la model card no detalla el corpus utilizado, por lo que el comportamiento fuera del género o la época de entrenamiento es incierto.
- Sesgo de anotación: como cualquier modelo entrenado sobre treebanks, hereda las convenciones de anotación de sus datos de origen; las etiquetas pueden no coincidir con las de otros esquemas gramaticales.
- Riesgo de errores en textos ruidosos: en inscripciones, manuscritos con abreviaturas o texto con erratas de OCR, la tokenización y la lematización pueden degradarse.
- Licencia: Apache 2.0 permite uso comercial y modificación con atribución y aviso de cambios; no obstante, conviene revisar las licencias de los recursos auxiliares incluidos en el paquete (embeddings y diccionarios), que la model card no detalla.
- Tamaño del repositorio: 8,6 GB de descarga, lo que puede ser problemático en entornos con espacio o ancho de banda limitados.
- Sin capacidades generativas: no debe emplearse para tareas de generación, resumen o diálogo; su salida es anotación estructurada.
- Idiomas: exclusivamente latin; no cubre griego antiguo ni otras lenguas clásicas en este paquete.
- Actualización automática: la model card indica que el repositorio se prepara de forma automática con `hugging_stanza.py`, por lo que la versión puede cambiar sin un registro detallado de cambios en la propia card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-la
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio de Stanza en GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de preparación de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
