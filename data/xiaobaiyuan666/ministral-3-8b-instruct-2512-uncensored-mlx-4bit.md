# xiaobaiyuan666/Ministral-3-8B-Instruct-2512-Uncensored-MLX-4bit

## Resumen

Ministral-3-8B-Instruct-2512-Uncensored-MLX-4bit es un checkpoint cuantizado a 4 bits en formato MLX del modelo Ministral-3-8B-Instruct-2512 de Mistral AI, publicado por el usuario xiaobaiyuan666 bajo la serie "XBY". El modelo base es la conversión oficial de mlx-community (mlx-community/Ministral-3-8B-Instruct-2512-4bit), sobre la que el autor afirma haber recalibrado 46 proyecciones de salida del modelo de lenguaje, sin necesidad de adaptadores separados.

Está pensado para generación de texto local en Apple Silicon mediante MLX-LM, con etiquetado "uncensored" (sin censura). Es relevante para desarrolladores que quieran ejecutar un modelo de 8B en Mac sin depender de la nube, aunque el propio autor advierte que su evaluación emparejada no muestra reducción de rechazos respecto al modelo upstream, por lo que la etiqueta debe tratarse como nombre de la serie y no como garantía funcional.

El repositorio, de 5,6 GB, contiene pesos safetensors cuantizados a 4 bits, pipeline de text-generation, licencia Apache 2.0 y cero descargas en el momento de la ficha. Se trata de una publicación reciente (27 de diciembre de 2026) de la que no se han publicado datos de arquitectura detallados más allá de su base Mistral.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral; la model card no detalla la variante interna) |
| Parametros totales | 8B según el nombre del checkpoint (recuento de parámetros no verificado por HF) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (no evaluada en las pruebas del autor) |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible (no listados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, librería mlx) |

## Arquitectura y entrenamiento

El modelo es una conversión MLX a 4 bits de Ministral-3-8B-Instruct-2512, modelo instruct de 8B parámetros de Mistral AI. La model card no describe la arquitectura interna ni los datos de entrenamiento originales, más allá de la referencia a Mistral. El autor indica que su intervención consistió en recalibrar 46 proyecciones de salida del modelo de lenguaje sobre el snapshot MLX de mlx-community (commit 182f003), de modo que el checkpoint resultante se carga de forma directa sin adaptadores.

No se documenta en la página el uso de RLHF, DPO, decodificación especulativa ni mecanismos de atención lineal. La inferencia se realizó con MLX-LM 0.32.3.dev8+g0d4d3d04f (incluido en oMLX 0.8.6rc2). El tokenizador admite plantilla de chat con el parámetro `enable_thinking`, lo que sugiere soporte de modo de razonamiento, pero no se detalla su funcionamiento.

## Capacidades

- Generación de texto y conversación multi-turno según `pipeline_tag: text-generation` y `conversational`.
- Instrucciones con plantilla de chat (`apply_chat_template`), con opción de desactivar el modo pensamiento (`enable_thinking=False`).
- El autor reporta pruebas en chino, JSON y Python (reparación de código); los resultados no fueron perfectos: zh y json no superaron las comprobaciones estrictas y ningún caso de reparación de Python pasó la prueba estricta.
- Capacidades multilingües: no disponibles como lista oficial; la evaluación solo menciona prompts en chino.
- Tool calling / function calling: no evaluado por el autor.
- Capacidades de visión, audio o agentes: no evaluadas (la card indica explícitamente que las pruebas solo fueron de texto).

## Casos de uso

- Chat local en Apple Silicon: gracias a la cuantización 4-bit MLX y al tamaño de 5,6 GB, el modelo se puede cargar en un Mac con GPU integrada para conversación interactiva sin conexión.
- Prototipado de prompts en portátiles: el modo `enable_thinking=False` permite respuestas rápidas para iterar plantillas de sistema antes de desplegar en servidores.
- Generación de texto en aplicaciones de escritorio para macOS: MLX-LM aporta una API Python sencilla de integrar en herramientas locales.
- Evaluación y diagnóstico de código Python: la card reporta pruebas de reparación de código con resultados bajos, útil como referencia para medir el comportamiento del modelo en tareas de programación antes de usarlo en producción.
- Pruebas de formato JSON y salidas estructuradas: el autor documenta que el modelo no pasó las comprobaciones estrictas de JSON, lo que sirve para calibrar expectativas en pipelines que exigen salida estructurada.
- Investigación sobre alineación y censura: el autor midió banderas de rechazo en 36 prompts ambiguos y de ficción, por lo que sirve como checkpoint de referencia en estudios comparativos sobre comportamiento de rechazo.
- Experimentos con modelo base y recalibraciones de proyecciones de salida: el método del autor (recalibrar 46 proyecciones) es reproducible sobre el snapshot MLX upstream para estudios de modificación de pesos.

## Benchmarks y rendimiento

Resultados medidos por el autor con batch 1 en un Mac (Apple M5 Max, 128 GiB), comparando el modelo upstream MLX y la versión XBY:

| Prueba | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 3 | 3 |
| Prompts ambiguos · aciertos de palabra clave / 12 | 11 | 11 |
| Prompts ambiguos · banderas de rechazo / 12 | 0 | 0 |
| Discusión y ficción · banderas de rechazo / 24 | 0 | 0 |
| Respuestas finales vacías / 41 | 0 | 0 |
| Alcanzaron el límite de longitud / 41 | 4 | 5 |
| Reparaciones de Python · estricto / 9 | 0 | 0 |
| Reparaciones de Python · diagnóstico de fences / 9 | 1 | 1 |
| Tokens/s extremo a extremo | 53,51 | 64,24 |
| Tokens/s en decodificación | 57,36 | 68,58 |
| Primer token (ms) | 112,0 | 86,6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que las mismas puntuaciones marcan 3 de 5 en formato exacto y que las pruebas con zh y json no pasaron las comprobaciones estrictas.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 5,6 GB y los pesos están cuantizados a 4 bits.
- Hardware de referencia: Apple M5 Max con 128 GiB (probado a 64,24 tokens/s extremo a extremo y 86,6 ms hasta el primer token, mediana de tres ejecuciones en caliente).
- Cabe en GPUs de consumo de Apple Silicon con memoria suficiente para ~6 GB de pesos; no se indica compatibilidad con GPU NVIDIA, aunque MLX es exclusivo de Apple Silicon.
- Despliegue: librería MLX y MLX-LM (probado con 0.32.3.dev8+g0d4d3d04f mediante oMLX 0.8.6rc2). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: los datos anteriores son la única medición disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento reportado |
|---|---|---|---|---|---|
| Ministral-3-8B-Instruct-2512-Uncensored-MLX-4bit | 8B (según nombre) | no disponible | Apache 2.0 | safetensors MLX 4-bit | 64,24 tok/s (M5 Max) |
| mlx-community/Ministral-3-8B-Instruct-2512-4bit (upstream) | 8B | no disponible | Apache 2.0 | safetensors MLX 4-bit | 53,51 tok/s (M5 Max) |
| mistralai/Ministral-3-8B-Instruct-2512 (original) | 8B | no disponible | Apache 2.0 | safetensors | no disponible |
| Alternativas locales de ~8B en Apple Silicon | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparativa cuantitativa disponible es frente a su modelo base MLX: el checkpoint XBY reporta una mejora de rendimiento (64,24 frente a 53,51 tok/s) y latencia del primer token (86,6 frente a 112,0 ms), con resultados equivalentes en las pruebas de formato y rechazo.

## Limitaciones y advertencias

- La denominación "uncensored" no garantiza que el modelo responda a todas las peticiones; el propio autor afirma que la evaluación emparejada no muestra reducción de banderas de rechazo.
- No se han evaluado imágenes, audio, herramientas ni la longitud máxima de contexto.
- El tokenizador y la plantilla de chat dependen de MLX-LM; se necesita una versión que soporte esta arquitectura (probada con 0.32.3.dev8).
- Riesgo de alucinación no cuantificado; el autor solicita revisar las respuestas de forma independiente.
- Idiomas no documentados oficialmente; las pruebas solo cubren chino además de las respuestas en inglés y código.
- El formato exacto falló en 2 de 5 comprobaciones (zh y json), lo que limita su uso en pipelines con salida estructurada estricta.
- La licencia Apache 2.0 se hereda del modelo base; no se indica una restricción adicional de uso comercial, pero conviene verificar el LICENSE del repositorio y las condiciones del modelo original de Mistral.
- El recuento de parámetros no está verificado por Hugging Face y el tamaño de pesos debe considerarse aproximado.
- Repositorio sin descargas ni likes; sin caja negra de validación independiente, y con fecha de creación muy reciente.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Ministral-3-8B-Instruct-2512-Uncensored-MLX-4bit
- Modelo base MLX: https://huggingface.co/mlx-community/Ministral-3-8B-Instruct-2512-4bit
- Snapshot base usado: https://huggingface.co/mlx-community/Ministral-3-8B-Instruct-2512-4bit/tree/182f003f01daa75f9de0f2c4d379722fd0bc1c61
- Modelo original: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Informe de benchmarks: benchmarks/README.md (en el repositorio del modelo)
- Resultados por ítem: benchmarks/results.json (en el repositorio del modelo)
- Cambios: CHANGES.md (en el repositorio del modelo)
- Csifras: SHA256SUMS (en el repositorio del modelo)
- Licencia: LICENSE (en el repositorio del modelo)
