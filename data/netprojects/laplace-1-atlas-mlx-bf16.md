# netprojects/Laplace-1-Atlas-MLX-bf16

## Resumen

Laplace-1-Atlas es un modelo de decisión de 27 000 millones de parámetros desarrollado por Juneo Lab sobre la base de Qwen3.8-27B. Su función principal no es la generación de texto libre, sino puntuar candidatos: recibe un estado, una pregunta y un conjunto de opciones, y devuelve una distribución de probabilidad sobre esas opciones en un único forward pass. Está diseñado para tareas de agente y seguridad de agentes, como decidir quién debe ejecutar una tarea, quién puede ver qué información, si conviene actuar o preguntar primero, o si un resultado cumple el estándar exigido.

La versión aquí descrita es una conversión a MLX en bf16 publicada por NetProjects (Internet Projects Ltd), no afiliada a Juneo Lab ni a Alibaba Cloud. Mantiene los pesos completos en bf16 como referencia frente a las variantes cuantizadas del mismo autor (4, 6 y 8 bits). El repositorio ocupa 54,7 GB y contiene 27 356 728 560 parámetros reales según los safetensors.

La relevancia de esta ficha radica en que ofrece una vía práctica para ejecutar un modelo de decisión de 27B en Apple Silicon mediante mlx-lm y mlx-vlm, con API compatible con OpenAI a través de `mlx_lm.server`, y con resultados de evaluación publicados sobre el benchmark JevBench (231 ítems públicos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer sobre Qwen3.8-27B (tag `qwen3_5`); incluye torre de visión |
| Parametros totales | 27 356 728 560 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 en este build; el mismo autor publica variantes 4-bit, 6-bit y 8-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, bf16) |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3.8-27B, un transformer denso de 27B parámetros, y conserva la torre de visión del modelo base, por lo que puede cargarse también en mlx-vlm. La innovación funcional no está en la arquitectura de atención sino en el uso del modelo: la decisión se obtiene leyendo los logits del siguiente token correspondientes a las letras que etiquetan los candidatos (A, B, C…) y aplicando softmax sobre esas posiciones. Es el helper `score_candidates` de Juneo, portado a mlx-lm con el mismo prompt.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. La model card menciona que Juneo reporta sus resultados de decisión sobre texto, y que el modo thinking se desactiva (`enable_thinking: false`) tanto en la puntuación de candidatos como en la predicción del siguiente estado. El autor de la conversión verificó que los 20 archivos de pesos de la revisión upstream coinciden con los hashes SHA-256 del Hub.

## Capacidades

- Puntuación de candidatos: devuelve una distribución de probabilidad sobre hasta 26 opciones etiquetadas por letra en un solo forward pass.
- Predicción del siguiente estado de un entorno: dado un estado, un historial y una acción en JSON, genera la próxima observación.
- Toma de decisiones de agente: asignación de propietario de tarea, control de acceso, decisión entre actuar o preguntar, validación de resultados frente a un estándar.
- Seguridad de agentes: evaluación de permisos y conformidad con reglas incluidas en el estado.
- Procesamiento de imágenes: la torre de visión está incluida y el modelo carga en mlx-vlm, aunque los resultados de decisión reportados son sobre texto.
- API compatible con OpenAI mediante `mlx_lm.server`.
- Modo thinking configurable (desactivado por defecto en los flujos de decisión documentados).
- No se documentan capacidades multilingües específicas ni soporte explícito de tool calling o function calling en la información disponible.

## Casos de uso

- Control de acceso en sistemas multiagente: se pasa como estado la lista de permisos del solicitante y la acción pedida, y el modelo devuelve la probabilidad de permitir o denegar. Es adecuado porque la decisión se reduce a puntuar dos candidatos con las reglas explícitas en el estado.
- Enrutado de tareas entre agentes: dado el estado del sistema y la descripción de cada agente candidato, el modelo asigna la tarea al propietario más probable. Aprovecha la puntuación de hasta 26 candidatos en una sola pasada.
- Validación de resultados en pipelines: se introduce el estándar de calidad como estado y las variantes "cumple" / "no cumple" como candidatos, permitiendo un filtro automático antes de publicar artefactos.
- Decisión actuar versus preguntar: en asistentes conversacionales, el modelo evalúa si la información disponible basta para ejecutar una acción o si conviene solicitar aclaración, reduciendo ejecuciones erróneas.
- Simulación y predicción de entornos: con las reglas del entorno como system prompt y el estado más la acción en JSON, genera la siguiente observación, útil para pruebas de agentes en entornos sintéticos.
- Evaluación de políticas de seguridad: se compara la distribución de probabilidad del modelo sobre decisiones permitidas y denegadas con la política escrita, detectando ambigüedades en la especificación.
- Despliegue local en Apple Silicon: mediante `mlx_lm.server` se expone una API compatible con OpenAI para integrar el modelo en herramientas existentes sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor de la conversión sobre los 231 ítems públicos de JevBench (MIT), con thinking desactivado y en un MacBook Pro M5 Max de 128 GB:

| Build | Precision | easy | original | hard | Memoria pico | KL vs bf16 |
|---|---|---|---|---|---|---|
| bf16 (este) | 91,8% | 48/48 | 71/72 | 93/111 | 53,2 GB | referencia |
| 8-bit | 92,2% | 48/48 | 71/72 | 94/111 | 29,2 GB | 0,006 |
| 6-bit | 91,8% | 48/48 | 71/72 | 93/111 | 23,0 GB | 0,008 |
| 4-bit | 91,3% | 48/48 | 71/72 | 92/111 | 16,7 GB | 0,079 |

En 24 casos de decisión adicionales escritos para la verificación, todas las variantes eligen el mismo candidato que bf16. El build de 6 bits coincide con bf16 en la respuesta principal en los 231 ítems de JevBench.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 53,2 GB de pico en bf16 según las pruebas del autor; el repositorio ocupa 54,7 GB en disco.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; las pruebas se realizaron en un MacBook Pro M5 Max de 128 GB.
- Cabe en GPU de consumo: en el ecosistema Apple, sí en equipos con 64 GB o más de memoria unificada; para GPUs NVIDIA no se documenta soporte en esta conversión MLX.
- Opciones de despliegue: mlx-lm (incluye `mlx_lm.generate` y `mlx_lm.server` con API compatible con OpenAI), mlx-vlm para uso con visión, y LM Studio según los tags del repositorio.
- Versiones probadas: mlx 0.32.4, mlx-lm 0.32.2, mlx-vlm 0.7.11.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | JevBench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Laplace-1-Atlas MLX bf16 (este) | 27,4B | no disponible | 91,8% | apache-2.0 | Hugging Face, MLX |
| Laplace-1-Atlas MLX 6-bit | 27,4B (cuantizado) | no disponible | 91,8% | apache-2.0 | Hugging Face, MLX |
| Laplace-1-Atlas MLX 4-bit | 27,4B (cuantizado) | no disponible | 91,3% | apache-2.0 | Hugging Face, MLX |
| Laplace-1-Vector MLX 6-bit | 4B | no disponible | no disponible | apache-2.0 | Hugging Face, MLX |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Las probabilidades devueltas son relativas al conjunto de candidatos suministrado, no una probabilidad calibrada de acierto; no deben interpretarse como confianza absoluta.
- Las reglas que gobiernan la decisión deben incluirse explícitamente en el estado; el modelo no las infiere de conocimiento externo de forma fiable.
- Riesgo de alucinación en la predicción del siguiente estado de un entorno, especialmente si las reglas del sistema son incompletas o ambiguas.
- No se documentan idiomas soportados ni comportamiento multilingüe; la evaluación publicada es sobre texto en el benchmark JevBench.
- Longitud de contexto no disponible; conviene validar empíricamente el tamaño máximo antes de usarlo en producción con estados largos.
- Esta conversión MLX está pensada para Apple Silicon; no se documenta soporte para CUDA, vLLM o TGI.
- El autor de la conversión no está afiliado a Juneo Lab ni a Alibaba Cloud; la licencia apache-2.0 aplica a este build, pero conviene revisar las condiciones del modelo base upstream para uso comercial.
- El rendimiento en el tier hard de JevBench es notablemente inferior (93/111 en bf16) que en easy y original, lo que sugiere mayor fragilidad en decisiones complejas.
- La torre de visión está incluida, pero los resultados de decisión reportados por Juneo son sobre texto; el rendimiento multimodal no está cuantificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-bf16
- Modelo base: https://huggingface.co/JuneoAI/Laplace-1-Atlas
- Variante 6-bit: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-8bit
- Variante 4-bit: https://huggingface.co/netprojects/Laplace-1-Atlas-MLX-4bit
- Modelo hermano Laplace-1-Vector MLX 6-bit: https://huggingface.co/netprojects/Laplace-1-Vector-MLX-6bit
- JevBench: https://github.com/fstandhartinger/jevbench
- NetProjects: https://netprojects.com
