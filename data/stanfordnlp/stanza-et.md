# stanfordnlp/stanza-et

## Resumen

Stanza-et es el paquete de modelos lingüísticos de Stanza para el estonio (código ISO `et`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, ofreciendo modelos de estado del arte para más de 70 idiomas. Este repositorio concreto contiene los pesos del pipeline completo para estonio en su versión 1.16.0.

El modelo resuelve tareas de procesamiento del lenguaje natural a nivel lingüístico: segmentación de frases y palabras, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades. No es un modelo generativo ni un LLM conversacional, sino un conjunto de anotadores neuronales especializados que se encadenan en un pipeline. Es relevante para investigadores y desarrolladores que necesitan anotación lingüística precisa en estonio dentro de flujos de NLP clásicos (corpus, extracción de información, búsqueda).

El repositorio ocupa 5,0 GB e incluye todos los componentes del pipeline. La licencia Apache 2.0 permite uso comercial sin restricciones significativas. La arquitectura subyacente de Stanza combina BiLSTM con embeddings contextuales, aunque los detalles exactos de esta versión no se detallan en la model card.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline neuronal de Stanza (tokenización, lematización, POS, dependencias, NER); detalles internos no disponibles en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en formato nativo de Stanza) |
| Idiomas soportados | estonio (et) |
| Licencia | apache-2.0 |
| Formato de pesos | formato nativo de Stanza (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura de pipeline neuronal en la que cada tarea (tokenización, lematización, etiquetado POS, análisis de dependencias y NER) se resuelve con un modelo independiente que consume la salida del anterior. Los modelos de Stanza se basan históricamente en redes BiLSTM con embeddings de palabras y caracteres, y en versiones recientes incorporan embeddings contextuales. La model card no especifica la composición exacta del dataset de entrenamiento, el número de tokens ni si se aplicaron técnicas de RLHF o ajuste fino supervisado más allá del entrenamiento estándar de los anotadores.

El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la versión empaquetada es la 1.16.0. No se documentan innovaciones técnicas específicas para este paquete más allá de las propias del framework Stanza (pipeline en cascada, modelos multilingües entrenados sobre treebanks de Universal Dependencies).

## Capacidades

- Tokenización y segmentación de frases en estonio.
- Lematización de formas verbales y nominales.
- Etiquetado morfosintáctico (POS) con inventario de etiquetas de Universal Dependencies.
- Análisis de dependencias sintácticas (árboles de dependencias).
- Reconocimiento de entidades nombradas (NER) en estonio.
- Anotación en cascada: cada componente consume la salida del anterior.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al estonio en este paquete (el framework Stanza cubre otros idiomas con paquetes separados).

## Casos de uso

- Anotación de corpus lingüísticos: procesar grandes volúmenes de texto estonio para obtener árboles de dependencias y etiquetas POS, útil en investigación lingüística y creación de recursos.
- Extracción de información estructurada: identificar entidades (personas, organizaciones, lugares) en documentos estonios para poblar bases de datos o índices.
- Búsqueda y recuperación: la lematización permite normalizar consultas y documentos, mejorando la coincidencia en motores de búsqueda sobre estonio.
- Preprocesamiento para otros modelos: generar anotaciones lingüísticas que alimenten modelos posteriores de clasificación o extracción de relaciones.
- Análisis de sentimiento y minería de opiniones: el etiquetado POS y las dependencias ayudan a identificar sujetos y modificadores en reseñas en estonio.
- Enriquecimiento de pipelines de NLP en producción: integrar Stanza como paso de anotación previo a tareas de resumen, traducción o análisis de contenido.
- Docencia y evaluación de herramientas NLP: comparar la salida de Stanza con otros analizadores para estonio en cursos o benchmarks internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el tamaño del repositorio (5,0 GB) incluye todos los componentes del pipeline, pero la carga en memoria depende de qué anotadores se activen.
- GPU recomendadas: no especificadas; Stanza puede ejecutarse en CPU y en GPU. Para procesamiento por lotes de corpus grandes se recomienda una GPU con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: sí, previsiblemente en tarjetas como RTX 3060 o superiores, aunque no hay cifras oficiales.
- Opciones de despliegue: biblioteca Python `stanza` (carga el paquete desde Hugging Face o desde el repositorio de Stanza); no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-et | estonio | Tokenización, POS, lematización, dependencias, NER | Apache 2.0 | Nativo Stanza | Hugging Face, repo Stanza |
| spaCy (modelo estonio) | estonio | Tokenización, POS, dependencias, NER | MIT (código); modelos con licencias variables | spaCy | spaCy models |
| UDPipe (modelo estonio) | estonio | Tokenización, POS, lematización, dependencias | Modelos UD con licencias variables | UDPipe | LINDAT/CLARIN |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado en análisis lingüístico; no genera texto ni mantiene conversaciones.
- El rendimiento en estonio depende de la calidad y dominio del texto de entrada; puede degradarse en textos muy informales o con ruido.
- Riesgo de errores en la lematización y el etiquetado de palabras ambiguas u OOV (fuera de vocabulario).
- No se documentan sesgos específicos en la model card; como todo modelo entrenado con corpus, puede reflejar sesgos presentes en los datos de origen.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los treebanks subyacentes si se redistribuyen los pesos.
- El repositorio se actualiza automáticamente; fijar la versión (v1.16.0) para reproducibilidad en producción.
- Sin soporte de cuantización estándar (GGUF, etc.), lo que limita su despliegue en entornos sin Python o sin la librería Stanza.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stanfordnlp/stanza-et
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
