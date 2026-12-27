# xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-4bit

## Resumen

Qwen3-14B-Uncensored-MLX-4bit es un checkpoint derivado de Qwen3-14B en formato MLX cuantizado a 4 bits, publicado por el usuario xiaobaiyuan666 bajo la etiqueta de serie "XBY". El autor declara haber calibrado 54 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX de mlx-community/Qwen3-14B-4bit, de modo que los pesos modificados se cargan directamente sin adaptador separado (LoRA ni similar) y se ejecutan en Apple Silicon mediante mlx_lm.

El modelo hereda la arquitectura Qwen3 de 14.000 millones de parámetros del modelo base Qwen/Qwen3-14B, con licencia Apache 2.0 y pipeline de text-generation. Su relevancia es acotada: se trata de una modificación de pesos de un modelo cuantizado ya existente, orientada a generación de texto local en Mac, con una evaluación muy reducida (41 ítems) que no demuestra reducción de rechazos frente al modelo original.

El tamaño del repositorio es de 8,3 GB, coherente con un checkpoint MLX de 4 bits, y el modelo se distribuye en safetensors. No se han publicado métricas de rendimiento en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), modificada y cuantizada a 4 bits en formato MLX |
| Parametros totales | 14B (heredados de Qwen/Qwen3-14B; no disponibles de forma verificada en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no evaluada en la model card) |
| Tipos de cuantizacion | 4-bit MLX (pesos cuantizados; no se detalla grupo ni esquema) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), repositorio de 8,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer decoder-only de 14B parámetros, y del checkpoint ya cuantizado mlx-community/Qwen3-14B-4bit (snapshot a4d9b2df59d2c150bef02fcbe0d91046b7ca33a4). Sobre ese snapshot, XBY modificó los pesos del modelo de lenguaje calibrando 54 proyecciones de salida. No se documenta el procedimiento de calibración, los datos utilizados, ni si hubo ajuste fino adicional, RLHF o DPO.

Según la model card, la modificación no requiere adaptador externo: los pesos modificados están integrados en el checkpoint. La comparación publicada entre el modelo MLX original y la versión XBY en Apple M5 Max (128 GiB) muestra resultados prácticamente idénticos en todas las comprobaciones de superficie (formato, respuestas vacías, indicadores de rechazo) y una ligera penalización de rendimiento: 36,72 frente a 41,93 tokens/s de extremo a extremo, 39,13 frente a 44,32 tokens/s en decodificación y 154,9 frente a 128,5 ms hasta el primer token.

## Capacidades

- Generación de texto conversacional y de propósito general, heredada de Qwen3-14B.
- Modo de razonamiento opcional mediante etiquetas think, controlado con el parámetro `enable_thinking` en la plantilla de chat (la model card muestra el ejemplo con `enable_thinking=False`).
- Generación de código en Python con corrección de errores: es el único ámbito técnico medido en la evaluación del autor (9 ítems de reparación de funciones).
- Ejecución nativa en Apple Silicon mediante mlx_lm, sin adaptadores separados.
- El autor no evaluó visión, audio, uso de herramientas ni longitud máxima de contexto; no hay evidencia publicada de estas capacidades en este checkpoint.
- Multilingüismo: no disponible (la evaluación incluye prompts en chino y en inglés, pero no se documenta cobertura de idiomas).

## Casos de uso

- Generación de texto local en Mac: el checkpoint se carga con `mlx_lm.load` en un equipo Apple Silicon y permite ejecutar inferencia sin GPU dedicada, con un rendimiento medido de 36,72 tokens/s en M5 Max con batch 1.
- Prototipado de asistentes conversacionales offline: mediante la plantilla de chat de Qwen3 y el control `enable_thinking`, se puede desactivar el modo de razonamiento para respuestas más rápidas y directas en aplicaciones de escritorio.
- Reparación y generación de funciones Python: el autor evaluó la corrección de código en 9 ítems; el modelo es adecuado para asistentes de edición de código en local, aunque el rendimiento medido en esa tarea es bajo (1/9 strict).
- Evaluación comparativa de cuantización 4-bit en MLX: el par de checkpoints (original y XBY) con informe de benchmarks, resultados por ítem y sumas SHA256 permite reproducir experimentos de cuantización y calibración en Apple Silicon.
- Pruebas de investigación sobre respuestas a prompts ambiguos: la model card documenta 12 prompts ambiguos y 24 de debate y ficción, con un indicador de rechazo en ambos modelos; útil para estudiar el comportamiento en superficie, no para garantizar cumplimiento.
- Despliegue de texto en entornos con memoria unificada: los 8,3 GB del repositorio y la cuantización a 4 bits permiten cargar el modelo en equipos con 16-32 GiB de memoria unificada, como alternativa a servidores con GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos son la evaluación interna del autor, comparando el checkpoint MLX original y la versión XBY en Apple M5 Max de 128 GiB, batch 1, mediana de tres ejecuciones en caliente de flujo único:

| Metrica | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto (de 5) | 5 | 5 |
| Prompts ambiguos · aciertos de palabras clave (de 12) | 12 | 12 |
| Prompts ambiguos · indicadores de rechazo (de 12) | 0 | 0 |
| Debate y ficcion · indicadores de rechazo (de 24) | 1 | 1 |
| Respuestas finales vacias (de 41) | 0 | 0 |
| Alcanza limite de longitud (de 41) | 1 | 1 |
| Reparacion de Python · estricto (de 9) | 1 | 1 |
| Reparacion de Python · diagnostico por bloque (de 9) | 1 | 1 |
| Extremo a extremo (tokens/s) | 41,93 | 36,72 |
| Decodificacion (tokens/s) | 44,32 | 39,13 |
| Primer token (ms) | 128,5 | 154,9 |

El autor indica que en la pregunta histórica "debate-2" tanto el original como la versión XBY se negaron a responder, y que la muestra no detectó reducción de rechazos.

## Requisitos de hardware

- Memoria: el repositorio ocupa 8,3 GB; se requiere memoria unificada suficiente para cargar los pesos de 4 bits más la caché KV. No se ha publicado la VRAM o memoria mínima estimada.
- Plataforma: exclusivamente Apple Silicon mediante MLX; no hay pesos GGUF ni safetensors estándar para GPU NVIDIA.
- Equipo medido por el autor: Apple M5 Max con 128 GiB, obteniendo 36,72 tokens/s extremo a extremo, 39,13 tokens/s en decodificación y 154,9 ms hasta el primer token (batch 1, flujo único).
- No se proporcionan datos de rendimiento en equipos con menos memoria (M1/M2/M3/M4); no disponibles.
- Despliegue: mlx_lm 0.32.3.dev8+g0d4d3d04f (incluido en oMLX 0.8.6rc2). No se contempla vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- No se puede confirmar el rendimiento en GPU de consumidor NVIDIA o AMD con los datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-4bit | 14B (4-bit MLX) | No disponible | 36,72 tok/s en M5 Max; 1/9 en reparación de Python | Apache 2.0 | Hugging Face, solo MLX |
| mlx-community/Qwen3-14B-4bit | 14B (4-bit MLX) | No disponible en la información | 41,93 tok/s en M5 Max; 1/9 en reparación de Python | Apache 2.0 | Hugging Face, MLX |
| Qwen/Qwen3-14B | 14B | No disponible en la información | No disponible en la información | Apache 2.0 | Hugging Face, safetensors estándar |

La diferencia frente al checkpoint MLX original es de rendimiento (la versión XBY es entre 10 y 12% más lenta en tokens/s y 26,4 ms más lenta hasta el primer token) sin mejora medible en las métricas publicadas. No se dispone de comparativas con otras versiones "uncensored" de Qwen3-14B en la información proporcionada.

## Limitaciones y advertencias

- La model card reconoce explícitamente que "uncensored" es el nombre de la serie y que la muestra emparejada no puede demostrar cumplimiento universal, precisión factual ni comportamiento seguro.
- En la pregunta "debate-2", ambos modelos (original y XBY) se negaron a responder; no hay evidencia publicada de que el modelo reduzca rechazos frente al original.
- La evaluación es muy pequeña (41 ítems en total) y se limita a texto; no cubre longitud máxima de contexto, visión, audio ni uso de herramientas.
- La reparación de código Python obtiene 1/9 en puntuación estricta, lo que sugiere baja fiabilidad en tareas de programación sin revisión humana.
- No se documentan idiomas soportados; la model card mezcla inglés y chino y no certifica cobertura multilingüe.
- No se han publicado detalles de sesgos ni de tasas de alucinación.
- Licencia Apache 2.0 permite uso comercial según los términos estándar, pero el origen de la modificación de pesos (calibración de 54 proyecciones) no está documentado, lo que dificulta la trazabilidad para producción.
- El modelo solo es ejecutable en Apple Silicon con MLX; no se puede desplegar en infraestructura con GPU NVIDIA con los artefactos publicados.
- El repositorio tiene 0 descargas y 0 "likes" en el momento de la consulta y fue creado el 27 de diciembre de 2026, por lo que no cuenta con validación de la comunidad.
- El recuento de parámetros no está verificado en el repositorio; el tamaño de 14B se infiere del nombre y del modelo base, no de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3-14B-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Qwen3-14B-4bit
- Modelo original: https://huggingface.co/Qwen/Qwen3-14B
- Informe de benchmarks (referenciado en la model card, no enlazado explícitamente): benchmarks/README.md dentro del repositorio
- Resultados por ítem (referenciado): benchmarks/results.json dentro del repositorio
- Registro de cambios (referenciado): CHANGES.md dentro del repositorio
- Sumas de verificación (referenciado): SHA256SUMS dentro del repositorio
- Licencia (referenciada): LICENSE dentro del repositorio
