# vanch007/Agnes-3.1-Flash-Uncensored-oQ4e-mtp

## Resumen
Agnes-3.1-Flash-Uncensored-oQ4e-mtp es una compilación cuantizada en formato MLX (oMLX) del modelo multimodal `Agnes-AI/Agnes-3.1-Flash`, publicada por el usuario vanch007. Se trata de un MoE disperso de aproximadamente 42B parámetros totales y unos 4,4B parámetros activos, con 48 capas, 256 expertos (8 activos por token), una tabla PLE de n-gramas de 20B, una cabeza MTP de 0,9B y un tower de visión de 0,45B. El modelo base tiene una ventana de contexto de 1M de tokens y acepta entradas de texto e imagen (pipeline `image-text-to-text`).

El modelo está orientado a Apple Silicon: se distribuye en 10 shards safetensors que suman 39,35 GB, un 3,23× menos que los 127,27 GB en BF16. La cuantización es mixta: expertos enrutados en 4-bit afín, tabla PLE en 4-bit, expertos compartidos y proyecciones sensibles en 8-bit, y tower de visión, normas y routers en BF16/FP32. Además, se ha aplicado una ablación quirúrgica de las direcciones de rechazo en 44 matrices residuales de las capas 14 a 35 para eliminar el comportamiento de negativa estándar ("uncensored").

Su relevancia radica en que permite ejecutar un MoE multimodal de gran tamaño y contexto de 1M en Macs con memoria unificada de 48 GB o más, manteniendo la cabeza MTP para decodificación especulativa, a costa de una cuantización agresiva y de la eliminación de las salvaguardas de rechazo.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `agnes_moe` (`AgnesMoeForConditionalGeneration`, mapeado a `qwen4_exp` en oMLX); MoE disperso con atención híbrida (`agnes_delta_attention` → linear_attention, `agnes_global_attention` → qwen_sparse_attention) y tower de visión |
| Parametros totales | Aproximadamente 42B (42B MoE disperso; incluye tabla PLE n-gramas de 20B, cabeza MTP de 0,9B y tower de visión de 0,45B) |
| Parametros activos | Aproximadamente 4,4B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | Mixta: 4-bit afín (group_size=64) en los 256 expertos enrutados (incluida MTP); 4-bit afín (group_size=32) en la tabla PLE de 128 shards; 8-bit afín (group_size=128) en expertos compartidos; 8-bit afín (group_size=64) en `embed_tokens`, `lm_head`, `hyper_connection`, `linear_attn`, `self_attn`, `indexer`, `ple.key/value_proj` y `mtp.fc_*`; BF16/FP32 en tower de visión, normas, routers, conv1d, `A_log` y `dt_bias` |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors MLX (10 shards, 39,35 GB), librería `mlx` / oMLX |

## Arquitectura y entrenamiento
El modelo es un transformer MoE disperso con 48 capas, 256 expertos enrutados y 8 activos, complementado por expertos compartidos y por una tabla PLE de n-gramas de 20B parámetros. La atención es híbrida: combina capas delta/linear (`agnes_delta_attention`) con capas globales dispersas (`agnes_global_attention`), esquema que permite alcanzar 1M de contexto. Incluye una cabeza de predicción multi-token (MTP de 0,9B parámetros) pensada para decodificación especulativa, y un tower de visión de 0,45B que hace del modelo un VLM (`image-text-to-text`).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en el modelo base. La model card de esta compilación describe únicamente el procedimiento de cuantización y ablación: se extrajeron direcciones unitarias de rechazo en las capas 14 a 35 con 32 pares bilingües (EN + ZH) de prompts dañinos/inofensivos sobre el modelo ya cuantizado (normas de vector crecientes de 0,619 en L14 a 6,780 en L35); después se recargaron las 44 matrices residuales de esas capas (`self_attn.o_proj`, `linear_attn.out_proj`, `mlp.shared_expert.down_proj`) desde los safetensors BF16 originales, se ortogonalizaron en FP32 (`W' = W - 1.0 * r (r^T W)`) y se cuantizaron a 8-bit en una sola pasada. Los 256 expertos 4-bit, la tabla PLE, la cabeza MTP y el tower de visión no se tocaron.

## Capacidades
- Generación de texto y razonamiento multimodal: entradas de texto e imagen mediante pipeline `image-text-to-text` con tower de visión de 0,45B.
- Contexto largo: ventana de 1M tokens apta para documentos extensos y conversaciones multi-turno prolongadas.
- Codificación y matemáticas básicas verificadas en la smoke test del autor (comprobación aritmética `17 * 23 = 391`).
- Decodificación especulativa: la cabeza MTP de 0,9B está preservada, aunque la smoke test se midió con MTP desactivado (AR pura).
- Bilingüe inglés–chino según los metadatos de idioma.
- Comportamiento "uncensored": la ablación reduce las negativas estándar del modelo base.
- Capacidades de tool calling y uso de agentes: no disponibles en la información proporcionada.
- Modo thinking o de razonamiento explícito: no disponible en la información proporcionada.

## Casos de uso
- Asistente multimodal local en Mac: ejecutar un VLM de 42B MoE con 1M de contexto en un Mac con 48–128 GB de memoria unificada, útil para análisis de documentos e imágenes sin salir del dispositivo.
- Procesamiento de documentos extensos: usar los 1M de tokens de contexto para resumir o extraer información de contratos, informes o actas de gran longitud.
- Atención al cliente bilingüe EN/ZH: conversaciones multi-turno con historial largo apoyadas en la ventana de 1M y en el tower de visión para adjuntos.
- Investigación sobre seguridad y alineamiento: comparar el comportamiento del modelo base frente a la versión abliterated en pruebas de rechazo y sesgo.
- Análisis de imágenes en flujos locales: el pipeline `image-text-to-text` permite describir o extraer texto de imágenes en entornos sin conexión.
- Prototipado y generación de código en local: el MoE con ~4,4B activos mantiene latencia de decodificación moderada (57–70 tok/s en M3 Max) para tareas de código y matemáticas.
- Despliegue con decodificación especulativa: activando la cabeza MTP preservada se puede acelerar la generación en Macs compatibles con MLX.

## Benchmarks y rendimiento

El autor publica smoke tests en Apple Silicon (M3 Max 128 GB, SSD externo, modo residente, `mlx 0.33.0` + `mlx-vlm 0.8.1` + oMLX `qwen4_exp`, AR pura con MTP off):

| Medida | Valor |
|---|---|
| Tiempo de carga (en caliente) | 23,58 s (0 claves ausentes o inesperadas) |
| Memoria unificada pico | 39,22–39,29 GB |
| Prefill (prompts cortos en caliente) | 261,5–287,4 tok/s |
| Decode (AR pura) | 57,3–70,3 tok/s (caso `17 * 23 = 391` a 70,27 tok/s) |

No se han publicado resultados de benchmarks de conocimiento o razonamiento (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware
- Memoria: pico medido de 39,22–39,29 GB en modo residente; el autor indica que cabe en Macs Apple Silicon de 48, 64 y 128 GB.
- Plataforma: exclusivamente Apple Silicon con macOS, MLX y una build de oMLX que alias `agnes_moe` a `qwen4_exp` (con los mapeos de atención descritos).
- GPU recomendadas: M3 Max (128 GB) probado; no aplicable a GPU NVIDIA.
- No cabe en GPU de consumo con 24 GB (RTX 4090) por el tamaño de 39,35 GB.
- Opciones de despliegue: `mlx` + `mlx-vlm` y oMLX. vLLM, llama.cpp, Ollama y TGI no están soportados por este formato.
- Descarga: `hf download vanch007/Agnes-3.1-Flash-Uncensored-oQ4e-mtp --local-dir Agnes-3.1-Flash-Uncensored-oQ4e-mtp`.
- Latencia y throughput: 261,5–287,4 tok/s de prefill y 57,3–70,3 tok/s de decode en M3 Max con SSD externo y MTP desactivado; la carga inicial desde almacenamiento en frío dependerá del SSD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / plataforma | Licencia |
|---|---|---|---|---|
| Agnes-3.1-Flash-Uncensored-oQ4e-mtp (esta ficha) | ~42B totales / ~4,4B activos, MoE | 1M | MLX 4-bit mixto, ~39,35 GB, Apple Silicon | Apache-2.0 |
| Agnes-AI/Agnes-3.1-Flash (modelo base) | ~42B totales / ~4,4B activos, MoE | 1M | BF16 safetensors, ~127,27 GB | Apache-2.0 |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

La única comparativa directa posible es con el modelo base: la versión oQ4e-mtp reduce el tamaño 3,23× (a costa de cuantización 4-bit en expertos y PLE) y añade la ablación que reduce las negativas estándar. No se dispone de datos sobre modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias
- La ablación quirúrgica de rechazo reduce las negativas estándar: el modelo puede generar contenido dañino o no seguro. El uso debe cumplir la legislación local y las políticas de la plataforma.
- La cuantización mixta 4-bit en expertos y tabla PLE introduce pérdida de precisión frente al BF16 original, no medida en benchmarks en la información disponible.
- Riesgo de alucinación: no se han publicado resultados de evaluación de fidelidad; el comportamiento del modelo base en este aspecto no está cuantificado.
- Idiomas limitados a inglés y chino; no hay soporte declarado de otros idiomas.
- No hay soporte documentado de tool calling, function calling ni uso como agente.
- Plataforma muy restringida: depende de Apple Silicon, MLX y una build de oMLX con los alias de arquitectura, lo que impide desplegar en la infraestructura habitual de GPU NVIDIA.
- Aunque la licencia es Apache-2.0, el modelo es una modificación derivada del base; conviene revisar la ficha del modelo base y las obligaciones de atribución al redistribuir.
- La smoke test no activa la cabeza MTP, por lo que el rendimiento con decodificación especulativa real no está medido.

## Enlaces
- Hugging Face: https://huggingface.co/vanch007/Agnes-3.1-Flash-Uncensored-oQ4e-mtp
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
