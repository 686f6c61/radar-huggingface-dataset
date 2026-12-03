# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s40

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl5-s40 es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B (Apache-2.0) desarrollado por el usuario ryusuke8318. Se trata de un modelo "lector" (reader) especializado en tareas de generacion aumentada por recuperacion (RAG) sobre Wikipedia en japones: recibe una pregunta junto con un conjunto de fragmentos (chunks) recuperados y devuelve un JSON con la respuesta y el identificador del chunk que la respalda. El modelo no esta pensado como asistente general, sino como componente de un pipeline RAG de dos etapas (pregunta compuesta -> recuperacion -> lectura).

El modelo parte de un "model soup": la media elemento a elemento de tres ajustes previos (r6, r11 y r8), todos ellos LoRA sobre Qwen3.5-0.8B y fusionados en los pesos. Sobre esa base (s3r8) se aplico un entrenamiento adicional con refuerzo (GRPO) durante 40 pasos, con una recompensa compuesta al 50 % por coincidencia exacta de la respuesta y al 50 % por coincidencia del chunk_id de evidencia. El resultado es un checkpoint de 873.438.784 parametros (aproximadamente 0,87 B) en formato safetensors, con licencia Apache-2.0 y declarado unicamente para japones.

Su relevancia es acotada pero clara: demuestra un flujo completo de especializacion de un modelo pequeno para una tarea estructurada y verificable (extraccion de respuesta + cita de evidencia), con datos derivados de JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa. No es un modelo de proposito general ni compite en benchmarks abiertos; su valor esta en el formato de salida estricto y en la senal de recompensa orientada a la fidelidad de la cita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 873.438.784 (segun safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors es convertible a GGUF/AWQ/GPTQ por herramientas externas, pero no se documenta |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 1,8 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen. Sobre esa base se aplico un ajuste LoRA que posteriormente se fusiono en los pesos. El checkpoint publicado (rl5-s40) se construye en dos fases: primero un "model soup" que promedia elemento a elemento los pesos de tres variantes previas (r6, r11 y r8), y despues un entrenamiento con aprendizaje por refuerzo mediante GRPO durante 40 pasos, tambien con LoRA.

La funcion de recompensa es explicita y verificable: 0,5 x coincidencia exacta de la respuesta + 0,5 x coincidencia del chunk_id de la evidencia. Esta combinacion penaliza tanto respuestas incorrectas como respuestas correctas con cita erronea, lo que empuja al modelo hacia la fidelidad extractiva. Los datos de partida son JSQuAD (train), JEMHopQA (train), JaQuAD (train) y auto-wiki-qa, combinados con preguntas de dos etapas construidas de forma mecanica a partir de nombres de articulos y con negativos que incluyen chunks del mismo articulo o material deliberadamente confuso. La model card indica que no se usaron las preguntas del conjunto de evaluacion propio ni el fichero de preguntas de la competicion.

El formato de entrada es el mismo `answer_prompt` del notebook de envio, y la salida esperada es un JSON con las claves `answer` y `chunk_id`. No se documentan innovaciones arquitectonicas adicionales (atencion lineal, decodificacion especulativa, modos de razonamiento) en la informacion disponible.

## Capacidades

- Extraccion de respuestas extractivas sobre contexto recuperado en japones, con salida JSON estructurada (`answer`, `chunk_id`).
- Citacion de evidencia: identifica el chunk concreto que respalda la respuesta, una capacidad reforzada explicitamente por la recompensa de GRPO.
- Manejo de preguntas de dos etapas (preguntas encadenadas construidas a partir de nombres de articulos), segun los datos de entrenamiento descritos.
- Robustez ante contexto con distractores: parte del entrenamiento incluye negativos con chunks del mismo articulo y material confuso.
- Generacion de texto conversacional segun el pipeline declarado, aunque el uso previsto es la tarea de lectura RAG.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso autonomo: no disponible (el "multi-paso" aqui se refiere a la estructura de la pregunta, no a un bucle de agente).
- Capacidades multilingues: solo japones declarado; no se documenta transferencia a otros idiomas.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Pipeline RAG sobre Wikipedia en japones: el modelo actua como etapa final de lectura, recibiendo la pregunta y los chunks recuperados y devolviendo la respuesta junto con el chunk_id de evidencia. Su formato de salida fijo simplifica el parseo en produccion.
- Sistemas de respuesta con trazabilidad: al devolver el chunk_id, permite mostrar al usuario la fuente exacta de cada respuesta, lo que es util en entornos donde se exige verificabilidad documental.
- Preguntas encadenadas o de dos saltos: el entrenamiento incluye preguntas de dos etapas construidas mecanicamente, por lo que el modelo esta expuesto a este patron y puede emplearse en pipelines que descomponen la consulta en dos recuperaciones sucesivas.
- Filtrado y validacion de recuperacion: si el modelo no encuentra evidencia en los chunks, la estructura de salida permite detectar desalineaciones entre el recuperador y la pregunta, util para monitorizar la calidad del indice.
- Asistencia documental interna en japones: busqueda sobre corpus propios en formato chunk + id, siempre que se respete el esquema de prompt del notebook de envio.
- Evaluacion comparativa de recuperadores: manteniendo fijo el lector, se pueden comparar distintas estrategias de recuperacion midiendo la tasa de acierto de respuesta y de cita de evidencia.
- Prototipado de bajo coste: con menos de mil millones de parametros, cabe en GPUs de consumo y permite iterar rapidamente sobre pipelines RAG sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas propias de exactitud o de acierto de cita sobre el conjunto de evaluacion interno.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 1,7-1,8 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits, en torno a 0,9-1 GB; en 4 bits, alrededor de 0,5-0,6 GB (estimaciones por tamano, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 con contexto moderado; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobradamente suficientes. El modelo esta claramente en el rango de GPU de consumo.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas de VRAM.
- Opciones de despliegue: transformers (formato safetensors nativo), vLLM y TGI para servicio; llama.cpp y Ollama requieren conversion previa a GGUF, que no se distribuye en el repo. Para el formato JSON de salida conviene validar la respuesta con un parser tolerante o con decodificacion restringida.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl5-s40 | 873 M | no disponible | Lector RAG japones con cita de chunk | Apache-2.0 | Hugging Face (351 descargas) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Variantes r6, r11 y r8 del mismo autor | ~0,8 B | no disponible | Lectores RAG previos al soup y al RL | Apache-2.0 (presumible, no confirmado) | No distribuidas como repos independientes en la informacion disponible |
| Modelos RAG japoneses de mayor tamano | no disponible | no disponible | Lectores/generadores RAG | variable | no disponible |

La comparacion cuantitativa con alternativas de la misma categoria no esta disponible: no hay benchmarks publicados ni modelos comparables identificados en la informacion proporcionada.

## Limitaciones y advertencias

- Alcance muy restringido: el modelo esta entrenado para una unica tarea (lectura RAG sobre Wikipedia japonesa con salida JSON) y no debe usarse como asistente general.
- Idioma: solo japones declarado; el rendimiento en castellano u otros idiomas no esta documentado y previsiblemente sera deficiente.
- Riesgo de alucinacion: aunque la recompensa penaliza respuestas sin evidencia correcta, un modelo de este tamano puede generar respuestas plausibles con chunk_id erroneo; conviene validar el chunk_id contra el conjunto recuperado antes de mostrarlo.
- Dependencia del formato de prompt: la model card indica que la entrada debe seguir el `answer_prompt` del notebook de envio; desviarse de ese formato puede degradar la salida o romper el JSON.
- Datos de entrenamiento con licencias CC BY-SA (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa y chunks derivados de Wikipedia): aunque el checkpoint se publica como Apache-2.0, la procedencia de los datos impone obligaciones de atribucion y compartir-igual sobre los derivados que conviene revisar antes de un uso comercial.
- Ausencia de benchmarks: no hay evidencia publicada de calidad frente a alternativas; la evaluacion debe hacerse sobre el propio corpus.
- Contexto maximo no documentado: no se puede planificar el tamano de los chunks ni el numero de fragmentos por consulta sin probarlo empiricamente.
- Madurez: 0 likes y 351 descargas en el momento de la consulta; es un artefacto de experimentacion, no un modelo con soporte ni mantenimiento garantizado.
- Sin cuantizaciones oficiales publicadas: el despliegue en llama.cpp u Ollama exige conversion propia y validacion posterior del formato de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s40
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
