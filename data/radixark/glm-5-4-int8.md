# RadixArk/GLM-5.4-INT8

## Resumen

GLM-5.4-INT8 es una versión cuantizada en W8A8 INT8 del modelo GLM-5.4 de Zhipu AI (zai-org), publicada por RadixArk el 23 de diciembre de 2026. Se trata de un transformer MoE multimodal de gran escala con 753.985.860.610 parámetros en los pesos totales del Hub, 256 expertos enrutados por capa MoE y una ventana de contexto nativa de 1.048.576 tokens. El checkpoint conserva además la torre de visión, de modo que el pipeline declarado es image-text-to-text.

La aportación de esta ficha no es un modelo nuevo, sino una cuantización de precisión reducida (pesos INT8 simétricos por canal de salida con activaciones INT8 dinámicas por token) de todos los 59.044 proyectores lineales del modelo base, en formato `compressed-tensors`. El tamaño del payload tensorial es de 705,54 GiB repartidos en 142 shards de safetensors, frente a los 704,99 GiB del checkpoint original en FP8 block-128: la cuantización no reduce el pie de memoria, sino que cambia el esquema numérico a INT8, lo que resulta relevante para entornos de inferencia y kernels que aprovechan W8A8 (por ejemplo, SGLang con `--quantization w8a8_int8`) y para auditar la fidelidad numérica del proceso.

Su interés práctico radica en que permite desplegar un modelo MoE de 754.000 millones de parámetros con contexto de un millón de tokens usando 16 GPUs en paralelo de tensor y de expertos, con decodificación especulativa EAGLE y soporte de tool calling y parser de razonamiento en el runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con arquitectura loop (`GlmLoopForConditionalGeneration`): 78 capas físicas más 1 capa borrador NextN/MTP integrada, equivalente a 106 slots efectivos de loop; atención MLA y indexadores dispersos DSA; codificador de visión multimodal |
| Parametros totales | 753.985.860.610 (metadatos del Hub); 142 shards de safetensors |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (nativa) |
| Tipos de cuantizacion | W8A8 INT8 por canal de salida con activaciones INT8 simétricas dinámicas por token (`compressed-tensors`, `format: "int-quantized"`); torre de visión, embeddings, normas, gates de router, gates de loop y `lm_head` conservados en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | GLM-5.4 License (`license: other`, `license_name: glm-5.4`), heredada de zai-org/GLM-5.4 |
| Formato de pesos | safetensors (142 shards, `format: pt`) más config/tokenizer/chat template en formato Hugging Face; compatible con `transformers` y SGLang |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE con mecanismo de "loop" (`glm_loop`), formado por 78 capas físicas más una capa borrador NextN/MTP, que da lugar a 106 slots efectivos de loop. Cada capa MoE cuenta con 256 expertos enrutados. La atención es MLA (Multi-head Latent Attention) con indexadores dispersos DSA (Dynamic Sparse Attention), y el modelo incorpora además una torre de visión y un merger para entrada de imágenes, de ahí el pipeline `image-text-to-text`. El modelo base zai-org/GLM-5.4 se distribuye originalmente en FP8 con bloques de 128 y un peso de 704,99 GiB.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible (número de tokens, composición del dataset, uso de RLHF/DPO o datos multimodales concretos quedan como no disponibles). Lo que sí documenta el autor de la cuantización es el contrato numérico: 59.044 proyectores lineales se cuantizan a INT8, de los cuales 58.368 corresponden a expertos enrutados repartidos en 76 capas MoE (75 capas del tronco, de la 3 a la 77, más 1 capa MTP, 256 expertos × `gate_proj`/`up_proj`/`down_proj`) y 676 a proyecciones no enrutadas (MLP densas 0..2, atención MLA `q/kv/o`, indexadores DSA y `shared_experts`). Se preservan byte a byte 892 tensores de alta precisión: torre de visión y merger, `embed_tokens`, `lm_head`, normas, gates y sesgos de corrección del router, y gates de la región de loop. La cuantización de pesos es simétrica por canal de salida (`scale = clamp(absmax / 127, finfo(fp32).eps)`, redondeo al más cercano limitado a [-127, 127]) con `weight_scale` en FP32 de forma `[N, 1]`.

## Capacidades

- Generación de texto autoregresiva y multimodal (imagen + texto como entrada), con chat template byte a byte idéntico al modelo base.
- Razonamiento y seguimiento de cadena de pensamiento: el runtime documentado incluye `--reasoning-parser auto`, lo que implica soporte de modo de razonamiento en el modelo base.
- Tool calling / function calling: el arranque de SGLang emplea `--tool-call-parser auto`.
- Uso en agentes y razonamiento multi-paso, apoyado en el contexto nativo de 1.048.576 tokens.
- Decodificación especulativa con EAGLE y la capa borrador NextN/MTP integrada en el checkpoint.
- Atención dispersa dinámica (DSA) y paralelismo de contexto para prefill en secuencias muy largas.
- Capacidades multilingües: no disponible (el Hub no lista los idiomas soportados).

## Casos de uso

- Atención al sector legal o de cumplimiento normativo: documentos completos de hasta 1.048.576 tokens pueden procesarse en una sola pasada sin troceado, gracias al contexto nativo del modelo y al prefill con paralelismo de contexto (`--enable-prefill-cp`).
- Análisis de informes técnicos con figuras: al ser un modelo image-text-to-text, permite extraer datos de capturas de pantalla, gráficos o PDF rasters acompañados de texto largo en una misma ventana.
- Asistentes de programación en pipeline CI/CD: con tool calling y contexto de un millón de tokens, el modelo puede revisar repositorios completos, invocar herramientas de build y comentar resultados dentro de un flujo automatizado.
- Agentes de investigación en múltiples pasos: la capa NextN/MTP y la decodificación especulativa EAGLE reducen la latencia por token, lo que hace viable ciclos largos de razonamiento con llamadas a herramientas.
- Indexación y recuperación de código o documentación en grandes corpus: el modelo puede generar resúmenes o preguntas de evaluación sobre ficheros extensos en una sola inferencia.
- Evaluación comparativa de cuantizaciones: útil para equipos que necesitan decidir entre el checkpoint FP8 original y un W8A8 INT8, validando fidelidad numérica con la auditoría SHA256 de ficheros de configuración y tokenizer.
- Servicio de inferencia de alta concurrencia con SGLang: el despliegue documentado (`--tp-size 16 --ep-size 16 --attn-dp-size 16 --enable-dp-lm-head`, KV cache en BF16) sirve de referencia para configuraciones de expertos paralelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card únicamente documenta auditoría estructural y numérica: 142/142 shards verificados, 59.044/59.044 proyectores lineales almacenados como `I8` + `weight_scale` FP32, 0 claves `_scale_inv` residuales y 0 valores no finitos durante de-cuantización/re-cuantización en FP32, así como sumas de comprobación SHA256 de `config.json`, `tokenizer.json`, `chat_template.jinja` y `model.safetensors.index.json`.

## Requisitos de hardware

- Payload tensorial de 705,54 GiB (705,55 GiB en disco) en 142 shards; el checkpoint original FP8 ocupaba 704,99 GiB. Para cargar pesos y ejecutar inferencia hacen falta, como mínimo, unas 16 GPUs de 80 GiB (H100, H200, A100 80GB o similares) sumando 1.280 GiB de VRAM, además del espacio para KV cache.
- El despliegue documentado por el autor es un servidor SGLang con `--tp-size 16 --ep-size 16 --attn-dp-size 16 --enable-dp-lm-head`, KV cache en bfloat16 y decodificación especulativa EAGLE (2 pasos, top-k 1, 3 tokens borrador).
- Para contexto largo con paralelismo de prefill: `--tp-size 16 --ep-size 16 --enable-prefill-cp --attn-cp-size 16 --cp-strategy interleave`.
- No cabe en GPU de consumo (RTX 4090 de 24 GB o similares); tampoco en un nodo de 8×H100 sin cuantización adicional o mecanismos de offload no documentados.
- Opciones de despliegue documentadas: SGLang (`--quantization w8a8_int8`) y `transformers` (declarado como `library_name`). No se documentan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión / formato | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| GLM-5.4-INT8 (RadixArk) | 753.985.860.610 | 1.048.576 | W8A8 INT8 (`compressed-tensors`), 705,54 GiB | Sí (image-text-to-text) | GLM-5.4 License | Hugging Face, 191 descargas, 4 likes |
| GLM-5.4 (zai-org) | 753.985.860.610 (mismo esqueleto) | 1.048.576 | FP8 block-128, 704,99 GiB | Sí | GLM-5.4 License | Hugging Face (modelo base) |
| Otros modelos MoE comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La model card no incluye comparativas frente a otros modelos; los dos únicos datos de referencia disponibles son el modelo base FP8 y este checkpoint INT8.

## Limitaciones y advertencias

- No hay benchmarks publicados que respalden una degradación o mejora de calidad frente al checkpoint FP8 original; la cuantización W8A8 puede afectar a la perplejidad y a tareas sensibles a la precisión.
- La cuantización no reduce el tamaño del repo (705,54 GiB frente a 704,99 GiB del FP8 original): no sirve para ahorrar memoria, solo para cambiar el esquema numérico de ejecución.
- Los 892 tensores en BF16/FP32 (torre de visión, `lm_head`, embeddings, normas y gates) siguen requiriendo precisión completa y memoria acorde; no se documenta una versión completamente cuantizada.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada; el modelo base no documenta ni evaluación de sesgos ni límites de idioma, y los idiomas soportados no están listados.
- El contexto de 1.048.576 tokens no evita errores de recuperación en el centro de ventanas largas; aquí no hay evaluación publicada de "recall" en contexto extenso.
- Licencia `glm-5.4` (categoría "other"): se hereda de zai-org/GLM-5.4 y no se detallan aquí las condiciones de uso comercial; conviene revisar el `LICENSE` del repositorio antes de desplegar en producción.
- Requiere código remoto (`--trust-remote-code`) y un runtime muy específico (SGLang con soporte w8a8_int8 y EAGLE); la compatibilidad con `transformers` puro no está validada en la documentación.
- Checkpoint recién publicado (23-24 de diciembre de 2026) con solo 191 descargas y 4 likes: poca validación comunitaria, pese a la auditoría SHA256 de la configuración y el tokenizer.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RadixArk/GLM-5.4-INT8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Licencia del repositorio: https://huggingface.co/RadixArk/GLM-5.4-INT8/blob/main/LICENSE
