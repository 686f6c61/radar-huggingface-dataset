# stanfordnlp/corenlp-chinese

## Resumen

Stanford CoreNLP Chinese es el paquete de modelos linguísticos en chino del conjunto de herramientas CoreNLP de la Universidad de Stanford, un framework de procesamiento de lenguaje natural escrito en Java. No es un modelo generativo de lenguaje: es una colección de modelos estadísticos y neuronales especializados que producen anotaciones lingüísticas estructuradas sobre texto en chino (segmentación de frases y tokens, etiquetado morfosintáctico, reconocimiento de entidades nombradas, análisis sintáctico de dependencias y constituyentes, resolución de correferencias, análisis de sentimiento, atribución de citas y extracción de relaciones).

El repositorio, alojado en Hugging Face bajo el identificador `stanfordnlp/corenlp-chinese`, ocupa unos 5,7 GB y contiene los modelos preentrenados necesarios para ejecutar el pipeline de CoreNLP sobre chino. El autor es el grupo Stanford NLP (stanfordnlp), que mantiene tanto el repositorio GitHub de CoreNLP como el sitio web oficial del proyecto. La licencia es GPL-2.0, lo que condiciona su uso en productos comerciales cerrados.

Su relevancia actual radica en que ofrece un pipeline de anotación lingüística completo, listo para usar en producción, con modelos entrenados específicamente para chino, y con integración directa en el ecosistema Java de CoreNLP. El paquete es de 2022 y la model card fue regenerada automáticamente en diciembre de 2026, sin que ello implique nueva versión del modelo. No hay información disponible sobre arquitectura, número de parámetros ni longitud de contexto, ya que no se trata de un modelo transformer único sino de un conjunto de anotadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de anotadores estadísticos y neuronales de CoreNLP; no es un transformer generativo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por el tamaño del documento procesado por el pipeline) |
| Tipos de cuantizacion | no disponible (los modelos se distribuyen en formato propio de CoreNLP; no hay versiones GGUF/GGML) |
| Idiomas soportados | chino (zh) |
| Licencia | GPL-2.0 |
| Formato de pesos | no disponible (archivos de modelos de CoreNLP; el repositorio ocupa 5,7 GB) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura ni el entrenamiento en la model card proporcionada. Por la descripción general de CoreNLP, el paquete incluye modelos para token y sentence boundaries, parts of speech, named entities, numeric and time values, dependency y constituency parses, coreference, sentiment, quote attributions y relations. El paquete combina anotadores estadísticos clásicos (como los de la familia de modelos de Stanford) y anotadores neuronales con embeddings.

No hay datos disponibles sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni sobre innovaciones técnicas específicas de este paquete. La model card indica únicamente que el repositorio se preparó automáticamente con `hugging_corenlp.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Segmentación de tokens y frases en chino.
- Etiquetado morfosintáctico (parts of speech).
- Reconocimiento de entidades nombradas (named entities).
- Normalización de valores numéricos y temporales.
- Análisis sintáctico de dependencias.
- Análisis sintáctico de constituyentes.
- Resolución de correferencias.
- Análisis de sentimiento.
- Atribución de citas (quote attributions).
- Extracción de relaciones.
- Integración en pipeline Java de CoreNLP mediante `jianlp`/CoreNLP Properties.
- No incluye generación de texto libre, tool calling, function calling, capacidades de agentes ni razonamiento multi-paso.

## Casos de uso

- Análisis de documentos en chino en aplicaciones Java: el pipeline de CoreNLP permite anotar texto con tokenización, POS, NER y parsing sintáctico en una única pasada, sin necesidad de salir del entorno JVM.
- Extracción de entidades y relaciones en corpus chinos: útil para construir grafos de conocimiento o bases de datos estructuradas a partir de noticias o informes en chino, aprovechando NER y extracción de relaciones.
- Análisis de sentimiento en redes sociales y opiniones de producto en chino: el anotador de sentimiento permite clasificar polaridad a nivel de frase o documento dentro de un pipeline de monitorización.
- Resolución de correferencias en documentos largos: permite sustituir pronombres y referencias por sus antecedentes, facilitando tareas posteriores de resumen o búsqueda.
- Atribución de citas en prensa en chino: identificación de quién dijo qué en artículos periodísticos, con el anotador de quote attributions.
- Normalización temporal y numérica en documentos financieros o administrativos en chino: convertir expresiones de fecha, importes y cantidades a formatos estructurados mediante el anotador de time values.
- Investigación en lingüística computacional del chino: uso del pipeline como línea base reproducible para comparar nuevos anotadores o modelos sobre las tareas cubiertas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se dispone de datos específicos de VRAM, GPU recomendadas ni latencia para este paquete en la información proporcionada.
- El repositorio de modelos ocupa 5,7 GB en disco; el consumo de memoria en ejecución debe añadirse al del proceso Java de CoreNLP.
- Opciones de despliegue: CoreNLP en Java (JVM) con los modelos locales del repositorio; no hay formato GGUF/GGML ni integración indicada con vLLM, llama.cpp, Ollama o TGI.
- No hay datos disponibles sobre throughput ni latencia estimados.
- No hay información sobre si el paquete cabe en GPU consumer; CoreNLP está orientado a ejecución en CPU con JVM, aunque algunos anotadores neuronales pueden requerir recursos adicionales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/corenlp-chinese | no disponible | no disponible | no disponible | GPL-2.0 | Hugging Face, GitHub |
| Stanford CoreNLP (paquete inglés) | no disponible | no disponible | no disponible | GPL-2.0 | Stanford NLP |
| HanLP (paquete chino) | no disponible | no disponible | no disponible | Apache 2.0 (según versión) | GitHub y Hugging Face |
| spaCy zh models | no disponible | no disponible | no disponible | MIT / CC BY-SA (según paquete) | GitHub |

No se dispone de información en la fuente proporcionada sobre estos modelos alternativos, por lo que la comparación se limita a licencia y disponibilidad. No hay datos de rendimiento comparado.

## Limitaciones y advertencias

- Licencia GPL-2.0: el uso en productos comerciales cerrados puede verse condicionado por las obligaciones de copyleft de la GPL; conviene revisar la implicación legal antes de integrarlo en software propietario.
- Riesgo de alucinación: al ser un conjunto de anotadores estadísticos y neuronales, sus errores se manifiestan como etiquetas incorrectas (NER, POS, parsing) y no como texto inventado, pero pueden propagarse en pipelines posteriores.
- Cobertura de idioma limitada al chino: no está indicado soporte para otros idiomas en este repositorio.
- No es un modelo generativo: no permite chat, tool calling ni razonamiento multi-paso; no debe confundirse con un LLM.
- La model card no documenta versión específica de los modelos, datos de entrenamiento ni métricas de precisión, lo que dificulta la evaluación de calidad y la reproducibilidad.
- El repositorio tiene 5,7 GB y requiere análisis de disco y memoria adicionales en producción.
- La fecha de creación es marzo de 2022 y la actualización de diciembre de 2026 corresponde a la regeneración de la model card; no se ha indicado una revisión de los modelos en sí.
- No hay información disponible sobre sesgos conocidos, rendimiento en dominios específicos ni requisitos de producción.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/corenlp-chinese
- Sitio oficial de CoreNLP: https://stanfordnlp.github.io/CoreNLP
- Repositorio GitHub de CoreNLP: https://github.com/stanfordnlp/CoreNLP
