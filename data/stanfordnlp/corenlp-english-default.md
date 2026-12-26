# stanfordnlp/corenlp-english-default

## Resumen

`stanfordnlp/corenlp-english-default` es el paquete de modelos por defecto para ingles de CoreNLP, el conjunto de herramientas de procesamiento del lenguaje natural en Java desarrollado por el Stanford NLP Group. No es un modelo generativo: agrupa los modelos estadisticos y neuronales que CoreNLP utiliza para producir anotaciones linguisticas sobre texto, como segmentacion de tokens y frases, etiquetado morfosintactico (POS), reconocimiento de entidades nombradas, valores numericos y temporales, analisis de dependencias y constituyentes, correferencia, analisis de sentimiento, atribucion de citas y extraccion de relaciones.

El repositorio ocupa 3,3 GB y se publica bajo licencia GPL-2.0, lo que condiciona su integracion en productos propietarios. Esta pensado para su uso dentro de la libreria CoreNLP (Java) y su servidor HTTP, no como pesos de un unico transformer: la model card no documenta un modelo concreto, sino el paquete "english-default" que CoreNLP carga por defecto para el pipeline en ingles.

Su relevancia actual es la de una referencia historica y una alternativa practica para pipelines de anotacion linguistica deterministas, auditables y con licencia abierta, frente a soluciones basadas en LLM. El repositorio se prepara automaticamente con el script `hugging_corenlp.py` del repositorio `stanfordnlp/huggingface-models`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (paquete de modelos estadisticos y neuronales de CoreNLP: CRF, perceptron estructurado, modelos neuronales segun el anotador; no se especifica en la model card) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No disponible (depende de la memoria y configuracion del pipeline de CoreNLP; no es un modelo de contexto) |
| Tipos de cuantizacion | No disponible (no se distribuyen pesos cuantizados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | GPL-2.0 |
| Formato de pesos | No disponible (artefactos serializados de CoreNLP en Java; el repositorio pesa 3,3 GB) |

## Arquitectura y entrenamiento

La model card no describe una arquitectura unica. El identificador corresponde al paquete de modelos por defecto de CoreNLP para ingles, que integra un anotador por cada tarea del pipeline: separacion de frases, tokenizacion, POS, lematizacion, NER, normalizacion de valores numericos y temporales, parseo de dependencias y constituyentes, correferencia, sentimiento, atribucion de citas y relaciones. Cada uno de esos anotadores tiene su propia arquitectura y sus propios datos de entrenamiento, y no se detallan en la informacion disponible.

No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset, uso de RLHF o DPO, ni sobre innovaciones tecnicas como decodificacion especulativa o atencion lineal. El repositorio se actualiza mediante una generacion automatica con `hugging_corenlp.py`, y la model card indica como ultima actualizacion el 26 de diciembre de 2026.

## Capacidades

- Segmentacion de tokens y de frases sobre texto en ingles.
- Etiquetado de partes de la oracion (POS) y anotaciones morfosintacticas adicionales.
- Reconocimiento de entidades nombradas (NER).
- Reconocimiento y normalizacion de valores numericos y temporales (timex).
- Analisis sintactico de dependencias y de constituyentes.
- Resolucion de correferencia.
- Analisis de sentimiento.
- Atribucion de citas (quote attribution).
- Extraccion de relaciones.
- Ejecucion como servidor HTTP y como libreria Java; interoperabilidad con el ecosistema `hugging_corenlp` de Hugging Face.
- No dispone de capacidades de generacion de texto, razonamiento libre, tool calling ni modo de pensamiento.

## Casos de uso

- Anonimizacion y redaccion de entidades en textos clinicos o legales en ingles: el pipeline detecta personas, organizaciones y lugares mediante NER, y despues se sustituyen por marcadores antes de almacenar o compartir el documento.
- Extraccion de relaciones para construccion de grafos de conocimiento: la salida de los anotadores de dependencias y relaciones permite transformar noticias o informes en triplas estructuradas listas para una base de datos.
- Analisis de sentimiento en resenas y encuestas: el anotador de sentimiento de CoreNLP clasifica frases y oraciones como positivas, negativas o neutras, lo que permite agregar resultados a nivel de documento.
- Normalizacion de fechas y cantidades en informes: el anotador de timex y valores numericos convierte expresiones como "el próximo 12 de marzo" en valores normalizados, util en tareas de indexacion temporal.
- Resolucion de correferencia para resumenes y sistemas de preguntas y respuestas: el anotador de coreferencia enlaza menciones a una misma entidad, lo que mejora el enlazado de entidades y la trazabilidad en documentos largos.
- Analisis sintactico en pipelines de formacion o investigacion linguistica: la salida de constituyentes y dependencias sirve como capa base para estudios gramaticales o para preparar datos de entrenamiento de otros modelos.
- Servidor de anotaciones para equipos internos: CoreNLP puede exponerse como servicio HTTP en Java, de modo que varios componentes de una organizacion consuman las mismas anotaciones con un esquema coherente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete completo ocupa 3,3 GB en disco; el espacio de trabajo de CoreNLP en memoria puede ser de varios GB adicionales segun los anotadores activos.
- No se documenta VRAM, porque no es un modelo de deep learning unitario con requisitos de GPU definidos; puede ejecutarse en CPU.
- GPU: no disponible. No se especifican GPUs recomendadas ni soporte GPU en la model card.
- Cabe en una maquina de sobremesa con suficiente RAM y en instancias cloud de proposito general; cualquier GPU con memoria suficiente para el pipeline que se cargue (no detallado).
- Opciones de despliegue: libreria Java de CoreNLP y su servidor HTTP incluido; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/corenlp-english-default | No disponible | No disponible | Anotacion linguistica completa en ingles | GPL-2.0 | Hugging Face (repo de 3,3 GB) |
| spaCy `en_core_web_trf` / `en_core_web_sm` | No disponible | No disponible | Pipeline linguistico (POS, NER, dependencias) | MIT (codigo); modelos con licencias propias | Paquetes de spaCy |
| Stanza `en_...` (Stanford) | No disponible | No disponible | Pipeline linguistico multi-idioma basado en redes neuronales | GPL-2.0 / Apache 2.0 segun componentes | Hugging Face y GitHub de Stanza |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo cubre ingles: no se debe usar con texto en otros idiomas sin cambiar el paquete de modelos.
- Licencia GPL-2.0: su uso en productos propietarios o distribuciones cerradas exige revisar las obligaciones de copyleft; conviene consultar con el equipo legal antes de integrarlo.
- No es un generador: no produce texto libre, no razona y no admite tool calling; cualquier expectativa de ese tipo no se cumple.
- No se documentan sesgos, cobertura de dominios ni tasas de alucinacion o error; la model card no publica evaluaciones.
- La arquitectura, el entrenamiento y el rendimiento no se pueden verificar con la informacion disponible.
- El repositorio se actualiza automaticamente; conviene fijar una version o commit concreto en produccion para evitar cambios no controlados.
- Los componentes individuales del paquete (p. ej., sentimiento o relaciones) pueden no estar mantenidos al mismo ritmo ni tener la misma calidad; no se aportan datos al respecto.
- CoreNLP y sus modelos estan orientados a Java; integrarlos en stacks Python requiere el servidor HTTP o wrappers, con la sobrecarga que ello implica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/corenlp-english-default
- Web oficial de CoreNLP: https://stanfordnlp.github.io/CoreNLP
- Repositorio GitHub de CoreNLP: https://github.com/stanfordnlp/CoreNLP
- Repositorio de generacion de modelos en HF: https://github.com/stanfordnlp/huggingface-models
