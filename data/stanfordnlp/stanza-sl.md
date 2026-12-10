# stanfordnlp/stanza-sl

## Resumen

Stanza-sl es el paquete de modelos lingueisticos de Stanza para el esloveno (codigo ISO `sl`), desarrollado por el Stanford NLP Group. No se trata de un modelo generativo unico, sino de una coleccion de modelos especializados que cubren el pipeline clasico de procesamiento del lenguaje natural: tokenizacion, segmentacion de frases, analisis morfologico (POS y rasgos), lematizacion, analisis de dependencias y reconocimiento de entidades nombradas. Se distribuye a traves de la libreria `stanza` y se publica en Hugging Face con la etiqueta `token-classification`.

El modelo resuelve el problema del analisis linguistico profundo del esloveno, un idioma eslavo con morfologia rica y orden de palabras relativamente libre, para el que existen pocos recursos de PLN de alta calidad. Su relevancia actual radica en que permite construir pipelines de anotacion linguistica listos para produccion sin necesidad de entrenar modelos propios, algo especialmente util para investigacion en linguistica computacional, construccion de corpus anotados y sistemas downstream que requieren analisis sintactico o lematizacion.

El repositorio ocupa 8,7 GB e incluye los pesos de todos los componentes del pipeline. La version documentada es la 1.16.0. La licencia del modelo es Apache 2.0, aunque el diccionario del lematizador incorpora entradas derivadas del lexico Sloleks 3.1 bajo licencia CC BY-SA 4.0, lo que introduce una condicion adicional a tener en cuenta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenizacion, POS, lematizacion, dependencias y NER); arquitecturas internas no detalladas en la model card |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | esloveno (sl) |
| Licencia | Apache 2.0; el diccionario del lematizador incluye entradas de Sloleks 3.1 bajo CC BY-SA 4.0 |
| Formato de pesos | pesos de la libreria Stanza (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza es un toolkit de analisis linguistico que encadena varios modelos neuronales especializados, cada uno entrenado para una tarea concreta del pipeline: segmentacion de tokens y frases, etiquetado morfologico, lematizacion, analisis de dependencias y reconocimiento de entidades. La model card no detalla las arquitecturas internas de cada componente ni los volumentes de datos de entrenamiento, el numero de tokens utilizados o si se aplicaron tecnicas de ajuste como RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion tecnica destacable en este paquete concreto es la integracion, en el lematizador del esloveno, de un diccionario derivado del lexico morfologico Sloleks 3.1 (CLARIN.SI), que amplia la cobertura de lemas. La model card remite a la pagina de modelos combinados de Stanza para una descripcion de las modificaciones aplicadas sobre dichas entradas.

## Capacidades

- Tokenizacion y segmentacion de frases en texto esloveno.
- Etiquetado morfologico (part-of-speech) y asignacion de rasgos gramaticales.
- Lematizacion, con apoyo de un diccionario derivado de Sloleks 3.1.
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (NER), segun el pipeline estandar de Stanza.
- Procesamiento por lotes de documentos y anotacion de corpus.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingues limitadas al esloveno en este paquete.

## Casos de uso

- Anotacion linguistica de corpus: procesar grandes volumenes de texto esloveno para obtener analisis morfologico, lemas y arboles de dependencias, aprovechando el pipeline completo de Stanza.
- Construccion de recursos para investigacion: generar capas de anotacion sintactica y morfologica sobre corpus nuevos para estudios de linguistica computacional.
- Preprocesamiento para sistemas downstream: lematizar y etiquetar texto esloveno antes de alimentar modelos de recuperacion de informacion, busqueda o clasificacion.
- Extraccion de entidades en documentos: usar el componente NER para localizar personas, organizaciones y lugares en textos administrativos o periodisticos en esloveno.
- Enriquecimiento de bases de datos lexicas: emplear la lematizacion con soporte de Sloleks para normalizar formas verbales y nominales en catalogos o glosarios.
- Analisis de texto para humanidades digitales: estudiar patrones sintacticos y morfologicos en corpus literarios o historicos eslovenos.
- Docencia y prototipado: integrar el pipeline en cuadernos o demos para ensenar PLN con un idioma de morfologia rica sin entrenar modelos desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 8,7 GB, por lo que se recomienda disponer de al menos 10-12 GB de espacio en disco para la descarga y el almacenamiento de los pesos.
- VRAM estimada para inferencia: no disponible en la model card; depende de los componentes cargados simultaneamente.
- GPU recomendadas: no especificadas por el autor; al ser un pipeline de modelos de tamano moderado, es habitual ejecutarlo en CPU para lotes pequenos y en GPU consumer (por ejemplo, RTX 3060 o superiores) para procesamiento por lotes.
- Despliegue mediante la libreria `stanza` de Python; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-sl | Esloveno | Pipeline completo (tokenizacion, POS, lemas, dependencias, NER) | Apache 2.0 (con caveat CC BY-SA en el lematizador) | Hugging Face y libreria Stanza |
| stanfordnlp/stanza-hr | Croata | Pipeline completo | Apache 2.0 | Hugging Face y libreria Stanza |
| stanfordnlp/stanza-sr | Serbio | Pipeline completo | Apache 2.0 | Hugging Face y libreria Stanza |
| Modelos de la familia UDPipe | Multiples idiomas eslavos | Tokenizacion, POS, lemas, dependencias | Varía segun modelo | Repositorios de UDPipe |

La comparacion con alternativas concretas de la misma categoria para el esloveno no esta disponible en la informacion proporcionada; los modelos de la misma familia Stanza para idiomas vecinos son la referencia mas directa.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en esloveno; no cubre otros idiomas.
- No es un modelo generativo: no puede usarse para chat, generacion de codigo ni tareas de razonamiento abierto.
- Riesgo de errores en textos con ortografia no estandar, jerga o dominios muy alejados de los datos de entrenamiento; la model card no documenta evaluaciones de robustez.
- Sesgos conocidos: no documentados en la informacion disponible.
- Restriccion de licencia: aunque el modelo es Apache 2.0, el diccionario del lematizador incorpora entradas de Sloleks 3.1 bajo CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y compartir-igual en productos derivados que utilicen ese componente.
- La model card indica que el repositorio y la tarjeta se generan automaticamente; conviene verificar la version (v1.16.0) antes de desplegar en produccion.
- No se documentan requisitos de hardware ni latencias, por lo que el dimensionamiento debe hacerse mediante pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-sl
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Descripcion de modelos combinados y modificaciones sobre Sloleks: https://stanfordnlp.github.io/stanza/combined_models.html#sloleks
- Lexico Sloleks 3.1 (CLARIN.SI): http://hdl.handle.net/11356/2080
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
