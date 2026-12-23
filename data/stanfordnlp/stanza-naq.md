# stanfordnlp/stanza-naq

## Resumen

Stanza para khoekhoe (codigo ISO `naq`) es el paquete de modelos linguisticos que la suite Stanza de Stanford NLP publica para el procesamiento del khoekhoe, una lengua khoisan hablada en Namibia. El repositorio, alojado en Hugging Face bajo el identificador `stanfordnlp/stanza-naq`, contiene los modelos entrenados para tareas de etiquetado de secuencias (token classification) dentro del pipeline de Stanza y se distribuye con licencia Apache 2.0.

El modelo resuelve la ausencia de herramientas de analisis linguistico para una lengua de bajos recursos: permite tokenizar, etiquetar morfosintacticamente y reconocer entidades sobre texto en khoekhoe mediante la interfaz unificada de Stanza, que expone un pipeline coherente entre lenguas. Su relevancia actual radica en que forma parte de la version 1.16.0 de Stanza, un conjunto de herramientas ampliamente usado en investigacion linguistica computacional y en proyectos de documentacion de lenguas minorizadas.

El repositorio ocupa aproximadamente 0,5 GB e incluye los pesos del modelo junto con los recursos auxiliares necesarios para cargarlo desde la libreria `stanza`. No se han publicado datos detallados sobre arquitectura interna, numero de parametros ni corpus de entrenamiento en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline de etiquetado de secuencias de Stanza) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | khoekhoe (`naq`) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (repositorio de la libreria `stanza`, ~0,5 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura concreta del modelo. Stanza emplea habitualmente redes neuronales recurrentes y transformers para sus modulos de tokenizacion, etiquetado de partes de la oracion, lematizacion, analisis de dependencias y reconocimiento de entidades, pero la model card de `stanfordnlp/stanza-naq` no especifica que combinacion se usa en esta lengua ni el tamano de la red.

Tampoco se documentan el numero de tokens de entrenamiento, la composicion del corpus (procedencia, anotadores, calidad de las anotaciones) ni si se aplicaron tecnicas de ajuste fino supervisado o aprendizaje por transferencia desde otras lenguas. El unico dato de versionado es que el modelo corresponde a la version 1.16.0 de Stanza y que la model card se genero automaticamente con el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, actualizado el 20 de diciembre de 2026.

## Capacidades

- Etiquetado de secuencias (token classification) sobre texto en khoekhoe, tarea principal declarada en el pipeline del repositorio.
- Integracion en el pipeline multilingue de Stanza, que encadena tokenizacion, analisis morfosintactico y reconocimiento de entidades cuando los modulos correspondientes estan disponibles para la lengua.
- Procesamiento de texto en khoekhoe (`naq`), una lengua de bajos recursos sin soporte en la mayoria de suites NLP comerciales.
- Interfaz programatica mediante la libreria `stanza` de Stanford NLP, con carga directa desde Hugging Face.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Documentacion linguistica de campo: investigadores que transcriben grabaciones en khoekhoe pueden pasar los textos por el pipeline de Stanza para obtener segmentacion en tokens y etiquetas morfosintacticas, acelerando la anotacion manual de corpus.
- Construccion de corpus anotados para lenguas khoisan: el modelo sirve como preanotador en flujos de anotacion asistida, reduciendo el coste de etiquetar manualmente textos en `naq`.
- Busqueda y recuperacion de informacion en textos khoekhoe: el etiquetado de tokens y entidades permite indexar nombres propios y terminos relevantes en archivos historicos o etiquetas de audio.
- Investigacion comparativa tipologica: al compartir la misma interfaz que el resto de lenguas de Stanza, los resultados en khoekhoe pueden compararse directamente con los de otras lenguas del repositorio en estudios de tipologia cuantitativa.
- Ensenanza y preservacion del idioma: instituciones educativas en Namibia pueden usar el pipeline para analizar textos didacticos y generar glosas morfologicas de apoyo.
- Integracion en aplicaciones de archivo comunitario: proyectos de revitalizacion linguistica pueden incorporar Stanza en herramientas de catalogacion de material en khoekhoe, siempre que se valide la calidad de las anotaciones antes de publicarlas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa aproximadamente 0,5 GB, por lo que el modelo cabe con holgura en GPU de consumo, pero no se especifica el consumo real en memoria.
- GPU recomendadas: no disponibles en la documentacion; por el tamano del paquete, cualquier GPU con al menos unos pocos GB de memoria libre deberia ser suficiente.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas como RTX 3060 o superiores, aunque no hay cifras oficiales.
- Opciones de despliegue: la libreria `stanza` de Stanford NLP (carga directa desde Hugging Face); no se documentan exportaciones a GGUF, vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Lengua | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `stanfordnlp/stanza-naq` | khoekhoe (`naq`) | token classification | Apache 2.0 | Hugging Face, libreria `stanza` |
| Otros paquetes de Stanza para lenguas de bajos recursos | segun lengua | token classification y pipeline linguistico | Apache 2.0 | Hugging Face, libreria `stanza` |
| Modelos especificos de lenguas khoisan fuera de Stanza | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre `stanza-naq` y alternativas para khoekhoe en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero al tratarse de un modelo entrenado sobre corpus limitados de una lengua de bajos recursos, es probable que su cobertura lexica y morfologica sea reducida y que los errores se concentren en variantes dialectales o en texto fuera de dominio.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de etiquetados incorrectos en tokens ambiguos o desconocidos; conviene validar manualmente en usos criticos.
- Limitaciones de contexto e idioma: el modelo solo cubre khoekhoe (`naq`); no se documenta el tratamiento de texto mixto con ingles u otras lenguas presentes en Namibia.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificacion con atribucion; no obstante, la licencia del modelo no exime de respetar los derechos sobre los corpus de entrenamiento subyacentes, que no se detallan.
- Caveat para produccion: la model card se genero automaticamente y carece de informacion sobre calidad, metricas o versionado de datos; antes de desplegar el modelo en un producto conviene evaluar su precision en el dominio concreto de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-naq
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
