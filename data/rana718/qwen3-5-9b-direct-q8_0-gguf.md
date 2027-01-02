# rana718/Qwen3.5-9B-Direct-Q8_0-GGUF

## Resumen

Qwen3.5-9B-Direct-Q8_0-GGUF es una modificación comunitaria del modelo Qwen3.5-9B publicada por el usuario rana718 en Hugging Face. Se distribuye como un único archivo GGUF cuantizado en Q8_0 (9,79 GB) con plantilla de chat Jinja embebida y cabeza de predicción multi-token (MTP), pensado para ejecutarse en llama.cpp y runtimes compatibles.

La intervención principal es una edición direccional de pesos orientada a reducir rechazos (abliteración parcial): se modificaron 48 matrices de salida en los bloques 6 a 29 del transformer, partiendo de los pesos BF16 originales. El modelo conserva la arquitectura, el tamaño (9,20 mil millones de parámetros) y el contexto del Qwen3.5-9B original, pero cambia el comportamiento conversacional: responde de forma más directa, a costa de posibles alteraciones en precisión, tono y seguimiento de instrucciones.

Es relevante para desarrolladores que necesitan un modelo de ~9B ejecutable en local con cuantización de alta precisión (Q8_0), sin censura excesiva en tareas de generación de texto, y con soporte de contexto largo (probado hasta 131.072 tokens con cachés KV en Q8). La licencia Apache 2.0 facilita su uso comercial, aunque al ser un derivado comunitario no cuenta con garantías de calidad del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5) con cabeza de predicción multi-token (MTP); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (~9,2 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Probado hasta 131.072 tokens con cachés KV en Q8; el contexto efectivo depende de memoria y runtime (ejemplo de servidor: 8.192 tokens) |
| Tipos de cuantizacion | Q8_0 (pesos principales), F32 para tensores seleccionados |
| Idiomas soportados | No disponible (no declarados en la model card ni en los metadatos) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (un único archivo de 9,79 GB; repo de 9,8 GB) |

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3.5 con 9,2 mil millones de parámetros, derivado de los pesos BF16 originales de Qwen/Qwen3.5-9B. Incluye una cabeza de predicción multi-token (MTP), cuyos tensores permanecen sin cambios respecto a la exportación Q8_0 no modificada. La edición comunitaria consistió en una modificación direccional de pesos sobre 48 matrices de salida en los bloques 6 a 29, orientada a reducir rechazos. Una comparación byte a byte con la exportación Q8_0 original muestra 346 de 394 tensores idénticos.

La cuantización Q8_0 retiene ciertos tensores en F32, y la plantilla Jinja de chat va embebida en el GGUF. La plantilla añade una instrucción de redacción concisa cuando no se proporciona mensaje de sistema ni herramientas; los clientes que definen sus propias instrucciones pueden observar comportamientos distintos. El nombre de modelo almacenado internamente conserva la etiqueta de origen "Qwen3.5 9B BF16". No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional con respuestas directas, gracias a la edición direccional de pesos que reduce rechazos.
- Razonamiento y resolución de preguntas mixtas (evaluado localmente con 20 de 24 respuestas correctas en un conjunto mixto con el modo de pensamiento desactivado).
- Generación de código en Python (15 de 32 respuestas correctas en la evaluación local del autor, frente a 13 del Q8_0 sin modificar).
- Modo de pensamiento (thinking) heredado de Qwen3.5, que puede consumir todo el presupuesto de tokens sin devolver respuesta final en algunos casos.
- Soporte de plantilla de chat Jinja con instrucciones de sistema y herramientas (tools), aunque la plantilla embebida añade una instrucción de redacción concisa cuando no se aportan.
- Predicción multi-token (MTP) para decodificación especulativa en runtimes compatibles.
- Contexto largo: probado hasta 131.072 tokens con cachés KV en Q8.
- Capacidades multilingües: no disponibles (idiomas no declarados).
- Visión: no incluida; esta distribución es solo para inferencia de texto y no incorpora proyector de visión.

## Casos de uso

- Asistente local de generación de texto en estación de trabajo: con 9,8 GB de archivo GGUF y cuantización Q8_0, puede ejecutarse en una GPU consumer de 24 GB (por ejemplo, RTX 4090) o en CPU con llama.cpp, ofreciendo respuestas directas para tareas de redacción y consulta sin depender de la nube.
- Atención al cliente automatizada: la ventana de contexto probada hasta 131.072 tokens permite gestionar conversaciones multi-turno extensas con historial completo, manteniendo coherencia en diálogos largos cuando la memoria lo permite.
- Generación de código en pipelines de desarrollo: el modelo produce código Python y puede integrarse en flujos locales con llama-server, con revisión humana obligatoria antes de aplicar cambios en producción dado el riesgo de errores.
- Análisis de documentos extensos: con contexto largo y cachés KV en Q8, es adecuado para resumir o extraer información de contratos, informes o documentación técnica de decenas de miles de tokens en entornos con memoria suficiente.
- Prototipado de agentes locales: la plantilla Jinja con soporte de herramientas y el formato GGUF compatible con endpoints permiten montar agentes multi-paso en local, aunque el autor recomienda aprobación humana para herramientas con efectos externos.
- Evaluación de modelos abliterados en investigación: sirve como caso de estudio para medir el efecto de ediciones direccionales de pesos sobre rechazos, precisión y seguimiento de instrucciones, comparándolo con la exportación Q8_0 sin modificar (346 de 394 tensores idénticos como línea base).
- Inferencia sin conexión en entornos aislados: al ser un archivo único verificable con SHA256SUMS y licencia Apache 2.0, encaja en despliegues air-gapped donde no se permite acceso a APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandarizados (MMLU, HumanEval, GSM8K) en la información disponible. El autor solo reporta una comparación local pequeña con el modo de pensamiento desactivado:

| Evaluación local (thinking off) | Direct (este modelo) | Q8_0 sin modificar |
|---|---|---|
| Preguntas mixtas (24) | 20 correctas | 21 correctas |
| Preguntas de salida Python (32) | 15 correctas | 13 correctas |

El propio autor advierte que estos resultados no establecen una mejora general de calidad ni garantizan respuestas sin restricciones.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 9,79 GB; con cachés KV en Q8 y contexto de 8.192 tokens se requieren aproximadamente 11-13 GB de VRAM; con contexto de 131.072 tokens la memoria necesaria crece sustancialmente y depende del runtime.
- GPU recomendadas: RTX 4090 (24 GB) para contexto moderado y alto rendimiento; A100 o H100 para contextos muy largos (131.072 tokens) y despliegue en servidor.
- GPU consumer: cabe en tarjetas de 16 GB o más con contexto moderado; en tarjetas de 12 GB es ajustado con contexto corto; en 8 GB no cabe la cuantización Q8_0 completa.
- Opciones de despliegue: llama.cpp (llama-server con `--jinja -c 8192`), cualquier runtime GGUF que soporte la arquitectura Qwen3.5 y su plantilla Jinja; compatibilidad con endpoints declarada en los tags.
- Latencia y throughput estimados: no disponibles (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Direct-Q8_0-GGUF (este) | 9,2 mil millones | Hasta 131.072 tokens probados | 20/24 mixtas, 15/32 Python (evaluación local del autor) | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,2 mil millones | No disponible en la información | 21/24 mixtas, 13/32 Python (exportación Q8_0, evaluación local del autor) | Apache 2.0 | Pesos originales en Hugging Face (referencia c202236235762e1c871ad0ccb60c8ee5ba337b9a) |
| Exportación Q8_0 sin modificar de Qwen3.5-9B | 9,2 mil millones | No disponible | 21/24 mixtas, 13/32 Python (evaluación local del autor) | Apache 2.0 | No disponible como artefacto concreto en esta ficha |

No se dispone de datos de benchmarks estandarizados ni de comparaciones con otros modelos de la misma categoría (como Llama o Mistral de ~8-9B) en la información proporcionada.

## Limitaciones y advertencias

- La edición direccional de pesos puede reducir rechazos, pero también alterar la precisión, el tono y el seguimiento de instrucciones; el autor no garantiza respuestas sin restricciones ni una mejora general de calidad.
- Riesgo de alucinación: el modelo puede producir salidas ofensivas, inexactas o engañosas; se recomienda revisar el texto y el código generados antes de usarlos.
- Modo de pensamiento: en ocasiones consume todo el presupuesto de tokens sin devolver una respuesta final.
- Comportamiento dependiente de la plantilla: la plantilla Jinja embebida añade una instrucción de redacción concisa cuando no hay mensaje de sistema ni herramientas; clientes que definen sus propias instrucciones pueden obtener comportamientos distintos.
- Idiomas soportados no declarados: no hay garantía documentada de cobertura multilingüe más allá del comportamiento heredado del modelo base.
- Sin capacidades de visión: esta distribución no incluye proyector de visión.
- Herramientas con efectos externos: el autor recomienda aprobación humana obligatoria antes de ejecutar acciones con efectos secundarios.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un derivado comunitario sin soporte oficial del equipo Qwen; las modificaciones de pesos, cuantización y plantilla son responsabilidad del autor comunitario.
- El nombre de modelo almacenado internamente ("Qwen3.5 9B BF16") no refleja la cuantización real Q8_0, lo que puede confundir en herramientas que lo muestren.

## Enlaces

- Hugging Face: https://huggingface.co/rana718/Qwen3.5-9B-Direct-Q8_0-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Archivo SHA256SUMS: https://huggingface.co/rana718/Qwen3.5-9B-Direct-Q8_0-GGUF/blob/main/SHA256SUMS
- Licencia: https://huggingface.co/rana718/Qwen3.5-9B-Direct-Q8_0-GGUF/blob/main/LICENSE
