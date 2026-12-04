# sahilchachra/Inkling-2-Mini-Uncensored-MXFP8

## Resumen

Inkling-2-Mini-Uncensored-MXFP8 es una conversión cuantizada a MXFP8 del modelo OpenUncensored/Inkling-2-Mini-Uncensored, una variante "uncensored" (con los mecanismos de rechazo ablacionados) del Inkling-2-Mini de Thinking Machines. El modelo original es un transformer de mezcla de expertos (MoE) con decodificador en bucle ("looped decoder"), 26.388.641.280 parámetros totales y aproximadamente 3.400 millones de parámetros activos, capaz de procesar entrada de imagen y texto. Esta conversión, publicada por el usuario sahilchachra, está pensada específicamente para Apple Silicon mediante la librería mlx-vlm.

El interés de esta ficha reside en que documenta un caso de reempaquetado de pesos: los expertos de las capas 0 a 19, almacenados nativamente en NVFP4, se ensanchan a MXFP8 de 8 bits, mientras que los de las capas 20 a 23 ya estaban en MXFP8 y se copian bit a bit. El resultado pesa 27,70 GB (frente a los 19,53 GB del checkpoint nativo), por lo que no recupera precisión que los pesos originales de 4 bits nunca tuvieron, pero reduce el error de redondeo frente a otras alternativas de cuantización como MXFP4.

La relevancia práctica es doble: por un lado, ofrece un punto de despliegue para Macs con 48 GB o más de memoria unificada; por otro, sirve como referencia metodológica de conversión streaming módulo a módulo, con validación de integridad byte a byte y métricas de divergencia frente al modelo nativo. No obstante, el propio autor advierte que la validación es una comprobación de regresión pequeña, no un benchmark.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con decodificador en bucle (looped decoder) y torre de visión |
| Parametros totales | 26.388.641.280 |
| Parametros activos | ~3.400 millones (3.4B active MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (esta versión); el modelo base usa NVFP4 en capas 0-19 y MXFP8 en capas 20-23 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX), 26 shards principales + 0.64 GB de draft DSpark |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos con un decodificador en bucle, según indican los tags del repositorio (`moe`, `inkling2_loop`). Incluye una torre de visión que se mantiene a la precisión original del checkpoint fuente, y dispone de un draft DSpark (`mtp.safetensors`) para decodificación especulativa, copiado byte a byte del original. Los pesos del router y su sesgo, los controladores de bucle, las consultas de atención residual y cross-pass (en FP32), todas las normalizaciones, los tensores de convolución corta (incluidas sus proyecciones dinámicas de pesos) y las proyecciones de attention-sink se conservan a la precisión de origen.

El proceso de conversión decodifica cada módulo cuantizado una sola vez a FP32 mediante el cargador fijado de mlx-vlm (códigos FP4 × escalas de bloque E4M3 × la escala externa FP32 por experto) y redondea una única vez al formato destino, sin paso intermedio de reconstrucción en BF16. La conversión se realiza en streaming módulo a módulo con un pico de memoria de aproximadamente 9 GB mediante el script `convert.py` incluido. Las 20 proyecciones de salida de atención (`o_proj` / `wo_ud`, capas 4-23) editadas por OpenUncensored se mantienen en BF16 para no añadir redondeo adicional a la modificación que define la variante (unos 0,2 GB). El error relativo medio de peso introducido es de 0,027 para las matrices densas MXFP8 (n=126) y de 0,026 para los expertos convertidos de NVFP4 a MXFP8 (n=60). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con un modo de razonamiento interno (bloque de pensamiento) que en las pruebas de validación agotó el presupuesto de 160 tokens en algunas tareas.
- Aritmética y resolución de problemas verbales de matemáticas (por ejemplo, un problema de porcentajes y otro de palabras con resultado 72).
- Generación de código: en la validación produjo una función `is_prime` correcta.
- Comprensión de imágenes: la validación incluyó tareas de reconocimiento de formas sintéticas (círculo rojo, cuadrado azul) con acierto.
- Capacidades multilingües limitadas a lo observado: traducción inglés→francés correcta en la prueba de validación; no hay lista oficial de idiomas.
- Recuperación de información en contexto: localizó un código dentro de un prompt de 1645 tokens.
- Conversación multi-turno (tag `conversational`).
- Variante sin rechazos ("uncensored"): los mecanismos de rechazo del modelo base fueron ablacionados por OpenUncensored.
- No se documenta soporte explícito de tool calling ni de function calling en la información disponible.

## Casos de uso

- Despliegue local en Mac de sobremesa: con 48 GB o más de memoria unificada el modelo cabe completamente residente en Apple Silicon; para Macs de 24 GB existe la opción de offload de expertos a SSD mediante mlx-vlm, con un rendimiento de 3,0 tok/s en decodificación medido en un M5 Pro.
- Asistente multimodal en el escritorio: la pipeline image-text-to-text permite adjuntar capturas o imágenes junto a preguntas de texto, útil para prototipos de accesibilidad o análisis de documentos escaneados.
- Investigación sobre cuantización: el repositorio incluye `convert.py`, `verification.json` y `validation.json`, lo que lo convierte en una referencia reproducible para estudiar el impacto de reensanchar NVFP4 a MXFP8 frente a MXFP4 y MXFP4-Mixed.
- Generación de código en entornos de desarrollo locales: la validación confirma la generación de funciones correctas y la recuperación de fragmentos de código en contextos de más de 1600 tokens, adecuado para asistentes de programación en el IDE sin conexión.
- Traducción y reescritura de textos: la prueba inglés→francés fue correcta, por lo que puede emplearse en tareas de traducción puntual en local, siempre con revisión humana.
- Experimentación con modelos sin censura: para investigadores que estudian el comportamiento de modelos con los rechazos ablacionados, esta versión MXFP8 ofrece una fidelidad alta respecto al modelo nativo (concordancia top-1 de 0,983 y KL de 0,0046).
- Evaluación comparativa de formatos de cuantización en Apple Silicon: al existir versiones MXFP4 y MXFP4-Mixed del mismo modelo, permite medir el compromiso entre tamaño (14,75 GB, 17,50 GB y 27,70 GB) y fidelidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente una validación de regresión con prompts fijos, decodificación greedy y comparación contra el checkpoint nativo ejecutado de la misma forma en un M5 Pro de 24 GB con offload de expertos a SSD (caché de 2,5 GB):

| Modelo | Pesos (GB) | Tareas texto | Visión | Concordancia top-1 vs nativo | KL vs nativo (top-20) | NLL de la continuación nativa | Salidas greedy idénticas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nativo NVFP4/MXFP8 (fuente) | 19,53 | 9/9 | 2/2 | 0,988 | 0 | 0,229 | – |
| MXFP4 | 14,75 | 9/9 | 2/2 | 0,962 | 0,0288 | 0,252 | 1/9 |
| MXFP4-Mixed | 17,50 | 9/9 | 2/2 | 0,972 | 0,0186 | 0,247 | 1/9 |
| MXFP8 (este modelo) | 27,70 | 9/9 | 2/2 | 0,983 | 0,0046 | 0,230 | 1/9 |

La velocidad medida con offload en 24 GB fue de 3,0 tok/s en decodificación (3,5 tok/s en el nativo), limitada por la paginación de expertos desde SSD y no representativa de la velocidad con el modelo completamente residente. El alcance de la validación excluye MMLU, contexto largo (más de 2k tokens), múltiples imágenes y pruebas del draft especulativo.

## Requisitos de hardware

- VRAM/memoria unificada: se necesitan 48 GB o más en un Mac para ejecutar el modelo completamente residente (27,70 GB de pesos principales más 0,64 GB de draft).
- En Macs con menos memoria, como un M5 Pro de 24 GB, es posible usar offload de expertos a SSD con una caché de 2,5 GB, a costa de una velocidad de 3,0 tok/s.
- GPU recomendadas: Apple Silicon con memoria unificada de 48 GB o superior; no se documenta soporte para GPU NVIDIA (A100, H100, RTX 4090) en esta conversión, que está empaquetada para MLX.
- Cabe en GPU de consumo: sí, en Macs de gama alta con 48 GB o más; no hay datos para GPUs de consumo NVIDIA con este formato.
- Opciones de despliegue: mlx-vlm (versión 0.8.1, commit 91b37cd) con MLX 0.32.4 y transformers 5.16.1; el script `convert.py` permite reproducir la conversión.
- Latencia y throughput: 3,0 tok/s en decodificación con offload en un M5 Pro de 24 GB; sin datos de rendimiento con el modelo residente.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Uncensored-MXFP8 (este) | 26,4B totales / 3,4B activos | no disponible | safetensors MLX | apache-2.0 | Hugging Face, 0 descargas |
| Inkling-2-Mini-Uncensored (base) | 26,4B totales / 3,4B activos | no disponible | safetensors | apache-2.0 | Hugging Face |
| Inkling-2-Mini (original) | 26,4B totales / 3,4B activos | no disponible | safetensors | no disponible | Hugging Face |
| MXFP4 del mismo modelo | 26,4B totales / 3,4B activos | no disponible | safetensors MLX | apache-2.0 | Hugging Face |
| MXFP4-Mixed del mismo modelo | 26,4B totales / 3,4B activos | no disponible | safetensors MLX | apache-2.0 | Hugging Face |

Las alternativas comparables son las otras cuantizaciones del mismo modelo base, ya que no se dispone de información sobre modelos de terceros con arquitectura y tamaño equivalentes. En términos de fidelidad, MXFP8 es la opción más cercana al nativo (KL de 0,0046 frente a 0,0186 de MXFP4-Mixed y 0,0288 de MXFP4), a cambio del mayor tamaño en disco (27,70 GB frente a 17,50 GB y 14,75 GB).

## Limitaciones y advertencias

- El ensanchamiento de NVFP4 a MXFP8 no recupera precisión que los pesos originales de 4 bits nunca tuvieron; el error relativo medio de peso es de aproximadamente 0,026-0,027.
- La validación es una comprobación de regresión pequeña (9 prompts de texto y 2 de visión, 953 tokens), no un benchmark; no cubre MMLU, contexto largo, múltiples imágenes ni el draft especulativo.
- En algunas tareas de razonamiento la generación agotó el presupuesto de 160 tokens dentro del bloque de pensamiento, sin llegar a una respuesta final; el autor señala que esto también ocurre en el modelo nativo según el prompt.
- El modelo es una variante "uncensored" con los rechazos ablacionados: puede producir contenido que el modelo original rechazaría, lo que exige filtros y políticas de uso adicionales en producción.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto, lo que limita la evaluación para despliegues multilingües o de contexto largo.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base original de Thinking Machines, cuya licencia no se detalla en la información disponible.
- El formato está atado a MLX y Apple Silicon; no es directamente utilizable en ecosistemas CUDA sin reconversión.
- El rendimiento medido con offload (3,0 tok/s) no representa la velocidad con el modelo residente y depende del almacenamiento SSD.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sahilchachra/Inkling-2-Mini-Uncensored-MXFP8
- Modelo base cuantizado: https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Anuncio de Thinking Machines: https://thinkingmachines.ai/news/inkling-2-mini/
- Repositorio mlx-vlm (commit fijado): https://github.com/Neywa-Labs/mlx-vlm/tree/91b37cd5c5d02282d1101e6d1fcfd199636a912c
