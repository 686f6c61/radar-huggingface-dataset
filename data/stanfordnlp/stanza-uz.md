# stanfordnlp/stanza-uz

## Resumen

Stanza-uz es el paquete de modelos linguisticos de Stanza para el uzbeko (codigo ISO `uz`), desarrollado por el Stanford NLP Group. Stanza es una coleccion de herramientas para el analisis linguistico de mas de 70 idiomas que cubre desde la tokenizacion hasta el analisis sintactico y el reconocimiento de entidades nombradas, pasando por el etiquetado morfosintactico y la lematizacion. Este repositorio concreto empaqueta los modelos entrenados para uzbeko y se distribuye con la libreria `stanza` como interfaz de inferencia.

El modelo se publica bajo la etiqueta `token-classification` en Hugging Face, pero en la practica se trata de un conjunto de modelos neuronales (tokenizador, etiquetador POS, lematizador, parser de dependencias y NER) que se cargan conjuntamente a traves del pipeline de Stanza. La version empaquetada es la 1.16.0, etiquetada como `v1.16.0` en el repositorio, con un tamano de 0,5 GB y licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Su relevancia radica en que el uzbeko es un idioma de recursos limitados dentro del procesamiento del lenguaje natural: disponer de un pipeline completo y mantenido por un grupo academico de referencia facilita tareas de anotacion linguistica, construccion de corpus y preprocesamiento para aplicaciones downstream en turco y otras lenguas turchicas. No es un modelo generativo ni un LLM, sino una cadena de modelos discriminativos especializados por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline neuronal de Stanza (tokenizador, etiquetador POS, lematizador, parser de dependencias y NER; redes neuronales recurrentes con embeddings contextualizados) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oracion, sin ventana fija documentada) |
| Tipos de cuantizacion | no disponible (pesos en precision completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | uzbeko (`uz`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch (`.pt`) cargados por la libreria `stanza`; repositorio de 0,5 GB |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura de pipeline neuronal en la que cada componente (segmentacion de frases, tokenizacion, etiquetado POS y de rasgos morfologicos, lematizacion, analisis de dependencias y reconocimiento de entidades) se entrena de forma independiente. Los componentes se basan en redes neuronales profundas con embeddings de palabras y de caracteres, y en el caso del parser y del etiquetador se apoyan en representaciones contextualizadas derivadas de modelos tipo BiLSTM. El entrenamiento se realiza sobre treebanks y corpus anotados del idioma correspondiente, en este caso el uzbeko, siguiendo la metodologia descrita en el paper de Stanza (Qi et al., 2020).

No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a este tipo de modelos discriminativos). La innovacion principal del proyecto es la unificacion de todas las tareas linguisticas en una sola interfaz y la cobertura multilingue con modelos mantenidos y versionados de forma automatica.

## Capacidades

- Tokenizacion y segmentacion de frases en uzbeko.
- Etiquetado morfosintactico (POS) con rasgos morfologicos (caso, numero, persona, tiempo verbal, etc.).
- Lematizacion de formas superficiales.
- Analisis sintactico de dependencias (Universal Dependencies).
- Reconocimiento de entidades nombradas (NER): personas, organizaciones, lugares y otras categorias segun el esquema del corpus de entrenamiento.
- Procesamiento por lotes y en GPU o CPU a traves de la API de Stanza.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es un conjunto de modelos discriminativos de etiquetado.
- Capacidad multilingue limitada al uzbeko en este repositorio (el proyecto Stanza cubre otros idiomas en repositorios separados).

## Casos de uso

- Preprocesamiento linguistico para NLP downstream en uzbeko: tokenizacion, POS y lemas como entrada para modelos de clasificacion, busqueda o traduccion automatica. Es adecuado porque ofrece anotaciones consistentes con Universal Dependencies.
- Construccion y enriquecimiento de corpus: anotacion automatica de grandes volumenes de texto en uzbeko para entrenar o evaluar otros sistemas, aprovechando el procesamiento por lotes de Stanza.
- Extraccion de entidades en documentos: deteccion de nombres de personas, organizaciones y lugares en noticias, informes o textos administrativos en uzbeko.
- Analisis sintactico para linguistica computacional: generacion de arboles de dependencias para estudios gramaticales y comparativos de lenguas turchicas.
- Normalizacion y lematizacion en motores de busqueda: reducir variantes morfologicas del uzbeko a su lema para mejorar la recuperacion de informacion.
- Enriquecimiento de pipelines de moderacion o analisis de sentimiento: el etiquetado POS y las dependencias ayudan a resolver negaciones y estructuras complejas antes de clasificar.
- Investigacion academica en idiomas de bajos recursos: base reproducible y con licencia permisiva para experimentos con el uzbeko.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 0,5 GB; en GPU la carga completa requiere aproximadamente 1-2 GB de VRAM, aunque no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona correctamente en tarjetas consumer como GTX 1650, RTX 3060 o superiores. Tambien puede ejecutarse en CPU con latencia mayor.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna e incluso en CPU para volumenes moderados.
- Opciones de despliegue: libreria `stanza` (PyTorch) como via principal; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| stanfordnlp/stanza-uz | uzbeko | Tokenizacion, POS, lemas, dependencias, NER | no disponible | no disponible | Apache 2.0 | Hugging Face, libreria stanza |
| spaCy (modelos para lenguas turchicas) | varios | Tokenizacion, POS, dependencias, NER | no disponible | no disponible | MIT | pip, Hugging Face |
| UDPipe (modelos UD) | varios | Tokenizacion, POS, lemas, dependencias | no disponible | no disponible | CC BY-NC-SA (segun modelo) | LINDAT, API |
| TurkuNLP / modelos UD especificos | varios | POS, lemas, dependencias | no disponible | no disponible | variable | Hugging Face |

La comparacion cuantitativa de rendimiento no esta disponible en la informacion proporcionada. La principal ventaja de Stanza-uz es la cobertura completa del pipeline en una sola libreria con licencia Apache 2.0 y mantenimiento activo por parte del Stanford NLP Group.

## Limitaciones y advertencias

- Modelo discriminativo: no genera texto ni mantiene conversaciones; no debe emplearse como sustituto de un LLM.
- Cobertura limitada al uzbeko; no procesa otros idiomas sin cargar los modelos correspondientes.
- El rendimiento depende de la calidad y el dominio del corpus de entrenamiento; el texto informal, dialectal o con errores ortograficos puede degradar las anotaciones.
- Riesgo de errores en la lematizacion y en la desambiguacion morfologica en formas poco frecuentes.
- No se documentan sesgos especificos, pero al derivarse de corpus anotados puede heredar sesgos de dominio y de genero presentes en dichos datos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus de entrenamiento subyacentes si se redistribuyen los pesos.
- El repositorio se actualiza automaticamente; fijar la version (`v1.16.0`) es recomendable para reproducibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-uz
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de preparacion de modelos de Hugging Face: https://github.com/stanfordnlp/huggingface-models
- Paper de Stanza (Qi et al., 2020): https://arxiv.org/abs/2003.07082
