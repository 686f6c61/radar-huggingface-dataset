# stanfordnlp/stanza-ps

## Resumen

Stanza para pastun (codigo de idioma `ps`) es el paquete de modelos lingüísticos de la suite Stanza, desarrollada por el grupo Stanford NLP, para el procesamiento del pastun. No es un modelo generativo ni un LLM: es un conjunto de anotadores de token-classification entrenados para tareas de analisis linguistico sobre texto en pastun, como la segmentacion de palabras y frases, el etiquetado morfosintactico y el reconocimiento de entidades nombradas.

El repositorio corresponde a la version 1.16.0 de los modelos de Stanza, etiquetada como `v1.16.0`, y ocupa aproximadamente 0,4 GB. Se publica bajo licencia Apache 2.0 y se distribuye con la libreria `stanza`, que expone una API en Python para descargar y ejecutar los modelos de forma automatica.

Su relevancia radica en que el pastun es un idioma de recursos limitados, con pocas herramientas de analisis linguistico maduras. Stanza cubre mas de 70 idiomas con una interfaz comun y modelos entrenados con datos de treebanks y corpus anotados, lo que permite incorporar analisis linguistico en pastun a pipelines de NLP sin entrenar modelos propios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de token-classification de Stanza, basados en redes neuronales; la model card no detalla la arquitectura concreta) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | pastun (`ps`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de la libreria `stanza`, tamano aproximado de 0,4 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el numero de parametros ni la composicion del dataset de entrenamiento. Stanza, como suite, agrupa modelos neuronales de token-classification y analisis sintactico entrenados sobre corpus anotados (treebanks y datasets de entidades) para cada idioma; en el caso del pastun, el repositorio contiene los anotadores correspondientes a la version 1.16.0.

No se documenta en la informacion disponible si hubo tecnicas de ajuste como RLHF o DPO, ni innovaciones tecnicas especificas de este paquete. El repositorio y la model card se generan automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Analisis linguistico de texto en pastun mediante la libreria Stanza.
- Tokenizacion y segmentacion de frases y palabras.
- Etiquetado de partes de la oracion (POS) y rasgos morfologicos, segun los anotadores disponibles para el idioma.
- Reconocimiento de entidades nombradas (NER), segun los anotadores disponibles para el idioma.
- Analisis de dependencias sintacticas, si el paquete del idioma incluye el anotador correspondiente.
- Integracion con la API de Stanza en Python para procesar texto en lote o por documento.
- No soporta generacion de texto, razonamiento, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Enriquecimiento linguistica de corpus en pastun: aplicar tokenizacion, POS y NER a colecciones de textos para construir datasets anotados o indices de busqueda con filtros morfologicos.
- Busqueda y recuperacion de informacion: normalizar y etiquetar entidades en documentos en pastun para indexar nombres de personas, lugares y organizaciones.
- Analisis de prensa y redes sociales: extraer entidades y estructura sintactica de noticias o publicaciones en pastun para monitorizacion de temas.
- Pipelines de investigacion linguistica: obtener anotaciones morfosintacticas y de dependencias para estudios comparativos o para entrenar modelos posteriores.
- Sistemas de moderacion o clasificacion previa: usar las anotaciones (entidades, POS) como caracteristicas de entrada en clasificadores de contenido.
- Traduccion asistida y preprocesamiento: segmentar y etiquetar texto en pastun antes de pasarlo a un sistema de traduccion o a un LLM con contexto limitado.
- Docencia y aprendizaje de la lengua: generar analisis gramatical de frases en pastun para materiales educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 0,4 GB, por lo que cabe en cualquier maquina con espacio en disco suficiente.
- Inferencia en CPU viable para volumenes moderados; los modelos de token-classification de Stanza son ligeros en comparacion con LLM.
- No se dispone de datos de VRAM, GPU recomendadas ni throughput en la informacion proporcionada.
- Despliegue mediante la libreria `stanza` en Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no son aplicables a este tipo de modelo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza ps 1.16.0 | Pastun | Tokenizacion, POS, NER, dependencias (segun anotadores) | Apache 2.0 | Hugging Face, libreria Stanza |
| spaCy para pastun | Pastun | Pipelines de NLP | No disponible en la informacion | No confirmado en la informacion disponible |
| UDPipe / modelos de Universal Dependencies para pastun | Pastun | Morfologia y dependencias | No disponible en la informacion | No confirmado en la informacion disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta el rendimiento ni las limitaciones especificas del paquete para pastun.
- Al ser modelos de token-classification, pueden aparecer errores en texto informal, dialectos o dominios alejados del corpus de entrenamiento.
- El reconocimiento de entidades y el etiquetado dependen de la disponibilidad y calidad de los anotadores incluidos en el paquete del idioma.
- No es un modelo generativo: no debe usarse para tareas de generacion, razonamiento o dialogo.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de las condiciones de la licencia.
- El repositorio se genera automaticamente; conviene verificar la version (1.16.0) frente a la instalacion de la libreria `stanza` para asegurar compatibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ps
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
