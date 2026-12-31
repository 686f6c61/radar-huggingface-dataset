# XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT2

## Resumen

NemoChonk-Nano-95B-A7B-AutoRound-Native-INT2 es un empaquetado cuantizado a muy baja precisión del modelo multimodal NemoChonk Nano 95B-A7B de Mistral AI (arquitectura Mixture-of-Experts con 95.000 millones de parámetros totales y 7.000 millones activos), publicado por el usuario XeWay como pack nativo para su motor de inferencia local XeWay, orientado a GPU Intel Arc (Alchemist y Battlemage) con API compatible con OpenAI y Anthropic.

El pack aplica una cuantización mixta agresiva: bloque MTP en MXFP4 sin pérdida, capas MoE frontera en AutoRound3 (3,25 bpw) y el resto de expertos del tronco en AutoRound2 (2,25 bpw), junto con proyecciones densas, embeddings y cabeza LM en Q8_0. El resultado ocupa 37,7 GB (35,1 GiB) y requiere unos 39,3 GiB de VRAM para dos slots de 131K de contexto, lo que permite ejecutar un MoE de 95B en configuraciones de 2× GPU Intel Arc de 24 GB.

Su relevancia reside en la reducción de huella de memoria (−18,3 GiB frente a la variante MXFP4) a costa de calidad en tareas deterministas y tool calling, lo que lo convierte en una opción específica para despliegue local con VRAM limitada en hardware Intel Arc, no en un sustituto generalista de la versión MXFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (transformer) con capas de atención; bloque MTP (multi-token prediction); torre de visión Pixtral; proyecciones gated-delta |
| Parametros totales | 95B (según nombre del modelo base) |
| Parametros activos | 7B (según nombre del modelo base, sufijo A7B) |
| Longitud de contexto | 131.072 tokens (verificado hasta 120K en pruebas; límite superior 139K rechazado con HTTP 400) |
| Tipos de cuantizacion | Mixta: MXFP4 sin pérdida (MTP), AutoRound3 group-128 3,25 bpw, AutoRound2 group-128 2,25 bpw, AutoRoundG64Rot128 4,25 bpw, Q8_0 (densas/embedding/head) |
| Idiomas soportados | No disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | Pack nativo XeWay (`xeway_model.json`, `tensors.bin`, `vision.bin`, `tokenizer/`); no safetensors ni GGUF estándar |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de 95B parámetros totales y 7B activos, con capas de atención que en este pack se preservan en dos regímenes: 224 proyecciones gated-delta en AutoRoundG64Rot128 (grupo 64 simétrico con rotación H128, 4,25 bpw) y 190 matrices densas (proyecciones densas, embedding de tokens, cabeza LM y densas MTP) preempaquetadas como GGML Q8_0. Se protege el bloque MTP 40 en MXFP4 sin pérdida para mantener la aceptación de decodificación especulativa en el rango 50,2%–55,1%.

La cuantización de expertos se distribuye en tres niveles: 14 tensores (4 capas MoE frontera `blk.3, 4, 36, 37` y 6 `down_proj` internos `*E` en `blk.7, 12, 17, 22, 27, 32`) en AutoRound3 con recorte MSE, y 42 tensores expertos del tronco en AutoRound2 con recorte MSE-óptimo y afín por mínimos cuadrados, lo que según el autor reduce el MSE entre un 54,5% y un 61,2% respecto a RTN min-max ingenuo. Norms, routers, biases, conv1d y vectores de hyper-connection se mantienen en BF16 (297 tensores) y F32 (306 tensores). La torre de visión es una tienda nativa Pixtral (277 tensores, 3.339.243.520 bytes) y el tokenizador se convirtió desde `tekken.json` (tekken-num3, vocabulario de 262.144 tokens, 532.391 merges).

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base recibió RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento de uso general mediante un MoE de 95B con 7B activos.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`) con torre de visión Pixtral nativa, incluyendo entradas concurrentes de texto e imagen.
- Decodificación especulativa mediante Multi-Token Prediction (MTP) con aceptación medida del 50,2%–55,1%.
- Soporte de tool calling / function calling, con calidad degradada por la cuantización de 2 bits (ver limitaciones).
- Streaming SSE y salida con esquema JSON estricto.
- Compatibilidad de API con OpenAI y Anthropic (`/v1/messages`).
- Contexto largo de hasta 131.072 tokens con recuperación exacta verificada en pruebas de aguja a 8K, 32K y 120K.
- Servidor con `parallel 2` (dos slots concurrentes) y reparto entre varias GPU (`--layer-split`).

## Casos de uso

- Atención al cliente multi-turno con contexto largo: el modelo mantiene conversaciones extensas gracias a su ventana de 131.072 tokens y dos slots concurrentes, adecuado para despliegues locales en hardware Intel Arc sin salida a la nube.
- Asistente de escritura y redacción local: con 84,9–87,7 tokens/s a concurrencia 1, es viable para generación de borradores, resúmenes y reescritura en estaciones de trabajo con dos GPU Arc de 24 GB.
- Análisis de documentos largos (contratos, informes, código): la recuperación exacta verificada a 120K tokens lo hace apto para consultas sobre corpus extensos, siempre con revisión humana dado el riesgo de alucinación.
- Clasificación y extracción con salida JSON: el soporte de esquema JSON estricto permite integrarlo en pipelines de extracción de datos estructurados.
- Servidor local compatible con API OpenAI/Anthropic: simplica la migración de aplicaciones que ya usan esas interfaces sin cambiar el código cliente.
- Descripción y preguntas sobre imágenes: la torre Pixtral permite demos de visión (descripción de escenas, verificación visual básica) en entornos con GPU compartidas.
- Entornos con restricciones de memoria: con 39,3 GiB de VRAM totales para dos slots, encaja en configuraciones de 2× Arc Pro 32 GB, algo inviable con cuantizaciones de 4 bits del mismo modelo.

No se recomienda para tool calling en producción ni para matemáticas deterministas, donde la variante MXFP4 rinde mejor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks convencionales (MMLU, HumanEval, GSM8K) en la información disponible. Se incluyen pruebas propias del autor sobre 2× Intel Arc Pro B70 32 GB:

| Prueba | Resultado |
|---|---|
| Arranque del servidor (con staging de visión dinámico) | 74,03 s; VRAM 19,5 + 19,8 GiB (39,3 GiB total, −18,3 GiB frente a MXFP4) |
| Suite básica + escalera de contexto + frontera | 9/9 PASS (matemática corta, SSE, JSON estricto, `/v1/messages`, agujas 8K/32K/120K, 117.671 tokens en 52,0 s; 139K → HTTP 400) |
| Visión (Pixtral nativa) | 3/3 PASS (rojo simple, rojo+azul, texto+imagen concurrente en 1,15 s) |
| Calidad codiciosa determinista (`q0..q8`) | 6/9 PASS (`q0..q4, q7` exactos; `q5` desviado en 4; `q6`/`q8` fallo) |
| Decodificación (4 prompts × 512 tok, temp 0, 2 repeticiones) | c=1: 84,9 tok/s agregado / 87,7 por chat; c=2 rep 1: 88,0 agregado / 46,4 por chat |
| Aceptación MTP (`BDONE`) | 50,2%–55,1% |
| Herramientas (`qual.py tools`, 40 llamadas) | 20/40 (`get_weather` 20/20; `add_numbers` emitió `get_numbers` 20/20 con argumentos exactos) |

## Requisitos de hardware

- VRAM medida para el pack completo con `--max-context 131072` y `parallel 2`: 39,3 GiB totales (19,5 + 19,8 GiB).
- Hardware de referencia del autor: 2× Intel Arc Pro B70 de 32 GB (`xe0` + `xe1`), 91,7 GiB de RAM, NVMe local; encaja holgadamente en 2× 32 GB y "cómodamente" en 2× 24 GB según el autor.
- No apto para una única GPU de consumo en esta configuración de contexto, aunque no se han publicado mediciones con cuantizaciones adicionales ni contextos reducidos.
- Motor y despliegue: exclusivamente XeWay (`xeway get nemochonk-autoround-native INT2`, `xeway start ...`), con API compatible con OpenAI y Anthropic. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido: 84,9 tok/s agregado a concurrencia 1 (87,7 por chat) y 88,0 tok/s agregado a concurrencia 2 (46,4 por chat) en el hardware de referencia.
- Arranque del servidor: 74,03 s incluyendo el staging dinámico de visión.
- No se han medido configuraciones de 4, 6 u 8 tarjetas, ni GPU Arc Alchemist, ni hardware de menor VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión de pesos | Tamaño | Licencia | Notas |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B AutoRound Native MXFP4 (XeWay) | 95B (7B activos) | 131.072 | MXFP4 sin pérdida en 29 capas | 57,4 GB (53,5 GiB) | mistral-5-ecosystem-open-weight-license | Variante primaria; recomendada para tool calling y matemáticas duras |
| NemoChonk-Nano-95B-A7B AutoRound Native INT3 (XeWay) | 95B (7B activos) | 131.072 | Mixta: MXFP4 + AutoRound3 (3,25 bpw) | 47,7 GB (44,5 GiB) | mistral-5-ecosystem-open-weight-license | Nivel intermedio de VRAM/calidad |
| NemoChonk-Nano-95B-A7B AutoRound Native INT2 (este) | 95B (7B activos) | 131.072 | Mixta: MXFP4 + AutoRound3 + AutoRound2 (2,25 bpw) | 37,7 GB (35,1 GiB) | mistral-5-ecosystem-open-weight-license | Menor VRAM; degradación medible en tool calling y tareas deterministas |
| urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound | 95B (7B activos) | No disponible | W4A16 group-64 | No disponible | No disponible | Modelo base de cuantización del que deriva este pack |

## Limitaciones y advertencias

- La cuantización a 2,25 bpw degrada la fiabilidad: en pruebas deterministas de calidad solo pasaron 6 de 9 casos, y en tool calling se obtuvieron 20 de 40 aciertos (fallo sistemático al inventar el nombre de la función `get_numbers` en lugar de `add_numbers`).
- El propio autor desaconseja usarlo para tool calling estricto y matemáticas duras, remitiendo a la variante MXFP4.
- El formato de pesos es propietario de XeWay (`xeway_model.json`, `tensors.bin`, `vision.bin`), no compatible con safetensors ni GGUF estándar, lo que bloquea el uso en vLLM, llama.cpp, Ollama o TGI.
- La licencia mistral-5-ecosystem-open-weight-license impone condiciones específicas de uso comercial que deben consultarse antes de producción; no es una licencia de código abierto permisiva estándar.
- Riesgo de alucinación inherente a un modelo de 95B cuantizado a 2 bits; se recomienda validación humana en contextos sensibles.
- Idiomas soportados no documentados; no se garantiza calidad multilingüe más allá del inglés.
- Mediciones limitadas al hardware de referencia (2× Arc Pro B70 32 GB); no hay datos para Alchemist, configuraciones de 4–8 tarjetas ni menor VRAM.
- El modelo base es una versión "Preview" del emisor; su estabilidad futura no está garantizada.
- Puntuación social muy baja (0 descargas, 1 like) en el momento de la consulta; el mantenimiento del repositorio es responsabilidad de un único autor.
- Se desconoce la composición del dataset y si el modelo base utilizó RLHF/DPO, por lo que no se puede evaluar sesgo de entrenamiento más allá de lo publicado por Mistral AI.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT2
- Variante MXFP4 (primaria): https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-MXFP4
- Variante INT3: https://huggingface.co/XeWay/NemoChonk-Nano-95B-A7B-AutoRound-Native-INT3
- Modelo base Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/blob/main/LICENSE.md
- Fuente de cuantización W4A16: https://huggingface.co/urakozz/NemoChonk-Nano-95B-A7B-Preview-W4A16-g64-AutoRound
- Motor XeWay: https://github.com/WelcomeToTheWeb/XeWay
