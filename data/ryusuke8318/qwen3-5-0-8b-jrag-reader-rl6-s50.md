# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s50

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s50 es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318, orientado especificamente a tareas de lectura dentro de pipelines de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones. El modelo no es un asistente generalista: esta entrenado para recibir un contexto documental y devolver una respuesta junto con el identificador del fragmento (chunk_id) que la sustenta, en formato JSON.

La variante rl6-s50 parte de un modelo previo denominado Reader-s3r8, que a su vez es un model soup resultante de promediar los pesos de tres ajustes LoRA independientes (r6, r11 y r8). Sobre esa base se aplico un entrenamiento de refuerzo con GRPO durante 50 pasos, con una recompensa compuesta al 50 por ciento por coincidencia exacta de la respuesta y al 50 por ciento por coincidencia del chunk_id de evidencia.

Con 873 millones de parametros y una licencia Apache 2.0, el modelo es relevante para quienes necesitan un componente de lectura ligero, desplegable en hardware modesto, especializado en extraccion de respuestas con trazabilidad de la fuente en corpus japoneses. Su ambito es acotado y su utilidad practica depende de integrarlo en un sistema RAG completo con un recuperador previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajuste fino con LoRA y entrenamiento por RL (GRPO) |
| Parametros totales | 873.438.784 |
| Parametros activos | no aplicable (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 873 millones de parametros. El ajuste se realizo mediante LoRA sobre el modelo base, con posterior fusion de los adaptadores en los pesos. La variante s3r8, punto de partida de este modelo, es un model soup: los pesos de tres modelos entrenados de forma independiente (r6, r11 y r8) se promediaron elemento a elemento con pesos de un tercio cada uno, sin entrenamiento adicional en ese paso.

Los datos de entrenamiento combinan JSQuAD (split de train), JEMHopQA (train) y, a partir de la variante r6, JaQuAD (train) y auto-wiki-qa como componente para construir preguntas de dos etapas. Se generaron 7.048 ejemplos de preguntas encadenadas uniendo preguntas de esos conjuntos con el titulo del articulo, y se anadieron conjuntos adicionales con preguntas en serie y distractores (3.090 ejemplos en r11; variante con documentos confusos en r8). La entrada sigue el formato `answer_prompt` del notebook de envio y la salida esperada es un JSON con las claves `answer` y `chunk_id`. Sobre esta base, rl6-s50 aplica GRPO durante 50 pasos con recompensa = 0,5 × coincidencia exacta de respuesta + 0,5 × coincidencia de chunk_id de evidencia, usando LoRA. No se emplearon los ficheros de preguntas de competicion en el entrenamiento.

## Capacidades

- Extraccion de respuestas extractivas a partir de un contexto documental en japones, devolviendo la respuesta y el identificador del fragmento de evidencia en formato JSON.
- Razonamiento de dos etapas: el modelo esta entrenado con preguntas encadenadas que requieren localizar informacion intermedia antes de responder.
- Discriminacion entre fragmentos plausibles: las variantes r11 y r8 incorporan negativos y documentos confusos para forzar la seleccion del chunk correcto.
- Generacion de texto y conversacion basica, heredadas del modelo base Qwen3.5-0.8B.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso fuera del esquema de lectura RAG.
- Capacidades multilingues limitadas al japones segun la model card.
- No se documentan modos especiales (thinking, vision, audio).

## Casos de uso

- Lectura en pipelines RAG sobre Wikipedia japonesa: el modelo recibe los fragmentos recuperados y devuelve la respuesta junto al chunk_id de soporte, lo que permite citar la fuente y auditar la respuesta en un sistema de busqueda documental.
- Preguntas encadenadas de dos etapas: adecuado para consultas que exigen resolver primero una entidad intermedia (por ejemplo, identificar un articulo y luego extraer un dato de el), gracias al entrenamiento con preguntas compuestas de JSQuAD y auto-wiki-qa.
- Verificacion de atribucion: al emitir el chunk_id, permite comprobar automaticamente si la respuesta esta respaldada por el contexto recuperado, util en flujos de control de calidad de respuestas.
- Extraccion de datos estructurados de documentacion corporativa en japones: con un recuperador propio, el modelo puede localizar el pasaje exacto que contiene un dato y devolverlo en JSON para su posterior procesado.
- Despliegue en entornos con recursos limitados: con menos de mil millones de parametros, cabe en GPU de consumo y puede ejecutarse en local para prototipos de asistentes documentales sin depender de APIs externas.
- Evaluacion de recuperadores: al devolver el chunk_id seleccionado, sirve como componente de medida para comparar la calidad de distintos recuperadores sobre el mismo corpus.
- Filtrado de contextos irrelevantes: los negativos y distractores del entrenamiento permiten usar el modelo para descartar fragmentos que no contienen la evidencia solicitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas cuantitativas de evaluacion, ni comparaciones con otros modelos en MMLU, HumanEval, GSM8K ni en tareas de lectura RAG.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 2,5 y 4 GB segun longitud de contexto y tamano de lote.
- En cuantizacion de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: cualquier GPU consumer moderna con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070, RTX 4090); tambien cabe en GPUs de datacenter como A100 o H100, aunque resultan sobredimensionadas para este tamano.
- Cabe en GPU de consumo y en CPU con llama.cpp u Ollama si se generan pesos GGUF, aunque no se distribuyen en el repositorio.
- Opciones de despliegue: transformers con safetensors, vLLM o TGI para servicio, llama.cpp u Ollama previa conversion a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-s50 | 873 M | no disponible | japones | Apache 2.0 | Lectura RAG con chunk_id |
| Qwen/Qwen3.5-0.8B (base) | 873 M | no disponible | multilingue | Apache 2.0 | Generacion generalista |
| Otros lectores RAG japoneses de la misma familia (s3r8, r6, r11, r8) | ~873 M | no disponible | japones | Apache 2.0 | Lectura RAG extractiva |

La comparacion con alternativas de otros autores no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia principal es la especializacion en extraccion de respuestas con evidencia y el entrenamiento con RL sobre recompensa de coincidencia exacta.

## Limitaciones y advertencias

- Ambito restringido al japones: la model card declara unicamente el idioma ja; su rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- Dependencia del recuperador: el modelo asume que el contexto contiene la evidencia; si el recuperador no aporta el fragmento correcto, la respuesta y el chunk_id seran incorrectos.
- Riesgo de alucinacion: aunque el entrenamiento premia la coincidencia con la evidencia, no se documentan mecanismos de abstenccion ni umbrales de confianza.
- Formato de salida rigido: espera el formato `answer_prompt` del notebook de envio y devuelve JSON con `answer` y `chunk_id`; desviarse del formato puede degradar los resultados.
- Entrenamiento con recompensa de coincidencia exacta: puede favorecer respuestas literales y penalizar parafrasis correctas.
- Procedencia de datos: los conjuntos de entrenamiento (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa) tienen licencias CC BY-SA, lo que conviene revisar si se redistribuyen derivados.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que se recomienda evaluacion propia antes de produccion.
- Modelo de nicho con pocas descargas (371) y sin likes: no hay validacion comunitaria amplia.
- No se documentan limitaciones especificas de sesgo; al entrenarse sobre Wikipedia en japones, puede heredar los sesgos de esa fuente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
