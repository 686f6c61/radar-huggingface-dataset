# stanfordnlp/stanza-orv

## Resumen

Stanza-orv es el paquete de modelos linguisticos de Stanza para el eslavo oriental antiguo (codigo ISO 639-3 `orv`), la variedad historica documentada entre los siglos XI y XV en la Rus de Kiev y sus territorios sucesores. Lo desarrolla el Stanford NLP Group dentro del proyecto Stanza, una coleccion de herramientas de analisis linguistico que cubre tokenizacion, lematizacion, etiquetado morfosintactico, analisis de dependencias y reconocimiento de entidades sobre texto en bruto. El repositorio se publica como un bundle de la libreria `stanza` (version 1.16.0) y esta etiquetado en Hugging Face con el pipeline `token-classification`.

El modelo no es un modelo generativo ni un LLM: es un conjunto de modelos discriminativos supervisados, entrenados sobre corpus anotados del eslavo oriental antiguo, que se cargan a traves de la API de Stanza para procesar texto historico. Su relevancia actual es de nicho pero clara para humanidades digitales: permite anotar automaticamente corpus medievales eslavos con etiquetas morfologicas y dependencias sintacticas, algo que los modelos multilingues modernos no cubren porque el `orv` no forma parte de sus inventarios de entrenamiento.

El repositorio pesa 3,7 GB, un tamano coherente con un bundle que incluye varios modelos (tokenizador, etiquetador, lematizador, parser y NER) con embeddings y pesos completos. La licencia es Apache 2.0 y el idioma declarado es exclusivamente `orv`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stanza (redes neuronales BiLSTM/CNN para tokenizacion, POS, lematizacion, dependencias y NER) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa por frases/oraciones, no por ventana fija) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | eslavo oriental antiguo (`orv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch dentro del bundle de Stanza (`.pt`), distribuidos via Hugging Face |
| Version del modelo | 1.16.0 (tag `v1.16.0`) |
| Tamano del repositorio | 3,7 GB |
| Libreria | `stanza` |
| Pipeline HF | `token-classification` |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura modular de tipo pipeline neuronal: un tokenizador y segmentador de frases, un etiquetador morfosintactico (POS y rasgos morfologicos), un lematizador, un parser de dependencias y un reconocedor de entidades, cada uno implementado como red neuronal (tipicamente BiLSTM con capas de atencion y embeddings de palabras y caracteres). Los modelos se entrenan de forma supervisada sobre treebanks y corpus anotados; en el caso del eslavo oriental antiguo, la fuente de anotacion es el corpus historico incluido en el ecosistema Stanza/Universal Dependencies para `orv`.

No se dispone de informacion publica en la model card sobre el numero de tokens de entrenamiento, la composicion exacta del dataset, ni sobre el uso de RLHF/DPO (no aplica, al no ser un modelo generativo). La innovacion tecnica relevante es la integracion de todo el pipeline en una unica API (`stanza.Pipeline(lang='orv')`) y la distribucion empaquetada de los pesos, que simplifica el despliegue en proyectos de humanidades digitales.

## Capacidades

- Tokenizacion y segmentacion de frases en texto en eslavo oriental antiguo.
- Etiquetado morfosintactico (POS) con rasgos gramaticales (caso, genero, numero, persona, tiempo, etc.).
- Lematizacion de formas historicas.
- Analisis de dependencias sintacticas (parser de dependencias).
- Reconocimiento de entidades nombradas (NER), si el bundle incluye el modelo correspondiente para `orv`.
- Procesamiento por lotes de corpus de texto en bruto.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo.
- Capacidad multilingue limitada al idioma `orv`; no traduce ni genera texto.

## Casos de uso

- Anotacion de corpus medievales eslavos: procesar colecciones de cronicas y documentos del siglo XI-XV para obtener lemas, categorias gramaticales y arboles de dependencias de forma automatica, reduciendo el trabajo manual de anotacion.
- Investigacion en linguistica historica: extraer estadisticas de frecuencia de formas y lemas para estudiar la evolucion morfologica del eslavo oriental antiguo.
- Construccion de treebanks y recursos anotados: generar anotaciones preliminares que luego se corrigen manualmente, acelerando la creacion de corpus para `orv`.
- Busqueda y recuperacion de informacion en archivos historicos: indexar documentos medievales por lema y categoria gramatical para permitir busquedas linguisticamente informadas.
- Analisis de entidades en textos historicos: identificar nombres de personas, lugares y organizaciones en cronicas para construir indices onomasticos.
- Docencia y formacion en filologia eslava: usar el pipeline para ilustrar analisis sintactico y morfologico sobre textos reales en el aula.
- Preprocesamiento para pipelines de humanidades digitales: normalizar y estructurar texto medieval antes de aplicar tecnicas de analisis posteriores (topic modeling, redes de personajes, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall ni F1 para las tareas del pipeline, y el repositorio no documenta evaluaciones comparativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el bundle completo pesa 3,7 GB, por lo que se requiere al menos esa cantidad de memoria (o de RAM si se ejecuta en CPU) para cargar todos los modelos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM puede cargar el bundle; GPU de datacenter (A100, H100) no son necesarias para inferencia.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y tambien en CPU para volumnes moderados.
- Opciones de despliegue: `stanza` (Python) como via principal; no se distribuye en formatos GGUF, ONNX ni vLLM, por lo que no es compatible directamente con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; al ser un pipeline BiLSTM sobre CPU/GPU, el rendimiento depende del hardware y del tamano del corpus.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stanfordnlp/stanza-orv | `orv` (eslavo oriental antiguo) | Pipeline Stanza (token-classification) | no disponible | no aplica | Apache 2.0 | Hugging Face |
| stanfordnlp/stanza-chu | `chu` (eslavo eclesiastico antiguo) | Pipeline Stanza | no disponible | no aplica | Apache 2.0 | Hugging Face |
| spaCy + modelos historicos | multilingue (sin `orv`) | Pipeline spaCy | no disponible | no aplica | MIT / varios | GitHub / pip |
| UDPipe (modelos UD) | varios, incluido `orv` en UD | Pipeline UDPipe | no disponible | no aplica | varios | LINDAT |

La comparacion directa es limitada porque Stanza-orv es un bundle especifico de un idioma historico con muy pocos equivalentes. UDPipe con modelos de Universal Dependencies para `orv` es la alternativa mas cercana en cobertura, mientras que Stanza-chu cubre una variedad historica relacionada pero distinta.

## Limitaciones y advertencias

- El modelo solo cubre el idioma `orv`; no procesa eslavo moderno ni otras lenguas.
- Al ser un pipeline discriminativo, no genera texto ni razona: no debe evaluarse como un LLM.
- Riesgo de errores de anotacion en formas historicas poco representadas en el corpus de entrenamiento; la precision depende de la cobertura del treebank original.
- No se documentan sesgos especificos, pero al entrenarse sobre un corpus historico limitado puede reflejar el sesgo de las fuentes conservadas (predominantemente religiosas y juridicas).
- No hay informacion publica sobre el rendimiento (F1, exactitud) del bundle, lo que dificulta estimar su calidad en produccion.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza del modelo (analisis linguistico) hace que el uso comercial sea poco habitual.
- El repositorio se actualiza automaticamente (ultima actualizacion 2026-12-10); conviene fijar la version `v1.16.0` para reproducibilidad.
- Requiere la libreria `stanza` y sus dependencias; no es un artefacto autonomo.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-orv
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
