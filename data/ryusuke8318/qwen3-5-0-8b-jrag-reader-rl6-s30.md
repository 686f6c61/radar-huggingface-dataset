# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s30

## Resumen

Qwen3.5-0.8B-JRAG-Reader-rl6-s30 es un ajuste fino especializado del modelo base Qwen3.5-0.8B, desarrollado por el usuario ryusuke8318. No se trata de un modelo de propósito general, sino de un "lector" (reader) diseñado específicamente para tareas de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés. El modelo recibe un contexto de recuperación y debe devolver un JSON con la respuesta y el identificador del fragmento (chunk_id) que la respalda.

El modelo parte de una fusión de pesos (model soup) de tres ajustes previos denominados r6, r11 y r8, todos ellos entrenados con LoRA sobre Qwen3.5-0.8B y posteriormente fusionados. Sobre esa base se aplicó una etapa de aprendizaje por refuerzo con GRPO durante 30 pasos (de ahí el sufijo rl6-s30), usando una recompensa compuesta que combina la coincidencia exacta de la respuesta y la coincidencia del chunk_id de evidencia.

Con 873 millones de parámetros y licencia Apache 2.0, es un modelo muy ligero orientado a entornos donde el coste de inferencia y la latencia importan, y donde la tarea está acotada a la extracción de respuestas con cita de evidencia en japonés. Su relevancia radica en la especialización: en lugar de competir en capacidades generales, optimiza una subtarea concreta del pipeline RAG.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5), ajuste LoRA fusionado |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-0.8B |
| Tamano del repositorio | 1.8 GB |
| Pipeline | text-generation |
| Etiquetas | conversational, text-generation |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 873 millones de parámetros. El autor aplicó ajuste fino con LoRA y fusionó los pesos resultantes en el modelo base. La versión s3r8 es una media elemento a elemento (model soup) de tres ajustes previos: r6, r11 y r8, sin entrenamiento adicional en esa etapa de fusión.

Los datos de entrenamiento provienen de JSQuAD (JGLUE) y JEMHopQA en su split de train, y a partir de r6 se añadieron JaQuAD y auto-wiki-qa. El autor generó preguntas de dos etapas concatenando preguntas de esos conjuntos con nombres de artículos, produciendo 7.048 ejemplos en r6, a los que r11 y r8 añadieron variantes con negativos del mismo artículo y distractores. Sobre la base s3r8 se aplicó una etapa de RL con GRPO (LoRA, 30 pasos) con recompensa compuesta: 0,5 × coincidencia exacta de respuesta + 0,5 × coincidencia del chunk_id de evidencia. El formato de salida es un JSON con las claves `answer` y `chunk_id`, y la entrada sigue el formato `answer_prompt` del notebook de entrega.

## Capacidades

- Extracción de respuestas con cita de evidencia: devuelve un JSON con la respuesta y el identificador del fragmento que la respalda.
- Comprensión de contexto de recuperación en japonés sobre artículos de Wikipedia.
- Manejo de preguntas de dos etapas (preguntas encadenadas o de varios saltos) gracias a los datos sintéticos de entrenamiento.
- Discriminación entre fragmentos relevantes y distractores del mismo artículo.
- Generación de texto conversacional básica heredada del modelo base.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta modo de razonamiento explícito ni capacidades multimodales.
- Cobertura multilingüe limitada: la model card declara únicamente japonés.

## Casos de uso

- Pipeline RAG sobre Wikipedia japonesa: el modelo actúa como lector final tras la recuperación, devolviendo la respuesta y el chunk_id que la sustenta, lo que permite citar la fuente de forma verificable.
- Sistemas de pregunta-respuesta con trazabilidad: al exigir el identificador del fragmento, facilita auditorías y reduce respuestas sin respaldo documental.
- Preguntas de varios saltos: los datos de entrenamiento incluyen preguntas de dos etapas, adecuadas para consultas que requieren combinar información de varios pasajes.
- Asistentes de documentación interna en japonés: puede integrarse en bases de conocimiento corporativas con formato de fragmentos similar al de Wikipedia.
- Filtrado y validación de recuperación: la coincidencia del chunk_id permite evaluar indirectamente la calidad del recuperador y detectar pasajes mal ordenados.
- Despliegue en entornos con recursos limitados: con menos de mil millones de parámetros, es viable en una sola GPU de consumo para servicios de baja latencia.
- Prototipado rápido de pipelines RAG: su licencia Apache 2.0 y su tamano permiten iterar sin costes elevados de infraestructura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas del conjunto de evaluación propio del autor.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB.
- En cuantización de 8 bits, el peso ronda los 0,9 GB; en 4 bits, unos 0,5 GB, aunque el autor no documenta cuantizaciones publicadas.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090 y similares con 8 GB o más.
- GPU de datacenter como A100 o H100 no son necesarias para un modelo de este tamano, salvo para servir muchas peticiones concurrentes.
- Opciones de despliegue: transformers, vLLM, llama.cpp u Ollama si se generan pesos GGUF (no publicados en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-rl6-s30 | 873 M | no disponible | ja | Apache 2.0 | Lector RAG especializado con salida JSON y cita de chunk |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | no disponible | multilingue | Apache 2.0 | Modelo generalista sin especialización en RAG japonés |
| Modelos RAG japoneses de mayor tamano | no disponible | no disponible | ja | variable | No se dispone de datos comparativos en la información proporcionada |

La comparación cuantitativa de rendimiento con alternativas no está disponible, ya que el autor no publica métricas de evaluación comparables.

## Limitaciones y advertencias

- Especialización estrecha: está entrenado para el formato `answer_prompt` y la salida JSON con `answer` y `chunk_id`; fuera de ese esquema su rendimiento puede degradarse.
- Idioma limitado al japonés según la model card; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación en la respuesta aunque se devuelva un chunk_id: la coincidencia del identificador no garantiza que el contenido citado respalde realmente la afirmación.
- Sesgos heredados del modelo base Qwen3.5-0.8B y de los corpus de entrenamiento (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa), con posible sobrerrepresentación de temáticas de Wikipedia.
- Los datos de entrenamiento derivan de conjuntos con licencias CC BY-SA (3.0 y 4.0); aunque el modelo se distribuye como Apache 2.0, conviene revisar las obligaciones de atribución de las fuentes.
- El proceso de model soup y el RL con solo 30 pasos pueden producir un ajuste limitado; no hay métricas publicadas que confirmen la mejora frente a la base.
- No se documentan la longitud de contexto soportada ni las cuantizaciones disponibles, lo que complica planificar el despliegue.
- El repositorio tiene pocas descargas (361) y ningún "like", por lo que la validación por parte de la comunidad es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-rl6-s30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
