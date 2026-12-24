# stanfordnlp/stanza-say

## Resumen
`stanfordnlp/stanza-say` es el paquete de modelos de procesamiento del lenguaje natural de la suite Stanza para el idioma zaar (codigo ISO 639-3 `say`), una lengua chadica hablada en Nigeria. Lo desarrolla el equipo Stanford NLP y forma parte de la coleccion de modelos que Stanza distribuye por idioma para tareas de analisis linguistico: tokenizacion, etiquetado gramatical (POS) y reconocimiento de entidades nombradas, entre otras.

El repositorio se publica con la etiqueta de pipeline `token-classification` y esta pensado para consumirse desde la libreria Stanza, no como un modelo generativo: no produce texto libre, sino anotaciones linguisticas sobre texto de entrada. El paquete pesa aproximadamente 0,5 GB y esta alineado con la version 1.16.0 de Stanza.

Su relevancia radica en que cubre un idioma de bajos recursos con un pipeline estandarizado y reproducible, generado de forma automatica mediante `hugging_stanza.py` en el repositorio `stanfordnlp/huggingface-models`. La arquitectura, el numero de parametros, la longitud de contexto y los datos de entrenamiento no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de Stanza para token classification) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | zaar (`say`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible de forma explicita; el paquete Stanza se distribuye en el repositorio de 0,5 GB |

## Arquitectura y entrenamiento
No se ha publicado informacion detallada sobre la arquitectura interna del modelo en la model card disponible. Stanza, en su version 1.16.0, emplea habitualmente redes neuronales para las tareas de tokenizacion, etiquetado morfosintactico y reconocimiento de entidades, pero el tipo concreto de red, el numero de capas y los parametros de este paquete para zaar no se especifican.

Tampoco se indican el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de ajuste como RLHF o DPO. El repositorio se genera automaticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, lo que sugiere un proceso de empaquetado estandarizado mas que un entrenamiento documentado de forma individual.

## Capacidades
- Analisis linguistico de texto en zaar (`say`): tokenizacion y etiquetado a nivel de token.
- Etiquetado gramatical (POS) y, segun el pipeline de Stanza, analisis morfologico y de dependencias cuando el idioma lo soporta.
- Reconocimiento de entidades nombradas (token classification) segun la etiqueta de pipeline declarada.
- Consumo integrado desde la libreria Stanza y su API de pipelines.
- No es un modelo generativo: no realiza generacion de texto, razonamiento libre, codigo, matematicas ni vision.
- No se documenta soporte de tool calling, function calling ni agentes.
- Multilingue: no, esta limitado al idioma `say`.

## Casos de uso
- Anotacion linguistica de corpus en zaar: procesar textos en este idioma con el pipeline de Stanza para obtener tokens, etiquetas POS y entidades, util en proyectos de documentacion de lenguas minoritarias.
- Investigacion en linguistica computacional de lenguas chadicas: disponer de un analizador estandarizado para comparar resultados entre experimentos y reproducir pipelines.
- Construccion de corpus etiquetados para entrenamiento: usar las anotaciones del modelo como preetiquetado y revision posterior por hablantes nativos.
- Sistemas de busqueda o indexacion linguistica: enriquecer textos en zaar con etiquetas gramaticales para mejorar filtros y consultas.
- Extraccion de entidades en textos administrativos o periodisticos en zaar: identificar nombres propios, lugares y organizaciones mediante la tarea de token classification.
- Integracion en aplicaciones de procesamiento de texto mediante Stanza: cargar el paquete en un pipeline de Python y encadenarlo con otras tareas linguisticas del mismo ecosistema.
- Docencia y demostraciones: mostrar el funcionamiento de herramientas NLP sobre un idioma de bajos recursos con una licencia permisiva.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de aproximadamente 0,5 GB, lo que da una referencia del espacio en disco, no de memoria en GPU.
- GPU recomendadas: no disponible; para modelos de este tipo y tamano de paquete, habitualmente es viable ejecutar en CPU o en GPU de gama media, pero no hay datos oficiales.
- Cabida en GPU de consumo: probablemente si, dado el tamano del paquete, aunque no confirmado en la documentacion.
- Opciones de despliegue: libreria Stanza y su API de pipelines; no se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este paquete.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares
No disponible: no se han identificado en la informacion proporcionada modelos comparables para token classification en zaar (`say`) ni paquetes Stanza equivalentes con los que contrastar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias
- Sesgos conocidos: no se documentan; al tratarse de un idioma de bajos recursos, el modelo puede reflejar sesgos del corpus de entrenamiento, que no se detalla.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las etiquetas predictivas pueden ser erroneas en texto fuera de dominio o con ruido ortografico.
- Limitaciones de contexto o idioma: el modelo esta restringido al idioma zaar (`say`); no se especifica la longitud maxima de entrada soportada.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial y modificacion, con obligacion de incluir el aviso de licencia y la atribucion correspondiente.
- Caveats para produccion: no hay benchmarks publicados, el modelo se genera automaticamente y cuenta con solo 142 descargas y 0 likes en el momento de la consulta, por lo que conviene validarlo con datos propios antes de usarlo en entornos criticos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-say
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
