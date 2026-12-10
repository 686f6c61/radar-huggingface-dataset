# stanfordnlp/stanza-naq

## Resumen

Stanza para khoekhoe (naq) es un paquete de modelos linguisticos de la suite Stanza, desarrollada por el grupo Stanford NLP. No se trata de un modelo generativo ni de un LLM, sino de un conjunto de modelos de etiquetado de secuencias (token-classification) y analisis linguistico entrenados especificamente para el khoekhoe, una lengua khoisan hablada principalmente en Namibia. El repositorio contiene los pesos correspondientes a la version 1.16.0 de Stanza, empaquetados para su uso directo con la libreria homonima.

El modelo resuelve tareas de procesamiento del lenguaje natural de tipo pipeline clasico: tokenizacion, lematizacion, etiquetado POS, analisis de dependencias y reconocimiento de entidades nombradas, todo ello para un idioma de bajos recursos. Su relevancia radica en que el khoekhoe cuenta con muy pocas herramientas computacionales disponibles, y Stanza ofrece una via estandarizada y reproducible para procesarlo dentro de un ecosistema ampliamente utilizado en investigacion linguistica y digital humanities.

El repositorio ocupa aproximadamente 0,2 GB y se distribuye bajo licencia Apache 2.0. La model card es generada automaticamente por el script `hugging_stanza.py`, por lo que no incluye detalles sobre composicion del corpus de entrenamiento ni metricas de evaluacion especificas para este idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de etiquetado de secuencias (token-classification) de Stanza; arquitectura interna no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos distribuidos para la libreria stanza, sin variantes GGUF/cuantizadas publicadas) |
| Idiomas soportados | khoekhoe (codigo ISO 639-3: naq) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch gestionados por la libreria stanza (repo de 0,2 GB); no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

Stanza es una coleccion de herramientas de analisis linguistico que encadena modelos neuronales para tokenizacion, lematizacion, etiquetado de partes de la oracion, analisis de dependencias y reconocimiento de entidades. Cada idioma dispone de un paquete de pesos propio; el de khoekhoe corresponde a la version 1.16.0 de la suite y se carga a traves de la API de Stanza indicando el codigo de idioma `naq`.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del corpus, ni si se aplicaron tecnicas de ajuste fino supervisado especificas. La model card indica unicamente que el repositorio y la tarjeta se generaron de forma automatica mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, sin documentar innovaciones tecnicas particulares para este idioma.

## Capacidades

- Tokenizacion de texto en khoekhoe.
- Segmentacion de oraciones.
- Lematizacion.
- Etiquetado de partes de la oracion (POS tagging).
- Analisis morfologico y de rasgos gramaticales, segun la cobertura del paquete para el idioma.
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (NER), en la medida en que el paquete incluya el modelo correspondiente.
- Procesamiento por pipeline configurable mediante la libreria Stanza.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision ni tool calling: es un modelo discriminativo de etiquetado.

## Casos de uso

- Anotacion linguistica de corpus en khoekhoe: el pipeline permite generar automaticamente capas de POS, lemas y dependencias sobre textos recopilados, acelerando la creacion de treebanks y corpus anotados para investigacion.
- Documentacion y preservacion de lenguas minorizadas: investigadores pueden procesar materiales en khoekhoe y obtener analisis gramatical estructurado para estudios de documentacion linguistica.
- Busqueda y recuperacion de informacion en textos khoekhoe: la tokenizacion y el etiquetado permiten indexar y filtrar documentos por categorias gramaticales o entidades.
- Analisis de corpus para linguistica comparada: al compartir la interfaz de Stanza con decenas de otros idiomas, facilita estudios tipologicos con pipelines homogeneos.
- Extraccion de entidades en textos historicos o etnograficos: el componente NER, si esta incluido en el paquete, permite localizar nombres de personas, lugares y organizaciones en documentacion en khoekhoe.
- Preprocesamiento para tareas posteriores de NLP: la salida del pipeline (tokens, lemas, dependencias) puede alimentar modelos estadisticos o de aprendizaje automatico que requieran texto normalizado y analizado.
- Ensenanza asistida de la lengua: herramientas didacticas que muestren analisis gramatical de oraciones en khoekhoe para estudiantes y docentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; el repositorio completo ocupa 0,2 GB, por lo que la huella en memoria es reducida y cabe en GPU consumer de gama baja.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre es suficiente en la practica; tambien puede ejecutarse en CPU para cargas moderadas.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 2060, RTX 3060 y superiores.
- Opciones de despliegue: libreria `stanza` (Python) como via principal; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles; dependen del hardware y de la longitud del texto, pero al ser modelos pequenos la inferencia en CPU es viable para lotes pequenos.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stanza naq (este modelo) | khoekhoe | Pipeline linguistico (token-classification) | no disponible | Apache 2.0 | Hugging Face, libreria stanza |
| Stanza para otros idiomas de bajos recursos | varios | Pipeline linguistico | no disponible | Apache 2.0 | Hugging Face, libreria stanza |
| spaCy para lenguas minorizadas | varios | Pipeline linguistico | no disponible | MIT (libreria) | pip, modelos por idioma |
| UDPipe | multilingue | Pipeline linguistico | no disponible | CC BY-NC-SA (modelos UD) | Repositorio UFAL |

La comparacion se limita a herramientas de analisis linguistico, ya que no existen LLM generativos publicos especificos para khoekhoe en la informacion disponible.

## Limitaciones y advertencias

- Cobertura limitada al khoekhoe: no procesa otros idiomas y su calidad depende del corpus disponible para una lengua de bajos recursos.
- Riesgo de errores en textos fuera de dominio: al entrenarse con datos posiblemente escasos, la precision en vocabulario tecnico, nombres propios o variantes dialectales puede degradarse.
- Sesgos: no documentados en la model card; es probable que reflejen los sesgos del corpus de origen, no especificado.
- Alucinacion: no aplica en el sentido generativo, pero el etiquetado puede producir analisis incorrectos que deben validarse manualmente en contextos criticos.
- Licencia Apache 2.0: permite uso comercial y modificacion, pero conviene revisar las condiciones de los datos de entrenamiento originales, no detalladas.
- Model card auto-generada: carece de informacion sobre metricas, composicion del corpus y limitaciones especificas, lo que dificulta una evaluacion rigurosa previa a produccion.
- Sin soporte documentado para cuantizacion ni despliegue en servidores de inferencia genericos; el uso esta ligado a la libreria stanza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-naq
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
