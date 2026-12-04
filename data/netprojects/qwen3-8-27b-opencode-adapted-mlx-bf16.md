# netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16

## Resumen

Qwen3.8-27B-opencode-adapted-MLX-bf16 es una conversión al formato MLX, en precisión bf16, del modelo Qwen3.8-27B de Alibaba Qwen sobre el que se ha fusionado un adaptador LoRA entrenado por harness-hub para operar como modelo subyacente del agente de programación OpenCode. El resultado es un modelo de 27.781 millones de parámetros, multimodal (image-text-to-text), empaquetado específicamente para Apple Silicon y distribuido con licencia Apache 2.0. La conversión la firma el usuario netprojects y utiliza mlx-vlm, incluyendo tanto el codificador visual como la capa MTP (multi-token prediction) de Qwen.

El interés de esta ficha reside en que el adaptador original fue entrenado con aprendizaje por refuerzo (AsyncGRPO en TRL) sobre tareas de ingeniería de software y de terminal, y sus resultados publicados muestran una mejora sustancial frente al modelo base en OpenCode con el modo de razonamiento desactivado: SWE-bench Pro (hard 51) pasa del 35,3 % al 51,0 % y Terminal-Bench 2.1 del 46,4 % al 52,4 %. Además, con thinking off iguala al modelo base con thinking al máximo esfuerzo generando aproximadamente una sexta parte de los tokens, lo que reduce coste y latencia en bucles de agente.

Esta build concreta es la referencia de fidelidad del repositorio: 55,6 GB de pesos en bf16, pensada para Macs de 128 GB o superiores. El autor publica además variantes de 8, 6, 4 y 3 bits, un adaptador LoRA suelto de 638 MB y una familia GGUF para llama.cpp, Ollama y LM Studio, de modo que el mismo modelo puede desplegarse en equipos desde 16 GB (con cuantización agresiva) hasta estaciones de trabajo de gama alta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B) con codificador visual y capa MTP, convertido a MLX |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bf16 (esta build); el repositorio ofrece tambien 8-bit, 6-bit, 4-bit, 3-bit y LoRA; familia GGUF con IQ2_M, Q3_K_M, Q4_K_M, Q6_K y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx); GGUF en repositorios hermanos |

## Arquitectura y entrenamiento

La base es Qwen3.8-27B, un transformer multimodal de Qwen (Alibaba) con codificador de visión y una capa de multi-token prediction (MTP) que esta conversión preserva explícitamente. Sobre esa base, harness-hub fusionó un adaptador LoRA entrenado con aprendizaje por refuerzo mediante AsyncGRPO en la librería TRL, orientado a tareas de ingeniería de software y de terminal dentro del agente OpenCode. La model card indica que el adaptador se entrenó y evaluó con el modo de razonamiento desactivado, y que en ese régimen el modelo iguala al base con thinking al máximo esfuerzo generando alrededor de una sexta parte de los tokens.

La conversión a MLX la realiza netprojects con mlx-vlm, manteniendo el tokenizador y la plantilla de chat originales de harness-hub, de modo que el vocabulario y el formato de tool calls son idénticos a los de Qwen3.8-27B. El repositorio documenta métricas de fidelidad de las distintas cuantizaciones frente a bf16: la de 6 bits conserva el 98,7 % del siguiente token con KL 0,0014; la de 8 bits el 99,2 % con KL 0,0004; la de 4 bits el 96,7 % con KL 0,0203; y la de 3 bits el 93,4 % con KL 0,0812.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Comprensión de imágenes y texto (pipeline image-text-to-text), con codificador visual incluido en la conversión; útil para leer capturas de terminal, diagramas o interfaces.
- Tool calling en formato XML de Qwen (`<tool_call><function=...><parameter=...>`), compatible con el servidor OpenAI de mlx-lm.
- Ejecución como agente de programación multi-paso dentro de OpenCode, con bucles de edición, ejecución de tests y corrección.
- Tareas de terminal e ingeniería de software, evaluadas en SWE-bench Pro y Terminal-Bench 2.1.
- Modo de razonamiento opcional (thinking) mediante la plantilla de chat; el adaptador está optimizado para thinking off.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Agente de programación local en Mac: servir el modelo con `mlx_lm.server` y conectarlo a OpenCode mediante el proveedor OpenAI-compatible, de modo que el agente resuelva incidencias en el repositorio, ejecute tests y proponga parches sin enviar código a la nube.
- Corrección de bugs guiada por tests: el adaptador está entrenado para leer fallos de `pytest`, localizar la causa y editar el fichero adecuado, como muestra el ejemplo de la model card con `tests/test_parser.py`.
- Automatización de tareas de terminal: uso del modelo como motor de un agente que interpreta la salida de comandos, encadena pasos y verifica resultados, aprovechando su rendimiento en Terminal-Bench 2.1.
- Análisis de capturas e interfaces: gracias al codificador visual, puede recibir una captura de pantalla de un terminal o de un IDE y describir el error o el estado de la aplicación.
- Asistente de código en LM Studio: cargar la build de 6 u 8 bits en LM Studio con backend MLX para autocompletado, explicación de código y refactorizaciones en local.
- Integración en pipelines de CI/CD: desplegar el modelo en un runner con Apple Silicon para triaje automático de fallos de build, generación de mensajes de commit o revisión preliminar de parches antes de la revisión humana.
- Prototipado de agentes con tool calling: usar el servidor OpenAI-compatible de mlx-lm para conectar el modelo a frameworks de agentes que necesiten function calling en formato Qwen.

## Benchmarks y rendimiento

Resultados publicados por harness-hub para el adaptador, en OpenCode y con thinking off, comparados con el modelo base:

| Benchmark | Modelo base | Adaptador (thinking off) |
|---|---|---|
| SWE-bench Pro (hard 51) | 35,3 % | 51,0 % |
| Terminal-Bench 2.1 | 46,4 % | 52,4 % |

Fidelidad de las cuantizaciones MLX frente a bf16 (según el autor):

| Build | Tamano | Mismo siguiente token que bf16 | KL frente a bf16 |
|---|---|---|---|
| 6-bit (recomendada) | 23,1 GB | 98,7 % | 0,0014 |
| 8-bit | 30,0 GB | 99,2 % | 0,0004 |
| 4-bit | 16,3 GB | 96,7 % | 0,0203 |
| 3-bit | 13,8 GB | 93,4 % | 0,0812 |
| bf16 | 55,6 GB | referencia | referencia |

No se han publicado en la información disponible resultados de MMLU, HumanEval o GSM8K para esta build.

## Requisitos de hardware

- Esta build bf16 ocupa 55,6 GB de pesos; el autor la sitúa en Macs de 128 GB o superiores como referencia.
- Para 64 GB: build de 8 bits (30,0 GB) o GGUF Q8_0 (29,0 GB).
- Para 48 GB: build de 6 bits (23,1 GB, recomendada) o GGUF Q6_K (22,4 GB).
- Para 32 GB: build de 4 bits (16,5 GB) o GGUF Q4_K_M (16,8 GB).
- Para 24 GB: build de 3 bits (13,1 GB) o GGUF Q3_K_M (13,5 GB).
- Para 16 GB: GGUF IQ2_M (10,2 GB) como opción ajustada, cerrando aplicaciones y limitando la longitud del prompt.
- Despliegue en Apple Silicon con mlx-lm (servidor OpenAI-compatible), mlx-vlm (inferencia con imágenes) y LM Studio con backend MLX; en el resto de plataformas, mediante llama.cpp, Ollama o LM Studio con los GGUF del repositorio hermano.
- El autor recomienda reservar como máximo un 60 % de la memoria del equipo para la descarga del modelo, dejando margen para macOS y prompts largos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-opencode-adapted-MLX-bf16 (esta ficha) | 27,78 B | no disponible | Agente de código, multimodal, MLX | Apache 2.0 | Hugging Face, builds de 3 a 8 bits y GGUF |
| Qwen3.8-27B (base) | 27,78 B | no disponible | Modelo general multimodal | Apache 2.0 (segun el modelo base referenciado) | Hugging Face |
| harness-hub/Qwen3.8-27B-opencode-adapted (adaptador original) | LoRA sobre 27,78 B | no disponible | Agente de código, formato original | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de datos de otros modelos comparables de la misma categoría (por ejemplo, alternativas de código de tamaño similar) para ampliar la tabla con parámetros y rendimiento verificables.

## Limitaciones y advertencias

- El adaptador fue entrenado y evaluado con thinking off; activar el modo de razonamiento puede degradar el comportamiento esperado y aumentar mucho el consumo de tokens.
- Los benchmarks publicados (SWE-bench Pro, Terminal-Bench 2.1) provienen del autor del adaptador y se midieron en OpenCode; no hay verificación independiente en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en explicaciones de código o en la interpretación de salidas de terminal poco habituales.
- Idiomas soportados no documentados; el rendimiento en castellano no está validado por el autor.
- Longitud de contexto no indicada en la información disponible; conviene consultar la model card del modelo base antes de usarlo con prompts muy largos.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse también la licencia del modelo base Qwen3.8-27B y del adaptador original.
- Esta build bf16 requiere hardware de gama alta (128 GB o más); en equipos menores debe recurrirse a las variantes cuantizadas, con la pérdida de fidelidad que reflejan las métricas KL.
- El formato de tool calls es el XML propietario de Qwen; frameworks que esperen JSON estándar necesitarán adaptación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-bf16
- Modelo base del adaptador: https://huggingface.co/harness-hub/Qwen3.8-27B-opencode-adapted
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Build de 6 bits (recomendada): https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-8bit
- Build de 4 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-4bit
- Build de 3 bits: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-3bit
- Adaptador LoRA en MLX: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-MLX-adapter
- Familia GGUF: https://huggingface.co/netprojects/Qwen3.8-27B-opencode-adapted-GGUF
- Perfil del autor con el selector de builds: https://huggingface.co/netprojects
- OpenCode: https://opencode.ai
