# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-w11a50

## Resumen

Qwen3.5-0.8B-JRAG-Reader-w11a50 es un modelo de lectura extractiva para tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés. Lo desarrolla el usuario ryusuke8318 como un fine-tuning del modelo base Qwen/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 873 millones de parámetros. El modelo resuelve un problema muy concreto: dado un prompt con una pregunta y un conjunto de chunks de contexto recuperados, devolver un JSON con la respuesta y el identificador del chunk que la contiene.

La relevancia del modelo es acotada y específica: no es un modelo de propósito general, sino un componente de "reader" dentro de un pipeline RAG japonés, probablemente orientado a una competición o evaluación de JRAG (Japanese RAG). Su interés técnico reside en el método de construcción: los pesos finales son una interpolación lineal elemento a elemento (WiSE-FT) al 50 % de dos fine-tunings LoRA distintos (denominados r6 y r11) sobre el mismo modelo base, sin entrenamiento adicional tras la interpolación.

Al ser un modelo de 0,8B parámetros con licencia Apache-2.0 y pesos en safetensors, es ligero y desplegable en hardware modesto, pero su alcance está limitado al idioma japonés y a la tarea de lectura extractiva con formato de salida JSON fijo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), fine-tuning LoRA con pesos interpolados |
| Parámetros totales | 873.438.784 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamaño del repositorio | 1,8 GB |
| Descargas | 263 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 con unos 873 millones de parámetros. Sobre ese base se realizaron dos fine-tunings independientes con LoRA, cuyos pesos se integraron en el modelo base y después se combinaron mediante interpolación lineal elemento a elemento al 50 % (WiSE-FT). No hubo entrenamiento adicional tras esa interpolación, según indica el autor.

Los datos de entrenamiento de la variante r6 combinan JSQuAD train y JEMHopQA train, más 7.048 preguntas de dos etapas construidas de forma mecánica a partir de las preguntas de JSQuAD, JaQuAD y auto-wiki-qa encadenadas con el nombre del artículo. La variante r11 añade al conjunto de r6 otras 3.090 preguntas de dos etapas en serie, con un chunk distinto del mismo artículo como negativo. El autor declara que ninguno de los dos conjuntos incluye las preguntas ni los chunks de evidencia de su conjunto de evaluación propio, y que no se usó el fichero de preguntas de la competición. La entrada replica el formato `answer_prompt` del notebook de entrega y la salida esperada es un JSON con las claves `answer` y `chunk_id`.

## Capacidades

- Lectura extractiva sobre contexto recuperado: dada una pregunta y chunks de Wikipedia japonesa, localiza la respuesta y el chunk que la contiene.
- Salida estructurada en JSON con el formato `{"answer", "chunk_id"}`.
- Comprensión de preguntas de dos etapas (preguntas encadenadas que requieren combinar información).
- Manejo de preguntas con contexto negativo (chunks del mismo artículo que no contienen la respuesta).
- Generación de texto y conversación básica heredadas del modelo base Qwen3.5-0.8B.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles como capacidad declarada; el modelo está especializado en lectura de un solo paso con contexto dado.
- Capacidades multilingües: limitadas al japonés según la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reader en pipelines RAG sobre Wikipedia japonesa: el modelo recibe la pregunta del usuario y los chunks recuperados por un retriever y devuelve la respuesta junto con el identificador del chunk de evidencia, lo que permite citar la fuente y auditar la respuesta.
- Evaluación de sistemas de recuperación: al devolver el `chunk_id`, se puede medir si el retriever ha colocado la evidencia en el contexto y separar errores de recuperación de errores de generación.
- Preguntas encadenadas de dos etapas: el fine-tuning con preguntas de dos pasos (7.048 en r6 y 3.090 adicionales en r11) lo hace adecuado para consultas que requieren localizar un artículo intermedio y después responder sobre otro.
- Asistente de documentación interna en japonés: desplegado sobre un corpus de documentos en japonés con un retriever propio, puede devolver respuestas con referencia al fragmento exacto.
- Filtrado de contexto irrelevante: el entrenamiento con negativos del mismo artículo le permite descartar chunks que mencionan la entidad pero no contienen la respuesta.
- Prototipado local en hardware de consumo: con 873 millones de parámetros y pesos safetensors de 1,8 GB, cabe en GPUs de consumo para pruebas de pipelines RAG sin coste de API.
- Generación de conjuntos de evaluación sintéticos: su formato de salida JSON fijo facilita la comparación automática contra respuestas de referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 3 y 4 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 1 GB para pesos; en 4 bits, en torno a 0,5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM para fp16, como RTX 3060, RTX 4060, RTX 4090; A100 o H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPUs con 6 GB o más en fp16, y en GPUs integradas o CPU con cuantización.
- Opciones de despliegue: transformers con safetensors; vLLM, TGI, llama.cpp u Ollama requerirían conversión previa a los formatos correspondientes, que el autor no proporciona.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-w11a50 | 873 M | no disponible | ja | Apache-2.0 | Reader RAG japonés (fine-tuning) |
| Qwen/Qwen3.5-0.8B (base) | ~873 M | no disponible | multilingüe | Apache-2.0 | Modelo de propósito general |
| Otros readers RAG japoneses de tamaño similar | no disponible | no disponible | ja | no disponible | no disponible |

La comparación directa con alternativas específicas de reader RAG en japonés no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en el formato de salida JSON y en la tarea de lectura con `chunk_id`, a costa de perder generalidad.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para un formato de prompt concreto (`answer_prompt`) y una salida JSON fija; usarlo fuera de ese formato puede degradar mucho el rendimiento.
- Idioma: solo japonés declarado; el rendimiento en otros idiomas no está garantizado ni documentado.
- Longitud de contexto no documentada: no se especifica la ventana máxima, lo que es crítico en RAG donde el contexto recuperado puede ser largo.
- Riesgo de alucinación: aunque devuelve un `chunk_id`, el modelo podría generar una respuesta no presente en el chunk citado; conviene validar la respuesta contra el texto del chunk en producción.
- Interpolación de pesos sin validación publicada: el método WiSE-FT al 50 % no viene acompañado de métricas que confirmen que la mezcla supera a cada componente por separado.
- Sin cuantizaciones oficiales: no hay GGUF ni versiones cuantizadas publicadas, lo que limita el despliegue en llama.cpp u Ollama sin trabajo adicional.
- Datos de entrenamiento con licencias CC BY-SA: JSQuAD, JEMHopQA, JaQuAD y auto-wiki-qa son CC BY-SA 4.0 o 3.0; aunque los pesos se distribuyen como Apache-2.0, la procedencia de los datos puede imponer obligaciones de atribución y compartir-igual en determinados usos.
- Modelo con pocas descargas (263) y sin likes: no hay validación comunitaria ni informes independientes de calidad.
- Sin información sobre sesgos: no se documentan sesgos conocidos más allá de los heredados del modelo base y de la Wikipedia japonesa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-w11a50
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
