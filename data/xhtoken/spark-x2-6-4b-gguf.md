# XHToken/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B es un modelo de lenguaje compacto de 4.447 millones de parámetros (aproximadamente 4,4B) desarrollado por XHToken, orientado a despliegue en dispositivo (on-device) y flujos de trabajo agénticos. Esta ficha corresponde a la variante cuantizada en formato GGUF, publicada bajo licencia Apache 2.0 y con soporte para inglés y chino. El modelo es la evolución de Spark-X2.5-4B y conserva exactamente la misma arquitectura, logrando sus mejoras mediante un post-entrenamiento refinado.

La propuesta diferencial del modelo es su enfoque en tareas reales de agente: extracción estructurada de campos, uso de herramientas, planificación multi-paso y verificación dirigida, con un mecanismo de "presupuesto de razonamiento" configurable en tres niveles (none, low, high). Esto permite ajustar latencia, coste de inferencia y calidad de razonamiento de forma dinámica según la tarea.

El modelo declara alcanzar rendimiento de referencia entre modelos de tamaño similar e incluso igualar o superar a modelos de ~9B en varios benchmarks, aunque la información proporcionada no incluye las cifras numéricas concretas. Su formato GGUF y su compatibilidad con llama.cpp y Ollama lo sitúan como candidato para despliegues locales y en el borde.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (misma arquitectura que Spark-X2.5-4B; detalles internos no disponibles) |
| Parámetros totales | 4.447.623.680 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la model card menciona capacidades de contexto largo sin cifra) |
| Tipos de cuantización | GGUF (variantes Q4_K_M, Q5_K_M mencionadas en discusiones; catálogo completo no disponible) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo cuantizado); modelo base en safetensors |

## Arquitectura y entrenamiento

Spark-X2.6-4B mantiene la arquitectura de su predecesor Spark-X2.5-4B, sin cambios estructurales; las ganancias de capacidad provienen íntegramente de un post-entrenamiento mejorado. La model card no detalla la composición del dataset, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. Sí se destaca el desarrollo de capacidades en código, agentes, contexto largo, multilingüismo y razonamiento como resultado de ese post-entrenamiento.

La innovación técnica más destacada es el control del presupuesto de razonamiento: el modelo expone tres niveles (none, low, high) que permiten a la aplicación decidir si el modelo razona antes de responder y con qué profundidad. En runtimes compatibles con llama.cpp se configura mediante `chat_template_kwargs.enable_thinking` y `thinking_budget_tokens`. La model card advierte que el presupuesto de generación cubre tanto el razonamiento como la respuesta final, y que una salida vacía o truncada debe tratarse como resultado incompleto.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento con modo "thinking" configurable en tres niveles (none, low, high).
- Capacidades de código y ingeniería de software, con mejoras sustanciales respecto a X2.5.
- Flujos agénticos: uso complejo de herramientas, planificación multi-paso y verificación dirigida.
- Extracción estructurada de campos y generación de JSON validable.
- Capacidades de contexto largo (sin cifra concreta publicada).
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con endpoints OpenAI (`endpoints_compatible`) y con llama.cpp / Ollama.
- Capacidad de operar como subagente con presupuestos de razonamiento separados por fase.

## Casos de uso

- Extracción estructurada de campos en pipelines de datos: con thinking desactivado y un límite de salida dimensionado al JSON esperado, el modelo devuelve JSON parseable en pocas decenas de tokens (la model card reporta 23 tokens generados en una prueba de extracción con thinking off).
- Verificación dirigida en flujos de agente: enviar solo los campos marcados y su evidencia de origen con un presupuesto de razonamiento de 16–64 tokens, útil para validar resultados parciales sin disparar el coste.
- Asistencia de código en local: generación y revisión de código en entornos de desarrollo sin conexión, aprovechando su tamaño compacto y su mejora en tareas de software engineering.
- Agentes autónomos de escritorio o móvil: planificación multi-paso y uso de herramientas en dispositivos con recursos limitados, gracias a su orientación on-device.
- Automatización de clasificación y copia de identificadores: tareas deterministas donde conviene thinking off para minimizar latencia y evitar salidas vacías.
- Procesamiento de documentos largos en inglés o chino: resumen y extracción sobre contextos extensos, apoyándose en sus capacidades de contexto largo.
- Chat de atención al cliente bilingüe (en/zh): conversaciones multi-turno con control de latencia mediante el nivel de razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados numéricos de benchmarks en la información disponible. La model card incluye gráficos comparativos (agent, code, math, general y knowledge) frente a modelos on-device de tamaño similar como Qwen3.5-4B y Gemma-E4B, y afirma rendimiento de referencia en su categoría, igualando o superando a modelos de ~9B en varios benchmarks, pero sin cifras extraíbles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un modelo de ~4,4B, las cuantizaciones Q4_K_M y Q5_K_M son las referenciadas en las discusiones y permiten inferencia en GPU de consumo, aunque no se publican cifras exactas de VRAM.
- GPU recomendadas: no disponibles en la información proporcionada; por tamaño, el modelo está pensado para despliegue en el borde y en hardware de consumo.
- Cabe en GPU de consumo: sí, según el enfoque on-device del modelo y las pruebas con llama.cpp y Ollama citadas (Q4_K_M, Q5_K_M).
- Opciones de despliegue: llama.cpp (incluida su API compatible con OpenAI), Ollama (con `options.num_predict` como límite de salida), y runtimes compatibles con endpoints OpenAI.
- Latencia y throughput: no disponibles; la model card afirma eficiencia de inferencia a la par o mejor que Qwen3.5-4B y Gemma-E4B, sin cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Spark-X2.6-4B | ~4,4B | no disponible | Apache 2.0 | GGUF y safetensors en HF | Orientado a agentes on-device; thinking configurable |
| Qwen3.5-4B | ~4B | no disponible | no disponible en esta ficha | no disponible | Referencia de eficiencia citada por el autor |
| Gemma-E4B | no disponible | no disponible | no disponible en esta ficha | no disponible | Referencia de eficiencia citada por el autor |

Los datos de rendimiento comparativo proceden únicamente de las afirmaciones del autor; no se dispone de cifras verificables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Riesgo documentado de salidas vacías o truncadas en modo thinking: en la discusión GGUF #12, una réplica independiente en llama.cpp con Q5_K_M devolvió contenido final vacío en 9 de 10 turnos con 1.024 o 2.048 tokens generados por turno.
- En la discusión 4B #70, una prueba con Q4_K_M y Ollama 0.40.19 registró un turno con thinking activado que alcanzó 6.000 tokens sin respuesta final.
- En una prueba local con Q4_K_M y llama.cpp con tope de 64 tokens, el nivel High agotó el presupuesto en razonamiento y dejó la respuesta final vacía; con Off devolvió el JSON esperado en 23 tokens.
- El presupuesto de generación incluye el razonamiento, por lo que un límite mal dimensionado puede impedir la respuesta final.
- Riesgo de alucinación no cuantificado; la model card recomienda verificar la evidencia citada contra su fuente.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de las cuantizaciones de terceros.
- En producción, validar siempre el JSON y tratar salidas vacías o con parada por longitud como incompletas.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Guía de presupuesto de razonamiento: ./THINKING-BUDGET.md
- FAQ de despliegue y thinking: ./FAQ.md
- Informe de subagente (discusión): https://huggingface.co/XHToken/Spark-X2.6-4B/discussions/29#6b173a88edbea5398d304d2c
- Discusión GGUF #12: https://huggingface.co/XHToken/Spark-X2.6-4B-GGUF/discussions/12#6b0fb88e96a51ae538d9afd7
- Discusión 4B #70: https://huggingface.co/XHToken/Spark-X2.6-4B/discussions/70
- Guía rápida DSpark: https://huggingface.co/XHToken/Spark-X2.6-4B-DSpark-GGUF#quick-start-on-cpu
- Slack: https://join.slack.com/t/tokenspark/shared_invite/zt-432qf8l2f-5~dLyXv8uETr0P0UuC07nw
- Discord: https://discord.gg/kTDE2Hg8aw
- YouTube: https://www.youtube.com/@SparkLLM
- dev.to: https://dev.to/sparkllm
- Bluesky: https://bsky.app/profile/sparkllm.bsky.social
- X: https://x.com/sparkllm
- Zhihu: https://www.zhihu.com/people/zhiikz7qh7m
