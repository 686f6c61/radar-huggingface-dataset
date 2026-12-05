# ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r7

## Resumen

Qwen3.5-0.8B-JRAG-Reader-r7 es un ajuste fino mediante LoRA del modelo base Qwen/Qwen3.5-0.8B, publicado por el usuario ryusuke8318 en Hugging Face. Está diseñado específicamente como "lector" (reader) dentro de un pipeline de generación aumentada por recuperación (RAG) sobre Wikipedia en japonés, con capacidad para resolver cadenas de preguntas multietapa de una en una. El modelo no es un asistente generalista: es un componente especializado que recibe un contexto recuperado y devuelve una respuesta estructurada en JSON con los campos `answer` y `chunk_id`.

Con 873.438.784 parámetros reales (aproximadamente 0,87 mil millones) y un tamaño de repositorio de 1,8 GB en safetensors, se trata de un modelo compacto pensado para ejecutarse en hardware modesto. Su relevancia radica en que demuestra el patrón de especialización de modelos pequeños para tareas concretas de RAG multietapa en un idioma específico (japonés), un enfoque cada vez más común frente al uso de modelos grandes generalistas para tareas de lectura extractiva.

La licencia Apache 2.0 del modelo base y del ajuste facilita su uso comercial, aunque los datos de entrenamiento derivan de conjuntos con licencias CC BY-SA, lo que introduce consideraciones adicionales que se detallan en la sección de limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen3.5) |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (repo en safetensors bf16; cuantizaciones GGUF no publicadas por el autor) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura de Qwen3.5-0.8B, un transformer decoder-only denso de aproximadamente 0,87 mil millones de parámetros. Sobre esa base se aplicó un ajuste fino con LoRA durante 2 épocas en precisión bf16, tras lo cual los pesos del adaptador se fusionaron con los del modelo base para producir un checkpoint único en safetensors.

Los datos de entrenamiento proceden de varias fuentes: JSQuAD (JGLUE) y JEMHopQA, ambas con licencia CC BY-SA 4.0, y en la ronda r6 también JaQuAD (CC BY-SA 3.0) y auto-wiki-qa (CC BY-SA 4.0). Además, se añadieron 2.707 ejemplos sintéticos de preguntas multietapa (cadenas) construidos por reglas a partir de nombres de artículos, fechas de nacimiento y lugares de origen de los chunks distribuidos, con ejemplos de planificación, lectura, reescritura y respuesta final. Se excluyeron los ejemplos de las mismas cadenas de verificación y no se utilizó el fichero de preguntas del concurso. El formato de entrada replica los prompts `answer_prompt`, `plan_prompt` y `rewrite_prompt` del notebook de entrega (006), y la salida esperada es un JSON con `answer` y `chunk_id`.

## Capacidades

- Lectura extractiva sobre contexto recuperado en japonés: dado un contexto y una pregunta, devuelve la respuesta y el identificador del chunk de origen.
- Resolución de cadenas de preguntas multietapa: planificación, lectura, reescritura de la consulta y respuesta final, un paso por iteración.
- Salida estructurada en JSON con los campos `answer` y `chunk_id`, lo que facilita su integración en pipelines automatizados.
- Generación de texto y conversación en japonés, heredadas del modelo base Qwen3.5-0.8B.
- No se documenta soporte de tool calling ni de function calling en la información disponible.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de visión o audio.
- Capacidad multilingüe limitada: el ajuste está orientado exclusivamente al japonés.

## Casos de uso

- RAG sobre Wikipedia en japonés: el modelo actúa como lector final del pipeline, recibiendo los chunks recuperados y devolviendo la respuesta junto con el `chunk_id` que la respalda, lo que permite trazabilidad de la fuente.
- Preguntas multietapa o multihop: para consultas que requieren encadenar varias búsquedas (por ejemplo, "¿en qué ciudad nació el autor de la obra X?"), el modelo resuelve cada paso con los prompts de planificación y reescritura, manteniendo el estado entre iteraciones.
- Sistemas de preguntas y respuestas documentales internas: con un corpus en japonés y un recuperador externo, el modelo puede extraer respuestas citando el fragmento exacto, útil en atención al cliente o bases de conocimiento corporativas.
- Evaluación de pipelines de recuperación: al devolver el `chunk_id` seleccionado, sirve para medir la calidad del recuperador de forma aislada del generador.
- Prototipado en hardware de consumo: con menos de mil millones de parámetros, cabe en GPUs consumer y permite iterar rápidamente en el diseño de sistemas RAG sin depender de infraestructura grande.
- Investigación en ajuste fino especializado: como ejemplo reproducible de LoRA sobre un modelo pequeño para una tarea concreta de lectura extractiva, útil para estudiar el impacto de datos sintéticos multietapa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 1,8-2 GB solo para los pesos, más overhead de activaciones y caché KV; en la práctica, unos 3-4 GB para contextos moderados.
- En cuantización de 8 bits: alrededor de 1 GB de pesos; en 4 bits, en torno a 0,5 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) es suficiente; también cabe en GPUs de datacenter como A100 o H100 con holgura, aunque estarían sobredimensionadas.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs dedicadas modernas e incluso en algunas integradas con memoria compartida suficiente.
- Opciones de despliegue: transformers con safetensors de forma nativa; para cuantización sería necesario convertir a GGUF y usar llama.cpp u Ollama, o emplear vLLM/TGI si se genera una versión compatible (no publicada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera una latencia baja en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-0.8B-JRAG-Reader-r7 | 873 M | No disponible | Japones | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8 B | No disponible | Multilingue | Apache 2.0 | Hugging Face |
| Modelos RAG japoneses especializados de tamano similar | No disponible | No disponible | Japones | Variable | No disponible |

La comparación directa con alternativas especializadas en RAG japonés de tamaño comparable no está disponible en la información proporcionada. Frente a su modelo base, la diferencia principal es la especialización en el formato de entrada/salida del pipeline RAG y en las cadenas multietapa, a costa de perder generalidad y cobertura multilingüe.

## Limitaciones y advertencias

- Modelo especializado: está entrenado para el formato concreto de prompts del notebook de entrega (006); fuera de ese formato su rendimiento puede degradarse notablemente.
- Idioma: solo se declara soporte de japonés; el uso en castellano u otros idiomas no está respaldado por el entrenamiento.
- Riesgo de alucinación: como todo modelo generativo, puede producir respuestas no respaldadas por el contexto recuperado, aunque el formato JSON con `chunk_id` facilita la verificación.
- Datos de entrenamiento con licencia CC BY-SA: aunque el modelo se distribuye como Apache 2.0, las obligaciones de atribución y compartición derivadas de los datasets (JSQuAD, JEMHopQA, JaQuAD, auto-wiki-qa y los chunks de Wikipedia) deben evaluarse antes de un uso comercial.
- Datos sintéticos: parte del entrenamiento se generó por reglas, lo que puede introducir sesgos de formato o patrones artificiales en las respuestas.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas, lo que dificulta la comparación objetiva.
- Longitud de contexto no documentada: se desconoce la ventana máxima efectiva, un dato crítico para pipelines RAG con contextos largos.
- Sin cuantizaciones oficiales: la ausencia de versiones GGUF o AWQ publicadas obliga a generarlas manualmente si se necesita desplegar en hardware limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryusuke8318/Qwen3.5-0.8B-JRAG-Reader-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/
