# stanfordnlp/stanza-sr

## Resumen

Stanza for Serbian (sr) es el paquete de modelos de análisis lingüístico que el proyecto Stanza (Stanford NLP) publica para el serbio. No es un modelo generativo, sino un conjunto de modelos de etiquetado de tokens y análisis sintáctico (tokenización, lematización, POS tagging, dependencias y NER) entrenados para procesar texto en serbio desde texto bruto hasta representaciones lingüísticas estructuradas.

El repositorio corresponde a la versión 1.16.0 del pipeline de Stanza y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Su relevancia radica en que ofrece un pipeline lingüístico completo y mantenido para una lengua eslava de bajos recursos como el serbio, con modelos entrenados sobre corpus anotados y una interfaz uniforme con el resto de idiomas soportados por Stanza.

El repositorio ocupa 8,9 GB, un tamaño que refleja que contiene múltiples componentes (tokenizador, tagger, parser, lematizador, NER) y sus ficheros de vocabulario y embeddings asociados, no un único modelo neuronal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenización, POS tagging, lematización, análisis de dependencias y NER); arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa documentos completos mediante segmentación en frases) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Serbio (sr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Ficheros de modelo de Stanza (formato propio de la librería `stanza`); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico que encadena varios modelos neuronales especializados: un tokenizador, un etiquetador de partes de la oración (POS), un lematizador, un analizador de dependencias y un reconocedor de entidades nombradas (NER). Cada componente se entrena de forma supervisada sobre corpus anotados del idioma correspondiente y se ejecuta secuencialmente sobre el texto de entrada.

La información disponible no detalla el número de tokens de entrenamiento, la composición exacta de los datasets del serbio ni si se aplicaron técnicas de ajuste fino específicas más allá del entrenamiento supervisado estándar de cada componente. El repositorio se actualiza automáticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, y la versión publicada es la 1.16.0.

## Capacidades

- Tokenización de texto en serbio, incluyendo segmentación en frases y palabras.
- Etiquetado de partes de la oración (POS tagging) con el conjunto de etiquetas del proyecto Universal Dependencies.
- Lematización de formas flexionadas a su lema.
- Análisis sintáctico de dependencias (dependency parsing) para obtener la estructura de la oración.
- Reconocimiento de entidades nombradas (NER) mediante etiquetado de tokens.
- Procesamiento de texto bruto de principio a fin con una única llamada al pipeline.
- Interfaz coherente con el resto de idiomas de Stanza, lo que facilita el procesamiento multilingüe cuando se combina con otros paquetes de idioma.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso, y no tiene modo de pensamiento ni capacidades de visión o audio.

## Casos de uso

- Análisis de opiniones y redes sociales en serbio: el pipeline extrae POS, lemas y entidades de publicaciones y comentarios, lo que permite construir índices de búsqueda y estudios de opinión sobre corpus serbios sin depender de servicios en la nube.
- Construcción de corpus lingüísticos anotados: investigadores pueden procesar grandes volúmenes de texto serbio para obtener anotaciones morfosintácticas y sintácticas que sirvan como base de estudios o de entrenamiento de otros modelos.
- Normalización y enriquecimiento de datos para motores de búsqueda: la lematización y el POS tagging permiten indexar documentos serbios por lema en lugar de por forma superficial, mejorando la recuperación ante variaciones morfológicas.
- Extracción de entidades para sistemas de información: el componente NER identifica personas, organizaciones y lugares en noticias y documentos serbios, útil para sistemas de seguimiento de medios o de gestión documental.
- Preprocesamiento para pipelines de NLP aguas abajo: el análisis de dependencias y el POS tagging sirven de entrada a tareas como extracción de relaciones, análisis de sentimiento basado en aspectos o resumen extractivo.
- Digitalización y análisis de patrimonio documental serbio: el pipeline procesa textos históricos o administrativos para generar metadatos lingüísticos que faciliten su consulta y preservación.
- Evaluación y benchmarking de herramientas de NLP para lenguas eslavas del sur: al ser un pipeline mantenido y con licencia permisiva, sirve como línea base reproducible en comparativas de análisis lingüístico para el serbio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 8,9 GB en disco, aunque en tiempo de ejecución solo se cargan los componentes del pipeline que se invoquen; el consumo de memoria depende de los procesadores activados.
- Inferencia en CPU: viable para volúmenes moderados de texto, ya que los modelos de Stanza son de tamaño reducido por componente en comparación con modelos generativos.
- GPU: no es imprescindible; Stanza puede ejecutarse en CPU y aprovecha GPU (CUDA) si está disponible para acelerar el procesamiento por lotes.
- No se dispone de estimaciones de VRAM específicas ni de cifras de latencia o throughput en la información proporcionada.
- Despliegue: la librería `stanza` de Python es la vía principal; el paquete se descarga desde Hugging Face o desde los servidores del proyecto. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no tratarse de un modelo generativo con pesos en formatos estándar de inferencia.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Contexto / alcance | Disponibilidad |
|---|---|---|---|---|---|
| Stanza sr (este modelo) | Serbio | Pipeline lingüístico (tokenización, POS, lemas, dependencias, NER) | Apache 2.0 | Documento completo por segmentación en frases | Hugging Face, librería `stanza` |
| spaCy sr | Serbio | Pipeline lingüístico | MIT (librería); modelos con licencias propias | Documento completo | Repositorio de modelos de spaCy |
| UDPipe (modelos UD para serbio) | Serbio | Pipeline lingüístico (tokenización, POS, lemas, dependencias) | Apache 2.0 / UD | Documento completo | Repositorio UDPipe y Universal Dependencies |
| Stanza para otros idiomas eslavos del sur (p. ej. hr, sl) | Croata, esloveno | Pipeline lingüístico | Apache 2.0 | Documento completo | Hugging Face, librería `stanza` |

No se dispone de datos de rendimiento comparativo en la información proporcionada; la comparación se limita a alcance, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en serbio; el texto en otros idiomas o en variantes cercanas (croata, bosnio) puede degradar la calidad de la anotación.
- Al ser un pipeline de etiquetado y no un modelo generativo, no puede responder preguntas, generar texto ni mantener conversaciones.
- El rendimiento en dominios muy alejados del corpus de entrenamiento (texto histórico, jerga, dominios técnicos muy específicos) no está documentado y puede ser inferior.
- Riesgo de errores en la tokenización de texto ruidoso (redes sociales, abreviaturas) y en la desambiguación morfológica de formas ambiguas del serbio.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus anotados subyacentes si se redistribuyen datos derivados.
- El repositorio se actualiza automáticamente y su tamaño (8,9 GB) puede suponer un coste de almacenamiento y descarga considerable en entornos con recursos limitados.
- No se publican métricas de evaluación en la información disponible, por lo que no es posible verificar el rendimiento actual frente a versiones anteriores o alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-sr
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
