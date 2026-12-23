# stanfordnlp/stanza-fro

## Resumen

Stanza-fro es el paquete de modelos lingüísticos de la suite Stanza (Stanford NLP) para el francés antiguo (`fro`), un idioma histórico sin recursos modernos abundantes. No es un modelo generativo, sino un conjunto de modelos de etiquetado de tokens y análisis sintáctico (tokenización, lematización, POS tagging, dependencias y NER) entrenados específicamente para este idioma dentro del ecosistema Stanza, que ofrece una interfaz unificada para el análisis lingüístico de más de 70 idiomas.

El modelo se publica bajo licencia Apache 2.0 y se distribuye a través de la librería `stanza` de Python. Su relevancia radica en que permite aplicar pipelines de procesamiento del lenguaje natural de última generación a corpus de francés antiguo, un caso de uso habitual en humanidades digitales, filología y estudios medievales, donde las herramientas estándar de NLP no cubren el idioma.

La versión del paquete es la 1.16.0 y el repositorio ocupa 4,6 GB, lo que refleja la inclusión de múltiples componentes (tokenizador, tagger, lematizador, parser y NER) más sus recursos auxiliares (vectores de palabras, diccionarios, etc.).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline Stanza basado en redes neuronales; componentes de tokenización, POS tagging, lematización, parsing de dependencias y NER) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Francés antiguo (`fro`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propietarios de Stanza (checkpoints `.pt` gestionados por la librería `stanza`) |

## Arquitectura y entrenamiento

Stanza es un toolkit de análisis lingüístico desarrollado por el Stanford NLP Group. Cada paquete de idioma agrupa varios modelos neuronales especializados: un tokenizador, un etiquetador morfosintáctico (UPOS, rasgos morfológicos), un lematizador, un analizador de dependencias y, cuando aplica, un reconocimiento de entidades nombradas. Los modelos se basan en arquitecturas de tipo BiLSTM y/o transformer según el componente, entrenados sobre corpus anotados del idioma correspondiente.

En el caso de `fro` (francés antiguo), los datos de entrenamiento proceden de corpus históricos anotados (como los utilizados en proyectos de filología computacional medieval). La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste fino con RLHF/DPO (no aplica, al no ser un modelo generativo). Tampoco se documentan innovaciones técnicas específicas para esta variante.

## Capacidades

- Tokenización de texto en francés antiguo.
- Etiquetado morfosintáctico (POS tagging) con inventario UPOS y rasgos morfológicos.
- Lematización.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER), según los componentes incluidos en el paquete.
- Procesamiento por lotes mediante la API de Stanza en Python.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No dispone de modo de razonamiento (thinking) ni capacidades multimodales (visión, audio).

## Casos de uso

- Análisis filológico de corpus medievales: aplicar el pipeline Stanza a ediciones digitales de textos en francés antiguo para obtener tokenización, lemas y análisis sintáctico de forma automatizada, acelerando la anotación manual.
- Humanidades digitales y estudios literarios: procesar grandes colecciones de textos medievales (chansons de geste, romances) para extraer estadísticas morfosintácticas y de dependencias.
- Construcción de corpus anotados: generar anotaciones preliminares (POS, dependencias) que luego se revisan manualmente, reduciendo el coste de creación de treebanks.
- Búsqueda y recuperación de información en textos históricos: usar la lematización y el etiquetado para normalizar variantes ortográficas y permitir búsquedas más robustas.
- Análisis de entidades en textos medievales: identificar nombres propios (personajes, lugares) mediante el componente NER para construir índices onomásticos.
- Docencia e investigación en lingüística histórica: disponer de un pipeline reproducible y de código abierto para experimentos comparativos entre variedades del francés antiguo.
- Integración en herramientas de edición digital: incorporar el análisis lingüístico automático en plataformas de edición crítica (por ejemplo, TEI) mediante la API de Stanza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: viable para volúmenes moderados de texto; los modelos neuronales de Stanza son ligeros por componente, aunque el repositorio completo ocupa 4,6 GB en disco.
- GPU recomendada: no es imprescindible; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) acelera el procesamiento por lotes.
- Cabe en GPU consumer: sí, con amplio margen de VRAM (los componentes individuales son pequeños).
- Opciones de despliegue: librería `stanza` de Python (API oficial); no se documenta soporte nativo para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-fro | Francés antiguo (`fro`) | Pipeline NLP (tokenización, POS, dependencias, NER) | Apache 2.0 | Hugging Face / Stanza |
| Otros paquetes Stanza (por ejemplo, `stanza-frm` para francés medio) | Francés medio | Pipeline NLP | Apache 2.0 | Hugging Face / Stanza |
| Modelos UDPipe para francés antiguo (si existen) | Francés antiguo | Pipeline NLP | Según proyecto | Repositorios UDPipe |
| spaCy (modelos estándar) | Francés moderno | Pipeline NLP | MIT | spaCy |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en francés antiguo (`fro`); no debe usarse para francés moderno ni otros idiomas.
- Al ser un pipeline de análisis lingüístico, no genera texto ni responde a instrucciones; no es apto para tareas generativas.
- Riesgo de errores de anotación en textos con ortografía muy variable o poco representada en los datos de entrenamiento.
- La model card no documenta sesgos específicos ni métricas de evaluación; se recomienda validar el rendimiento en el corpus concreto de uso.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución; no obstante, conviene revisar las licencias de los corpus de entrenamiento subyacentes si se redistribuyen derivados.
- El tamaño del repositorio (4,6 GB) puede ser un inconveniente en entornos con almacenamiento limitado.
- No se documentan limitaciones de longitud de contexto; el procesamiento es por frases o documentos según la configuración de Stanza.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-fro
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
