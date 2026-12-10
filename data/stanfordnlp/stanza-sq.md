# stanfordnlp/stanza-sq

## Resumen

Stanza para albanés (`sq`) es el paquete de modelos lingüísticos que el proyecto Stanza de la Universidad de Stanford publica para el procesamiento del albanés. Forma parte de la suite Stanza, una colección de herramientas para el análisis lingüístico de más de 70 idiomas que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. El repositorio se etiqueta como `token-classification` y se distribuye a través de la librería `stanza`, con licencia Apache 2.0.

El modelo resuelve la tarea de anotación lingüística completa en albanés: segmentación de frases y palabras, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades nombradas. No es un modelo generativo ni un LLM, sino un conjunto de modelos estadísticos y neuronales empaquetados para su uso mediante el pipeline de Stanza. La versión publicada es la 1.16.0, con actualizaciones automáticas del repositorio.

Su relevancia radica en que el albanés es un idioma con recursos limitados, y Stanza ofrece una de las pocas cadenas de procesamiento completas y mantenidas para él. El paquete ocupa 1.9 GB en el repositorio, lo que refleja la inclusión de múltiples modelos (tokenizador, lematizador, POS, parser de dependencias y NER) y sus vectores asociados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenización, lematización, POS, dependencias y NER); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por frases, no por ventana fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Albanés (sq) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios de Stanza (no safetensors ni GGUF); repositorio de 1.9 GB |

## Arquitectura y entrenamiento

Stanza es un pipeline modular: cada tarea lingüística (tokenización, lematización, etiquetado POS, análisis de dependencias y NER) se resuelve con un modelo neuronal independiente que se encadena secuencialmente. La model card no detalla la arquitectura concreta de cada componente ni los datos de entrenamiento empleados para el albanés (número de tokens, composición del corpus, uso de RLHF o DPO). Tampoco se especifican innovaciones técnicas particulares para este paquete.

El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, y la versión corresponde a la etiqueta v1.16.0 de Stanza. Para obtener detalles sobre la arquitectura y los datos de entrenamiento sería necesario consultar la documentación y los papers del proyecto Stanza, no incluidos en la información disponible.

## Capacidades

- Tokenización y segmentación de frases en albanés.
- Lematización de palabras.
- Etiquetado morfosintáctico (POS tagging) con etiquetas Universal Dependencies.
- Análisis de dependencias sintácticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por frases, adecuado para documentos de longitud arbitraria mediante segmentación previa.
- No incluye generación de texto, razonamiento, código, matemáticas, visión ni tool calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al albanés en este paquete concreto.

## Casos de uso

- Anonimización y extracción de entidades en textos albaneses: el componente NER permite identificar nombres de personas, organizaciones y lugares para su enmascaramiento en flujos de datos sensibles.
- Construcción de corpus anotados para investigación lingüística: el pipeline genera anotaciones POS, lemas y dependencias listas para entrenar otros modelos o para estudios sintácticos del albanés.
- Búsqueda y recuperación de información en albanés: la lematización y el etiquetado POS permiten normalizar términos y mejorar la coincidencia en motores de búsqueda sobre documentos en este idioma.
- Análisis de opiniones y minería de texto: la segmentación y el POS tagging facilitan la extracción de sintagmas y la clasificación de reseñas en albanés.
- Preprocesamiento para traducción automática o modelos downstream: las anotaciones lingüísticas sirven como características de entrada para sistemas de traducción o clasificación que trabajen con albanés.
- Enriquecimiento de bases de datos documentales: la extracción de entidades y dependencias permite poblar grafos de conocimiento con información estructurada a partir de texto no estructurado en albanés.
- Docencia y aprendizaje de lengua albanesa: las anotaciones morfosintácticas y sintácticas pueden usarse en herramientas educativas que expliquen la estructura gramatical de las frases.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el paquete completo ocupa 1.9 GB en disco, por lo que la inferencia en CPU es viable.
- GPU recomendadas: no especificadas; al tratarse de modelos pequeños de procesamiento lingüístico, una GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente si se desea aceleración.
- Cabe en GPU consumer: sí, con amplio margen, dado el tamaño reducido de los componentes individuales.
- Opciones de despliegue: la librería `stanza` (Python) es la vía oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza sq (este modelo) | Albanés | Tokenización, lematización, POS, dependencias, NER | Apache 2.0 | Hugging Face, librería stanza |
| spaCy para albanés | Albanés | Pipeline básico (tokenización, POS, NER) | MIT (librería) | Modelos comunitarios, cobertura variable |
| UDPipe para albanés | Albanés | Tokenización, POS, dependencias | Modelos derivados de Universal Dependencies | Repositorios de UDPipe |

La comparación cuantitativa de rendimiento no está disponible en la información proporcionada. Stanza destaca por ofrecer una cadena completa y mantenida oficialmente para el albanés, mientras que las alternativas dependen de modelos comunitarios o de cobertura parcial.

## Limitaciones y advertencias

- Al estar entrenado sobre corpus concretos, puede heredar sesgos presentes en los datos de origen; la model card no documenta análisis de sesgo.
- Riesgo de errores en textos con ortografía no estándar, jerga o variantes dialectales del albanés.
- El rendimiento en dominios especializados (legal, médico, técnico) no está documentado.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los corpus de entrenamiento subyacentes, no detalladas.
- El paquete solo cubre albanés; no es un modelo multilingüe.
- No es un modelo generativo: no debe emplearse para tareas de generación, razonamiento o diálogo.
- El repositorio se actualiza automáticamente; fijar la versión (v1.16.0) es recomendable para reproducibilidad en producción.
- El tamaño del repositorio (1.9 GB) incluye varios componentes; el despliegue debe planificar el almacenamiento y la carga de todos ellos.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-sq
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
