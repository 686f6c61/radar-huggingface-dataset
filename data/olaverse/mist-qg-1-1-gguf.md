# olaverse/MIST-QG-1.1-GGUF

## Resumen

MIST-QG-1.1 es un modelo especializado en generacion de preguntas (question generation) a partir de un pasaje de texto. Desarrollado por Olaverse Lab, lee un fragmento y produce las preguntas que ese pasaje responde, con control explicito del idioma de salida y, opcionalmente, del numero de preguntas. Segun la model card, cubre 324 idiomas y admite direcciones cross-lingual (pasaje en un idioma, preguntas en otro).

La version aqui descrita es la cuantizacion GGUF de MIST-QG-1.1, pensada para llama.cpp y todo lo construido sobre el (Ollama, LM Studio). Los pesos originales suman 4.205.751.296 parametros (aproximadamente 4,2 mil millones), un tamano que permite ejecucion local en CPU y en GPUs de consumo. El repositorio GGUF ocupa 26,9 GB e incluye multiples niveles de cuantizacion, desde BF16 hasta Q3_K_M.

Su relevancia practica esta en la generacion de datos sinteticos para recuperacion (retrieval) y evaluacion: genera pares pregunta-respuesta multilingues de forma masiva sin depender de APIs externas. La licencia Apache-2.0 facilita su integracion en productos y pipelines comerciales. La model card advierte de que para generacion a gran escala en GPU conviene usar los pesos originales con vLLM, ya que los GGUF estan orientados a portatiles, CPUs y aplicaciones locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo transformer de la familia base MIST-QG-1.1; la model card no detalla la arquitectura) |
| Parametros totales | 4.205.751.296 (unos 4,2 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens recomendados (suficiente para un pasaje de unos 2.000 caracteres y sus preguntas) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M (con importance matrix multilingue) |
| Idiomas soportados | 324 idiomas (multilingue y cross-lingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base MIST-QG-1.1 (tipo de transformer, atencion, composicion del dataset o numero de tokens de entrenamiento). Lo que si se documenta es la funcion: el modelo recibe un pasaje etiquetado con su idioma y una instruccion que especifica el idioma de las preguntas y, opcionalmente, su cantidad, y responde con una pregunta por linea precedida de "- ". No usa plantilla de chat; el prompt es texto plano con nombres de idioma escritos completos en ingles.

El aspecto tecnico mas destacable de esta release es el proceso de cuantizacion: todas las versiones GGUF se generaron con una importance matrix (imatrix) calculada a partir de prompts y respuestas de MIST-QG en unos 300 idiomas, ademas de ejemplos cross-lingual. Esto preserva los pesos relevantes para la tarea en todos los idiomas cubiertos, en lugar de optimizar solo para ingles. El repositorio incluye el propio fichero imatrix para quien quiera generar cuantizaciones adicionales.

## Capacidades

- Generacion de preguntas a partir de un pasaje: produce las preguntas que el texto responde, redactadas "con tus propias palabras" segun la instruccion del prompt.
- Control del numero de preguntas: se puede pedir un numero concreto (por ejemplo, "3 questions in English...").
- Control del idioma de salida: se especifica el idioma de las preguntas de forma explicita.
- Soporte multilingue amplio: 324 idiomas declarados.
- Generacion cross-lingual: pasaje en un idioma y preguntas en otro distinto.
- Generacion de datos sinteticos para retrieval y evaluacion de sistemas de busqueda.
- Salida estructurada simple: una pregunta por linea con prefijo "- ", y parada automatica tras la ultima.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de datos sinteticos para entrenar retrievers: dado un corpus de documentos, el modelo produce preguntas que cada pasaje responde, generando pares pregunta-pasaje para fine-tuning de modelos de embedding y reranking. Su cobertura de 324 idiomas permite construir datasets multilingues con un solo modelo.
- Evaluacion de sistemas RAG: generar preguntas a partir de los documentos indexados permite crear conjuntos de evaluacion automatizados y comprobar si el sistema recupera el pasaje correcto para cada pregunta.
- Busqueda cross-lingual: con un corpus en un idioma (por ejemplo, yoruba o hausa) se pueden generar preguntas en ingles para construir indices o evaluar la recuperacion entre idiomas, como ilustra la propia model card.
- Ampliacion de FAQs y bases de conocimiento: a partir de articulos o documentacion interna se generan preguntas frecuentes candidatas que luego se revisan y publican.
- Generacion de quizzes y material educativo: a partir de apuntes o textos de estudio se obtienen preguntas sobre el contenido, ajustando el numero y el idioma al alumnado.
- Ejecucion local en portatiles y aplicaciones de escritorio: con Q4_K_M (2,7 GB) el modelo cabe en equipos sin GPU dedicada y se integra via llama.cpp, Ollama o LM Studio para herramientas de anotacion o generacion de preguntas offline.
- Preprocesado en pipelines de datos: integrado en scripts de Python con llama-cpp-python para enriquecer datasets con preguntas derivadas antes de indexar o entrenar.

## Benchmarks y rendimiento

La model card de la version GGUF remite a la model card del modelo base (olaverse/MIST-QG-1.1) para los benchmarks y detalles completos, pero no incluye cifras en el texto proporcionado.

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas overhead. Q4_K_M (2,7 GB) requiere unos 3-4 GB; Q8_0 (4,5 GB) unos 5-6 GB; BF16 (8,4 GB) unos 9-10 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060/4060, RTX 4070, RTX 4090) para las cuantizaciones de 4 a 8 bits; A100/H100 solo tienen sentido para despliegues masivos, y en ese caso la model card recomienda los pesos originales con vLLM en lugar de GGUF.
- Cabe en GPU de consumo: si, en todas las cuantizaciones; Q4_K_M e IQ4_XS caben incluso en GPUs de 4-6 GB.
- CPU: el modelo esta pensado explicitamente para CPU y portatiles; Q4_K_M (2,7 GB) es el valor por defecto recomendado para estos entornos.
- Opciones de despliegue: llama.cpp (llama-completion), llama-cpp-python, Ollama y LM Studio. Para alto throughput en GPU, los pesos originales con vLLM o Transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada. La model card solo indica que los pesos originales con vLLM ofrecen un throughput muy superior para generacion a gran escala.
- Configuracion de inferencia: temperatura 0,3 y top-p 0,9; evitar decodificacion greedy (temperatura 0) porque puede provocar repeticiones, sobre todo con los ficheros mas pequenos. Contexto de 4.096 tokens y stop string opcional de linea en blanco.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos comparables de generacion de preguntas. Como referencia de categoria, se trata de un modelo especializado de unos 4,2 mil millones de parametros, licencia Apache-2.0 y despliegue local via GGUF, frente a alternativas genericas de proposito general de tamano similar que requeririan prompting especifico y no ofrecen control nativo de idioma de salida ni de numero de preguntas.

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato local |
|---|---|---|---|---|---|
| MIST-QG-1.1-GGUF | 4,2 mil millones | 4.096 tokens | Generacion de preguntas multilingue (324 idiomas) | Apache-2.0 | GGUF |
| Alternativas de proposito general de tamano similar | no disponible | no disponible | Generica | variable | variable |

## Limitaciones y advertencias

- Es un modelo especializado: no esta pensado como asistente general ni para tool calling, agentes o vision; su uso fuera de la generacion de preguntas dara resultados pobres.
- Riesgo de repeticion: la model card advierte de que la decodificacion greedy (temperatura 0) puede hacer que repita la misma pregunta, especialmente con las cuantizaciones mas pequenas (Q3_K_M). Usar temperatura 0,3 y top-p 0,9.
- Perdida de calidad en Q3_K_M: la propia model card indica que es la opcion con mas repeticiones y solo apta para borradores rapidos.
- Problemas con escrituras de marcas combinantes en llama.cpp: algunos sistemas de escritura se tokenizan de forma distinta al modelo original, principalmente escrituras indicas (hindi, marati, bengali, punyabi y otras), arabe con marcas vocalicas, hebreo con puntos vocalicos, sinhalés y dhivehi. El texto en alfabeto latino no se ve afectado. Para estos sistemas se recomienda usar los pesos originales con vLLM o Transformers, o la API de Olaverse.
- Contexto limitado a unos 4.096 tokens (pasajes de unos 2.000 caracteres); no apta para documentos largos sin troceado previo.
- Riesgo de alucinacion: como todo modelo generativo, puede producir preguntas que el pasaje no responde realmente; conviene validar o filtrar en produccion.
- Sesgos: no se documentan sesgos especificos en la informacion disponible; al entrenar sobre datos multilingues, pueden aparecer sesgos propios de la composicion del corpus, que no se detalla.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar el aviso de licencia y la atribucion.
- Para generacion masiva en GPU, los GGUF no son la via recomendada; usar los pesos originales con vLLM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/olaverse/MIST-QG-1.1-GGUF
- Modelo base: https://huggingface.co/olaverse/MIST-QG-1.1
- Coleccion MIST-QG 1.1: https://huggingface.co/collections/olaverse/mist-qg-11-6af865b795c64cce97c1f0a1
- API de Olaverse (generacion de preguntas): https://docs.olaverselab.com/api/questions/
- Coleccion PurpleMIST: https://huggingface.co/collections/olaverse/purplemist-20-6ae771b98861230e9443e1ff
- Coleccion MIST-Extract: https://huggingface.co/collections/olaverse/mist-extract-10-6ad008b9093aba9665cea8e8
- Modelos YellowMIST: https://huggingface.co/olaverse?search_models=YellowMIST
- Coleccion diacnet: https://huggingface.co/collections/olaverse/diacnet-2-6ac550b6514eaed9460baf34
- Coleccion LID-608: https://huggingface.co/collections/olaverse/lid-6a372d2eb89e73b8e2643b71
- Todos los modelos de Olaverse: https://huggingface.co/olaverse
