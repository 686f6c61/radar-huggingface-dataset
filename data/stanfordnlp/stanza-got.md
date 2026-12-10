# stanfordnlp/stanza-got

## Resumen

Stanza-got es el paquete de modelos de procesamiento del lenguaje natural de Stanza para el gótico (código ISO `got`), una lengua germánica oriental extinta. Lo desarrolla el grupo Stanford NLP y se distribuye como parte del ecosistema Stanza, una colección de herramientas para el análisis lingüístico de más de 70 idiomas que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. Este repositorio concreto contiene los pesos del pipeline lingüístico completo para gótico, empaquetados para su uso directo con la librería Stanza.

El modelo se publica bajo licencia Apache 2.0 y la versión empaquetada es la 1.16.0. El repositorio ocupa 2,4 GB, un tamano coherente con un pipeline que incluye varios componentes (tokenización, lematización, etiquetado POS, análisis de dependencias y NER) en lugar de un único transformer. La etiqueta de pipeline en Hugging Face es `token-classification`, que corresponde al componente de etiquetado morfosintáctico y reconocimiento de entidades.

Su relevancia es acotada pero específica: cubre una lengua histórica con pocos recursos digitales, lo que lo convierte en una herramienta útil para humanistas digitales, lingüistas históricos y proyectos de corpus de lenguas germánicas antiguas. No es un modelo generativo ni un LLM, sino un conjunto de clasificadores y analizadores entrenados para una tarea concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stanza (tokenizador, etiquetador POS, lematizador, parser de dependencias y NER basados en redes neuronales; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oracion, no de ventana fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | gótico (`got`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos propios de Stanza (no safetensors ni GGUF; se cargan via la libreria `stanza`) |

## Arquitectura y entrenamiento

Stanza es un toolkit de análisis lingüístico que encadena varios componentes: segmentación de frases, tokenización, lematización, etiquetado de partes de la oración, análisis de dependencias y reconocimiento de entidades nombradas. Cada componente se implementa con redes neuronales (historicamente BiLSTM con embeddings, y en versiones recientes variantes basadas en transformers) y se entrena de forma supervisada sobre treebanks y corpus anotados. El repositorio `stanza-got` empaqueta el conjunto de modelos entrenados para gótico en la versión 1.16.0.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO; en un toolkit de análisis lingüístico estos pasos no son habituales. La fuente de datos principal para gótico sería presumiblemente el treebank anotado disponible para esa lengua, aunque el detalle no se especifica en la model card.

## Capacidades

- Tokenización y segmentación de frases en texto gótico.
- Lematización de formas verbales y nominales.
- Etiquetado de partes de la oración (POS tagging) con rasgos morfológicos.
- Análisis de dependencias sintácticas (parseo).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por lotes mediante la API de Stanza (`stanza.Pipeline`).
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No es multilingüe: está especializado exclusivamente en gótico.

## Casos de uso

- Análisis de corpus de textos góticos (por ejemplo, la Biblia de Wulfila): el pipeline permite tokenizar, lematizar y anotar sintácticamente pasajes completos para su estudio lingüístico.
- Humanidades digitales: investigadores pueden procesar colecciones de inscripciones y manuscritos góticos y obtener anotaciones morfosintácticas estructuradas para análisis estadísticos.
- Construcción de treebanks aumentados: el parser de dependencias permite preanotar nuevos textos que luego se corrigen manualmente, acelerando la creación de corpus anotados.
- Búsqueda lematizada en archivos históricos: la lematización permite recuperar todas las formas de una palabra gótica independientemente de su flexión.
- Docencia de lingüística histórica: el etiquetado POS y el parseo sirven como herramienta de apoyo para ilustrar estructuras gramaticales del gótico.
- Extracción de entidades en textos históricos: el componente NER puede identificar nombres propios y topónimos en corpus góticos para su catalogación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 2,4 GB en disco y los componentes neuronales son de tamano moderado, por lo que la inferencia cabe previsiblemente en GPUs de consumo, aunque no se confirma en la información disponible.
- GPU recomendadas: no especificadas; por el tamano del paquete, una GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, pero es una estimación no verificada.
- Cabe en GPU de consumo: probablemente sí, sin dato oficial.
- Opciones de despliegue: librería Python `stanza` (instalable con pip); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-got | Gótico | Pipeline Stanza (POS, lematización, dependencias, NER) | no disponible | Apache 2.0 | Hugging Face |
| stanfordnlp/stanza-* (otros idiomas) | Varios | Pipeline Stanza | no disponible | Apache 2.0 | Hugging Face |
| spaCy models | Varios (no gótico) | Pipeline NLP | no disponible | MIT / propietaria según modelo | spaCy |
| UDPipe | Varios (incluye lenguas históricas) | Pipeline NLP | no disponible | varía | LINDAT |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Especializado exclusivamente en gótico; no sirve para otros idiomas.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- La calidad depende del corpus anotado disponible para gótico, que es limitado; puede haber menor precisión que en lenguas con más recursos.
- Riesgo de errores en textos con ortografía no normalizada o variantes manuscritas.
- No se documentan sesgos específicos, pero al entrenarse sobre un corpus histórico puede reflejar las convenciones de ese corpus.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes, no detalladas.
- El repositorio se actualiza automáticamente; la versión empaquetada (1.16.0) debe fijarse explícitamente en producción para evitar cambios inesperados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-got
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de preparación de modelos: https://github.com/stanfordnlp/huggingface-models
