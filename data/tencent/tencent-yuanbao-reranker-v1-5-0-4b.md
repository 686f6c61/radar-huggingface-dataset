# tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B

## Resumen

Yuanbao-Reranker v1.5 0.4B es un reranker denso pointwise desarrollado por Tencent, publicado en Hugging Face bajo el identificador `tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B`. No es un modelo generativo de propósito general, sino un cross-encoder especializado en reordenar candidatos recuperados por un sistema de búsqueda o RAG: recibe una consulta y un documento y emite una puntuación de relevancia. Su interés práctico reside en que ofrece calidad de ranking cercana a la de su predecesor de 0,596B con un 31% menos de parámetros.

El modelo se obtiene podando estructuralmente un checkpoint ya entrenado de Yuanbao-Reranker v1 (0,596B, 28 capas) en dos ejes: el ancho de la FFN (de 3072 a 2560) y la profundidad (de 28 a 18 capas, conservando un prefijo contiguo). Posteriormente se recupera la calidad de ranking mediante un objetivo de entrenamiento sensible al ranking a la profundidad completa del modelo fuente. El resultado es una arquitectura Qwen3 densa estándar, sin máscaras ni kernels dispersos ni código personalizado, que carga con `transformers` y se sirve en cualquier stack compatible con Qwen3.

Con 410.155.520 parámetros reales, pesos en bfloat16 (0,76 GiB) y vocabulario de 151.669 tokens, está pensado para entornos de producción con requisitos de latencia y memoria ajustados, donde un reranker de 0,6B o superior resulta demasiado costoso por consulta. Soporta inglés, chino y contenido multilingüe, y se distribuye bajo una licencia propia de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso (Qwen3), cross-encoder pointwise |
| Parametros totales | 410.155.520 (0,410B; embedding atado contado una vez) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bfloat16) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | tencent-yuanbao-reranker-license (license: other) |
| Formato de pesos | safetensors (0,76 GiB, bfloat16) |

Datos arquitectónicos adicionales: hidden size 1024, dimensión de cabeza 128, 16 cabezas de consulta y 8 cabezas KV, FFN intermedia de 2560, 18 capas, vocabulario de 151.669. Los FLOPs del decoder a T=2048 retienen el 59,21% del modelo fuente; los parámetros retienen el 68,84%.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder denso de tipo Qwen3, sin mecanismos de atención dispersa ni kernels personalizados. El modelo se construye en dos fases: primero se poda estructuralmente el checkpoint de Yuanbao-Reranker v1 (0,596B, 28 capas) reduciendo el ancho de la FFN de 3072 a 2560 y eliminando las últimas 10 capas (se conserva un prefijo contiguo de 18); después se aplica una recuperación de calidad con un objetivo de ranking a la profundidad completa del modelo fuente. Las dimensiones de hidden size (1024), cabeza (128) y el número de cabezas de consulta (16) y KV (8) se mantienen intactas.

El entrenamiento combina poda estructurada y destilación de conocimiento, según las etiquetas del repositorio. El modelo puntúa de forma pointwise: para cada par consulta-documento se construye un prompt con plantilla propia (distinta de la de Qwen3) y se leen los logits de los tokens `yes` (id 9693) y `no` (id 2152) en la última posición. La puntuación final es `sigmoid(z_yes - z_no)`, equivalente en ordenación a `softmax([z_no, z_yes])[yes]`. La plantilla v1 emite un bloque de cuatro saltos de línea como señal de respuesta, de modo que la secuencia de servicio termina con cinco saltos de línea contando el del encabezado del asistente; usar la plantilla de Qwen3 altera silenciosamente la secuencia de tokens y, por tanto, la puntuación.

## Capacidades

- Puntuación de relevancia consulta-documento mediante cross-encoder pointwise, con salida en el rango [0, 1].
- Reordenación de candidatos recuperados por un modelo de embeddings (el protocolo de evaluación usa Top-100 recuperados por Qwen3-Embedding-0.6B).
- Soporte de instrucción configurable por consulta mediante el campo `Instruct` del prompt; por defecto, "Given a web search query, retrieve relevant passages that answer the query".
- Capacidad multilingüe declarada (en, zh, multilingual), evaluada en paneles como MMTEB-R y MLDR.
- Evaluado también en dominios de código (panel MTEB-Code), lo que indica uso previsto en recuperación sobre documentación técnica y código.
- No soporta tool calling, agentes, visión ni audio: es un modelo de ranking, no un generador de propósito general.
- No dispone de modo thinking ni de razonamiento multi-paso; la decisión se toma en un único forward pass por candidato.

## Casos de uso

- Reordenación en pipelines RAG: tras una recuperación inicial de 50-100 fragmentos con un modelo de embeddings, el reranker puntúa cada par consulta-fragmento y reordena; su coste de 0,410B permite ejecutarlo en cada consulta sin disparar la latencia del pipeline.
- Búsqueda web y motores internos de documentación: el modelo está entrenado con la instrucción por defecto de recuperación de pasajes web y evalúa en BEIR y MMTEB-R, por lo que encaja como segunda etapa de un buscador corporativo.
- Atención al cliente con base de conocimiento: reordenar artículos candidatos antes de pasarlos al LLM generador reduce el contexto irrelevante y, con ello, las alucinaciones y el coste por token de entrada.
- Recuperación sobre código y documentación técnica: el panel MTEB-Code del protocolo de evaluación mide específicamente este escenario, útil para asistentes de desarrollo que buscan en repositorios y APIs.
- Filtrado y deduplicación de resultados: la puntuación continua permite fijar umbrales para descartar candidatos poco relevantes antes de etapas posteriores más costosas.
- Despliegue en entornos con GPU de gama media: al ser un Qwen3 denso estándar de 0,410B en bfloat16 (0,76 GiB de pesos), puede servirse en una única GPU consumer, lo que facilita reranking on-premise sin infraestructura dedicada.
- Evaluación comparativa de recuperadores: como cross-encoder independiente del generador, sirve para medir la calidad de distintas estrategias de chunking o de distintos modelos de embeddings en un banco de pruebas controlado.

## Benchmarks y rendimiento

Protocolo de cinco paneles de Yuanbao-Reranker v1: reordenación del Top-100 recuperado por Qwen3-Embedding-0.6B, MTEB v1.38.9, inferencia en FP16, métrica nDCG@10 × 100.

| Modelo | Params | CMTEB-R | MMTEB-R | BEIR | MLDR | MTEB-Code | Media | Δ vs este |
| :--- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Yuanbao-Reranker v1.5 0.4B (este modelo, referencia) | 0,410 | 75,32 | 69,42 | 59,53 | 68,05 | 75,19 | 69,50 | — |
| Yuanbao-Reranker v1 0.6B (publicado) | 0,596 | 75,60 | 70,49 | 61,30 | 68,94 | 78,44 | 70,96 | +1,46 |
| Qwen3-Reranker-0.6B (publicado) | 0,596 | 71,43 | 65,61 | 59,61 | 66,89 | 73,03 | 67,32 | −2,18 |
| Qwen3-Reranker-0.6B I+L, misma forma 0,410B | 0,410 | 74,33 | 68,88 | 59,15 | 67,75 | 75,37 | 69,10 | −0,40 |
| Qwen3-Reranker-0.6B I+H+L, 0,382B | 0,382 | 73,65 | 67,74 | 58,56 | 67,85 | 72,48 | 68,06 | −1,44 |

Las diferencias positivas indican que la fila supera a este checkpoint. La comparación válida es la de igual número de parámetros (fila I+L, 0,410B), donde este modelo gana por 0,40 puntos. Frente a su predecesor de 0,596B cede 1,46 puntos a cambio de un 31% menos de parámetros. La mayor pérdida por panel se concentra en MTEB-Code (−3,25 frente al predecesor, según el texto de la model card, que queda truncado).

## Requisitos de hardware

- VRAM para inferencia: aproximadamente 0,76 GiB solo para pesos en bfloat16; con overhead de activaciones y tokenizador, un entorno de 2-4 GiB por instancia es suficiente para lotes pequeños.
- GPU recomendadas: cualquier GPU con soporte bfloat16, incluidas RTX 4090, RTX 3090, L4, A10, A100 y H100; para alto throughput, A100/H100 con lotes grandes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 4-6 GiB de VRAM libre; también es viable en CPU para volúmenes moderados.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (ruta de referencia de la model card); al ser arquitectura Qwen3 estándar, es compatible con stacks que sirvan Qwen3 (vLLM, TGI, llama.cpp/Ollama si convierten los pesos a GGUF).
- Consideraciones de batching: el padding debe ser por la izquierda (`tokenizer.padding_side = "left"`), ya que la decisión se lee en la posición `-1`; el padding por la derecha lee los logits de un token de relleno y corrompe la puntuación.
- Latencia y throughput: no disponibles en la información proporcionada. Como referencia estructural, los FLOPs del decoder a T=2048 son el 59,21% del modelo fuente de 0,596B.

## Comparativa con modelos similares

| Modelo | Params | Contexto | Media 5 paneles | Licencia | Disponibilidad |
| :--- | ---: | ---: | ---: | :--- | :--- |
| Yuanbao-Reranker v1.5 0.4B | 0,410B | no disponible | 69,50 | tencent-yuanbao-reranker-license | Hugging Face |
| Yuanbao-Reranker v1 0.6B | 0,596B | no disponible | 70,96 | licencia Tencent Yuanbao | Hugging Face |
| Qwen3-Reranker-0.6B | 0,596B | no disponible | 67,32 | no disponible en la información | Hugging Face |
| Qwen3-Reranker-0.6B podado a 0,410B (I+L) | 0,410B | no disponible | 69,10 | no disponible en la información | derivado, no publicado como checkpoint |

Frente a Qwen3-Reranker-0.6B completo, este modelo es un 31% más pequeño y aun así 2,18 puntos superior en la media del protocolo. Frente a su propio predecesor, la elección es explícita: 1,46 puntos de calidad a cambio de 0,186B menos de parámetros.

## Limitaciones y advertencias

- Solo se realizó una ejecución de recuperación por objetivo, sin variabilidad entre semillas ni estimación de significancia; diferencias de unas pocas décimas de punto quedan dentro de la variación entre ejecuciones.
- La media de cinco paneles es un resumen, no una cota por panel; la mayor pérdida se da en MTEB-Code, por lo que su uso en recuperación de código debe validarse con datos propios.
- La plantilla de prompt es la de Yuanbao v1, no la de Qwen3; usar la plantilla de Qwen3 altera la secuencia de tokens y las puntuaciones de forma silenciosa.
- El padding por la derecha produce puntuaciones incorrectas; es obligatorio el padding por la izquierda en modo batch.
- Licencia `tencent-yuanbao-reranker-license` (license: other): es necesario revisar el texto de LICENSE antes de cualquier uso comercial; no es una licencia open source estándar.
- Idiomas declarados: inglés, chino y multilingüe; no hay datos publicados sobre rendimiento en castellano específicamente.
- Riesgo de sesgo y de calibración: no se documentan análisis de sesgo ni curvas de calibración de las puntuaciones; los umbrales deben ajustarse empíricamente por dominio.
- Es un modelo de ranking, no un generador: no debe usarse para producir respuestas, y su salida es una puntuación, no texto.
- La longitud de contexto no se especifica en la información disponible; conviene truncar documentos largos antes de puntuar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B
- Licencia del modelo: https://huggingface.co/tencent/Tencent-Yuanbao-Reranker-v1.5-0.4B/blob/main/LICENSE
- Tencent (sitio corporativo): https://www.tencent.com/
- Tencent en Wikipedia: https://en.wikipedia.org/wiki/Tencent
- Paper, blog o repositorio específicos del modelo: no disponibles en la información proporcionada.
