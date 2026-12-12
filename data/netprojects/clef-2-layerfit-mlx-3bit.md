# netprojects/Clef-2-LayerFit-MLX-3bit

## Resumen

Clef-2 LayerFit MLX 3-bit es una cuantización de 3 bits del modelo Cloudflare/clef-2, un modelo de decisión construido sobre el backbone Qwen4-35B-A3B (arquitectura MoE con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token). El modelo original, desarrollado por Cloudflare, no genera texto: recibe un estado (JSON o texto libre) y un conjunto de preguntas tipadas (sí/no, elección entre opciones, puntuación ordinal) y devuelve, en un único forward pass, una probabilidad para cada opción permitida de cada pregunta. Esta versión la publica NetProjects el 12 de diciembre de 2026 y está pensada para ejecutarse en Apple Silicon mediante MLX.

La relevancia de esta build concreta es la eficiencia: aplica la receta LayerFit de NetProjects, que mantiene en 8 bits los pesos que intervienen en cada token (atención, expertos compartidos, hiperconexiones y embeddings) y comprime únicamente los expertos enrutados a 3 bits, redondeados con una matriz de importancia medida sobre los pesos BF16 originales. El resultado ocupa 30,6 GB frente a los 61,4 GB de la build de 8 bits, con una fidelidad del 97,3% en la coincidencia de la opción top respecto a la referencia BF16 y una brecha media de probabilidad de 0,034.

El repositorio incluye además `clef2_mlx`, un runtime ligero con un servidor `/v1/systemone` que ejecuta el backbone en MLX y la cabeza de esquema conjunta de Cloudflare por encima. La licencia es Apache 2.0, la misma que el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (backbone Qwen4-35B-A3B) con cabeza de esquema conjunta (joint schema head) |
| Parametros totales | 55.964.637.075 (según safetensors del repo) |
| Parametros activos | Aproximadamente 3.000 millones (backbone Qwen4-35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3 bits (expertos enrutados); 8 bits en atención, expertos compartidos, hiperconexiones, embeddings y capa de salida; cabeza conjunta en BF16 |
| Idiomas soportados | no disponible (la model card menciona pruebas con texto en griego en el conjunto de humo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); existe build GGUF para llama.cpp en netprojects/Clef-2-GGUF |

## Arquitectura y entrenamiento

El modelo base es Cloudflare/clef-2, un ajuste fino del backbone Qwen4-35B-A3B al que se añade una cabeza de esquema conjunta que lee las filas de tokens de opción de la capa de salida. La arquitectura es un transformer con mezcla de expertos (MoE): de los aproximadamente 35.000 millones de parámetros del backbone, solo unos 3.000 millones se activan por token. El modelo no decodifica texto; produce directamente distribuciones de probabilidad sobre las opciones permitidas de cada pregunta en un solo forward pass. La cabeza MTP (multi-token prediction) del backbone se omite en esta build porque Clef-2 no genera texto.

La cuantización LayerFit de NetProjects mantiene en 8 bits todos los pesos que participan en cada token y comprime solo los expertos enrutados a 3 bits, aplicando una matriz de importancia calculada sobre los pesos BF16 propios de Clef-2. La cabeza de esquema conjunta se distribuye sin cambios en BF16 (`joint_head.safetensors`) y la capa de salida permanece en 8 bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original; la model card remite a la de Cloudflare para esos detalles.

## Capacidades

- Clasificación y decisión estructurada: responde preguntas tipadas (`noul` sí/no, `choice` entre opciones, `score` sobre una escala ordinal) devolviendo una probabilidad por cada opción permitida.
- Procesamiento de estado arbitrario: acepta como entrada cualquier JSON o texto libre, lo que permite pasar tickets, reseñas, mensajes o registros estructurados.
- Inferencia en un solo paso: no genera texto, por lo que la latencia es la de un forward pass y no la de una decodificación autoregresiva.
- Multilingüe: la model card no detalla idiomas soportados, aunque el conjunto de humo incluye texto en griego.
- Sin soporte de tool calling ni de agentes multi-paso: el modelo no genera llamadas a funciones ni texto intermedio.
- Solo texto: no admite imágenes ni vídeo ("Text input only for now").
- Servidor compatible con API HTTP: el runtime `clef2_mlx` expone `/v1/systemone` para integrar el modelo en servicios.
- Integración con el ecosistema MLX: funciona con mlx-vlm 0.8.4 estándar y, si está instalado oMLX, usa su runtime de Qwen4.

## Casos de uso

- Enrutamiento de tickets de soporte: se envía el mensaje del cliente como estado y preguntas de tipo `choice` para clasificar la intención (reembolso, envío, otro) y de tipo `noul` para detectar enfado; el modelo devuelve probabilidades calibradas que permiten umbrar y derivar a un humano cuando la confianza es baja.
- Moderación y detección de spam: clasificación binaria o multietiqueta de comentarios y reseñas con una sola pasada, adecuada para volúmenes altos donde no se necesita texto generado.
- Triaje de urgencia: pregunta de tipo `score` con criterios ordinales (baja, media, alta, crítica) para priorizar colas de atención en función de la probabilidad asignada a cada nivel.
- Etiquetado de datos a escala: uso como anotador automático de datasets de clasificación, aprovechando que devuelve distribuciones completas por opción en lugar de una única etiqueta.
- Evaluación de reseñas de producto: extracción de sentimiento y de categorías de queja mediante preguntas tipadas sobre el texto de la reseña, con la posibilidad de ejecutarlo localmente en un Mac.
- Filtrado previo en pipelines de código: clasificación de fragmentos o issues (por ejemplo, tipo de error o severidad) antes de pasarlos a un modelo generador, reduciendo coste y latencia.
- Prototipado en local sobre Apple Silicon: el servidor `/v1/systemone` permite levantar un endpoint de decisión en un MacBook Pro sin GPU dedicada, útil para pruebas de concepto y demos.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K ni similares). Incluye únicamente una comprobación de fidelidad de la cuantización frente a la referencia BF16 sobre un conjunto de humo de 20 peticiones y 37 preguntas:

| Build | Tamano | Coincidencia opcion top vs BF16 | Brecha media de probabilidad |
|---|---|---|---|
| 3 bits (este repo) | 30,6 GB | 97,3% | 0,034 |
| 4 bits | 34,9 GB | 97,3% | 0,022 |
| 6 bits | 48,2 GB | 97,3% | 0,012 |
| 8 bits | 61,4 GB | 100,0% | 0,008 |

El autor indica explícitamente que se trata de una verificación de fidelidad de los pesos cuantizados, no de un benchmark. No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada: el repo pesa 30,6 GB, por lo que se necesita al menos esa cantidad de memoria unificada más el overhead del runtime; en la práctica, un equipo con 36 GB o más de memoria unificada.
- Hardware probado: MacBook Pro con M5 Max, MLX 0.32.5 y mlx-vlm 0.8.4.
- GPU dedicadas: no se documenta soporte para CUDA; el formato es MLX y está orientado a Apple Silicon. Para llama.cpp existe la build GGUF en netprojects/Clef-2-GGUF.
- Cabe en GPU de consumo: no hay datos para RTX 4090 u otras GPU NVIDIA en esta build; la ruta equivalente sería la GGUF.
- Opciones de despliegue: servidor `clef2 serve` del paquete `clef2_mlx` (endpoint `/v1/systemone`), uso programático con `ClefMLX(...).systemone(request)` y, de forma opcional, el runtime de Qwen4 de oMLX.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clef-2 LayerFit MLX 3-bit (este repo) | 55.964.637.075 totales, ~3.000 millones activos | no disponible | Modelo de decisión (clasificación probabilística) | Apache 2.0 | Hugging Face, MLX; GGUF aparte |
| Cloudflare/clef-2 (BF16) | mismos parámetros | no disponible | Modelo de decisión | Apache 2.0 | Hugging Face |
| Clef-2 LayerFit MLX 4/6/8 bits | mismos parámetros | no disponible | Modelo de decisión, cuantización mayor | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B LayerFit MLX 4-bit | ~35.000 millones totales, ~3.000 millones activos | no disponible | Modelo generativo MoE | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes más allá de la tabla de fidelidad de cuantización incluida en la model card.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier caso de uso que requiera respuestas redactadas, resúmenes o código necesita un modelo generativo adicional.
- Solo admite entrada de texto; no procesa imágenes ni vídeo.
- La model card no detalla sesgos conocidos ni composición del dataset de entrenamiento; la evaluación de sesgos queda pendiente de la documentación de Cloudflare.
- Riesgo de calibración: las probabilidades son el producto de un forward pass; la brecha media de 0,034 frente a BF16 en la build de 3 bits implica que las decisiones por umbral pueden diferir de la referencia en casos límite.
- La comprobación de fidelidad se hizo sobre 20 peticiones y 37 preguntas, un conjunto demasiado pequeño para garantizar el comportamiento en dominios no vistos.
- Idiomas soportados no documentados; no se garantiza un rendimiento uniforme fuera del inglés.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE; el autor declara no estar afiliado a Cloudflare, Alibaba Group ni al equipo de Qwen.
- LayerFit es una marca registrada de NetProjects; la receta de cuantización no está documentada en detalle en la model card.
- Dependencia del ecosistema MLX: el despliegue en GPU NVIDIA requiere la build GGUF, cuyas características no se detallan en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-3bit
- Modelo base: https://huggingface.co/Cloudflare/clef-2
- Build de 4 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-4bit
- Build de 6 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-6bit
- Build de 8 bits: https://huggingface.co/netprojects/Clef-2-LayerFit-MLX-8bit
- GGUF para llama.cpp: https://huggingface.co/netprojects/Clef-2-GGUF
- Backbone Qwen4-35B-A3B LayerFit MLX 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- NetProjects: https://netprojects.com
