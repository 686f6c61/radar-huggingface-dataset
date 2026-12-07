# strikke/Qwen4-35B-A3B-oQ8e-mtp

## Resumen

Qwen4-35B-A3B-oQ8e-mtp es una cuantización de 8 bits del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario strikke en formato MLX para su ejecución en hardware Apple Silicon. El modelo base es un transformer de mezcla de expertos (MoE) con 35 mil millones de parámetros nominales y aproximadamente 3 mil millones activos por token, con una ventana de contexto de un millón de tokens y capacidades de visión y lenguaje. Esta versión concreta aplica una cuantización uniforme de 8 bits (esquema oQ8e) con grupo de tamaño 64, preservando el módulo de predicción multi-token (MTP) del modelo original.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamaño y contexto largo en equipos con memoria unificada de 64 GB, algo imposible con los pesos en BF16 (que ocuparían más de 110 GB). El autor reporta un uso residente de aproximadamente 36,5 GB con offload del módulo PLE a SSD y caché KV de 8 bits, lo que lo sitúa en el límite práctico de un Mac de gama alta.

El modelo está pensado para tareas de razonamiento, generación de código, matemáticas y comprensión de imágenes, con un modo de razonamiento explícito (thinking) que mejora notablemente los resultados en benchmarks. La licencia Apache 2.0 del modelo base se mantiene en esta cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con visión y módulo MTP |
| Parametros totales | 56.823.261.843 (≈56,8 B en safetensors) |
| Parametros activos | ≈3 B por token (según model card del base) |
| Longitud de contexto | 1.000.000 tokens (según model card del base) |
| Tipos de cuantizacion | oQ8e: 8 bits uniforme, grupo 64; 8-bit/32 en shards PLE n-gram; 8-bit/128 en 261 tensores; salida BF16 |
| Idiomas soportados | Inglés (en) según metadatos; el base declara multilingüe pero esta ficha solo lista en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, ~9,8 bpw, 57,8 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35 B de parámetros totales y unos 3 B activos por token, lo que reduce el coste computacional por paso manteniendo una capacidad de representación alta. Incorpora un codificador visual para entrada image-text-to-text y una ventana de contexto de un millón de tokens. Incluye un módulo de predicción multi-token (MTP) que permite decodificación especulativa interna y acelera la generación. El autor de esta cuantización preserva dicho módulo y recomienda activarlo con profundidad adaptativa máxima de 3.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO en el modelo base, más allá de lo que declara la model card original (no incluida aquí). La innovación técnica de esta publicación es la cuantización oQ8e: un esquema de 8 bits con grupo 64 y matriz de importancia mejorada (enhanced imatrix), sin tensores de baja precisión en ninguna capa, con salida en BF16 y soporte de offload del módulo PLE a SSD. El autor reporta una perplejidad de 23,26 sobre 2.044 posiciones de Moby Dick, frente a 23,70 en la versión de 6 bits y 24,26 en la de 4 bits, lo que indica una degradación mínima por cuantización.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta un millón de tokens.
- Razonamiento explícito mediante modo thinking (etiquetas think), con mejora sustancial en benchmarks (media de 79,8 sin thinking frente a 91,8 con thinking).
- Razonamiento matemático: 96,0 en GSM8K en ambos modos.
- Comprensión de imágenes y texto (pipeline image-text-to-text).
- Generación de código y soporte de tool calling / function calling (heredado del modelo base, no verificado en esta cuantización).
- Decodificación especulativa mediante MTP con profundidad adaptativa.
- Capacidades multilingües limitadas según metadatos (solo en declarado).
- Cuantización KV en 8 bits (affine8) para reducir memoria en contextos largos.

## Casos de uso

- Análisis de documentos largos con imágenes: el modelo puede procesar contratos, informes o papers de cientos de miles de tokens junto con figuras y tablas, gracias a su contexto de 1 M y su entrada multimodal, en un Mac con 64 GB de memoria unificada.
- Asistente de código en local: con GSM8K de 96,0 y soporte de tool calling, puede integrarse en flujos de revisión de código o generación de tests dentro de un entorno de desarrollo sin conexión.
- Razonamiento matemático y resolución de problemas: útil para tutores automáticos o verificación de cálculos, con el modo thinking activado para mayor precisión.
- Atención al cliente automatizada: conversaciones multi-turno con historial extenso y adjuntos de imagen, aprovechando la ventana de 1 M tokens y el modo thinking para respuestas razonadas.
- Investigación académica en local: evaluación de modelos MoE multimodales en hardware de consumo, comparando precisión y latencia con distintas configuraciones de cuantización.
- Prototipado de agentes multi-paso: el MTP y el modo thinking permiten cadenas de razonamiento y llamadas a herramientas en un solo equipo, sin depender de la nube.
- Procesamiento de imágenes médicas o técnicas (con las cautelas oportunas): descripción y extracción de información de imágenes junto con texto largo.

## Benchmarks y rendimiento

Resultados reportados por el autor (100 muestras por suite, oMLX 0.8.5, thinking off/on):

| Suite | Thinking off (acc.) | Tiempo (s) | Thinking on (acc.) | Tiempo (s) |
|---|---|---|---|---|
| MMLU | 70,0 | 79 | 90,0 | 695 |
| HellaSwag | 91,0 | 36 | 95,0 | 158 |
| ARC-C | 82,0 | 39 | 94,0 | 104 |
| WinoGrande | 70,0 | 32 | 93,0 | 671 |
| GSM8K | 96,0 | 204 | 96,0 | 273 |
| TruthfulQA | 70,0 | 46 | 83,0 | 471 |
| Media | 79,8 | — | 91,8 | — |

Con n=100 por suite, el margen de error es de ±3–5 pp; diferencias inferiores a 5 pp entre configuraciones deben tratarse como ruido. No se han publicado comparaciones directas con otros modelos en la información disponible.

## Requisitos de hardware

- Memoria residente: ≈36,5 GB con offload del módulo PLE a SSD y caché KV de 8 bits.
- Tamaño del repo: 62,1 GB (13 shards, ~9,8 bpw), por lo que se necesita al menos ese espacio en disco más margen para el offload.
- GPU recomendadas: hardware Apple Silicon con memoria unificada de 64 GB o superior (M2 Max, M3 Max, M4 Max, M2/M3 Ultra). No es compatible con CUDA ni con GPUs NVIDIA de consumo tipo RTX 4090 (24 GB) por falta de memoria.
- No cabe en GPUs de consumo de 24 GB ni en Macs de 32 GB; el autor advierte que no coexiste con un segundo modelo grande en una máquina de 64 GB.
- Despliegue: librería MLX (oMLX 0.8.5 o superior), con `trust_remote_code: false`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Ajustes recomendados: `enable_thinking: true`, `mtp_enabled: true` con `mtp_adaptive_max_depth: 3`, `qwen4_ple_ssd_offload: true`, `a8_prefill_enabled: true` (mínimo 128 tokens), `turboquant_kv_enabled: true` con esquema affine8 y 8 bits.
- Latencia y throughput: no se proporcionan cifras de tokens por segundo; los tiempos de benchmark (por ejemplo, 695 s para MMLU con thinking) dan una idea del orden de magnitud en hardware Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ8e-mtp (esta ficha) | ≈56,8 B | ≈3 B | 1 M | Apache 2.0 | MLX safetensors 8-bit | Cuantización oQ8e, PPL 23,26 |
| Qwen4-35B-A3B (base, BF16) | ≈56,8 B | ≈3 B | 1 M | Apache 2.0 | safetensors BF16 | Requiere >110 GB; no cabe en 64 GB |
| Qwen4-35B-A3B oQ4e | ≈56,8 B | ≈3 B | 1 M | Apache 2.0 | MLX safetensors 4-bit | PPL 24,26; menor precisión, menor memoria |
| Qwen4-35B-A3B oQ6e | ≈56,8 B | ≈3 B | 1 M | Apache 2.0 | MLX safetensors 6-bit | PPL 23,70; compromiso entre memoria y precisión |

No se dispone de datos de benchmarks de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Solo se declara inglés como idioma soportado en los metadatos; el rendimiento en castellano no está verificado.
- Riesgo de alucinación inherente a los modelos de lenguaje, especialmente en modo thinking con cadenas largas; TruthfulQA se queda en 83,0 incluso con thinking.
- Los benchmarks tienen n=100 por suite (±3–5 pp), por lo que las diferencias pequeñas no son concluyentes.
- La cuantización de 8 bits introduce una degradación mínima pero medible (PPL 23,26 frente a la referencia BF16 no reportada).
- Requiere hardware Apple Silicon de 64 GB o más; no es desplegable en CUDA, vLLM ni llama.cpp según la información disponible.
- El offload del módulo PLE a SSD implica acceso a disco durante la inferencia, lo que puede afectar la latencia.
- El autor advierte que no debe cargarse junto a otro modelo grande en una máquina de 64 GB.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base y las dependencias de MLX para uso comercial.
- `trust_remote_code: false`: el código remoto de tokenización se conserva solo como referencia; no se ejecuta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strikke/Qwen4-35B-A3B-oQ8e-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Leaderboard de inteligencia oMLX: https://omlx.ai/benchmarks/intelligence
- Resultados MMLU (thinking off): https://omlx.ai/benchmarks/intelligence/1jhbp5v9
- Resultados HellaSwag (thinking off): https://omlx.ai/benchmarks/intelligence/9rf5798g
- Resultados ARC-C (thinking off): https://omlx.ai/benchmarks/intelligence/aby1uc0b
- Resultados WinoGrande (thinking off): https://omlx.ai/benchmarks/intelligence/8syv87fv
- Resultados GSM8K (thinking off): https://omlx.ai/benchmarks/intelligence/zrq6e3i5
- Resultados TruthfulQA (thinking off): https://omlx.ai/benchmarks/intelligence/uuqpgv37
- Resultados MMLU (thinking on): https://omlx.ai/benchmarks/intelligence/4rrlgi96
- Resultados HellaSwag (thinking on): https://omlx.ai/benchmarks/intelligence/00271n1i
- Resultados ARC-C (thinking on): https://omlx.ai/benchmarks/intelligence/jnajj7wo
- Resultados WinoGrande (thinking on): https://omlx.ai/benchmarks/intelligence/ke3tprf0
- Resultados GSM8K (thinking on): https://omlx.ai/benchmarks/intelligence/6a54vmfm
- Resultados TruthfulQA (thinking on): https://omlx.ai/benchmarks/intelligence/mcowciyk
