# stanfordnlp/stanza-oc

## Resumen

Stanza-oc es el paquete de modelos lingüísticos de Stanza para el occitano (código ISO `oc`), desarrollado por el Stanford NLP Group. Stanza es un conjunto de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, y este repositorio contiene los pesos entrenados específicamente para el occitano dentro de la versión 1.16.0 del proyecto.

El modelo se publica como un pipeline de `token-classification` sobre la librería Stanza, no como un modelo generativo de lenguaje. Su función es procesar texto en occitano y producir anotaciones lingüísticas estructuradas: segmentación de frases y palabras, lematización, etiquetado gramatical (POS), análisis de dependencias y reconocimiento de entidades. Esto lo convierte en una pieza de infraestructura para pipelines de procesamiento del lenguaje natural (PLN) en una lengua de bajos recursos.

La relevancia de este paquete radica en que el occitano es una lengua romance minorizada con escasa cobertura en herramientas NLP comerciales. Stanza ofrece modelos entrenados con anotaciones del Universal Dependencies y otros corpus, bajo licencia Apache 2.0, lo que permite su uso tanto en investigación como en productos. El repositorio ocupa aproximadamente 0,5 GB y se distribuye con la librería Stanza, que gestiona la descarga y ejecución de los modelos de forma automática.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales profundas de Stanza (BiLSTM y componentes neuronales para tokenización, POS, lematización y parsing de dependencias); detalles exactos por componente no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de Stanza) |
| Idiomas soportados | occitano (`oc`) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato nativo de Stanza (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza es una colección de pipelines neuronales modulares. Para cada idioma, el paquete incluye varios modelos especializados que se ejecutan en secuencia: tokenización y segmentación de frases, lematización, etiquetado POS y rasgos morfológicos (UPOS, XPOS, UFeats), y análisis de dependencias (parser de dependencias y, cuando está disponible, parser de constituyentes). Los componentes se basan en arquitecturas BiLSTM con embeddings de palabras y caracteres, aunque la model card no detalla la configuración exacta de capas ni dimensiones para el occitano.

Los datos de entrenamiento concretos para el occitano no se especifican en la información disponible. En el ecosistema Stanza, los modelos se entrenan habitualmente sobre treebanks del proyecto Universal Dependencies y corpus anotados adicionales, con conversión automática al esquema de anotación de Stanza. No se indica en la información proporcionada si hubo ajuste con RLHF, DPO ni otras técnicas de alineación, algo esperable en un modelo de anotación lingüística y no generativo.

## Capacidades

- Tokenización y segmentación de frases en texto occitano.
- Lematización de palabras.
- Etiquetado gramatical (POS) con rasgos morfológicos según el esquema Universal Dependencies.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (el repositorio se etiqueta como `token-classification`, lo que incluye esta tarea).
- Procesamiento por lotes de documentos mediante la API de Stanza.
- Integración con el pipeline multilingüe de Stanza, que permite combinar el occitano con otros idiomas en un mismo flujo.
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multimodales.
- No soporta tool calling ni razonamiento multi-paso de agentes.

## Casos de uso

- Anotación lingüística de corpus occitanos: el pipeline permite etiquetar POS, lemas y dependencias sobre colecciones de textos para investigación lingüística o construcción de treebanks, aprovechando que Stanza produce salidas en formato CoNLL-U.
- Digitalización y enriquecimiento de archivos históricos: para textos occitanos transcritos, el modelo segmenta frases y palabras y añade capas morfosintácticas que facilitan la búsqueda y el análisis posterior.
- Extracción de entidades en prensa y documentos occitanos: el componente de NER permite localizar nombres de personas, lugares y organizaciones en textos periodísticos o administrativos, útil para sistemas de indexación.
- Preprocesamiento para sistemas de búsqueda y recuperación: la lematización y el etiquetado POS mejoran la normalización de consultas y la indexación en motores de búsqueda especializados en lenguas románicas minorizadas.
- Enseñanza y aprendizaje del occitano: la anotación gramatical automática puede alimentar herramientas didácticas que muestren la estructura sintáctica y las categorías gramaticales de una frase introducida por el usuario.
- Investigación en lingüística comparada romance: al compartir el esquema de anotación de Stanza, las salidas del occitano pueden compararse directamente con las de catalán, francés u otras lenguas para estudios de tipología y sintaxis.
- Integración en pipelines de PLN multilingües: mediante la API de Stanza, el modelo se encadena con procesadores de otros idiomas en aplicaciones que gestionan contenido multilingüe y necesitan análisis morfosintáctico uniforme.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 0,5 GB en disco; la carga en memoria es moderada y muy inferior a la de un modelo generativo de gran tamaño.
- Inferencia viable en CPU para volúmenes moderados de texto; para procesamiento por lotes a gran escala se recomienda GPU.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4090, A100 o H100 aceleran el procesamiento por lotes.
- Cabe en GPU de consumo sin problemas, dado el tamaño reducido de los pesos.
- Opciones de despliegue: la librería oficial Stanza (Python) es la vía principal; no se distribuye en formatos GGUF ni safetensors, por lo que llama.cpp, Ollama o vLLM no son aplicables directamente. Es posible servir el pipeline mediante un servicio Python propio (por ejemplo, FastAPI) o integrarlo en flujos de procesamiento por lotes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-oc | Occitano | Tokenización, POS, lemas, dependencias, NER | Apache 2.0 | Hugging Face, librería Stanza |
| spaCy (modelos para lenguas romances, p. ej. catalán) | Catalán y otras | Tokenización, POS, dependencias, NER | MIT (librería); modelos con licencias variables | spaCy y Hugging Face |
| UDPipe (modelos Universal Dependencies) | Multilingüe, incluido occitano si existe treebank | Tokenización, POS, lemas, dependencias | Modelos según treebank; librería open source | LINDAT y repositorios UD |
| Stanza (otros idiomas, p. ej. stanza-ca) | Catalán y otros | Mismas tareas que stanza-oc | Apache 2.0 | Hugging Face, librería Stanza |

La comparación directa de rendimiento con estas alternativas no está disponible en la información proporcionada. La ventaja principal de stanza-oc es su integración en el ecosistema Stanza y su licencia permisiva; su limitación es la cobertura de un único idioma y la ausencia de datos públicos de evaluación en esta ficha.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en occitano; no procesa otros idiomas.
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- La calidad depende de la variedad dialectal y del dominio del texto; el rendimiento en occitano medieval o en registros muy informales puede degradarse.
- Riesgo de errores de anotación en palabras ambiguas, neologismos y nombres propios poco frecuentes.
- No se han publicado métricas de evaluación en la información disponible, por lo que no es posible cuantificar su precisión.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus de entrenamiento subyacentes si se redistribuyen derivados.
- El repositorio se actualiza con versiones del proyecto Stanza (versión 1.16.0 en esta ficha); fijar la versión es recomendable en producción para evitar cambios de comportamiento.
- No dispone de soporte para tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-oc
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
