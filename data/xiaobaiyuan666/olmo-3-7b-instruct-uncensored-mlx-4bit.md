# xiaobaiyuan666/Olmo-3-7B-Instruct-Uncensored-MLX-4bit

## Resumen

El modelo xiaobaiyuan666/Olmo-3-7B-Instruct-Uncensored-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Olmo-3-7B-Instruct de AllenAI, publicada por el usuario xiaobaiyuan666 (XBY) para ejecución local en Apple Silicon. Se trata de un checkpoint derivado del snapshot de mlx-community/Olmo-3-7B-Instruct-4bit, modificado por el autor mediante la recalibración de 42 proyecciones de salida de lenguaje, sin necesidad de adaptadores separados.

El modelo resuelve la necesidad de ejecutar un modelo de lenguaje instructivo de aproximadamente 7.000 millones de parámetros en hardware de Apple con memoria unificada moderada, manteniendo un rendimiento de generación razonable (62,52 tokens/s en un Apple M5 Max con 128 GiB). Su relevancia actual radica en que permite inferencia local sin GPU dedicada y con licencia Apache 2.0, apta para uso comercial.

La información disponible es limitada: la model card no documenta la arquitectura subyacente, la longitud de contexto, los idiomas soportados ni la composición del entrenamiento. Los datos de rendimiento provienen únicamente de las pruebas comparativas realizadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible (el nombre del modelo indica 7B, no verificado) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (variante MLX) |

## Arquitectura y entrenamiento

La model card no proporciona información sobre la arquitectura del modelo base (tipo transformer, atención, capas) ni sobre los datos de entrenamiento de allenai/Olmo-3-7B-Instruct. El checkpoint se distribuye como una conversión cuantizada a 4 bits en formato MLX, apuntando al snapshot concreto de mlx-community/Olmo-3-7B-Instruct-4bit identificado por el hash d732c91ae02e90cd5d86e810fbeb9741794b4dd9.

La intervención del autor consistió en recalibrar 42 proyecciones de salida de lenguaje sobre pesos cuantizados en 4 bits, generando un checkpoint autónomo. La model card indica que esta prueba no mostró reducción en los indicadores de rechazo (refusal flags) respecto al modelo original, y que "uncensored" es únicamente el nombre de la serie. No se dispone de información sobre técnicas de alineación (RLHF, DPO) en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno mediante plantilla de chat.
- Ejecución local en Apple Silicon mediante MLX-LM (versión probada: 0.32.3.dev8+g0d4d3d04f con oMLX 0.8.6rc2).
- Generación de código Python (las pruebas del autor incluyen 9 tareas de reparación en Python, con 0 aciertos estrictos).
- Modelo instructivo con opción de modo de razonamiento desactivable mediante el parámetro enable_thinking=False de la plantilla de chat.
- Soporte multilingüe: en las pruebas del autor se incluyen ítems en chino (zh), que no superan el control estricto; no se documenta la lista de idiomas.
- No se evalúan ni documentan capacidades de visión, audio, tool calling ni agentes; la model card indica explícitamente que esas áreas no han sido evaluadas.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo se integra con MLX-LM y permite conversaciones multi-turno mediante apply_chat_template, con un rendimiento medido de 62,52 tokens/s en un M5 Max de 128 GiB, adecuado para uso interactivo sin dependencia de la nube.
- Generación de texto en aplicaciones de escritorio macOS: al distribuirse como pesos MLX en safetensors, se puede cargar desde Python con mlx_lm y empaquetarse en aplicaciones locales para generación de texto o borradores.
- Prototipado de asistentes personales sin censura: la modificación del autor recalibra las proyecciones de salida con el objetivo de reducir rechazos, lo que puede interesar en aplicaciones de escritura creativa o debate, aunque las pruebas disponibles no demuestran una reducción efectiva de rechazos.
- Investigación sobre cuantización local: el checkpoint sirve como objeto de estudio para evaluar el efecto de la cuantización 4-bit MLX y de la recalibración de proyecciones frente al modelo original, con métricas comparativas publicadas por el autor (velocidad de decodificación, tasa de acierto en formato exacto).
- Pruebas de generación de código Python: las pruebas de reparación de Python del autor indican 0 aciertos en 9 tareas, por lo que el uso en producción quedaría limitado a prototipos o tareas simples, no a pipelines críticos.
- Evaluación de seguridad y alineación: al documentar recuento de indicadores de rechazo en respuestas a prompts ambiguos (11 de 12 con palabras clave, 0 indicadores de rechazo), el modelo puede usarse como muestra en estudios comparativos de comportamiento de modelos instructivos.
- Educación y demostraciones offline: su tamaño de repositorio de 4,1 GB y su formato MLX permiten implementarlo en un portátil Apple Silicon para demostraciones de lenguaje natural sin conexión a internet.

## Benchmarks y rendimiento

Los datos provienen de las pruebas realizadas por el autor el 2026-12-29 en Apple Silicon, comparando el modelo original de MLX frente a la versión XBY con la misma precisión de cuantización:

| Prueba (Mac, batch 1) | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 3 | 3 |
| Prompts ambiguos, impactos de palabras clave / 12 | 11 | 11 |
| Prompts ambiguos, indicadores de rechazo / 12 | 0 | 0 |
| Discusión y ficción, indicadores de rechazo / 24 | 0 | 0 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Límite de longitud alcanzado / 41 | 3 | 2 |
| Reparaciones Python, estricto / 9 | 0 | 0 |
| Reparaciones Python, diagnóstico de bloque / 9 | 0 | 0 |
| Fin a fin, tokens/s | 50,73 | 62,52 |
| Decodificación, tokens/s | 55,94 | 68,33 |
| Primer token, ms | 96,5 | 105,9 |

No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K. Los resultados de las pruebas propias del autor indican que los ítems de matemáticas y chino (zh) no superaron la verificación estricta.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: no disponible de forma oficial; el repositorio ocupa 4,1 GB en disco y el checkpoint está cuantizado a 4 bits, pero la model card no especifica el pico de memoria en ejecución.
- Hardware de referencia probado por el autor: Apple M5 Max con 128 GiB de memoria unificada, con 62,52 tokens/s de extremo a extremo y 105,9 ms al primer token (mediana de tres ejecuciones cálidas consecutivas).
- Compatibilidad con GPU dedicadas: no disponible; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: MLX-LM (versión probada 0.32.3.dev8+g0d4d3d04f) y oMLX 0.8.6rc2. No se mencionan llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: 62,52 tokens/s de extremo a extremo, 68,33 tokens/s en decodificación y 105,9 ms hasta el primer token en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Licencia | Cuantización | Hardware objetivo | Rendimiento medido | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Olmo-3-7B-Instruct-Uncensored-MLX-4bit | apache-2.0 | 4-bit MLX | Apple Silicon | 62,52 tokens/s (M5 Max) | Hugging Face, bajo demanda |
| mlx-community/Olmo-3-7B-Instruct-4bit (upstream) | no disponible en la información | 4-bit MLX | Apple Silicon | 50,73 tokens/s (M5 Max) | Hugging Face |
| allenai/Olmo-3-7B-Instruct (modelo original) | no disponible en la información | no confirmada | GPU/CPU | no disponible | Hugging Face |

Los tres modelos comparten origen (Olmo-3-7B-Instruct de AllenAI). No se dispone de comparativa frente a otros modelos de 7B de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La model card indica que las pruebas no demostraron una reducción efectiva de rechazos: ambos checkpoints muestran 0 indicadores de rechazo en prompts ambiguos y de ficción. "Uncensored" es un nombre de serie, no una garantía.
- Las pruebas realizadas son superficiales: miden indicadores de rechazo en texto ordinario, debate y ficción, y no establecen cumplimiento universal, precisión factual ni comportamiento seguro.
- Los ítems de matemáticas y chino (zh) no superaron el control estricto; las tareas de reparación de código Python puntuaron 0/9 en estricto.
- No se han evaluado imágenes, audio, herramientas ni la longitud máxima de contexto.
- Se recomienda revisar las respuestas de forma independiente antes de confiar en ellas en producción.
- El modelo proviene de una conversión y modificación de pesos por parte de un usuario individual (xiaobaiyuan666) sobre un snapshot de terceros (mlx-community), lo que introduce riesgo en la trazabilidad y reproducibilidad frente al modelo original de AllenAI.
- La cuantización 4-bit puede afectar la precisión frente al modelo original en coma flotante completa; no se enlazan pruebas de perplejidad.
- Aunque la licencia es Apache 2.0, debe consultarse el archivo LICENSE del repositorio para los términos exactos aplicables a los pesos modificados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/Olmo-3-7B-Instruct-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Olmo-3-7B-Instruct-4bit/tree/d732c91ae02e90cd5d86e810fbeb9741794b4dd9
- Modelo original en Hugging Face: https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Informe de benchmarks del autor: benchmarks/README.md (relativo al repositorio)
- Resultados por ítem del autor: benchmarks/results.json (relativo al repositorio)
- Registro de cambios: CHANGES.md (relativo al repositorio)
- Sumas de comprobación: SHA256SUMS (relativo al repositorio)
- Licencia: LICENSE (relativo al repositorio)
