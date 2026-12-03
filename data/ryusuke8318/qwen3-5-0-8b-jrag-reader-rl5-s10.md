# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s10

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl5-s10 es un ajuste fino especializado del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318. Se trata de un "reader" (lector) para tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés: recibe una pregunta junto con un conjunto de fragmentos (chunks) recuperados y debe devolver un JSON con la respuesta y el identificador del fragmento que la respalda. El modelo resuelve el problema de extracción de respuestas fundamentadas (grounded QA) en un dominio acotado y con salida estructurada.

La relevancia de esta ficha es doble: por un lado, documenta un caso de ajuste fino de un modelo muy pequeño (873 millones de parámetros) para una tarea concreta de RAG en japonés; por otro, ilustra una técnica de entrenamiento por refuerzo (GRPO) con recompensa compuesta aplicada sobre un model soup previo. El contexto de desarrollo es un ejercicio o competición de RAG en japonés, y el modelo se distribuye con licencia Apache-2.0.

El modelo parte de un "model soup" (s3r8) que promedia los pesos de tres ajustes LoRA previos (r6, r11, r8), y sobre esa base se aplica un entrenamiento adicional de 10 pasos con GRPO y LoRA. El resultado es un modelo de 0,8B parámetros, con salida JSON de dos campos, especializado exclusivamente en japonés y en la tarea de lectura extractiva con atribución de fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino con LoRA sobre el modelo base |
| Parametros totales | 873.438.784 (0,87B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | text-generation |
| Descargas | 326 |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5. El proceso de entrenamiento tiene dos fases documentadas. La primera es la construcción del punto de partida s3r8: un model soup que promedia, elemento a elemento con peso 1/3, los pesos de tres ajustes LoRA integrados (r6, r11 y r8). Cada uno de esos tres modelos se entrenó con LoRA sobre el mismo modelo base, con datos ligeramente distintos. r6 usó JSQuAD train y JEMHopQA train, más 7.048 preguntas de dos saltos construidas mecánicamente a partir de las preguntas de JSQuAD, JaQuAD y auto-wiki-qa enlazadas por el título del artículo. r11 añadió a los datos de r6 3.090 preguntas de dos saltos en serie con negativos del mismo artículo. r8 añadió a los datos de r6 preguntas de dos saltos con material de distracción.

La segunda fase, que da nombre a este modelo (rl5-s10), aplica entrenamiento por refuerzo con GRPO sobre el model soup s3r8, mediante LoRA y durante 10 pasos. La función de recompensa es compuesta: 0,5 × coincidencia exacta de la respuesta + 0,5 × coincidencia del chunk_id de la evidencia. No se documentan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa, etc.). El formato de entrada es el mismo `answer_prompt` del notebook de entrega, y la salida es un JSON con los campos `answer` y `chunk_id`.

## Capacidades

- Generación de texto conversacional y extractivo en japonés.
- Respuesta a preguntas de lectura (reading comprehension) sobre fragmentos recuperados.
- Salida estructurada en JSON con dos campos: `answer` (respuesta) y `chunk_id` (identificador del fragmento que respalda la respuesta).
- Atribución de evidencia: selecciona el fragmento concreto del contexto que fundamenta la respuesta.
- Manejo de preguntas de dos saltos (multi-hop) y de material de distracción, según los datos de entrenamiento.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso autónomo más allá de la tarea de lectura.
- No se documentan capacidades de visión ni audio.
- Capacidad multilingüe limitada al japonés según la model card.

## Casos de uso

- Atención al cliente sobre base documental en japonés: el modelo recibe la pregunta del usuario y los fragmentos recuperados por el retriever, y devuelve la respuesta junto con el chunk_id de origen, lo que permite citar la fuente exacta en la interfaz.
- Búsqueda con respuesta fundamentada (grounded QA) en enciclopedias internas: integrado en un pipeline RAG sobre Wikipedia o documentación corporativa en japonés, el modelo extrae la respuesta y la atribuye a un fragmento concreto, reduciendo el riesgo de respuestas sin respaldo.
- Verificación de citas en sistemas de compliance: al devolver el chunk_id, un sistema posterior puede validar que la respuesta procede de un documento autorizado y auditar la trazabilidad.
- Preguntas de dos saltos en bases de conocimiento: el ajuste con datos multi-hop permite resolver preguntas que requieren combinar información de varios fragmentos, útil en asistentes sobre documentación técnica.
- Filtrado y reordenación de resultados de recuperación: el chunk_id de salida puede usarse como señal para validar o descartar recuperaciones del retriever en un pipeline de reranking.
- Prototipado rápido en local: con menos de 1B parámetros y pesos safetensors de 1,8 GB, el modelo puede ejecutarse en hardware modesto para experimentar con pipelines RAG en japonés antes de escalar a modelos mayores.
- Evaluación de pipelines RAG: sirve como "lector" de referencia en experimentos controlados donde se quiere aislar el rendimiento de la etapa de lectura del de la etapa de recuperación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas de exactitud sobre conjuntos de evaluación públicos; solo describe la función de recompensa del entrenamiento GRPO (0,5 × coincidencia exacta de respuesta + 0,5 × coincidencia de chunk_id) sin reportar valores alcanzados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8-2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: en torno a 1 GB para pesos; en 4 bits, en torno a 0,5-0,7 GB.
- GPU recomendadas: cualquier GPU consumer con 6-8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente; en entornos de servidor, A100 o H100 no son necesarias para este tamaño, aunque pueden usarse para alto throughput.
- Cabe en GPU consumer: sí, con holgura, incluso en tarjetas de gama media.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con safetensors. No se documentan pesos GGUF en el repositorio.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl5-s10 | 0,87B | no disponible | ja | Apache-2.0 | Ajuste RAG especializado, salida JSON |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | multilingüe | Apache-2.0 | Modelo generalista sin ajuste RAG |
| Qwen3.5-0.8B-JRAG-Reader-s3r8 (punto de partida) | 0,87B | no disponible | ja | Apache-2.0 | Model soup previo al RL; no distribuido necesariamente como repo independiente |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de estos modelos entre sí. La comparación se limita a parámetros, licencia y propósito.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado exclusivamente para la tarea de lectura RAG con salida JSON de dos campos; su uso como modelo conversacional general no está validado.
- Idioma: solo japonés según la model card; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de alucinación: aunque la recompensa incluye la coincidencia de chunk_id, el modelo puede generar respuestas no respaldadas por el contexto o atribuir la evidencia a un fragmento incorrecto.
- Contexto: la longitud máxima de contexto no está documentada, lo que impide garantizar el comportamiento con contextos largos.
- Entrenamiento muy corto con RL: solo 10 pasos de GRPO, lo que puede limitar la magnitud de la mejora y hacer el resultado sensible a la semilla y a la configuración.
- Datos de entrenamiento con licencias CC BY-SA: los conjuntos de datos de origen (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa) tienen licencias CC BY-SA 3.0/4.0, lo que puede imponer obligaciones de atribución y compartir-al-igual sobre obras derivadas, aunque los pesos se distribuyan como Apache-2.0.
- Procedencia de los datos: parte de los datos se construyeron mecánicamente (preguntas de dos saltos), sin revisión manual, lo que puede introducir ruido en el entrenamiento.
- Sin datos de benchmarks públicos: no es posible evaluar su calidad frente a alternativas sin ejecutar evaluaciones propias.
- Repositorio con pocas descargas (326) y ningún like: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s10
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
