# TORNADOGE/gemma-4-e4b-tweet-GGUF

## Resumen

Gemma 4 E4B Tweet es un ajuste fino (fine-tuning) del modelo google/gemma-4-E4B-it orientado a una tarea muy concreta: convertir una nota breve y desordenada ("spark") en un tuit publicable. Lo desarrolla el usuario TORNADOGE y se distribuye principalmente como GGUF cuantizado Q4_K_M (5,3 GB) para su uso local en LM Studio o llama.cpp, además de incluir el adaptador LoRA (rango 16) y los scripts de entrenamiento, fusión y evaluación.

El modelo parte de la familia Gemma 4 de Google, con 7.518.069.290 parámetros totales según los pesos en safetensors del repositorio. El ajuste se realizó con Unsloth en 4 bits sobre una única RTX 4070 Super (12 GB), con LoRA de rango 16 y alpha 16 aplicado solo a las capas de atención y MLP del modelo de lenguaje, durante 3 épocas y 234 pasos con una tasa de aprendizaje de 2e-4.

Su relevancia es acotada pero clara: es una alternativa local e independiente a un modelo propietario de generación de tuits (Inkling-2-Mini, alojado en Tinker y no descargable), entrenado sobre el mismo conjunto de datos abierto. Está pensado exclusivamente para inglés y para la tarea de redacción de tuits, no como un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 4), ajuste fino con LoRA sobre el modelo de lenguaje |
| Parametros totales | 7.518.069.290 (pesos en safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (5,3 GB); adaptador LoRA en precisión de entrenamiento |
| Idiomas soportados | Inglés (en) |
| Licencia | Gemma Terms of Use (modelo derivado de Gemma 4); datos de entrenamiento MIT |
| Formato de pesos | safetensors, GGUF, LoRA (adaptador) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del base google/gemma-4-E4B-it (cargado en 4 bits con Unsloth) mediante un adaptador LoRA de rango 16 y alpha 16, aplicado exclusivamente a las capas de atención y MLP del modelo de lenguaje. El entrenamiento consistió en 3 épocas y 234 pasos, con tasa de aprendizaje 2e-4 y tamaño de lote efectivo 8. La función de pérdida cubre únicamente el tuit generado, no el prompt, lo que concentra el aprendizaje en el estilo de salida. Todo el entrenamiento se ejecutó en una sola RTX 4070 Super de 12 GB.

Los datos provienen del split "open writer" del dataset poseljacob/tweet-human-vs-ai-v5 (licencia MIT), que empareja 619 notas breves ("sparks") con los tuits reales que sus autores escribieron a partir de ellas. El conjunto procede del proyecto Inkling-2-Mini tweet writer. No se menciona en la información disponible el uso de RLHF, DPO ni de datos adicionales más allá de ese split.

## Capacidades

- Generación de tuits a partir de una nota breve: recibe una única instrucción que empieza por `Spark:` y devuelve un tuit redactado.
- Generación de quote tweets: admite un formato en el que primero se incluye el texto citado y después la nota.
- Estilo conversacional y casual en inglés, alineado con el registro de Twitter.
- No está pensado para razonamiento multi-paso, código, matemáticas, visión ni tool calling; la información disponible no indica soporte para ninguna de estas capacidades.
- El modo "thinking" debe desactivarse (`reasoning_effort: "none"`), ya que el modelo se entrenó sin él.

## Casos de uso

- Redacción asistida de tuits para equipos de producto: dada una nota como "shipped dark mode today, took 3 weekends", el modelo produce un tuit listo para publicar con el tono adecuado, sin necesidad de reescribir manualmente.
- Automatización de borradores en herramientas de gestión de redes: integrado vía llama.cpp o LM Studio, puede generar borradores a partir de notas internas antes de la revisión humana.
- Generación de quote tweets: el formato con el texto citado primero permite crear respuestas citadas coherentes con la publicación original.
- Prototipado local sin dependencia de la nube: al ser un GGUF de 5,3 GB ejecutable en una GPU de consumo, sirve para experimentar con generación de contenido sin enviar datos a servicios externos.
- Evaluación de estilo y detección humano-vs-IA: el modelo y su comparación con el base resultan útiles para estudiar cómo los detectores (ModernBERT, RoBERTa) puntúan textos generados frente a reales.
- Base para nuevos ajustes: el adaptador LoRA y los scripts incluidos permiten reentrenar o adaptar el modelo a otros estilos o cuentas concretas partiendo de este punto.

## Benchmarks y rendimiento

La model card incluye una evaluación cualitativa sobre 71 sparks reservados (de 10 autores no vistos), ejecutando ambos modelos como GGUF Q4_K_M en LM Studio, con thinking desactivado y temperatura 0,8:

| Métrica | Tuits reales | Gemma 4 E4B base | Este modelo |
|---|---:|---:|---:|
| Longitud media (caracteres) | 186 | 995 | 255 |
| Respuestas con hashtag | 0 | 69 | 0 |
| Respuestas con guion em/en | 0 | 26 | 2 |
| Respuestas con emoji | 3 | 35 | 7 |
| Respuestas con saltos de línea | 34 | 71 | 63 |

Además, los detectores humano-vs-IA del autor del dataset (ModernBERT y RoBERTa) puntuaron las respuestas largas del modelo base como más humanas (77,8%) que los tuits reales (64,6%), un resultado que el autor descarta por estar fuera de la distribución de entrenamiento de los detectores. Este modelo obtuvo 64,6%, igual que los tuits reales. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-8 GB con la cuantización Q4_K_M de 5,3 GB, incluyendo overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM; el propio entrenamiento se hizo en una RTX 4070 Super de 12 GB.
- Cabe en GPU de consumo: sí, en tarjetas tipo RTX 3060 Ti/4060 Ti (8 GB), RTX 4070/4070 Super (12 GB), RTX 4080/4090 (16-24 GB), entre otras.
- Opciones de despliegue: LM Studio, llama.cpp; el adaptador LoRA también puede cargarse sobre unsloth/gemma-4-E4B-it.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B Tweet (este) | 7.518.069.290 | no disponible | Generación de tuits en inglés | Gemma Terms of Use | Hugging Face (GGUF + LoRA) |
| google/gemma-4-E4B-it (base) | no disponible | no disponible | Modelo generalista | Gemma Terms of Use | Hugging Face |
| Inkling-2-Mini tweet writer | no disponible | no disponible | Generación de tuits | no disponible | Solo en Tinker, no descargable |

Frente al base, este modelo produce tuits de longitud cercana a la real (255 vs 186 caracteres) y evita hashtags y guiones, mientras que el base genera posts largos y analíticos. Frente a Inkling-2-Mini, es una versión local e independiente entrenada sobre los mismos datos, pero no se dispone de métricas comparativas directas entre ambos.

## Limitaciones y advertencias

- Usa más saltos de línea que las personas: 63 de 71 respuestas frente a 34 de 71 tuits reales.
- A veces añade un emoji o una frase hecha como "I strongly recommend".
- Puede escribir desde el punto de vista equivocado, por ejemplo como creador de un producto cuando la nota era la queja de un usuario.
- Se detectó un carácter cirílico "С" dentro de "MCP" en una respuesta.
- Aproximadamente el 21% de los tuits de entrenamiento provienen de una sola cuenta, por lo que la voz se inclina hacia el estilo casual de ese autor.
- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- La licencia Gemma Terms of Use impone restricciones al uso comercial de los pesos derivados; conviene revisarlas antes de desplegar en producción.
- Riesgo de alucinación y de sesgo estilístico derivado del dataset, que no se ha evaluado de forma sistemática en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TORNADOGE/gemma-4-e4b-tweet-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo base usado en entrenamiento: https://huggingface.co/unsloth/gemma-4-E4B-it
- Dataset: https://huggingface.co/datasets/poseljacob/tweet-human-vs-ai-v5
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
