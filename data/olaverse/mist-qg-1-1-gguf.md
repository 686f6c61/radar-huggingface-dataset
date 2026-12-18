# olaverse/MIST-QG-1.1-GGUF

## Resumen

MIST-QG-1.1-GGUF es la version cuantizada en formato GGUF de MIST-QG-1.1, un modelo de generacion de preguntas desarrollado por Olaverse Lab. El modelo recibe un pasaje de texto y genera las preguntas que ese pasaje responde, en 324 idiomas, con la posibilidad de elegir el idioma de salida y, opcionalmente, el numero de preguntas. Esta pensado para la generacion de datos sinteticos, la construccion de conjuntos de evaluacion y la mejora de sistemas de recuperacion (RAG) mediante consultas derivadas del propio contenido.

El modelo base cuenta con 4.205.751.296 parametros y esta disenado especificamente para una tarea: la generacion de preguntas y consultas a partir de un pasaje. La version GGUF permite ejecutarlo con llama.cpp y todo su ecosistema (Ollama, LM Studio) en portatiles, CPUs y aplicaciones locales, con cuantizaciones desde 2,3 GB (Q3_K_M) hasta 8,4 GB (BF16). Las cuantizaciones se han generado con una importance matrix calculada a partir de prompts y respuestas de MIST-QG en unos 300 idiomas, lo que preserva la calidad especifica de la tarea en todos los idiomas.

Su relevancia actual radica en que cubre una necesidad concreta de los pipelines de datos y RAG: generar preguntas multilingues y direcciones cross-lingual de forma local, con licencia Apache-2.0 y sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base de tipo transformer, detalles no especificados) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens recomendados (suficiente para un pasaje de ~2.000 caracteres y sus preguntas) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, BF16 |
| Idiomas soportados | 324 idiomas (multilingue, con direccion cross-lingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con fichero de importance matrix (.imatrix.gguf) |

## Arquitectura y entrenamiento

La model card de la version GGUF no detalla la arquitectura interna del modelo base ni los datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF/DPO). El modelo base MIST-QG-1.1 tiene 4.205.751.296 parametros y esta especializado en una tarea de generacion: dado un pasaje, producir las preguntas que este responde, con control del idioma de salida y del numero de preguntas.

La innovacion tecnica destacable de esta version es el proceso de cuantizacion: todas las cuantizaciones se generaron con una importance matrix calculada a partir de prompts y respuestas de MIST-QG en aproximadamente 300 idiomas, mas ejemplos cross-lingual. Esto significa que la cuantizacion conserva los pesos relevantes para la tarea de generacion de preguntas en todos los idiomas cubiertos, en lugar de usar una matriz generica. El repositorio incluye el fichero `MIST-QG-1.1.imatrix.gguf` para que los usuarios puedan generar sus propias cuantizaciones.

## Capacidades

- Generacion de preguntas a partir de un pasaje de texto, en el idioma de salida que se elija.
- Control opcional del numero de preguntas solicitadas (por ejemplo, "3 questions in English...").
- Generacion cross-lingual: el pasaje puede estar en un idioma y las preguntas en otro distinto.
- Cobertura de 324 idiomas.
- Generacion de datos sinteticos para entrenamiento y evaluacion.
- Generacion de consultas para sistemas de recuperacion (query generation para RAG).
- Salida estructurada simple: una pregunta por linea, cada una empezando por `- `, y el modelo se detiene por si mismo tras la ultima pregunta.
- No se menciona soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Generacion de datos sinteticos para entrenamiento: el modelo produce preguntas que un pasaje responde, lo que permite construir pares pregunta-respuesta multilingues de forma local y a gran escala para ajustar modelos de QA o de recuperacion.
- Mejora de sistemas RAG: dado un fragmento recuperado, el modelo genera consultas alternativas o preguntas derivadas que amplian la cobertura de la busqueda, especialmente en escenarios multilingues donde la consulta del usuario y el documento estan en idiomas distintos.
- Construccion de conjuntos de evaluacion: generar preguntas automaticamente a partir de corpus de referencia para medir la calidad de sistemas de recuperacion y de modelos de QA en 324 idiomas.
- Generacion cross-lingual de preguntas: con un pasaje en yoruba o hausa, el modelo puede generar preguntas en ingles, lo que facilita la creacion de benchmarks y datasets paralelos entre idiomas.
- Procesamiento local en portatiles y CPUs: con la cuantizacion Q4_K_M (2,7 GB) el modelo cabe en equipos sin GPU dedicada, lo que permite generar preguntas en aplicaciones de escritorio o pipelines offline sin depender de APIs.
- Enriquecimiento de bases de conocimiento: generar preguntas frecuentes o consultas de busqueda a partir de documentacion tecnica, articulos o contenido web, en el idioma del usuario final.
- Aplicaciones educativas: a partir de un texto de estudio, generar preguntas de repaso o de examen en el idioma que se elija, incluido cross-lingual para practica de idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la model card del modelo base (olaverse/MIST-QG-1.1) para los benchmarks y detalles completos.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q3_K_M 2,3 GB; IQ4_XS 2,5 GB; Q4_K_M 2,7 GB; Q5_K_M 3,1 GB; Q6_K 3,5 GB; Q8_0 4,5 GB; BF16 8,4 GB (tamanos de fichero; la VRAM real depende del contexto y del backend).
- Cabe en GPU de consumo: las cuantizaciones de 4 bits (Q4_K_M, IQ4_XS) y 3 bits (Q3_K_M) caben en GPUs de 4-8 GB de VRAM; Q8_0 y BF16 requieren 8-12 GB o mas.
- GPU recomendadas: no se especifican en la informacion disponible; para generacion a gran escala la model card recomienda el modelo base con vLLM en GPU en lugar de los GGUF.
- Opciones de despliegue: llama.cpp, llama-cpp-python, Ollama y LM Studio (todo lo construido sobre llama.cpp). Para millones de pasajes en GPU, la model card recomienda los pesos originales MIST-QG-1.1 con vLLM.
- Latencia y throughput estimados: no disponibles. La model card indica que los GGUF estan pensados para portatiles, CPUs y aplicaciones locales, y que vLLM con los pesos originales ofrece un throughput mucho mayor a gran escala.
- Ajustes recomendados: temperatura 0,3 y top-p 0,9; evitar decodificacion greedy (temperatura 0), que puede provocar repeticion de la misma pregunta, especialmente con los ficheros mas pequenos; stop string adicional `\n\n`; contexto de 4.096 tokens.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion proporcionada. Como referencia de categoria, el modelo compite con otros generadores de preguntas multilingues y con modelos generalistas de 4.000 millones de parametros, pero no hay datos verificables para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MIST-QG-1.1-GGUF | 4.205.751.296 | 4.096 tokens recomendados | 324 | Apache-2.0 | GGUF en Hugging Face |
| MIST-QG-1.1 (base) | 4.205.751.296 | No disponible | 324 | Apache-2.0 | Pesos originales en Hugging Face, compatible con vLLM y Transformers |
| Alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo esta especializado en una unica tarea (generacion de preguntas a partir de un pasaje); no es un modelo de proposito general y no se documentan capacidades de chat, codigo, matematicas ni tool calling.
- Riesgo de repeticion: con decodificacion greedy (temperatura 0) el modelo puede repetir la misma pregunta, especialmente en las cuantizaciones mas pequenas (Q3_K_M). Se recomienda temperatura 0,3 y top-p 0,9.
- La cuantizacion Q3_K_M presenta "notablemente mas repeticion" segun la model card y solo es adecuada para borradores rapidos.
- Problemas con escrituras que usan marcas combinantes: llama.cpp divide algunos sistemas de escritura en tokens de forma distinta al modelo original, principalmente escrituras indicas (hindi, marathi, bengali, punjabi y otras), arabe con marcas de vocal, hebreo con puntos de vocal, sinhala y dhivehi. El texto en alfabeto latino no se ve afectado. Para estas escrituras, la model card recomienda usar los pesos originales con vLLM o Transformers, o la API de Olaverse.
- El prompt es texto plano sin plantilla de chat; los nombres de los idiomas deben escribirse completos y en ingles.
- La longitud del pasaje de entrada esta limitada a unos 2.000 caracteres en el uso previsto, con un contexto recomendado de 4.096 tokens.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial, pero se deben respetar las condiciones de la licencia (atribucion y aviso de cambios).
- Para generacion a gran escala (millones de pasajes) los GGUF no son la opcion adecuada; la model card recomienda el modelo base con vLLM.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/olaverse/MIST-QG-1.1-GGUF
- Modelo base MIST-QG-1.1: https://huggingface.co/olaverse/MIST-QG-1.1
- Coleccion MIST-QG 1.1: https://huggingface.co/collections/olaverse/mist-qg-11-6af865b795c64cce97c1f0a1
- API de Olaverse (generacion de preguntas): https://docs.olaverselab.com/api/questions/
- Coleccion PurpleMIST: https://huggingface.co/collections/olaverse/purplemist-20-6ae771b98861230e9443e1ff
- Coleccion MIST-Extract: https://huggingface.co/collections/olaverse/mist-extract-10-6ad008b9093aba9665cea8e8
- Modelos YellowMIST: https://huggingface.co/olaverse?search_models=YellowMIST
- Coleccion diacnet: https://huggingface.co/collections/olaverse/diacnet-2-6ac550b6514eaed9460baf34
- Coleccion LID-608: https://huggingface.co/collections/olaverse/lid-6a372d2eb89e73b8e2643b71
- Todos los modelos de Olaverse: https://huggingface.co/olaverse
