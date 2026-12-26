# stanfordnlp/corenlp-italian

## Resumen

`stanfordnlp/corenlp-italian` es el paquete de modelos lingüísticos para italiano del framework Stanford CoreNLP, una suite de procesamiento del lenguaje natural escrita en Java y mantenida por el Stanford NLP Group. No es un modelo generativo, sino un conjunto de anotadores (tokenización, segmentación de frases, etiquetado morfosintáctico, reconocimiento de entidades nombradas, análisis de dependencias y de constituyentes, coreferencia, sentimiento, atribución de citas y relaciones) empaquetados para su uso mediante la librería CoreNLP.

El repositorio tiene un tamaño de 0,4 GB y contiene los pesos y recursos del pipeline en italiano. La model card es mínima: procede de una generación automática con el script `hugging_corenlp.py` del repositorio `stanfordnlp/huggingface-models`, por lo que no detalla arquitectura, datos de entrenamiento ni métricas.

Su relevancia actual es acotada pero clara: cubre la necesidad de un pipeline NLP clásico, determinista y de código abierto (GPL-2.0) para italiano, instalable de forma local sin GPU y sin dependencias de servicios en la nube, algo útil cuando se requiere análisis sintáctico o reconocimiento de entidades offline y reproducible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de anotadores estadísticos de Stanford CoreNLP (modelos supervisados de etiquetado y parsing); arquitectura interna concreta no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (CoreNLP procesa documentos por frases; no es una ventana de contexto de LLM) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Italiano (`it`) |
| Licencia | GPL-2.0 |
| Formato de pesos | Recursos Java/serializados propios de CoreNLP (no se indica safetensors ni GGUF); tamano del repo 0,4 GB |

## Arquitectura y entrenamiento

CoreNLP no expone una arquitectura de red única: el paquete para italiano agrupa varios modelos entrenados de forma independiente para cada tarea de anotación (POS tagging, NER, dependency parsing, constituency parsing, coreferencia, sentimiento y relaciones), ejecutados en cascada sobre el texto de entrada. La información disponible no especifica las arquitecturas concretas ni el tamaño de cada componente.

Tampoco se documenta el número de tokens de entrenamiento, la composición del corpus, ni si hubo fases de ajuste con datos anotados adicionales. La model card indica únicamente la procedencia automática del repositorio y enlaza a la documentación general de CoreNLP para detalles del funcionamiento.

## Capacidades

- Tokenización y segmentación de frases en italiano.
- Etiquetado de partes de la oración (POS) y análisis morfológico.
- Reconocimiento de entidades nombradas (personas, organizaciones, lugares, etc., según el inventario estándar de CoreNLP).
- Normalización de valores numéricos y temporales.
- Análisis sintáctico de dependencias y análisis de constituyentes.
- Resolución de correferencia.
- Análisis de sentimiento a nivel de frase o documento.
- Atribución de citas y extracción de relaciones.
- Anotación multilingüe limitada al italiano en este paquete.
- No dispone de generación de texto, razonamiento generativo ni mecanismos de tool calling o uso como agente.

## Casos de uso

- Preprocesamiento de corpus italianos para investigación: tokenización, POS tagging y parsing de dependencias antes de entrenar o evaluar modelos propios, aprovechando que la suite es determinista y offline.
- Extracción de entidades en documentos legales o administrativos italianos: aplicar el pipeline NER a contratos o expedientes para indexar personas, organizaciones y lugares sin enviar datos a servicios externos.
- Análisis de sentimiento en reseñas o prensa en italiano: el anotador de sentimiento permite clasificar opiniones por frase y agregarlas a nivel de documento.
- Construcción de grafos de conocimiento a partir de noticias: combinando NER, correferencia y extracción de relaciones se pueden generar tripletas sujeto-relación-objeto.
- Normalización temporal en documentos financieros: detección y normalización de expresiones de fecha y dinero permitida por los anotadores de valores numéricos y temporales.
- Resumen extractivo y atribución de fuentes en periodismo: la detección de citas y la correferencia ayudan a identificar quién dice qué en artículos italianos.
- Enseñanza y prototipado de NLP: al estar escrito en Java y empaquetado como librería, permite ilustrar conceptos de análisis sintáctico sin infraestructura de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión, recall o F1 para ninguna de las tareas de anotación en italiano, ni comparativas con otros modelos.

## Requisitos de hardware

- No requiere GPU: CoreNLP es una librería Java que se ejecuta en CPU.
- Memoria RAM: el pipeline completo para italiano puede necesitar entre 4 y 8 GB de RAM si se cargan todos los anotadores; no hay cifras oficiales disponibles en la información proporcionada.
- Almacenamiento: 0,4 GB para el repositorio de modelos.
- GPU recomendadas: no aplica.
- Opciones de despliegue: uso como librería Java (Maven/Gradle) a través de la API de CoreNLP; también existe el servidor HTTP integrado de CoreNLP para exponer anotaciones.
- Latencia y throughput: no disponibles. Dependen del número de anotadores activados y del hardware.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Stanford CoreNLP (paquete italiano) | Pipeline NLP clásico (Java) | Italiano | GPL-2.0 | Hugging Face / GitHub Stanford | Sin datos de benchmarks en la info disponible |
| spaCy (`it_core_news_*`) | Pipeline NLP clásico (Python) | Italiano | MIT (código) con modelos bajo licencia propia | Disponible vía spaCy | Alternativa Python; no se dispone de comparativa numérica en esta ficha |
| Stanza (Stanford NLP) | Pipeline neuronal (Python) | Italiano | Apache 2.0 | Disponible vía Stanford NLP | Misma institución, API más moderna; sin datos comparativos en la info disponible |

No se dispone de resultados de benchmarks ni de comparativas cuantitativas con estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Alucinación: al no ser un modelo generativo, no produce texto libre; los errores se manifiestan como etiquetas incorrectas (POS, NER, parses) más que como contenido inventado.
- Sesgos: no hay documentación sobre sesgos en los datos de entrenamiento del paquete italiano.
- Cobertura limitada al italiano; no se ha documentado el dominio de entrenamiento (noticias, web, etc.), lo que puede afectar el rendimiento en textos especializados.
- Licencia GPL-2.0: el uso comercial es posible, pero impone obligaciones de copyleft si se distribuye software derivado; conviene revisar el impacto antes de integrarlo en productos propietarios.
- Model card mínima y generada automáticamente, sin métricas ni instrucciones de uso específicas para el paquete italiano.
- Dependencia del ecosistema Java y de la gestión manual de anotadores; el pipeline completo es más pesado y lento que una selección parcial.
- No apto para tareas generativas, de razonamiento libre ni de conversación.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/corenlp-italian
- Sitio oficial de CoreNLP: https://stanfordnlp.github.io/CoreNLP
- Repositorio GitHub: https://github.com/stanfordnlp/CoreNLP
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
