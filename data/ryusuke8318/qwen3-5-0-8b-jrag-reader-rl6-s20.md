# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s20

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s20 es un ajuste fino del modelo Qwen/Qwen3.5-0.8B (Apache-2.0) publicado por el usuario ryusuke8318. Se trata de un modelo "lector" (reader) especializado en tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones. El modelo no es un asistente general: su funcion es recibir un prompt con contexto recuperado y devolver un JSON con la respuesta y el identificador del fragmento (chunk_id) que la sustenta.

El modelo parte de un "model soup" denominado s3r8, construido promediando elemento a elemento los pesos de tres ajustes previos (r6, r11 y r8), todos ellos LoRA sobre Qwen3.5-0.8B. Sobre esa base se aplico un entrenamiento adicional con refuerzo (GRPO) durante 20 pasos, con recompensa compuesta al 50 % por coincidencia exacta de la respuesta y al 50 % por coincidencia del chunk_id de evidencia. El resultado es el checkpoint rl6-s20 que se distribuye aqui.

Con 873 millones de parametros, un repositorio de 1,8 GB y licencia Apache-2.0, es un modelo pequeno pensado para despliegue economico en pipelines de recuperacion y respuesta en japones. Su relevancia es acotada pero clara: demuestra como un modelo sub-1000M puede especializarse en extraccion de evidencia con identificacion de fuente, una capacidad util para sistemas RAG con trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), ajuste fino con LoRA integrado |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion; pesos en safetensors (posible conversion a GGUF/AWQ por herramientas externas) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3.5-0.8B. El ajuste se realizo en dos fases. Primero se entrenaron tres variantes LoRA independientes (r6, r11 y r8) sobre Qwen3.5-0.8B, cada una con datos ligeramente distintos. r6 se entreno con JSQuAD train y JEMHopQA train, mas 7.048 preguntas de dos saltos construidas de forma mecanica uniendo preguntas de JSQuAD, JaQuAD y auto-wiki-qa con el titulo del articulo. r11 anadio a los datos de r6 3.090 preguntas de dos saltos en serie con negativos del mismo articulo; r8 anadio preguntas de dos saltos con documentos distractores. Los tres ajustes se fusionaron mediante un model soup promediando pesos elemento a elemento (1/3 cada uno), sin entrenamiento adicional en esa fase.

Sobre el soup s3r8 se aplico despues un entrenamiento con aprendizaje por refuerzo GRPO durante 20 pasos, con una recompensa que combina coincidencia exacta de la respuesta (peso 0,5) y coincidencia del chunk_id de evidencia (peso 0,5), de nuevo mediante LoRA. Esto es lo que produce el checkpoint rl6-s20. El formato de entrada replica el `answer_prompt` del notebook de envio del autor, y la salida esperada es un objeto JSON con las claves `answer` y `chunk_id`. Los datos de entrenamiento derivan de JSQuAD (CC BY-SA 4.0), JEMHopQA (CC BY-SA 4.0), JaQuAD (CC BY-SA 3.0) y auto-wiki-qa (CC BY-SA 4.0), y los chunks distribuidos provienen de Wikipedia japonesa (CC BY-SA 4.0). El autor declara que no se usaron los ficheros de preguntas del concurso.

## Capacidades

- Extraccion de respuestas a partir de contexto recuperado en japones, devolviendo la respuesta y el chunk_id de evidencia en formato JSON.
- Razonamiento de dos saltos (multi-hop) sobre documentos, segun los datos de entrenamiento empleados.
- Identificacion de la fuente (grounding) dentro de un conjunto de chunks, con recompensa explicita por acertar el chunk_id.
- Manejo de documentos distractores y negativos del mismo articulo, introducidos en las variantes r11 y r8.
- Generacion de texto y conversacion basica heredadas del modelo base Qwen3.5-0.8B.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo thinking en la informacion disponible.
- Capacidad multilingue limitada: el modelo esta declarado unicamente para japones.

## Casos de uso

- Pipeline RAG sobre Wikipedia japonesa: el modelo recibe la pregunta y los chunks recuperados y devuelve la respuesta junto con el chunk_id que la respalda, lo que permite trazabilidad de la fuente en cada respuesta.
- Sistemas de preguntas y respuestas con evidencia: al exigir un chunk_id, encaja en flujos donde el usuario necesita verificar de que fragmento procede la respuesta.
- Preguntas de dos saltos: los datos de entrenamiento incluyen preguntas multi-hop, por lo que puede resolver consultas que requieren combinar informacion de varios fragmentos.
- Filtrado y validacion de recuperacion: si el modelo no encuentra evidencia suficiente en los chunks, el formato de salida permite detectar respuestas sin soporte y descartarlas o reconsultar el indice.
- Despliegue economico en produccion: con menos de 900 millones de parametros, puede servirse en una sola GPU consumer o incluso en CPU con cuantizacion, abaratando el coste por consulta en volumen alto.
- Prototipado de asistentes documentales en japones: sirve como lector de referencia en entornos de investigacion o demos donde el presupuesto de computo es limitado.
- Evaluacion comparativa de tecnicas de RL para RAG: el checkpoint documenta una cadena de ajustes (LoRA, model soup, GRPO) que puede reproducirse como linea base en experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica unos 3-4 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5-0,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna con 4 GB o mas de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en A100/H100 sobradamente, aunque no son necesarias.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta con 4 GB o mas; en CPU tambien es viable con llama.cpp u Ollama.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (el modelo base es Qwen3.5, con soporte habitual en estos frameworks).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-s20 | 873 M | no disponible | ja | Apache-2.0 | Lector RAG especializado con salida JSON y chunk_id |
| Qwen/Qwen3.5-0.8B (base) | ~800 M (no confirmado) | no disponible | multilingue | Apache-2.0 | Modelo generalista sin especializacion en RAG japones |
| Qwen3.5-0.8B-JRAG-Reader-s3r8 (soup previo) | 873 M | no disponible | ja | Apache-2.0 | Punto de partida del rl6-s20, sin el paso de GRPO |

La comparacion con alternativas de la misma categoria (lectores RAG en japones de tamano similar) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para el formato `answer_prompt` del autor y devuelve JSON con `answer` y `chunk_id`; fuera de ese formato su comportamiento no esta garantizado.
- Idioma: declarado unicamente para japones; el rendimiento en castellano u otros idiomas no esta documentado y probablemente sea deficiente.
- Riesgo de alucinacion: al ser un modelo de 873 M, puede generar respuestas plausibles no sustentadas en el contexto; el chunk_id ayuda a detectarlo, pero no lo elimina.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenarse sobre Wikipedia japonesa y datasets academicos, puede heredar los sesgos de esas fuentes.
- Datos de entrenamiento con licencias CC BY-SA: aunque los pesos se distribuyen como Apache-2.0, los datasets de origen imponen atribucion y compartir igual; conviene revisar la compatibilidad si se redistribuye el modelo o se usa comercialmente.
- Sin datos de benchmarks: no hay evidencia publicada de su rendimiento frente a alternativas, por lo que la calidad real en produccion debe validarse con un conjunto propio.
- Longitud de contexto no documentada: no se puede garantizar el manejo de contextos largos sin verificacion previa.
- Autor y mantenimiento: publicado por un usuario individual (ryusuke8318) sin soporte corporativo; el modelo se actualizo por ultima vez el 2 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s20
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
