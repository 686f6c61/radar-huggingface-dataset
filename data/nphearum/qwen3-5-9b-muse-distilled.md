# nphearum/Qwen3.5-9B-Muse-Distilled

## Resumen

Qwen3.5-9B-Muse-Distilled es un ajuste fino independiente del modelo Qwen3.5-9B de Qwen, publicado por el usuario nphearum en Hugging Face. El modelo destila el comportamiento de razonamiento, respuestas y llamadas a herramientas de un modelo mayor, Muse-Glimmer-1.5-30B, sobre el modelo base más pequeño mediante QLoRA. Su objetivo declarado es resolver preguntas de matemáticas, programación y tareas de agente reduciendo el tiempo de "pensamiento" y aumentando la tasa de finalización de respuestas.

La ficha del modelo indica que el entrenamiento se realizó con 1.880 ejemplos de hasta 16.384 tokens, todos generados por la versión cuantizada a 4 bits de Muse-Glimmer-1.5-30B, y que el resultado se fusionó con los pesos originales de Qwen3.5-9B. El pipeline declarado es image-text-to-text y los pesos se distribuyen en safetensors (BF16) y GGUF (Q4_K_M), con la parte de visión portada sin cambios desde el modelo base.

Es relevante porque muestra una técnica de destilación de razonamiento eficiente: en la evaluación publicada, el modelo reduce de 3.300 a 544 los tokens medios por respuesta matemática, con una mejora en GSM8K (94 frente a 73 sobre 100 preguntas). La licencia Apache 2.0 y la disponibilidad en GGUF lo hacen fácilmente desplegable con llama.cpp. Se trata de un modelo recién publicado (27 de diciembre de 2026) con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (heredada de Qwen3.5-9B; no se detalla en la información) |
| Parametros totales | No disponible (el identificador del modelo indica "9B", dato no verificado; la model card advierte que el recuento de parámetros no está verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 16.384 tokens en los ejemplos de entrenamiento; la orden de ejemplo con llama.cpp usa `-c 32768`. La longitud máxima de contexto soportada no está confirmada en la model card |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits); safetensors en BF16. No se documentan otros tipos |
| Idiomas soportados | Inglés (único idioma declarado en la model card y en los tags) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16, 4 shards) y GGUF (Q4_K_M + mmproj F16 para visión) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de Qwen3.5-9B; se limita a indicar que este modelo es un ajuste fino independiente del modelo base Qwen/Qwen3.5-9B, sin afiliación ni respaldo de los equipos de Qwen o Muse. El pipeline declarado es image-text-to-text, coherente con la inclusión de pesos `mmproj` para el componente de imagen sin modificar respecto al modelo base.

El entrenamiento consistió en QLoRA con rango 16 y tasa de aprendizaje 1e-4, en dos rondas, sobre 1.880 ejemplos de hasta 16.384 tokens, seguido de la fusión de los adaptadores con los pesos originales. Todas las respuestas de entrenamiento fueron generadas por Muse-Glimmer-1.5-30B en versión de 4 bits. La composición del conjunto de destilación es la siguiente: 560 ejemplos de uso de herramientas (ToolACE), 462 de matemáticas (GSM8K), 333 de funciones Python (MBPP), 290 de sesiones de agente (SWE-rebench y pequeños proyectos derivados de MBPP) y 235 de programas completos pequeños (preguntas de fable-5-coding-and-debugging-traces; el código correspondiente no fue ejecutado para verificarlo). La mayor parte de los datos está publicada en el dataset nphearum/muse-coding-agent-traces, con la excepción de los programas completos. No se documenta RLHF ni DPO. Es probable que el modelo base exponga las etiquetas think características de los modelos Qwen de razonamiento, y que el ajuste haya reducido la longitud de ese razonamiento, según la propia model card.

## Capacidades

- Generación de texto en inglés y razonamiento en cadena con un modo de "pensamiento" más corto que el del modelo base.
- Resolución de problemas matemáticos (entrenado con GSM8K), con una media de 544 tokens por respuesta frente a 3.300 del original.
- Programación en Python, incluida la generación de funciones (MBPP) y pequeños programas completos.
- Llamadas a herramientas (tool use) y function calling, con una tasa de 99 sobre 100 en llamadas bien formadas según la evaluación del autor.
- Tareas de agente de varios pasos de ámbito pequeño, como sesiones sobre repositorios de SWE-rebench.
- Conversación multi-turno mediante plantilla de chat (`apply_chat_template` en transformers, `--jinja` en llama.cpp).
- Entrada de imagen a nivel de arquitectura (pipeline image-text-to-text), aunque la model card advierte que solo se ajustó texto y que las imágenes no se entrenaron ni se probaron adecuadamente tras el ajuste.

## Casos de uso

- Tutor matemático de bajo coste: el modelo puede responder problemas de aritmética y álgebra en estilo GSM8K reduciendo la longitud del razonamiento, lo que abarata la inferencia y reduce cortes por límite de tokens.
- Asistente de programación para funciones Python: generación de utilidades aisladas (por ejemplo, fusionar listas ordenadas), con llamadas a herramientas para completar la tarea.
- Agente de automatización ligero con tool calling: integración en flujos donde el modelo debe seleccionar y formatear llamadas a API o funciones con alta fiabilidad de sintaxis (99/100 en ToolACE según el autor).
- Revisión de errores en repositorios pequeños: sesiones acotadas sobre proyectos de tamaño reducido; la model card advierte que la tasa de éxito en bugs reales es baja (8 de 30).
- Generación de programas cortos con validación posterior: útil como primer borrador en pipelines donde un verificador ejecute y corrija el código, dado que las respuestas largas se truncan con frecuencia.
- Razonamiento con presupuesto de cómputo fijo: al reducir el número de tokens por respuesta, es adecuado para entornos con límites estrictos de latencia o de tokens de salida (la evaluación usó un límite de 6.000 tokens).
- Despliegue local en GPU de consumo mediante llama.cpp con el GGUF Q4_K_M, incluido el soporte de imagen mediante `mmproj`.

## Benchmarks y rendimiento

Los resultados publicados por el autor comparan el modelo con Qwen3.5-9B, ambos en cuantización Q4_K_M, con las mismas configuraciones y límites de respuesta (6.000 tokens), una sola ejecución por prueba y preguntas no usadas en el entrenamiento.

| Prueba | Qwen3.5-9B | Qwen3.5-9B-Muse-Distilled |
|---|---:|---:|
| Matemáticas (GSM8K, 100 preguntas) | 73 | 94 |
| Funciones Python (MBPP, 100 preguntas) | 64 | 70 |
| Llamadas a herramientas bien formadas (ToolACE, 100) | 100 | 99 |
| Tareas pequeñas de agente (40) | 36 | 37 |
| Bugs reales en proyectos open source (SWE-rebench, 30) | 5 | 8 |
| Media de tokens por respuesta matemática | 3.300 | 544 |

Según el autor, solo la mejora en matemáticas es claramente superior al azar; el resto de diferencias son pequeñas para el tamaño de las pruebas. De las 27 respuestas matemáticas incorrectas del modelo original, 24 se cortaron por el límite de 6.000 tokens, por lo que buena parte de la ganancia procede de un razonamiento más corto y no necesariamente de mayor capacidad. En los bugs reales, ambos modelos corrigieron el error en 11 de 30 proyectos, pero este modelo finalizó la sesión correctamente con más frecuencia. No hay resultados publicados de MMLU, HumanEval ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada: no cuantificada explícitamente en la información disponible. Con pesos BF16 en 4 shards y un repositorio de 25,4 GB (que incluye también el GGUF Q4_K_M y el mmproj F16), la carga en BF16 requiere del orden de 18-20 GB de VRAM, mientras que la versión Q4_K_M reduce el requisito sustancialmente (estimación aproximada no confirmada).
- GPU recomendadas: no se documentan GPU específicas; se desconoce si el autor probó modelos como A100, H100 o RTX 4090. La existencia de un GGUF Q4_K_M sugiere despliegue viable en GPU de consumo con memoria suficiente, pero no se aportan cifras concretas.
- Opciones de despliegue confirmadas: transformers (`AutoModelForImageTextToText`, `device_map="auto"`) y llama.cpp (`llama-server` con `-m`, `--mmproj`, `-ngl 999`, `-c 32768`, `--jinja`). No se mencionan vLLM, Ollama, TGI ni otros motores.
- Latencia y throughput: no disponibles. La model card solo señala que el razonamiento más corto reduce el tiempo de respuesta frente al modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas de rendimiento |
|---|---|---|---|---|---|
| Qwen3.5-9B (modelo base) | "9B" (no verificado) | No disponible | Apache 2.0 | Hugging Face (Qwen/Qwen3.5-9B) | GSM8K 73, MBPP 64, ToolACE 100, agente 36/40, SWE-rebench 5/30, 3.300 tokens por respuesta matemática |
| Qwen3.5-9B-Muse-Distilled | "9B" (no verificado) | Hasta 16.384 en entrenamiento; prueba con 32.768 en llama.cpp | Apache 2.0 | Hugging Face (nphearum) | GSM8K 94, MBPP 70, ToolACE 99, agente 37/40, SWE-rebench 8/30, 544 tokens por respuesta matemática |
| Muse-Glimmer-1.5-30B | 30B | No disponible | Apache 2.0 | Hugging Face (meta-models) | Modelo profesor (destilador); sin benchmarks publicados en esta información |

No se han identificado otros modelos comparables de la misma categoría en la información disponible. La comparación con el modelo base es la más directa, ya que comparten arquitectura y los autores probaron ambos en las mismas condiciones.

## Limitaciones y advertencias

- No es un agente fuerte para bugs difíciles en proyectos reales: solo resolvió 8 de 30 casos en SWE-rebench.
- Repite líneas hasta agotar los tokens en ocasiones, como el modelo base; se recomienda fijar un límite de tokens de salida.
- En tareas largas, como escribir programas completos, las respuestas se cortan a menudo: 12 de 20 con un límite de 6.000 tokens.
- Solo se ajustó texto y únicamente en inglés; las imágenes y otros idiomas no se entrenaron ni se probaron adecuadamente tras el ajuste, a pesar del pipeline image-text-to-text declarado.
- Los pesos opcionales `mtp` (multi-token prediction, para generación más rápida) no están incluidos.
- Parte de los datos de programas completos de entrenamiento (235 ejemplos) no tiene código verificado ni está publicada en el dataset de trazas.
- Los benchmarks son de una sola ejecución, con 30 a 100 preguntas, y el propio autor advierte que solo la mejora en matemáticas supera claramente el azar; no deben interpretarse como diferencias robustas en el resto de tareas.
- El recuento de parámetros está sin verificar según la plataforma; no se recomienda inferir tamaño de pesos ni VRAM a partir de él.
- El modelo es un ajuste independiente sin afiliación ni respaldo de los equipos de Qwen o Muse; la licencia Apache 2.0 se mantiene según la model card y el modelo base.
- Puede alucinar y no se documentan estudios de sesgos; el riesgo de alucinación no está evaluado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/nphearum/Qwen3.5-9B-Muse-Distilled
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo profesor: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de trazas: https://huggingface.co/datasets/nphearum/muse-coding-agent-traces
- Dataset ToolACE: https://huggingface.co/datasets/Team-ACE/ToolACE
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Dataset SWE-rebench: https://huggingface.co/datasets/nebius/SWE-rebench
- Dataset de trazas de depuración: https://huggingface.co/datasets/greghavens/fable-5-coding-and-debugging-traces
