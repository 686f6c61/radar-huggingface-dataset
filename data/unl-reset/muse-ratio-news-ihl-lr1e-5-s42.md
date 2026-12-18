# unl-reset/muse-ratio-news-ihl-lr1e-5-s42

## Resumen

`unl-reset/muse-ratio-news-ihl-lr1e-5-s42` es un checkpoint experimental de tipo "merged" derivado de `muse-bench/MUSE-news_target`, un modelo de la familia Llama con 6.738.415.616 parámetros totales (aproximadamente 6,7 mil millones). Lo publica el usuario `unl-reset` dentro del ecosistema del benchmark MUSE (Machine Unlearning Six-way Evaluation), que evalúa técnicas de desaprendizaje (unlearning) en modelos de lenguaje. El modelo se ha ajustado con el dataset `muse-bench/MUSE-News` durante 9 épocas con una tasa de aprendizaje de 1e-5 y semilla 42.

El interés de este checkpoint es metodológico: forma parte de una línea de experimentos sobre desaprendizaje de datos en dominios de noticias, y el autor declara explícitamente que se seleccionó de forma retrospectiva sobre el propio benchmark, sin split de validación independiente, y que no garantiza la eliminación de ningún dato concreto. No es un modelo pensado para producción, sino una pieza de investigación reproducible.

La relevancia actual radica en que el desaprendizaje de modelos es un área activa por requisitos regulatorios (derecho al olvido, RGPD) y por la necesidad de retirar datos contaminados o con derechos de autor de los pesos. Este checkpoint permite reproducir y auditar una configuración concreta (ratio, learning rate, semilla) dentro de ese marco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Llama (derivado de `muse-bench/MUSE-news_target`) |
| Parametros totales | 6.738.415.616 (~6,7 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; al ser pesos safetensors de un modelo Llama de 6,7B, son aplicables cuantizaciones estándar del ecosistema (GGUF, GPTQ, AWQ) aunque no están publicadas por el autor |
| Idiomas soportados | No disponible |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors (librería transformers) |
| Tamano del repo | 13,5 GB |
| Modelo base | muse-bench/MUSE-news_target |
| Dataset de ajuste | muse-bench/MUSE-News |
| Epocas | 9 |
| Learning rate | 1e-5 |
| Semilla | 42 |

## Arquitectura y entrenamiento

La arquitectura corresponde a un transformer decoder-only de la familia Llama, según los tags del Hub (`llama`) y la librería `transformers`. El número de parámetros (6.738.415.616) es consistente con un modelo Llama de aproximadamente 6,7B, típico de la variante Llama-2-7B o de un modelo derivado de ella. No se dispone de información detallada sobre la configuración exacta de capas, dimensiones de atención, tipo de normalización ni función de activación en la información proporcionada.

El entrenamiento es un ajuste fino (fine-tuning) sobre el checkpoint `muse-bench/MUSE-news_target` usando el dataset `muse-bench/MUSE-News`, con 9 épocas, learning rate de 1e-5 y semilla 42. El autor indica que el checkpoint es un "standalone merged checkpoint", lo que sugiere que se ha fusionado algún adaptador (posiblemente LoRA) con los pesos base para producir un modelo autónomo. La model card menciona un "Retain threshold satisfied: True", es decir, se ha comprobado que se cumple un umbral de retención de conocimiento tras el desaprendizaje. No se documenta el uso de RLHF, DPO ni otras técnicas de alineación, ni el número de tokens de entrenamiento.

La innovación técnica destacable no está en la arquitectura, sino en el procedimiento: se trata de un experimento de desaprendizaje con selección retrospectiva sobre el benchmark y sin validación independiente, lo que el propio autor advierte como limitación metodológica.

## Capacidades

- Generación de texto autoregresiva en el estilo de la familia Llama.
- Razonamiento y respuesta a instrucciones heredados del modelo base `muse-bench/MUSE-news_target`.
- Capacidad de desaprendizaje parcial de contenidos del dominio de noticias (dataset MUSE-News), según el procedimiento experimental aplicado.
- Soporte de tool calling / function calling: no disponible (no documentado).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingües: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación en desaprendizaje de modelos: el checkpoint sirve como punto de partida reproducible para comparar configuraciones (learning rate, épocas, semilla) en el benchmark MUSE-News, permitiendo medir cuánto conocimiento se olvida y cuánto se retiene.
- Auditoría de metodologías de unlearning: al declarar el autor que la selección es retrospectiva sobre el benchmark y sin split independiente, el modelo es útil para estudiar sesgos de evaluación y sobreajuste al propio benchmark.
- Reproducción de experimentos: con la semilla 42, learning rate 1e-5 y 9 épocas documentados, un investigador puede replicar el ajuste y verificar los resultados declarados.
- Estudio de cumplimiento normativo (RGPD, derecho al olvido): como caso de laboratorio para evaluar si el ajuste fino sobre un dataset de noticias reduce la memorización de contenidos concretos.
- Base para ajustes posteriores en dominio periodístico: el modelo puede servir como inicialización para tareas de generación de texto en el ámbito de noticias, aunque sin garantías de calidad en producción.
- Evaluación comparativa de checkpoints de la serie MUSE: al existir múltiples variantes con distintos hiperparámetros, permite construir tablas comparativas de rendimiento frente a retención.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara "Retain threshold satisfied: True" sin cifras concretas ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16-24 GB de VRAM.
- VRAM estimada con cuantización de 8 bits: en torno a 7-8 GB de pesos, viable en GPUs de 12-16 GB.
- VRAM estimada con cuantización de 4 bits (GGUF Q4): aproximadamente 4-5 GB de pesos, viable en GPUs consumer de 8 GB.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para inferencia en fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantización 8 bits; GPUs de 8 GB (RTX 3060 Ti, RTX 4060) para cuantización 4 bits.
- Cabe en GPU consumer: sí, en RTX 4090 sin cuantizar y en GPUs de 8-12 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`), vLLM y llama.cpp/Ollama mediante conversión a GGUF (no publicada por el autor).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| unl-reset/muse-ratio-news-ihl-lr1e-5-s42 | 6,7B | No disponible | llama2 | Desaprendizaje experimental (MUSE-News) |
| muse-bench/MUSE-news_target | No disponible en la informacion | No disponible | No disponible en la informacion | Modelo base del benchmark MUSE-News |
| Llama-2-7B (referencia de la familia) | 6,7B | 4.096 tokens (referencia estándar de la familia) | llama2 | Modelo generalista de propósito general |

La comparativa con Llama-2-7B es aproximada, ya que la información proporcionada no confirma que el modelo base sea exactamente Llama-2-7B, solo que pertenece a la familia Llama y tiene un tamaño compatible. No se dispone de datos de benchmarks para establecer comparaciones de rendimiento.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo es experimental y "no garantiza la eliminación de ningún dato concreto".
- Selección retrospectiva sobre el benchmark y ausencia de split de validación independiente: riesgo alto de sobreajuste al benchmark y de métricas infladas.
- Sesgos conocidos: no documentados, pero heredados del modelo base y del dataset MUSE-News (sesgos de género, político, geográfico propios de corpus periodísticos).
- Riesgo de alucinación: no evaluado en la información disponible; al ser un modelo de 6,7B ajustado en un dominio específico, el riesgo es comparable o superior al de un modelo generalista del mismo tamaño.
- Limitaciones de contexto: la longitud de contexto no está documentada; no debe asumirse la de Llama-2-7B sin verificación.
- Idiomas: no declarados; no se garantiza soporte multilingüe.
- Restricciones de licencia: licencia llama2 (Llama 2 Community License), con restricciones de uso comercial, umbrales de usuarios mensuales y obligaciones de atribución; revisar los términos antes de cualquier uso en producción.
- Caveat de producción: este checkpoint no está pensado para despliegue en producción; su uso previsto es la investigación en desaprendizaje.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin evidencia de uso comunitario ni validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-ihl-lr1e-5-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Benchmark MUSE: https://huggingface.co/muse-bench
