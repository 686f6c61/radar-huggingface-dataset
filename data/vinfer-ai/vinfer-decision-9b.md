# vInfer-ai/vInfer-Decision-9B

## Resumen

vInfer-Decision-9B es un modelo de decisión desarrollado por vInfer-ai que reformula tareas de clasificación, enrutamiento y extracción como un problema de probabilidad condicionada. A diferencia de un modelo generativo, recibe un estado (texto libre o JSON) junto con una o varias preguntas en lenguaje natural y devuelve, en un único forward pass, una distribución de probabilidad calibrada sobre las opciones de respuesta. No decodifica tokens, por lo que la latencia depende exclusivamente de la longitud de la entrada.

El modelo se construye sobre el backbone Qwen3.5, una arquitectura híbrida que combina Gated DeltaNet con atención clásica, y añade una cabeza de esquema ("schema head") derivada de Cloudflare Clef que lee los estados ocultos en las posiciones de la pregunta y de cada opción para puntuar todas las alternativas de forma conjunta. Esto permite responder varias preguntas sobre el mismo estado en una sola pasada y mantener coherencia probabilística entre ellas.

Con 9.075 millones de parámetros, licencia Apache 2.0 y soporte para preguntas de tipo sí/no, elección múltiple de hasta 52 opciones y valoración de 0 a 9, el modelo está pensado para decisiones operativas donde se necesita una probabilidad accionable (con umbral validable) en lugar de texto libre. Su relevancia actual radica en que ofrece una alternativa determinista y de baja latencia a los LLM generativos en pipelines de clasificación y enrutamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (Gated DeltaNet + atención) con cabeza de decisión de esquema |
| Parametros totales | 9.075.566.285 (9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors BF16; el autor publica variantes FP8 y NVFP4 para el modelo hermano vInfer-Guard-9B) |
| Idiomas soportados | en, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga mediante transformers con `trust_remote_code=True`) |

## Arquitectura y entrenamiento

El backbone es Qwen3.5, una arquitectura híbrida que intercala capas de Gated DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de atención estándar. Sobre este backbone se añade una cabeza de decisión de tipo esquema que, para cada pregunta, lee los estados ocultos correspondientes a la pregunta y a cada opción, y puntúa conjuntamente todas las alternativas. El resultado es una distribución de probabilidad por pregunta, sin generación de texto. La cabeza deriva de Cloudflare Clef (Apache 2.0), y el backbone de Qwen3.5 (Apache 2.0).

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card sí indica que el modelo no está entrenado para seguridad y remite a vInfer-Guard-9B para ese fin. La innovación técnica principal es el coste de decisión: un único prefill sin decodificación, con latencia proporcional solo a la longitud de entrada, y la capacidad de responder varias preguntas sobre un mismo estado en una sola pasada.

## Capacidades

- Clasificación y enrutamiento: devuelve una distribución de probabilidad calibrada sobre opciones definidas por el usuario.
- Preguntas de sí/no (tipo `noul`), con opciones `true` / `false`.
- Elección múltiple de hasta 52 opciones (tipo `choice`), devueltas como letras `A`, `B`, etc.
- Valoración en escala de 0 a 9 (tipo `score`).
- Procesamiento de estados en texto libre o JSON.
- Respuesta a varias preguntas sobre un mismo estado en una sola pasada (`decide_batch`).
- Extracción verificable: comprobación de campos extraídos frente a un esquema.
- Decisiones de política y cumplimiento con umbrales validables sobre las probabilidades.
- No genera texto libre; no soporta tool calling ni razonamiento multi-paso generativo.
- Idiomas: inglés y vietnamita (la precisión en vietnamita no se ha medido).

## Casos de uso

- Enrutamiento de tickets de soporte: el modelo recibe el texto del ticket y una pregunta de elección múltiple con las colas disponibles, devolviendo la probabilidad de cada una para asignar con umbral configurable.
- Decisión de cobertura en seguros: dado un siniestro descrito en texto o JSON, se plantea una pregunta de elección múltiple con las resoluciones posibles (denegar por exclusión, pagar con sublímite, etc.) y se obtiene la distribución de probabilidad, como ilustra la model card.
- Verificación de extracción de datos: tras un pipeline de extracción, se formula una pregunta de sí/no por cada campo para comprobar si el valor extraído es plausible antes de persistirlo.
- Moderación de contenido no crítica: para clasificar categorías de contenido en inglés o vietnamita (el autor remite a vInfer-Guard-9B para guardrails de seguridad).
- Análisis de sentimiento y NLI: el modelo se ha evaluado en fuentes de jev-bench que incluyen intención, inferencia de lenguaje natural, sentimiento y comprensión lectora, por lo que puede integrarse como clasificador en esos pipelines.
- Puntuación de riesgo o calidad: con preguntas de tipo `score` (0-9) se puede obtener una valoración graduada de un estado, útil para priorización o scoring interno.
- Decisiones de política en lote: `decide_batch` permite procesar muchos estados, cada uno con varias preguntas, en una sola llamada, adecuado para trabajos por lotes donde se necesita probabilidad y no texto.

## Benchmarks y rendimiento

Resultados medidos de extremo a extremo a través del repositorio (carga con `AutoModel`, `decide_batch`, BF16) sobre JevBench-mini v0.1.0:

| Metrica | Valor |
|---|---|
| Puntuación de coherencia JevBench-mini (0-100) ↑ | 81,3 |
| Precisión en preguntas con etiqueta dorada ↑ | 90,8% (1.938 preguntas) |
| Brier score ↓ | 0,118 |

Resultados sobre jev-bench v0.1.1 (revisión `c37b0f6`), 18 fuentes y 18.773 ítems de test (se excluyen las cuatro fuentes con 60-151 opciones por el límite de 52 opciones de la cabeza):

| Modelo | Precision ↑ | ECE ↓ | Brier ↓ | TVD a etiquetas humanas ↓ |
|---|:---:|:---:|:---:|:---:|
| vInfer-Decision-9B | 0,734 | 0,106 | 0,343 | 0,326 |
| vInfer-Guard-9B (tras entrenamiento de seguridad) | 0,736 | 0,071 | 0,323 | 0,309 |
| Jev 1.13.0 (API) ‡ | 0,715 | 0,120 | 0,362 | 0,432 |
| gemma-4-12B-it ‡ | 0,700 | 0,093 | 0,369 | 0,405 |
| Qwen3.5-9B ‡ (sin entrenamiento) | 0,675 | 0,100 | 0,386 | 0,423 |
| Qwen3.5-9B ‡ (readout LoRA, entrenado en jev-bench) | 0,752 | 0,060 | 0,304 | 0,301 |

‡ Recalculado por el autor sobre las mismas 18 fuentes a partir de los resultados por fuente publicados en el leaderboard de jev-bench; no re-ejecutado por el autor del modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos (el repo ocupa 18,4 GB), más memoria para activaciones y estados; se recomienda al menos 24 GB para margen.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en BF16 con cuidado en la longitud de entrada.
- Cuantización: el autor no publica variantes cuantizadas de este modelo; las variantes FP8 y NVFP4 existen para el modelo hermano vInfer-Guard-9B y podrían servir de referencia para el despliegue en Hopper y Blackwell.
- Opciones de despliegue: carga mediante `transformers` con `trust_remote_code=True` (probado con la versión 5.21); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: la decisión cuesta un único prefill sin decodificación, por lo que la latencia depende solo de la longitud de entrada; no se publican cifras concretas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vInfer-Decision-9B | 9B | no disponible | Decisión con cabeza de esquema, sin generación | Apache 2.0 | Hugging Face |
| vInfer-Guard-9B | 9B | no disponible | Guardrails de seguridad (en/vi) | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | no disponible | LLM generativo base | Apache 2.0 | Hugging Face |
| gemma-4-12B-it | 12B | no disponible | LLM generativo instruido | no disponible | Hugging Face |

En jev-bench, vInfer-Decision-9B supera a Qwen3.5-9B sin entrenamiento (0,734 frente a 0,675 de precisión) y a gemma-4-12B-it (0,700), y queda por debajo de Qwen3.5-9B con readout LoRA entrenado específicamente en jev-bench (0,752), que es un ajuste sobre el mismo benchmark. La comparación directa con modelos generativos no es del todo equivalente, ya que estos no devuelven distribuciones calibradas por opción.

## Limitaciones y advertencias

- No está entrenado para seguridad: no debe usarse como guardrail; el autor remite a vInfer-Guard-9B.
- Las probabilidades dependen de la calidad de la pregunta: conviene formular una pregunta clara por campo y validar el umbral sobre datos propios antes de confiar en él.
- Límite de 52 opciones por pregunta de elección múltiple y de 10 niveles en las valoraciones (0-9).
- Los benchmarks publicados son en inglés; la precisión de decisión en vietnamita no se ha medido.
- No genera texto libre, por lo que no sirve para tareas de generación, tool calling ni razonamiento multi-paso generativo.
- La coherencia de las probabilidades (81,3 sobre 100) no garantiza por sí sola que las respuestas sean correctas; debe leerse junto con la precisión y el Brier score.
- Requiere una versión de transformers con soporte para Qwen3.5 y `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar dicho código antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero el backbone y la cabeza derivan de terceros (Qwen3.5 y Cloudflare Clef, ambos Apache 2.0), por lo que deben conservarse los avisos correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vInfer-ai/vInfer-Decision-9B
- Modelo hermano de seguridad: https://huggingface.co/vInfer-ai/vInfer-Guard-9B
- Variante FP8 del guard: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-FP8
- Variante NVFP4 del guard: https://huggingface.co/vInfer-ai/vInfer-Guard-9B-NVFP4
- Dataset JevBench-mini: https://huggingface.co/datasets/JevBench/jevbench
- Dataset jev-bench: https://huggingface.co/datasets/Praveenrajus/jev-bench
