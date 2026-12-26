# stanfordnlp/corenlp-english-extra

## Resumen

Stanford CoreNLP English Extra es un paquete de modelos de procesamiento del lenguaje natural para ingles desarrollado por el Stanford Natural Language Processing Group (StanfordNLP), distribuido dentro del conjunto de modelos de CoreNLP. No es un modelo generativo ni un LLM: es un conjunto de modelos estadisticos y de aprendizaje profundo que producen anotaciones linguisticas estructuradas sobre texto en ingles, como tokenizacion, segmentacion de frases, etiquetado morfosintactico (POS), reconocimiento de entidades nombradas, valores numericos y temporales, analisis de dependencias y constituyentes, correferencia, analisis de sentimiento, atribucion de citas y extraccion de relaciones.

El paquete "english-extra" corresponde a los modelos adicionales (o extendidos) del pipeline en ingles de CoreNLP, que el proyecto publica como artefactos descargables. Su relevancia hoy es la de una referencia consolidada en Java para pipelines de anotacion linguistica en produccion, con una latencia baja y sin necesidad de GPU, muy utilizada como linea base en investigacion y como componente dentro de sistemas de extraccion de informacion.

El repositorio en Hugging Face ocupa aproximadamente 0,9 GB, esta etiquetado con licencia GPL-2.0, soporta unicamente ingles y no registra descargas en el momento de la consulta. La model card no aporta detalles sobre arquitectura interna, numero de parametros ni datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Suite de modelos de NLP (anotadores estadisticos y de aprendizaje profundo) sobre Java; no disponible el detalle por anotador |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible; el procesamiento es por frase/documento con ventanas acotadas |
| Tipos de cuantizacion | No disponible; los modelos se distribuyen como artefactos de CoreNLP en Java, sin cuantizacion orientada a LLM |
| Idiomas soportados | Ingles (en) |
| Licencia | GPL-2.0 |
| Formato de pesos | Artefactos de modelos de CoreNLP empaquetados para su uso en Java (no safetensors ni GGUF); tamano del repo 0,9 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del paquete. La model card describe CoreNLP como un framework en Java que permite derivar anotaciones linguisticas del texto: limites de token y de frase, partes de la oracion, entidades nombradas, valores numericos y temporales, analisis de dependencias y de constituyentes, correferencia, sentimiento, atribucion de citas y relaciones. Cada una de esas tareas se resuelve con su propio modelo especializado dentro del pipeline, y "english-extra" agrupa los modelos adicionales de ese pipeline.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de tecnicas de ajuste como RLHF o DPO, ni innovaciones tecnicas especificas. Los modelos de CoreNLP se ejecutan en la maquina virtual de Java y estan pensados para inferencia en CPU, sin requisitos de aceleracion por GPU.

## Capacidades

- Tokenizacion y segmentacion de frases en ingles.
- Etiquetado de partes de la oracion (POS tagging) y lematizacion.
- Reconocimiento de entidades nombradas (personas, organizaciones, lugares, etc.).
- Normalizacion de valores numericos y temporales.
- Analisis sintactico de dependencias y de constituyentes.
- Resolucion de correferencia.
- Analisis de sentimiento a nivel de frase y de documento.
- Atribucion de citas (quien dice que) y extraccion de relaciones.
- Ejecucion en Java mediante la libreria CoreNLP, con anotadores encadenables.
- No incluye generacion de texto libre, razonamiento conversacional, tool calling ni capacidad multimodal.

## Casos de uso

- Extraccion de informacion en documentos empresariales: el pipeline permite obtener entidades, relaciones y valores numericos o temporales de contratos e informes en ingles, estructurando el contenido para su carga en bases de datos o indices de busqueda.
- Analisis de sentimiento en resenas y encuestas: los anotadores de sentimiento de CoreNLP clasifican frases y documentos, lo que permite monitorizar la opinion de clientes en volumen sin coste de GPU.
- Construccion de grafos de conocimiento: la combinacion de NER, correferencia y extraccion de relaciones facilita poblar entidades y aristas en un grafo a partir de corpus en ingles.
- Procesamiento previo para busqueda y recuperacion: la tokenizacion, el etiquetado POS y la lematizacion sirven de normalizacion linguistica para indexadores y motores de busqueda que requieran analisis morfosintactico.
- Analisis de discurso y citas en prensa: la atribucion de citas y la segmentacion de frases permiten identificar quien afirma que en articulos y transcripciones, util para monitorizacion de medios.
- Linea base en investigacion de NLP: se usa como referencia para comparar sistemas de NER, analisis sintactico o correferencia en articulos academicos.
- Pipelines de anotacion por lotes en entornos sin GPU: al ejecutarse en Java y en CPU, encaja en procesos batch sobre grandes volumenes de texto en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en CPU: los modelos de CoreNLP estan disenados para ejecutarse en la JVM sin GPU; el requisito principal es memoria RAM suficiente para cargar el paquete de aproximadamente 0,9 GB y el heap de Java.
- GPU: no se requiere ni se documenta aceleracion por GPU para este paquete.
- Cabe en equipos consumer: si, en cualquier maquina con Java y RAM suficiente (del orden de varios GB para el pipeline completo).
- Opciones de despliegue: libreria CoreNLP para Java, el servidor HTTP integrado de CoreNLP y los envoltorios de terceros existentes para Python y otros lenguajes; no aplica vLLM ni llama.cpp, que estan orientados a LLM.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Stanford CoreNLP english-extra | Suite de anotadores de NLP en Java | Ingles | GPL-2.0 | Paquete de modelos adicionales del pipeline en ingles |
| spaCy (modelos en_core_web_*) | Libreria de NLP en Python | Multiples, con modelos por idioma | MIT (libreria); licencias de modelos especificas | Enfoque en velocidad y pipeline industrial |
| Stanford Stanza | Libreria de NLP en Python (StanfordNLP) | Multiples | Apache 2.0 / GPL segun componente | Sucesor en espiritu de CoreNLP para Python, basado en redes neuronales |

La comparativa se limita a alternativas conocidas de la misma categoria (pipelines de anotacion linguistica). No hay datos de rendimiento disponibles en la informacion proporcionada para comparar metricas numericamente.

## Limitaciones y advertencias

- Solo soporta ingles; no debe utilizarse con otros idiomas.
- Licencia GPL-2.0: su uso en productos propietarios o cerrados puede estar condicionado por las obligaciones de copyleft de la GPL-2.0; conviene revisar el cumplimiento legal antes de integrarlo en software comercial.
- No es un modelo generativo: no produce texto, no soporta conversacion ni tool calling.
- No se han publicado datos de arquitectura, parametros, entrenamiento ni evaluacion en la informacion disponible, lo que limita la evaluacion tecnica detallada.
- Como todo sistema de anotacion estadistica, puede producir errores en entidades, analisis sintactico y correferencia, especialmente en texto ruidoso, dominios especializados o lenguaje informal.
- El repositorio registra cero descargas y dos "likes" en el momento de la consulta; su mantenimiento se realiza dentro del proyecto CoreNLP, no como un modelo independiente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stanfordnlp/corenlp-english-extra
- Web oficial de CoreNLP: https://stanfordnlp.github.io/CoreNLP
- Repositorio GitHub de CoreNLP: https://github.com/stanfordnlp/CoreNLP
- Repositorio de preparacion de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models (referenciado en la model card)
