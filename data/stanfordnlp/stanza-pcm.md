# stanfordnlp/stanza-pcm

## Resumen

Stanza para naija (pcm) es el paquete de modelos linguisticos que el proyecto Stanza de la Universidad de Stanford publica para el pidgin nigeriano (naija). Stanza es una coleccion de herramientas de analisis linguistico que cubre desde la tokenizacion hasta el analisis sintactico y el reconocimiento de entidades, y este repositorio contiene los pesos especificos para el pipeline de naija en la version 1.16.0.

El modelo se distribuye como un pipeline completo de procesamiento del lenguaje natural (NLP) y no como un modelo generativo: la etiqueta `token-classification` de Hugging Face refleja que el artefacto principal es un etiquetador de secuencias, aunque el paquete incluye tambien tokenizador, lematizador, etiquetador POS, parser de dependencias y reconocimiento de entidades. Esta pensado para integrarse en la libreria `stanza` y procesar texto en naija con anotaciones linguisticas completas.

Su relevancia es acotada pero clara: el pidgin nigeriano es una lengua con millones de hablantes y pocos recursos NLP de calidad. Stanza ofrece una via estandarizada, con licencia Apache 2.0, para incorporar analisis morfosintactico y NER en aplicaciones que trabajen con este idioma. El repositorio ocupa 2,1 GB y esta pensado para ejecutarse sobre CPU o GPU mediante la libreria Stanza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stanza (tokenizador, etiquetador POS, lematizador, parser de dependencias y NER basados en redes neuronales; no se detalla la arquitectura interna en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos en el formato nativo de Stanza) |
| Idiomas soportados | pcm (pidgin nigeriano, naija) |
| Licencia | apache-2.0 |
| Formato de pesos | formato nativo de Stanza (paquete `.pt` cargado por la libreria `stanza`); no disponible como safetensors o GGUF |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna ni los datos de entrenamiento. Stanza es un toolkit que combina componentes neuronales para tokenizacion, etiquetado morfosintactico, lematizacion, analisis de dependencias y reconocimiento de entidades; cada componente se entrena de forma supervisada sobre corpus anotados. El repositorio corresponde a la version 1.16.0 del modelo y fue generado automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del corpus, el uso de RLHF/DPO ni innovaciones tecnicas especificas para este idioma. Tampoco se documentan detalles sobre el preentrenamiento de los embeddings subyacentes.

## Capacidades

- Tokenizacion de texto en naija (segmentacion en palabras y frases).
- Etiquetado morfosintactico (POS tagging) adaptado al pidgin nigeriano.
- Lematizacion de tokens.
- Analisis sintactico de dependencias (dependency parsing).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por lotes y sobre GPU o CPU mediante la libreria Stanza.
- No incluye generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada a pcm; no cubre otros idiomas.

## Casos de uso

- Analisis linguistico de corpus en naija: anotar textos con POS, lemas y dependencias para estudios sociolinguisticos o construccion de treebanks.
- Extraccion de entidades en noticias o redes sociales en pidgin nigeriano: identificar personas, organizaciones y lugares en contenido informal.
- Preprocesamiento para busqueda y recuperacion: normalizar y lematizar texto en naija antes de indexarlo en un motor de busqueda.
- Enriquecimiento de datasets para entrenamiento: generar anotaciones automaticas que luego se revisan manualmente para crear corpus etiquetados.
- Moderacion de contenido asistida: usar NER y analisis sintactico para detectar menciones a entidades sensibles en plataformas que operan en Nigeria.
- Investigacion en linguistica computacional de lenguas de bajos recursos: comparar el rendimiento del pipeline con otros recursos disponibles para pcm.
- Integracion en pipelines de NLP multilingue: incorporar el naija como idioma adicional en un sistema que ya usa Stanza para otras lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete ocupa 2,1 GB en disco y el consumo en memoria depende de los componentes cargados.
- GPU recomendadas: cualquier GPU con suficiente memoria para cargar los modelos de Stanza; no se especifican modelos concretos.
- Cabe en GPU de consumo: probablemente si, dado el tamano del paquete, aunque no hay datos oficiales.
- Opciones de despliegue: libreria `stanza` (Python); no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables especificos para el pipeline linguistico completo en naija.

## Limitaciones y advertencias

- Solo cubre el idioma pcm; no es util para otros idiomas.
- Al ser un pipeline de anotacion, no genera texto ni responde a instrucciones.
- La calidad depende de los corpus de entrenamiento, que no se documentan; puede haber sesgos derivados de la fuente de los datos.
- Riesgo de errores en la anotacion de entidades y dependencias, especialmente en texto informal o con code-switching.
- No se especifican limitaciones de longitud de contexto; el rendimiento puede degradarse en documentos muy largos.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus subyacentes si se redistribuyen los pesos.
- La model card fue generada automaticamente y no incluye informacion detallada sobre el entrenamiento.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/stanfordnlp/stanza-pcm)
- [Sitio web de Stanza](https://stanfordnlp.github.io/stanza)
- [Repositorio GitHub de Stanza](https://github.com/stanfordnlp/stanza)
