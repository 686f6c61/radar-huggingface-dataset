# stanfordnlp/stanza-hy

## Resumen

Stanza-hy es el paquete de modelos de procesamiento del lenguaje natural para armenio (codigo ISO `hy`) desarrollado por el Stanford NLP Group dentro del proyecto Stanza. No se trata de un modelo generativo ni de un LLM conversacional, sino de una coleccion de modelos especializados que cubren el pipeline clasico de analisis linguistico: tokenizacion, segmentacion de frases, etiquetado morfosintactico (POS), lematizacion, analisis de dependencias y reconocimiento de entidades nombradas (NER).

El modelo se distribuye como un repositorio de 11,9 GB que empaqueta todos los componentes neuronales del pipeline para armenio, entrenados sobre treebanks y corpus anotados. La libreria Stanza actua como orquestador: el usuario carga el paquete con `stanza.Pipeline('hy')` y obtiene anotaciones linguisticas completas en una sola llamada. La tarea declarada en Hugging Face es `token-classification`, coherente con el componente de NER y POS.

Su relevancia radica en que el armenio es un idioma de bajos recursos con poca cobertura en herramientas NLP de calidad. Stanza ofrece un pipeline unificado, reproducible y con licencia Apache 2.0 que permite integrar analisis morfosintactico y sintactico de armenio en aplicaciones de investigacion, traduccion asistida, indexacion linguistica o construccion de corpus anotados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales por componente (BiLSTM y variantes transformer segun el modulo del pipeline Stanza); no es un transformer generativo unico |
| Parametros totales | no disponible (repositorio de 11,9 GB con multiples modelos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oracion, sin ventana fija declarada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio (`hy`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch gestionados por la libreria Stanza (no se distribuyen en safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza es un toolkit modular: cada tarea del pipeline (tokenizacion, segmentacion de frases, POS, lematizacion, dependencias, NER) se resuelve con un modelo neuronal independiente. Historicamente Stanza uso BiLSTM con embeddings contextuales; versiones mas recientes incorporan variantes basadas en transformers. El paquete `stanza-hy` agrega los pesos entrenados especificamente para armenio.

Los datos de entrenamiento concretos (numero de tokens, composicion del corpus, uso de treebanks como Universal Dependencies para armenio) no se detallan en la model card proporcionada. La model card indica que el repositorio se genera automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, por lo que no incluye informacion sobre hiperparametros ni procedimiento de entrenamiento. No se declara uso de RLHF ni DPO, algo esperable en modelos discriminativos de etiquetado.

## Capacidades

- Tokenizacion y segmentacion de frases en armenio.
- Etiquetado morfosintactico (POS) y rasgos morfologicos.
- Lematizacion de formas armenias.
- Analisis de dependencias sintacticas (parseo).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por lotes de documentos y corpus.
- Integracion con la API de Stanza en Python.
- No soporta generacion de texto, razonamiento, codigo ni vision.
- No soporta tool calling ni comportamiento agentico.
- Multilingue solo en el sentido de que Stanza ofrece paquetes por idioma; este paquete concreto es exclusivo de armenio.

## Casos de uso

- Anotacion linguistica de corpus armenios: usar `stanza.Pipeline('hy')` para generar capas de POS, lemas y dependencias sobre textos crudos, facilitando la creacion de treebanks y corpus anotados para investigacion.
- Indexacion y busqueda linguistica: extraer lemas y entidades para normalizar indices de busqueda en armenio, mejorando el recall frente a busquedas por forma superficial.
- Preprocesamiento para traduccion automatica: tokenizar y lematizar texto armenio antes de alimentar un sistema de traduccion o un modelo multilingue, reduciendo la variabilidad morfologica.
- Extraccion de entidades en documentos: aplicar el componente NER para identificar personas, organizaciones y lugares en noticias o textos administrativos armenios.
- Analisis de sentimiento o clasificacion de textos: emplear las anotaciones POS y de dependencias como caracteristicas en pipelines de clasificacion supervisada.
- Investigacion en linguistica computacional del armenio: comparar el rendimiento del parser y del etiquetador con otros recursos para idiomas de bajos recursos.
- Ensenanza y herramientas educativas: generar analisis gramaticales automaticos de oraciones armenias para materiales didacticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 11,9 GB, pero la inferencia carga solo los componentes del pipeline solicitados; el consumo de VRAM depende de los modulos activados.
- Inferencia en CPU viable para procesamiento por lotes; GPU recomendable para grandes volumenes.
- GPU consumer (por ejemplo, RTX 3060 o superiores) suficiente para el pipeline completo, dado que los modelos por componente son de tamano moderado.
- Despliegue mediante la libreria Stanza en Python; no es compatible de forma nativa con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-hy | Armenio | Pipeline linguistico (POS, NER, dependencias) | no aplica | Apache 2.0 | Hugging Face / Stanza |
| spaCy (modelos para armenio) | Armenio | Pipeline linguistico | no aplica | MIT (libreria); modelos con licencias variables | spaCy |
| UDPipe (modelos UD) | Multiples, incluido armenio | Pipeline linguistico | no aplica | varía segun modelo | LINDAT |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para chat, generacion de texto ni razonamiento.
- El rendimiento depende de la calidad y dominio de los datos de entrenamiento; puede degradarse en texto armenio informal, dialectal o de dominios especializados.
- Riesgo de errores en la tokenizacion y lematizacion de formas poco frecuentes o neologismos.
- El NER puede fallar en entidades ambiguas o fuera de los tipos cubiertos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los treebanks subyacentes si se redistribuyen los pesos.
- El repositorio es grande (11,9 GB); la descarga y el almacenamiento pueden ser costosos.
- No hay informacion publica sobre sesgos especificos del modelo en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-hy
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generacion de modelos: https://github.com/stanfordnlp/huggingface-models
