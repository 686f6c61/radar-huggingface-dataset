# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s50

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl5-s50 es un ajuste fino de tipo LoRA del modelo base Qwen/Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318. El modelo está especializado en tareas de lectura dentro de pipelines de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés: recibe una pregunta y un conjunto de fragmentos (chunks) recuperados, y devuelve un JSON con la respuesta y el identificador del chunk que la respalda. No es un modelo de propósito general, sino un componente de "lector" (reader) dentro de una arquitectura RAG de dos etapas (retrieval + reading).

El modelo parte de un checkpoint intermedio denominado s3r8, que a su vez es un model soup: la media elemento a elemento de tres ajustes LoRA previos (r6, r11, r8) entrenados sobre Qwen3.5-0.8B. Sobre esa base se aplicó un entrenamiento de refuerzo con GRPO durante 50 pasos, con una recompensa compuesta al 50 % por coincidencia exacta de la respuesta y al 50 % por coincidencia del chunk_id de evidencia. El resultado es un modelo de 873 millones de parámetros con licencia Apache-2.0 y pesos en safetensors.

La relevancia de este modelo es acotada pero clara: demuestra cómo un modelo pequeño (sub-1B) puede especializarse mediante RL con recompensas verificables en una tarea concreta de extracción de respuestas y atribución de fuentes, un patrón cada vez más común para construir componentes RAG ligeros y desplegables en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste fino con LoRA + GRPO |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1,8 GB |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Pipeline | text-generation |
| Fecha de creacion | 2026-11-24 |
| Ultima actualizacion | 2026-12-02 |
| Descargas | 379 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-0.8B (transformer decoder-only). Sobre esa base se aplicaron sucesivos ajustes LoRA que después se integraron en los pesos. El checkpoint de partida, s3r8, es un model soup: la media aritmética, elemento a elemento, de los pesos de tres modelos previos (r6, r11 y r8), cada uno entrenado con LoRA sobre Qwen3.5-0.8B y luego fusionado. El model soup no añade entrenamiento adicional; combina los pesos ya entrenados.

Los datos de entrenamiento de esos tres modelos provienen de JSQuAD (JGLUE), JEMHopQA, JaQuAD y auto-wiki-qa, todos con licencias CC BY-SA (3.0 o 4.0). r6 se entrenó con JSQuAD train y JEMHopQA train más 7.048 preguntas de dos etapas construidas mecánicamente uniendo preguntas de JSQuAD, JaQuAD y auto-wiki-qa con nombres de artículos. r11 añadió 3.090 preguntas de dos etapas en serie con negativos del mismo artículo, y r8 añadió preguntas de dos etapas con material confuso. Ninguno de los conjuntos incluye las preguntas ni los chunks de evidencia del conjunto de evaluación propio, y no se usaron los ficheros de preguntas de la competición.

Sobre s3r8 se aplicó un entrenamiento de refuerzo con GRPO durante 50 pasos, usando LoRA. La función de recompensa combina dos componentes a partes iguales: 0,5 × coincidencia exacta de la respuesta y 0,5 × coincidencia del chunk_id de evidencia. El formato de entrada es el mismo `answer_prompt` del notebook de entrega, y la salida es un JSON con las claves `answer` y `chunk_id`. No se documentan innovaciones arquitectónicas adicionales (atención lineal, decodificación especulativa, etc.).

## Capacidades

- Extracción de respuestas en japonés a partir de contexto recuperado: dado un prompt con pregunta y chunks, devuelve la respuesta y el chunk_id que la sustenta.
- Salida estructurada en JSON con las claves `answer` y `chunk_id`.
- Atribución de evidencia: identifica el fragmento concreto del contexto que respalda la respuesta.
- Manejo de preguntas de dos etapas (preguntas en serie que requieren encadenar información de varios fragmentos), capacidad reforzada en los datos de entrenamiento.
- Robustez ante material confuso o negativos del mismo artículo, según la composición de los datos de r8 y r11.
- Generación de texto conversacional (pipeline text-generation, tag conversational), aunque su uso previsto es la tarea de lectura RAG.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Lectura en pipelines RAG sobre Wikipedia en japonés: el modelo recibe la pregunta del usuario y los chunks recuperados por un retriever y devuelve la respuesta junto con el chunk_id de evidencia, lo que permite citar la fuente en la interfaz.
- Sistemas de pregunta-respuesta con atribución verificable: al devolver el chunk_id, se puede construir una capa de verificación que muestre al usuario el fragmento exacto que respalda cada respuesta, reduciendo el riesgo de respuestas sin fundamento.
- Preguntas de dos etapas o multi-salto: para consultas que requieren combinar información de varios fragmentos (por ejemplo, identificar una entidad y luego un atributo de esa entidad), el modelo fue entrenado específicamente con datos de este tipo.
- Desambiguación con material confuso: en dominios donde varios chunks del mismo artículo compiten por ser la evidencia correcta, el entrenamiento con negativos del mismo artículo ayuda a seleccionar el fragmento adecuado.
- Componente de bajo coste en producción: con 873 millones de parámetros y pesos en safetensors de 1,8 GB, puede desplegarse en infraestructura modesta como lector especializado, reservando modelos mayores para otras etapas del pipeline.
- Evaluación y experimentación en investigación RAG: sirve como referencia para estudiar el efecto del RL con recompensas verificables (coincidencia de respuesta y de evidencia) en modelos sub-1B.
- Procesamiento por lotes de corpus japonés: al ser una tarea de extracción con salida JSON acotada, se presta a ejecución batch sobre grandes conjuntos de pares pregunta-contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 873 millones de parámetros en safetensors (fp16/bf16), los pesos ocupan aproximadamente 1,7-1,8 GB; en fp32, unos 3,5 GB.
- GPU recomendadas: no documentadas por el autor. Por tamaño, el modelo cabe en GPUs de consumo como RTX 3060, RTX 4060, RTX 4070 o superiores; también en A100, H100 y L4 para despliegue por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en precisión reducida, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: no documentadas. Al publicarse solo en safetensors, el despliegue requeriría frameworks que carguen pesos de Hugging Face (transformers, vLLM, TGI); no se ofrecen pesos GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl5-s50 | 873 M | no disponible | Lector RAG en japones con salida JSON y chunk_id | Apache-2.0 | Hugging Face (safetensors) |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | Proposito general, multilingue | Apache-2.0 | Hugging Face |
| Qwen3.5-0.8B-JRAG-Reader-s3r8 (checkpoint de partida) | ~0,8 B | no disponible | Lector RAG en japones (sin RL) | Apache-2.0 (heredada) | Referenciado en la model card |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo está entrenado como lector RAG en japonés; su uso fuera de ese formato de prompt y salida (JSON con `answer` y `chunk_id`) no está garantizado.
- Idioma: solo se declara soporte de japonés (ja); el rendimiento en otros idiomas no está documentado.
- Longitud de contexto: no disponible; no se puede garantizar el comportamiento con contextos largos o muchos chunks.
- Alucinación: aunque la recompensa del RL premia la coincidencia con la evidencia, el modelo puede producir respuestas o chunk_id incorrectos, especialmente ante preguntas ambiguas o contextos incompletos.
- Sesgos: no se documentan análisis de sesgo; al entrenarse sobre Wikipedia en japonés y datasets derivados, puede heredar sesgos de esas fuentes.
- Licencia: Apache-2.0 para los pesos, pero los datos de entrenamiento tienen licencias CC BY-SA (3.0 y 4.0) con obligaciones de atribución y compartición; conviene revisar el cumplimiento si se redistribuye o se usa comercialmente el modelo junto con datos derivados.
- Sin datos de benchmarks ni de requisitos de hardware publicados por el autor; las estimaciones de VRAM son cálculos a partir del tamaño de los pesos, no cifras oficiales.
- Sin garantías de mantenimiento: 0 likes y un autor individual; la fecha de actualización es reciente pero no hay historial de soporte.
- El modelo no documenta soporte de tool calling, agentes ni modo de razonamiento, por lo que no debe asumirse en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl5-s50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
