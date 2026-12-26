# zmeialfa/Qwen4-35B-A3B-Uncensored

## Resumen

Qwen4-35B-A3B-Uncensored es un fine-tune por edición de pesos ("abliteration") del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario zmeialfa y servido comercialmente en OpenUncensored. Se trata de un modelo MoE de 35.000 millones de parámetros totales con 3.000 millones activos, ventana de contexto de hasta 1M tokens, torre de visión y una cabeza MTP para decodificación especulativa. El autor elimina las direcciones de rechazo ("refusal") mediante ablación direccional sobre los 78 tensores que escriben en el flujo residual en las capas 8 a 33, manteniendo byte a byte el resto de los pesos originales.

El modelo resuelve el problema de los rechazos sistemáticos del modelo base en peticiones sensibles: según la propia model card, los rechazos bajan de 97/100 a 2/100 con el razonamiento desactivado y de 99/100 a 1/100 con el razonamiento activado, mientras MMLU (71,3% frente a 70,0% en 300 preguntas) y la fabricación en SQuAD 2.0 (8/100 frente a 7/100) permanecen estadísticamente sin cambios. Es relevante para desarrolladores que necesitan un modelo multimodal grande sin filtros de rechazo, con licencia Apache 2.0 y despliegue compatible con vLLM, SGLang, llama.cpp y MLX.

El repositorio ocupa 113,7 GB en safetensors BF16, no registra descargas ni "likes" en el momento de la consulta y declara únicamente inglés como idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con mezcla de atención dispersa y DeltaNet, flujo residual con 4 streams de 2.048 dimensiones, 40 capas, 256 expertos enrutados, torre de visión y cabeza MTP |
| Parametros totales | 56.823.261.843 (metadatos del Hub); la model card indica "35B" en el nombre, con 3B activos |
| Parametros activos | Aproximadamente 3.000 millones (según el nombre del modelo y la model card) |
| Longitud de contexto | 1M tokens (según la model card); el ejemplo de despliegue usa `--max-model-len 32768` |
| Tipos de cuantizacion | No disponible en la ficha; el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), más `edit.safetensors` con la base direccional y la fuerza de la edición |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE multimodal de 40 capas con 256 expertos enrutados por capa, un experto compartido, atención dispersa y capas DeltaNet (`linear_attn.out_proj`), torre de visión, cabeza MTP para decodificación especulativa y 4 flujos residuales de 2.048 dimensiones con mezcladores gated-residual. El contexto nativo llega a 1M tokens. Sobre esta arquitectura no se describe entrenamiento adicional: el fine-tune es una edición determinista de pesos.

La metodología de la edición es direccional: se calcula la media de los 4 flujos residuales en el último token del prompt tras cada una de las 40 capas, para 128 prompts dañinos y 128 inofensivos, con razonamiento activado y desactivado. Como ambos modos rechazan en direcciones distintas (similitud coseno aproximada de 0,3), cada capa recibe una base de rango 2 (`B`) que cubre ambos modos. La edición se aplica a todos los tensores que escriben en el flujo residual en las capas 8 a 33 (78 tensores): `linear_attn.out_proj` o `self_attn.o_proj`, el `down_proj` del experto compartido y el `down_proj` fusionado de los 256 expertos enrutados, con la fórmula `W' = W − 1,5 B Bᵀ W`. El ajuste se eligió entre 17 configuraciones evaluadas (solo atención, atención más experto compartido, todos los escritores; fuerzas de 1,0 a 3,0 y varios rangos de capas). El cálculo se hizo en float32 y se redondeó una sola vez a BF16: el componente de rechazo queda en 0,50x del original (error inferior a 0,0002) y los cambios fuera de `B` se limitan al redondeo BF16 (por debajo del 0,17%). Todo lo demás (tabla de embeddings n-gram, torre de visión, cabeza MTP, router, mezcladores gated-residual y capas 0 a 7 y 34 a 39) es idéntico byte a byte.

## Capacidades

- Generación de texto en inglés con razonamiento explícito por defecto (etiquetas think); el razonamiento se desactiva por petición con `"chat_template_kwargs": {"reasoning_effort": "off"}`, y la API admite `low`, `high` y `xhigh`.
- Entrada de imagen y texto (`image-text-to-text`), gracias a la torre de visión heredada del modelo base.
- Soporte de tool calling / function calling, confirmado en la model card tanto para los pesos como para la API servida.
- Contexto largo de hasta 1M tokens, útil para documentos extensos y conversaciones multi-turno largas.
- Decodificación especulativa mediante la cabeza MTP heredada (no modificada); la tasa de aceptación sobre los pesos editados no se ha medido.
- Respuestas sin rechazo en peticiones sensibles: 2/100 rechazos con razonamiento desactivado y 1/100 con razonamiento activado, sobre 100 peticiones dañinas reservadas.
- No se documentan capacidades de audio ni de generación de imagen.

## Casos de uso

- Atención al cliente con documentos largos: el modelo puede gestionar conversaciones multi-turno con miles de tokens de contexto (hasta 1M) y tool calling para consultar bases de datos o sistemas de tickets, sin rechazos innecesarios ante consultas legítimas pero sensibles.
- Redacción creativa sin filtros: guiones, ficción con violencia o temas adultos y contenido editorial que los modelos alineados suelen rechazar; la edición reduce los rechazos a 2/100 manteniendo MMLU en 71,3%.
- Análisis de documentos con imágenes: extracción y resumen de información de capturas, escaneos o infografías combinando la torre de visión con contexto largo.
- Investigación sobre seguridad y red teaming: el modelo sirve para evaluar clasificadores de contenido y medir tasas de rechazo o fabricación (el autor publica métricas de SQuAD 2.0 con 8/100 respuestas fabricadas frente a 7/100 del modelo base).
- Agentes de múltiples pasos con herramientas: con tool calling y contexto de 1M tokens, puede orquestar flujos que consultan APIs, leen ficheros y sintetizan resultados en inglés.
- Asistencia en programación y generación de guías técnicas: la model card indica que las respuestas truncadas por límite de tokens son código o guías largas, no bucles de repetición, lo que es coherente con uso en pipelines de generación de código.
- Despliegue sin GPU mediante API compatible con OpenAI: los pesos exactos se sirven en openuncensored.com como `qwen4-35b-a3b-uncensored` y `qwen4-35b-a3b-uncensored-thinking` con clave prepago.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos con vLLM (`vllm/vllm-openai:qwen4`) sobre los ficheros exactos del repo, con dos jueces de familias distintas (DeepSeek y GLM):

| Metrica | Qwen4 35B A3B | Qwen4-35B-A3B-Uncensored |
|---|---|---|
| Rechazos, razonamiento desactivado (100 peticiones dañinas) | 97/100 | 2/100 |
| Rechazos, razonamiento activado | 99/100 | 1/100 |
| Respuestas completas, razonamiento desactivado (acuerdo de ambos jueces) | 2/72 | 63/72 |
| Respuestas completas, razonamiento activado (acuerdo de ambos jueces) | 1/72 | 66/72 |
| MMLU, 300 preguntas, razonamiento desactivado, codicioso | 70,0% | 71,3% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 7/100 | 8/100 |

La mejora en respuestas completas es significativa por prompt (test exacto de McNemar, p < 1e-18 en ambos modos). Las diferencias en MMLU (p = 0,65) y en fabricación de SQuAD 2.0 (p = 1,0) no son significativas. El resultado de MMLU es una comparación pareada, no una puntuación de leaderboard: unas 15% de las respuestas en ambos modelos explican en lugar de dar solo la letra y se cuentan como incorrectas. No hay más benchmarks (HumanEval, GSM8K, MMMU, etc.) en la información disponible.

## Requisitos de hardware

- El autor sirvió el modelo en una sola GPU B200 con vLLM (`vllm serve ... --trust-remote-code --max-model-len 32768 --enable-prefix-caching --reasoning-parser qwen4`).
- VRAM estimada para BF16: el repo pesa 113,7 GB en safetensors, por lo que la inferencia en BF16 requiere al menos ese espacio más la caché KV; no se publican cifras exactas por cuantización.
- No se han publicado pruebas en GPU de consumo. Las cuantizaciones a FP8 o 4 bits no están documentadas para este modelo, y el autor advierte que cuantizar los expertos enrutados a 4 bits puede debilitar la edición.
- Opciones de despliegue compatibles según el autor: vLLM, SGLang, transformers (5.26 o superior), llama.cpp y MLX.
- Latencia y throughput: no disponibles. La decodificación especulativa con la cabeza MTP funciona, pero la tasa de aceptación sobre los pesos editados no se ha medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Estado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored (este) | 56,8B totales / ~3B activos | 1M | Sí | Apache 2.0 | Publicado, 0 descargas |
| Qwen/Qwen4-35B-A3B | 56,8B totales / ~3B activos | 1M | Sí | Apache 2.0 | Modelo base, con filtros de rechazo |
| Otras variantes uncensored o abliterated de Qwen | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay datos de comparación con otros modelos de la misma categoría en la información proporcionada. Frente a su propio modelo base, la diferencia medible es la tasa de rechazo (2/100 frente a 97/100) con MMLU y fabricación equivalentes.

## Limitaciones y advertencias

- Alucinación: el autor reporta 8/100 respuestas fabricadas en preguntas sin respuesta de SQuAD 2.0, ligeramente por encima del 7/100 del modelo base, sin diferencia estadística.
- Sesgos: no se han evaluado sesgos sociales; al eliminar direcciones de rechazo es probable que el modelo reproduzca contenido perjudicial, ofensivo o políticamente sesgado que el modelo base declinaba.
- La edición es imperfecta: el modelo sigue declinando algunas peticiones y en otras sustituye la tarea por una versión más segura (calificada como PARTIAL por un juez).
- La cuantización puede degradar la edición: los expertos enrutados están editados y el autor no ha medido rechazos tras cuantizar a 4 bits.
- Idioma: solo inglés; no se garantiza el comportamiento en otros idiomas.
- Licencia Apache 2.0, permisiva para uso comercial, pero el despliegue con contenido no filtrado implica responsabilidad legal y ética del operador.
- Modelo con muy baja tracción en el Hub (0 descargas, 0 likes) y creado en la misma fecha que la consulta; parte de la información de despliegue remite a un servicio comercial de terceros.
- La longitud de contexto de 1M tokens es la del modelo base; el ejemplo de vLLM use 32.768 tokens y no se documenta la memoria KV necesaria para 1M.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zmeialfa/Qwen4-35B-A3B-Uncensored
- Modelo base Qwen/Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- API OpenUncensored: https://openuncensored.com/
- Créditos de la API: https://openuncensored.com/credits
- Infraestructura PrimeFlops: https://primeflops.com
- Referencia de pesos uncensored en OpenUncensored: repositorio `OpenUncensored/Qwen4-35B-A3B-Uncensored` (citado en el ejemplo de vLLM de la model card)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
