# stanfordnlp/stanza-sdh

## Resumen

Stanza es la coleccion de herramientas de analisis linguistico del grupo StanfordNLP, y este repositorio concreto contiene el paquete de modelos entrenados para el kurdo meridional (codigo ISO `sdh`). No se trata de un modelo generativo ni de un LLM: es un conjunto de modelos de etiquetado de secuencias (token classification) que cubren tareas de la cadena de procesamiento linguístico clasico, desde la tokenizacion y el etiquetado morfosintactico hasta el analisis de dependencias y el reconocimiento de entidades nombradas.

La relevancia de este artefacto es doble. Por un lado, da soporte de procesamiento linguístico de calidad a una lengua de bajos recursos, hablada principalmente en el oeste de Iran e Irak, para la que existen muy pocos recursos NLP publicados. Por otro, se integra directamente en la libreria Stanza, de modo que cualquier pipeline que ya use esta herramienta puede anadir el kurdo meridional como idioma sin cambiar de infraestructura.

El paquete corresponde a la version 1.16.0 de Stanza, se distribuye bajo licencia Apache 2.0 y ocupa aproximadamente 0,2 GB en el repositorio. La model card no aporta detalles sobre arquitectura interna, numero de parametros ni volumen de datos de entrenamiento, por lo que esos datos figuran como no disponibles en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de etiquetado de secuencias de la libreria Stanza) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kurdo meridional (`sdh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos consumidos por la libreria Stanza; repositorio de 0,2 GB) |

## Arquitectura y entrenamiento

La informacion publicada no detalla la arquitectura interna de los componentes incluidos en este paquete. Stanza combina historicamente modelos neuronales de etiquetado de secuencias para tokenizacion, lematizacion, POS, morfologia y dependencias, junto con reconocedores de entidades, pero la model card de este repositorio concreto no especifica que variante arquitectonica ni que dimensiones se han empleado para el kurdo meridional.

Tampoco se documentan en la informacion disponible el volumen de tokens de entrenamiento, la composicion del corpus, el uso de anotaciones manuales frente a transferencia desde otras lenguas ni si se aplicaron tecnicas de ajuste adicional. Lo unico verificable es la version del paquete (1.16.0), la fecha de actualizacion (diciembre de 2026) y que los artefactos se generaron de forma automatica mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Tokenizacion y segmentacion de oraciones en kurdo meridional.
- Etiquetado de partes de la oracion (POS) y rasgos morfologicos.
- Lematizacion.
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (el repositorio esta etiquetado como `token-classification`).
- Integracion nativa con la libreria Stanza y su API de pipelines.
- No es un modelo generativo: no produce texto libre, no razona y no soporta tool calling ni agentes.
- Sin capacidades multimodales (vision, audio) ni modo de razonamiento extendido.
- Multilinguismo limitado al kurdo meridional; no se documenta transferencia a otras variedades kurdas.

## Casos de uso

- Analisis linguístico de corpus en kurdo meridional: procesar textos para obtener POS, lemas y arboles de dependencias, util en investigacion linguistica y en la construccion de treebanks.
- Extraccion de entidades en documentos: identificar nombres de personas, lugares y organizaciones en textos en `sdh` para tareas de indexacion o busqueda.
- Construccion de pipelines de NLP multilingues: incorporar el kurdo meridional a un sistema Stanza ya existente sin reescribir la infraestructura, aprovechando que la API es la misma que para el resto de idiomas.
- Preprocesamiento para traduccion automatica o recuperacion de informacion: la tokenizacion y el etiquetado morfosintactico sirven como etapa previa en sistemas que necesiten representaciones linguisticas del kurdo meridional.
- Normalizacion y lematizacion de textos para motores de busqueda: reducir variantes morfologicas a lemas mejora la cobertura de consultas en una lengua con morfologia rica.
- Analisis de sentimiento o clasificacion de documentos asistido: usar las etiquetas POS y las entidades como rasgos de entrada en clasificadores supervisados entrenados aguas abajo.
- Docencia y preservacion linguistica: generar analisis gramaticales anotados de textos en kurdo meridional para materiales educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0,2 GB, lo que sugiere que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de memoria; tambien es viable en CPU para volumenes moderados.
- Cabe en GPU consumer (RTX 3060, RTX 4090, etc.) con margen amplio.
- Opciones de despliegue: la libreria Stanza (Python) es la via oficial; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza `sdh` (este) | kurdo meridional | tokenizacion, POS, lemas, dependencias, NER | Apache 2.0 | Hugging Face, via Stanza |
| Stanza `ckb` (kurdo central) | kurdo central | cadena linguística equivalente | Apache 2.0 | Hugging Face, via Stanza |
| spaCy models | varios (no consta `sdh`) | tokenizacion, POS, NER, dependencias | MIT (modelos) | GitHub / pip |
| UDPipe | varios (segun treebank) | tokenizacion, POS, lemas, dependencias | varía | GitHub |

La comparacion se limita a herramientas de la misma categoria (analisis linguístico clasico), ya que no existen alternativas publicas equivalentes para `sdh` documentadas en la informacion disponible. Para el resto de filas, los datos de rendimiento no estan disponibles en esta ficha.

## Limitaciones y advertencias

- No es un modelo generativo: no debe usarse para chat, generacion de texto ni razonamiento.
- Cobertura limitada a un unico idioma (`sdh`); no se documenta su comportamiento en otras variedades kurdas ni en textos code-switching.
- Rendimiento desconocido: no hay metricas publicadas de precision, recall o F1 en la informacion disponible, por lo que no se puede garantizar calidad en dominios especializados.
- Sensible a la calidad de la anotacion del corpus de entrenamiento; los sesgos del corpus (genero, registro, procedencia geografica) pueden propagarse a las etiquetas.
- Riesgo de errores en texto ruidoso, informal o con ortografia no estandar, habitual en lenguas de bajos recursos.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones de los datos de entrenamiento subyacentes, no detalladas.
- Dependencia de la version 1.16.0 de Stanza; cambios de version pueden alterar el comportamiento del pipeline.
- No apto para produccion critica sin una evaluacion previa sobre el dominio objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-sdh
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generacion de modelos: https://github.com/stanfordnlp/huggingface-models
