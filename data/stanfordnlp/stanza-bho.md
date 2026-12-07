# stanfordnlp/stanza-bho

## Resumen

Stanza-bho es el paquete de modelos de procesamiento del lenguaje natural que el proyecto Stanza de la Universidad de Stanford publica para el bhojpuri (codigo ISO `bho`), una lengua indoaria hablada principalmente en Bihar (India) y en zonas de Nepal, Mauricio y el Caribe. No se trata de un modelo generativo ni de un LLM conversacional: es un conjunto de modelos especializados de tokenizacion, etiquetado morfosintactico, lematizacion, analisis de dependencias y reconocimiento de entidades nombradas, empaquetados con la libreria `stanza` y expuestos en Hugging Face con el pipeline `token-classification`.

El repositorio lo mantiene el grupo Stanford NLP y se genera de forma automatica mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, por lo que la model card es minima y no documenta hiperparametros ni resultados concretos. Su relevancia actual es la de cubrir una lengua de bajos recursos dentro de un framework unificado: permite obtener anotaciones linguisticas completas de bhojpuri con la misma API con la que se procesan decenas de idiomas, algo poco habitual en el ecosistema de PLN.

El tamano del repositorio es de aproximadamente 0,6 GB, coherente con un paquete que incluye varios modelos (tokenizador, tagger, lematizador, parser y NER) y sus vocabularios. La licencia es Apache 2.0, lo que facilita su uso comercial y su redistribucion con atribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline Stanza: tokenizacion, POS, lematizacion, dependencias y NER basados en redes neuronales) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos para la libreria `stanza`; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | Bhojpuri (`bho`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios de Stanza (`.pt`), distribuidos via la libreria `stanza`; no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

Stanza emplea una cadena de modelos neuronales independientes que se ejecutan en secuencia sobre el texto: un tokenizador basado en redes recurrentes y un modelo de expansion de contracciones, un etiquetador de POS y rasgos morfologicos, un lematizador, un parser de dependencias (transformer con atencion, en las versiones recientes) y un reconocedor de entidades nombradas. Cada componente se entrena de forma supervisada sobre treebanks y corpus anotados; en el caso del bhojpuri, los datos proceden de los treebanks multilingues integrados en el ecosistema Universal Dependencies y de corpus anotados del proyecto Stanza.

La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de ajuste fino adicionales o de aumento de datos. Tampoco se documentan innovaciones tecnicas particulares para este idioma. La generacion automatica de la ficha y del repositorio implica que los detalles de entrenamiento deben consultarse en la documentacion general de Stanza y en las publicaciones del proyecto (Qi et al., 2020), no en este repositorio.

## Capacidades

- Tokenizacion y segmentacion de oraciones en bhojpuri.
- Etiquetado de partes de la oracion (POS) y rasgos morfologicos (caso, numero, genero, persona, tiempo, aspecto).
- Lematizacion de formas flexionadas.
- Analisis de dependencias sintacticas (arboles de dependencias universales).
- Reconocimiento de entidades nombradas (personas, organizaciones, lugares, etc., segun el esquema del corpus de entrenamiento).
- Procesamiento por lotes y en GPU mediante la API de `stanza`.
- Integracion con el pipeline multilingue de Stanza, lo que permite procesar textos mixtos seleccionando el idioma por documento.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni agentes: es exclusivamente un modelo de anotacion linguistica.

## Casos de uso

- Construccion de corpus anotados de bhojpuri: el paquete permite generar automaticamente anotaciones POS, lemas y dependencias sobre grandes volumenes de texto para entrenar o evaluar otros modelos, reduciendo el coste de anotacion manual.
- Investigacion linguistica sobre lenguas indoarias: los arboles de dependencias y las etiquetas morfologicas facilitan estudios de orden de constituyentes, concordancia y flexion en bhojpuri.
- Preprocesamiento para sistemas de traduccion automatica: la lematizacion y la segmentacion de oraciones mejoran la calidad de los pipelines de traduccion bhojpuri-hindi-ingles al normalizar las entradas.
- Extraccion de entidades en documentos: indexacion de nombres de personas, organizaciones y lugares en noticias o textos administrativos en bhojpuri para motores de busqueda y sistemas de recuperacion de informacion.
- Analisis de sentimiento y clasificacion de textos: las representaciones a nivel de token y las dependencias sirven como caracteristicas para clasificadores posteriores en tareas de moderacion o monitorizacion de redes sociales.
- Ensenanza y aprendizaje de la lengua: generacion de analisis gramaticales automaticos para materiales didacticos y herramientas de apoyo a estudiantes de bhojpuri.
- Digitalizacion de patrimonio documental: procesamiento de textos historicos o periodisticos en bhojpuri para su catalogacion y busqueda semantica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, recall ni F1 para ninguna de las tareas (POS, dependencias, NER), ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada: no disponible con precision; por el tamano del repositorio (0,6 GB) y la naturaleza de los modelos de Stanza, la inferencia cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 4 GB (GTX 1650, RTX 3050, RTX 4060) para procesamiento por lotes; A100 o H100 no son necesarias y solo aportarian ventaja en volumenes masivos.
- CPU: la inferencia es viable en CPU para volumenes moderados, aunque con mayor latencia.
- Opciones de despliegue: la libreria `stanza` (Python) es la via oficial; tambien puede invocarse desde el pipeline de Hugging Face cargando el repositorio con `stanza.Pipeline`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-bho | Bhojpuri | Tokenizacion, POS, lemas, dependencias, NER | Apache 2.0 | Hugging Face, libreria `stanza` |
| spaCy (modelos multilingues) | Multiples, sin bhojpuri especifico | Tokenizacion, POS, dependencias, NER | MIT (libreria); modelos con licencias variables | pip, Hugging Face |
| UDPipe (modelos Universal Dependencies) | Multiples, incluidos treebanks indoarios | Tokenizacion, POS, lemas, dependencias | CC BY-NC-SA en muchos modelos | Repositorio LINDAT |
| Stanza para hindi (`stanza-hi`) | Hindi | Mismas tareas que stanza-bho | Apache 2.0 | Hugging Face |

La comparacion directa con modelos especificos de bhojpuri es limitada porque la oferta de PLN para esta lengua es escasa; Stanza es una de las pocas opciones que cubre toda la cadena de analisis con una licencia permisiva.

## Limitaciones y advertencias

- No es un modelo generativo: no puede responder preguntas, resumir ni mantener conversaciones; usarlo para esas tareas daria resultados invalidos.
- La calidad depende de la cobertura y calidad del corpus de entrenamiento para bhojpuri, una lengua de bajos recursos; es previsible un rendimiento inferior al de idiomas con treebanks grandes (ingles, chino, hindi).
- Riesgo de errores en textos con ortografia no estandar, transliteraciones o mezcla de codigos (hindi, ingles), frecuente en redes sociales.
- La model card no documenta sesgos ni evaluacion de equidad; los sesgos presentes en los corpus anotados pueden propagarse a las anotaciones.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar la procedencia de los corpus de entrenamiento si se redistribuyen los pesos.
- El repositorio se actualiza automaticamente; la version de los modelos puede cambiar sin un registro de cambios detallado, lo que afecta a la reproducibilidad.
- No se publican metricas de rendimiento, por lo que cualquier evaluacion en produccion debe hacerse con un conjunto de validacion propio.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-bho
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generacion de modelos en Hugging Face: https://github.com/stanfordnlp/huggingface-models
- Paper de Stanza (Qi et al., 2020): https://arxiv.org/abs/2003.07082
