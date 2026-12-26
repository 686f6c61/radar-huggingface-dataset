# stanfordnlp/corenlp-french

## Resumen

Stanford CoreNLP for French es el paquete de modelos lingüísticos en francés del framework CoreNLP desarrollado por el Stanford Natural Language Processing Group (StanfordNLP). No es un modelo generativo de lenguaje: es un conjunto de anotadores estadísticos y basados en reglas que produce anotaciones lingüísticas sobre texto en francés, incluyendo segmentación de tokens y frases, etiquetado de partes de la oración, reconocimiento de entidades nombradas, valores numéricos y temporales, análisis sintáctico de dependencias y de constituyentes, correferencia, análisis de sentimiento, atribución de citas y relaciones.

El paquete se distribuye como repositorio de Hugging Face con 0,6 GB de tamaño y está preparado automáticamente mediante el script `hugging_corenlp.py` del repositorio `stanfordnlp/huggingface-models`. Su relevancia radica en que ofrece un pipeline de anotación maduro y ampliamente utilizado en la investigación en procesamiento del lenguaje natural, ejecutable en Java sin necesidad de GPU, y con licencia GPL-2.0.

El modelo está etiquetado exclusivamente para el idioma francés (`fr`), con 4 likes y 0 descargas registradas en la plataforma. La ficha refleja el estado del repositorio a 26 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de anotadores estadísticos y basados en reglas de CoreNLP (no es un transformer ni un modelo generativo); no disponible el detalle de los clasificadores internos |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (modelos Java serializados para CoreNLP, no cuantizables en el sentido habitual) |
| Idiomas soportados | Francés (`fr`) |
| Licencia | GPL-2.0 |
| Formato de pesos | Paquetes de modelos de CoreNLP (repositorio de 0,6 GB); no disponible el detalle de formato de serialización |

## Arquitectura y entrenamiento

CoreNLP es un framework escrito en Java que encadena anotadores especializados. El paquete en francés incluye modelos para tokenización y segmentación de frases, etiquetado POS, reconocimiento de entidades nombradas, normalización de valores numéricos y temporales, análisis de dependencias, análisis de constituyentes, resolución de correferencia, sentimiento, atribución de citas y extracción de relaciones. La model card no detalla qué clasificadores concretos (por ejemplo, perceptrón lineal, CRF o redes neuronales) componen cada anotador para este idioma.

La información disponible no especifica el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas para este paquete. La model card indica únicamente que el repositorio se preparó automáticamente con `hugging_corenlp.py` dentro del repositorio `stanfordnlp/huggingface-models`, con última actualización el 26 de diciembre de 2026.

## Capacidades

- Segmentación de tokens y de frases en texto en francés.
- Etiquetado de partes de la oración (POS tagging).
- Reconocimiento de entidades nombradas (NER).
- Normalización de valores numéricos y temporales.
- Análisis sintáctico de dependencias.
- Análisis sintáctico de constituyentes.
- Resolución de correferencia.
- Análisis de sentimiento.
- Atribución de citas (quote attribution).
- Extracción de relaciones.
- No dispone de generación de texto libre, razonamiento conversacional, tool calling, function calling ni capacidades de agente.
- No dispone de capacidades de visión ni audio.
- No dispone de modo de razonamiento ni etiquetas think.
- Soporte multilingüe limitado al francés en este paquete.

## Casos de uso

- Procesamiento de corpus de investigación en francés: el pipeline permite anotar morfosintáctica y sintácticamente conjuntos de texto para estudios lingüísticos o de sociolingüística, sin requerir GPU.
- Extracción de entidades en documentos empresariales francófonos: el anotador NER y la extracción de relaciones permiten poblar bases de conocimiento con personas, organizaciones, lugares y vínculos detectados en informes o contratos.
- Análisis de opiniones en reseñas y redes sociales: el anotador de sentimiento más la segmentación de frases permiten obtener polaridad a nivel de frase sobre texto en francés, integrable en pipelines analíticos en Java.
- Resolución de correferencia para resumen y extracción de información: la anotación de menciones y cadenas correferenciales facilita consolidar entidades a lo largo de documentos largos antes de aplicar extracción posterior.
- Normalización temporal y numérica para indexación documental: la detección de fechas, importes y cantidades permite construir índices estructurados de documentos legales o financieros en francés.
- Atribución de citas en prensa: el anotador de atribución de citas permite vincular declaraciones a hablantes dentro de artículos periodísticos, útil para monitorización de medios.
- Análisis sintáctico para sistemas de traducción o posprocesado: los árboles de dependencias y constituyentes sirven como entrada a sistemas externos que requieren estructura sintáctica en francés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere GPU: CoreNLP es un framework Java que ejecuta modelos estadísticos en CPU.
- VRAM estimada: no disponible (inferencia en CPU).
- GPU recomendadas: no aplica.
- Cabe en GPU de consumo: no aplica; la ejecución es en CPU.
- Opciones de despliegue: servidor de anotación de CoreNLP (Java), integración directa como biblioteca Java, uso mediante la API de Stanford CoreNLP; no disponible el soporte en vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de pesos de transformer.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Contexto | Datos disponibles |
|---|---|---|---|---|---|
| Stanford CoreNLP French | Pipeline de anotación | Francés | GPL-2.0 | No disponible | Repositorio de 0,6 GB |
| spaCy fr_core_news | Pipeline de anotación (transformers/CNN) | Francés | MIT (código); modelos con licencia propia | No disponible | No disponible en la información proporcionada |
| Stanza French | Pipeline de anotación neuronal | Francés | Apache 2.0 (código) | No disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos en la información proporcionada. La comparación se limita a aspectos de tipo, idioma y licencia.

## Limitaciones y advertencias

- Licencia GPL-2.0: el uso comercial debe cumplir las obligaciones de copyleft de la GPL, lo que puede afectar a la distribución de productos derivados; revisar con asesoría legal antes de integrarlo en software propietario.
- El paquete está limitado al francés; no debe usarse para otros idiomas sin modelos adicionales.
- CoreNLP no es un modelo generativo: no puede responder preguntas, generar texto, mantener conversaciones ni ejecutar acciones mediante tool calling.
- Riesgo de errores en NER, correferencia y análisis sintáctico sobre dominios poco representados en el entrenamiento; no se dispone de métricas específicas para este paquete.
- No se documentan sesgos conocidos en la información disponible.
- No se documenta el tamaño de contexto ni los requisitos de memoria en tiempo de ejecución.
- El repositorio se mantiene de forma automática con `hugging_corenlp.py`; la model card indica la fecha de última actualización (26 de diciembre de 2026) pero no documenta cambios funcionales.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/corenlp-french
- Web oficial de CoreNLP: https://stanfordnlp.github.io/CoreNLP
- Repositorio GitHub de CoreNLP: https://github.com/stanfordnlp/CoreNLP
- Repositorio de modelos de Hugging Face de StanfordNLP: `stanfordnlp/huggingface-models` (mencionado en la model card; no se proporciona URL directa en la información disponible)
