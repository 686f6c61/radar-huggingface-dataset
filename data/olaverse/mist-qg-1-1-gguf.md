# olaverse/MIST-QG-1.1-GGUF

## Resumen

MIST-QG-1.1-GGUF es la distribucion en formato GGUF del modelo MIST-QG-1.1, desarrollado por Olaverse Lab. Se trata de un modelo especializado en generacion de preguntas: recibe un pasaje de texto y produce las preguntas que ese pasaje responde, con la particularidad de que el usuario puede elegir el idioma de salida de forma independiente al idioma del pasaje de entrada. Esta capacidad cross-lingual, combinada con soporte para 324 idiomas, lo orienta a la generacion de datos sinteticos para entrenamiento, la construccion de datasets de recuperacion y la evaluacion de sistemas RAG.

El modelo base cuenta con 4.205.751.296 parametros (aproximadamente 4,2 mil millones) y se distribuye bajo licencia Apache-2.0. Esta version GGUF esta pensada para llama.cpp y todo su ecosistema (Ollama, LM Studio, llama-cpp-python), es decir, para ejecucion local en portatiles, CPUs y aplicaciones de escritorio. Para generacion a gran escala en GPU, el autor recomienda los pesos originales con vLLM.

La relevancia actual del modelo reside en su nicho: la generacion masiva de pares pregunta-respuesta multilingues es un cuello de botella habitual en la creacion de datasets sinteticos y en la evaluacion de recuperadores. Un modelo pequeno (4,2 B), con contexto de 4.096 tokens y cuantizaciones que caben en 2,5-4,5 GB, permite ejecutar esta tarea en hardware modesto sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de tipo transformer, segun el pipeline text-generation; detalles no publicados en la informacion disponible) |
| Parametros totales | 4.205.751.296 (~4,2 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4.096 tokens (suficiente para un pasaje de ~2.000 caracteres y sus preguntas) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M |
| Idiomas soportados | 324 idiomas (multilingue, con generacion cross-lingual) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

No se han publicado en la informacion disponible detalles sobre la arquitectura interna del modelo base (tipo de transformer, atencion, capas, dimensiones ocultas) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es el proceso de cuantizacion: todos los archivos GGUF se generaron con una importance matrix (imatrix) calculada a partir de prompts y respuestas de MIST-QG en aproximadamente 300 idiomas, ademas de ejemplos cross-linguales. Esto implica que la cuantizacion preserva especificamente las activaciones relevantes para la tarea de generacion de preguntas en todos los idiomas cubiertos, en lugar de usar una imatrix generica.

El modelo no usa plantilla de chat: el prompt es texto plano con un formato fijo que declara el idioma del pasaje y el idioma de las preguntas deseadas, y opcionalmente el numero de preguntas. La salida es una lista de preguntas, una por linea, cada una precedida de `- `. No se mencionan innovaciones como decodificacion especulativa o atencion lineal en la informacion proporcionada.

## Capacidades

- Generacion de preguntas a partir de un pasaje: produce las preguntas que el texto responde, reformuladas con palabras propias.
- Control del numero de preguntas: se puede solicitar un numero concreto (por ejemplo, "3 questions in English...").
- Generacion cross-lingual: el pasaje puede estar en un idioma y las preguntas generarse en otro distinto.
- Cobertura de 324 idiomas, incluidos idiomas de escritura latina, cirilica, arabe, indico, etc.
- Generacion de datos sinteticos para entrenamiento y evaluacion de sistemas de recuperacion.
- Salida estructurada simple: una pregunta por linea con prefijo `- `, facil de parsear.
- Parada automatica tras la ultima pregunta (stop adicional recomendado: linea en blanco).
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Generacion de datasets de QA sinteticos: a partir de un corpus de documentos, el modelo produce pares pregunta-respuesta que alimentan el entrenamiento de recuperadores o rerankers. Su tamano (4,2 B) y su licencia Apache-2.0 permiten generar a escala sin coste de API.
- Evaluacion de sistemas RAG: dado un fragmento recuperado, el modelo genera preguntas que ese fragmento deberia responder, lo que permite medir la cobertura y pertinencia de la recuperacion de forma automatica.
- Creacion de conjuntos de evaluacion multilingues: con soporte para 324 idiomas y generacion cross-lingual, se pueden construir benchmarks de recuperacion en idiomas con pocos recursos a partir de documentos existentes.
- Enriquecimiento de bases de conocimiento internas: convertir documentacion tecnica o manuales en indices de preguntas frecuentes en el idioma del usuario final, independientemente del idioma del documento fuente.
- Generacion local en portatiles y CPUs: con la cuantizacion Q4_K_M (2,7 GB) se puede ejecutar en un portatil sin GPU dedicada mediante llama.cpp u Ollama, util para prototipado y herramientas de escritorio.
- Preprocesado en pipelines de datos: integrado como paso de un pipeline (via llama-cpp-python) para anadir campos de preguntas a registros de un dataset antes de indexarlos o entrenar con ellos.
- Generacion de cuestionarios educativos: a partir de apuntes o material didactico, producir preguntas de estudio en el idioma del alumno, incluso si el material esta en otro idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina del modelo base (olaverse/MIST-QG-1.1) para los benchmarks y detalles completos, pero esos datos no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: BF16 8,4 GB; Q8_0 4,5 GB; Q6_K 3,5 GB; Q5_K_M 3,1 GB; Q4_K_M 2,7 GB; IQ4_XS 2,5 GB; Q3_K_M 2,3 GB. Hay que anadir la memoria del contexto (4.096 tokens) y el overhead de llama.cpp.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o mas de VRAM puede ejecutar Q4_K_M o Q8_0 con holgura (por ejemplo, RTX 3060, RTX 4060, RTX 4090). En A100 o H100 el modelo cabe sobradamente, pero para throughput a gran escala el autor recomienda los pesos originales con vLLM en lugar de GGUF.
- Cabe en GPU consumer: si, en todas las cuantizaciones desde Q3_K_M hasta Q8_0. Tambien funciona en CPU pura, que es el escenario principal de esta distribucion.
- Opciones de despliegue: llama.cpp (llama-completion, llama-server), llama-cpp-python, Ollama, LM Studio y cualquier runtime basado en llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor indica que para millones de pasajes en GPU, los pesos originales con vLLM ofrecen mucho mas throughput que los GGUF.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de generacion de preguntas ni datos de rendimiento que permitan una comparacion rigurosa. Como referencia de categoria, se trata de un modelo especializado de ~4,2 B parametros, licencia Apache-2.0 y contexto de 4.096 tokens, orientado a una unica tarea, lo que lo diferencia de modelos generalistas del mismo tamano.

## Limitaciones y advertencias

- Modelo de tarea unica: esta disenado para generar preguntas a partir de pasajes; no es un modelo conversacional general ni se documentan capacidades de codigo, matematicas o tool calling.
- Contexto limitado a 4.096 tokens: los pasajes de mas de ~2.000 caracteres pueden truncarse o degradar la calidad.
- Decodificacion greedy desaconsejada: con temperatura 0 el modelo puede repetir la misma pregunta, especialmente en las cuantizaciones mas pequenas (Q3_K_M). Se recomienda temperatura 0,3 y top-p 0,9.
- Perdida de calidad en cuantizaciones bajas: Q3_K_M presenta "bastante mas repeticion" segun el autor; Q4_K_M es el minimo recomendado para uso general.
- Problemas de tokenizacion en llama.cpp con escrituras que usan marcas combinantes: afecta principalmente a escrituras indicas (hindi, marati, bengali, punyabi y otras), arabe con marcas vocalicas, hebreo con puntos vocalicos, cingales y dhivehi. El texto en escritura latina no se ve afectado. Para estos casos se recomienda usar los pesos originales con vLLM o Transformers, o la API de Olaverse.
- Riesgo de alucinacion: al generar preguntas "en palabras propias", puede formular preguntas que el pasaje no responde realmente; conviene validar la salida en pipelines de produccion.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion disponible; al cubrir 324 idiomas, la calidad puede variar entre idiomas y la cobertura de idiomas con pocos recursos no esta cuantificada.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base y de los datos de entrenamiento (no detallados en la informacion disponible).
- Para produccion a gran escala en GPU, los GGUF no son la opcion optima en throughput; el autor recomienda los pesos originales con vLLM.

## Enlaces

- Repositorio GGUF: https://huggingface.co/olaverse/MIST-QG-1.1-GGUF
- Modelo base: https://huggingface.co/olaverse/MIST-QG-1.1
- Coleccion MIST-QG 1.1: https://huggingface.co/collections/olaverse/mist-qg-11-6af865b79564cce97c1f0a1
- API de Olaverse (generacion de preguntas): https://docs.olaverselab.com/api/questions/
- Coleccion PurpleMIST: https://huggingface.co/collections/olaverse/purplemist-20-6ae771b98861230e9443e1ff
- Coleccion MIST-Extract: https://huggingface.co/collections/olaverse/mist-extract-10-6ad008b9093aba9665cea8e8
- Modelos YellowMIST: https://huggingface.co/olaverse?search_models=YellowMIST
- Coleccion diacnet: https://huggingface.co/collections/olaverse/diacnet-2-6ac550b6514eaed9460baf34
- Coleccion LID-608: https://huggingface.co/collections/olaverse/lid-6a372d2eb89e73b8e2643b71
- Todos los modelos de Olaverse: https://huggingface.co/olaverse
