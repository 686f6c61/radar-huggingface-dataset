# ZYR3/PYRAX-2.1-Pro

## Resumen

PYRAX-2.1 Pro es un modelo de lenguaje de 1.543.714.304 parámetros (aproximadamente 1,5B) desarrollado por ZYR AI, especializado en corrección de errores y generación de código Python. Se construye como un ajuste fino (fine-tuning) del modelo Qwen/Qwen2.5-Coder-1.5B-Instruct, siguiendo la arquitectura Qwen2 de tipo decoder-only causal, y se distribuye bajo licencia Apache 2.0 en formato safetensors fp16.

El modelo resuelve dos tareas principales: localizar y corregir bugs en funciones Python (idealmente con sus tests) y escribir nuevas funciones a partir de una descripción. Su relevancia radica en que mantiene un tamaño reducido (1,5B) que permite ejecutarlo en GPUs modestas con baja latencia, mientras mejora los resultados de su predecesor PYRAX-2.1-Preview en HumanEvalFix (50,61% frente a 45,12%), HumanEval (70,73% frente a 62,80%) y MBPP (63,81% frente a 62,26%).

La información disponible no especifica la longitud de contexto del modelo ni los tipos de cuantización soportados, más allá de que los pesos se publican en fp16 y que es compatible con text-generation-inference y endpoints_compatible según las etiquetas del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (aproximadamente 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en fp16) |
| Idiomas soportados | Ingles (prompts en ingles, codigo Python) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (merged fp16, `model.safetensors`) |

## Arquitectura y entrenamiento

PYRAX-2.1 Pro es un transformer causal decoder-only basado en la arquitectura Qwen2, heredada de su modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. La línea de evolución documentada es: Qwen/Qwen2.5-Coder-1.5B-Instruct → PYRAX-1-Preview → PYRAX-2-Preview → PYRAX-2.1-Preview → PYRAX-2.1 Pro. Los pesos se publican fusionados (merged) en fp16 y se cargan con `transformers` de forma estándar.

El entrenamiento se realizó sobre datos abiertos con foco en correcciones de bugs verificadas por tests. Las fuentes documentadas incluyen: tareas Python de nvidia/OpenCodeInstruct (CC BY 4.0), de las que solo se usaron soluciones que pasan sus propios tests unitarios y a partir de las cuales se generaron pares de bug-fix añadiendo uno o dos bugs realistas (operadores, constantes, variables o orden de argumentos incorrectos), conservando el par solo cuando la copia con bug falla los tests; programas Python de nvidia/OpenCodeReasoning (CC BY 4.0); respuestas de Qwen/Qwen2.5-Coder-7B-Instruct (Apache 2.0) usadas como profesor, conservadas solo cuando el código pasa los tests unitarios de la tarea; chat cotidiano de OpenAssistant/oasst_top1_2023-08-25 (Apache 2.0); y bigcode/self-oss-instruct-sc2-exec-filter-50k (ODC-BY), commits reales de corrección de bigcode/commitpackft y creeperdatasets/python_debugging (MIT). Se eliminaron las filas que mencionaban nombres de funciones de HumanEval o MBPP del conjunto de entrenamiento. No se documenta el número total de tokens de entrenamiento ni el uso de RLHF o DPO.

## Capacidades

- Generación de código Python a partir de descripciones en lenguaje natural.
- Corrección de bugs en funciones Python, especialmente cuando se proporcionan los tests fallidos o el mensaje de error.
- Respuestas concisas: el modelo devuelve únicamente el código corregido, sin explicaciones adicionales, lo que facilita su integración en herramientas y pipelines.
- Conversación multi-turno básica en inglés, gracias al ajuste con datos de chat de OpenAssistant.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking mode), visión ni audio.
- Capacidades multilingües limitadas: los prompts están en inglés y el código en Python; otros lenguajes de programación funcionan peor según la model card.

## Casos de uso

- Corrección automática de bugs en CI/CD: el modelo recibe la función con bug junto con los tests que fallan y devuelve el código corregido; al ser conciso y de 1,5B, puede ejecutarse como paso de un pipeline que propone parches para revisión humana.
- Asistente de depuración en el IDE: integrado mediante `transformers` o text-generation-inference, sugiere correcciones de una sola función con baja latencia en GPUs modestas, adecuado para autocompletado o acciones bajo demanda.
- Generación de funciones Python desde especificaciones: con un 70,73% en HumanEval y un 63,81% en MBPP, es útil para crear utilidades, scripts y funciones auxiliares a partir de descripciones, siempre con tests posteriores.
- Revisión de código en pull requests: puede señalar y corregir errores comunes (operadores, constantes, orden de argumentos) en funciones individuales, como paso previo a la revisión humana.
- Generación de tests y reparación guiada por errores: al aceptar el mensaje de error o los tests fallidos como entrada, encaja en flujos donde primero se ejecutan tests y luego se pide al modelo una corrección dirigida.
- Prototipado rápido en entornos con recursos limitados: su tamaño de 1,5B y pesos fp16 (repo de 3,1 GB) permiten desplegarlo en GPUs de consumo para experimentación y herramientas internas.
- Educación y aprendizaje de Python: puede explicar implícitamente correcciones mediante el código devuelto, útil en entornos de práctica donde se compara la solución del estudiante con la corregida.

## Benchmarks y rendimiento

Los resultados son ejecuciones propias del autor (pass@1 con decodificación greedy, una muestra por problema, evaluadas ejecutando cada respuesta contra los tests del benchmark, con el mismo harness y system prompt para ambos modelos). No son cifras oficiales de leaderboard.

| Modelo | HumanEvalFix (corrección de bugs) | HumanEval | MBPP |
|---|---|---|---|
| PYRAX-2.1 Pro | 50,61% (83/164) | 70,73% (116/164) | 63,81% (164/257) |
| PYRAX-2.1-Preview | 45,12% (74/164) | 62,80% (103/164) | 62,26% (160/257) |

Detalles de evaluación: HumanEvalFix corresponde al split de Python de bigcode/humanevalpack (164 funciones con un bug cada una; el modelo ve la función con bug y sus tests); HumanEval cubre los 164 problemas; MBPP usa el split sanitized test con 257 problemas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3 GB solo para pesos (1,54B parámetros × 2 bytes), más overhead de activaciones y KV cache; en la práctica, unos 4-6 GB según longitud de contexto y batch.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para fp16; en cuantización de 8 bits o 4 bits (no documentada por el autor, pero aplicable con herramientas estándar) podría caber en GPUs de 4-6 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4070 o superiores con 8 GB o más en fp16; en GPUs de 4 GB requeriría cuantización.
- Opciones de despliegue: `transformers` (carga estándar documentada en la model card), text-generation-inference (etiqueta `text-generation-inference` en el Hub) y endpoints compatibles (etiqueta `endpoints_compatible`). No se documenta soporte explícito de llama.cpp, Ollama ni vLLM, aunque al ser arquitectura Qwen2 y safetensors es probable que funcionen con conversión previa; no hay confirmación en la información disponible.
- Latencia y throughput estimados: no disponibles. La model card solo indica que es "quick to answer" por su tamaño reducido.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HumanEval | HumanEvalFix | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| PYRAX-2.1 Pro | ~1,5B | No disponible | 70,73% | 50,61% | Apache 2.0 | Hugging Face (ZYR3/PYRAX-2.1-Pro) |
| PYRAX-2.1-Preview | ~1,5B | No disponible | 62,80% | 45,12% | No disponible | Hugging Face (predecesor del autor) |
| Qwen/Qwen2.5-Coder-1.5B-Instruct | ~1,5B | No disponible en la información | No disponible en la información | No disponible en la información | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos proporcionados en la información disponible; no se han publicado cifras de benchmarks de Qwen2.5-Coder-1.5B-Instruct en esta ficha porque no aparecen en la información suministrada. El modelo base es el punto de partida de la línea PYRAX, y PYRAX-2.1-Preview es el predecesor directo con el que el autor compara.

## Limitaciones y advertencias

- Es un modelo pequeño: corrige aproximadamente la mitad de los bugs de HumanEvalFix (50,61%), por lo que siempre deben ejecutarse tests sobre sus respuestas.
- Está ajustado para Python; otros lenguajes de programación funcionan peor según la model card.
- Funciona mejor con funciones individuales; los cambios grandes que abarcan varios archivos quedan fuera de lo que maneja de forma fiable.
- Como cualquier modelo de lenguaje, puede generar código que parece correcto pero es erróneo; no debe usarse en código crítico para seguridad sin revisión humana.
- Los prompts están en inglés y el código en Python; el soporte multilingüe es limitado (etiqueta de idioma: en).
- No se documenta la longitud de contexto, lo que impide planificar tareas que requieran ventanas largas.
- No se documentan sesgos específicos; al entrenarse con datos abiertos (OpenCodeInstruct, OpenCodeReasoning, OpenAssistant, etc.) hereda los sesgos de esas fuentes.
- Riesgo de alucinación presente, como en todo modelo generativo de código; la evaluación se hizo con decodificación greedy, que el autor recomienda por ofrecer código más fiable.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben mantenerse las atribuciones de los datos de entrenamiento indicadas en la model card.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y la fecha de creación es 2026-12-16; se trata de un lanzamiento reciente sin validación comunitaria independiente.
- La model card muestra un identificador de repositorio distinto en el ejemplo de código (`zyr-AGENT/PYRAX-2.1-Pro`) frente al ID del Hub (`ZYR3/PYRAX-2.1-Pro`), lo que puede causar errores al copiar el ejemplo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZYR3/PYRAX-2.1-Pro
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Profesor usado en entrenamiento: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- Dataset HumanEvalPack: https://huggingface.co/datasets/bigcode/humanevalpack
- Dataset OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct
- Dataset OpenCodeReasoning: https://huggingface.co/datasets/nvidia/OpenCodeReasoning
- Dataset OpenAssistant oasst_top1_2023-08-25: https://huggingface.co/datasets/OpenAssistant/oasst_top1_2023-08-25
- Dataset self-oss-instruct-sc2-exec-filter-50k: https://huggingface.co/datasets/bigcode/self-oss-instruct-sc2-exec-filter-50k
- Dataset commitpackft: https://huggingface.co/datasets/bigcode/commitpackft
- Dataset python_debugging: https://huggingface.co/datasets/creeperdatasets/python_debugging
