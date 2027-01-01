# timbuksu/Agnes-3.1-Pro-NVFP4-FLARE

## Resumen

Agnes-3.1-Pro-NVFP4-FLARE es un paquete de inferencia precompilado ("runtime core") para el modelo base `Agnes-AI/Agnes-3.1-Pro`, exportado y publicado por el usuario de Hugging Face `timbuksu`. No es un modelo nuevo: es una distribución cuantizada y optimizada del modelo original, pensada para ejecutarse con el runtime propietario Flare sobre GPU NVIDIA Blackwell SM120 (`gb202`).

El paquete incluye los pesos cuantizados en NVFP4 (expertos MoE enrutados) y MXFP8 (proyecciones densas sensibles), el tokenizador y toda la configuración de runtime necesaria para alcanzar una ventana de contexto de 1.000.000 de tokens con caché KV residente en VRAM (1.687.552 tokens KV) y decodificación especulativa DFlash2 de hasta 7 tokens por paso.

La relevancia de esta ficha es doble: por un lado, es un ejemplo de empaquetado "listo para producción" de un MoE grande con visión integrada y contexto extremadamente largo; por otro, sus restricciones son notables (runtime propietario, hardware SM120 exclusivo, licencia personalizada que conviene revisar antes de cualquier uso comercial).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE denso-esparcido híbrido con capas reutilizadas en bucle (48 capas únicas de decodificador), torre de visión BF16 de 27 capas, decodificación especulativa DFlash2 |
| Parámetros totales | No disponible (el número de parámetros no se indica en la información proporcionada) |
| Parámetros activos | No disponible (se indica router MoE con 512 expertos enrutados por capa, pero no el número de expertos activos ni el total de parámetros activos) |
| Longitud de contexto | 1.000.000 tokens (`max_sequence_tokens=1,000,000`) |
| Tipos de cuantización | NVFP4 (expertos MoE, cabeza de propuestas DFlash2), MXFP8 (proyecciones densas GDN/QSA, `lm_head`), BF16 (capas sensibles, torre de visión, embeddings residiendo en host) |
| Idiomas soportados | No disponible |
| Licencia | `agnes-3.1-pro-license` (licencia "other", enlace en el `LICENSE` del modelo fuente) |
| Formato de pesos | Paquete nativo de Flare (runtime core), no GGUF ni safetensors estándar |

## Arquitectura y entrenamiento

El modelo base `Agnes-AI/Agnes-3.1-Pro` combina un backbone de decodificador con bloques GDN (proyecciones `in_proj_qkv`, `in_proj_z`, `out_proj`, `in_proj_b`, `in_proj_a`) y bloques QSA (atención con `q_proj`, `k_proj`, `v_proj`, `o_proj` e `indexer.index_qk_proj`), más un router MoE con 512 expertos enrutados por capa. La versión FLARE aplica una deduplicación estructural de capas en bucle: las capas 20..23, 24..27 y 28..31 se almacenan y cargan una única vez, quedando 48 capas únicas de decodificador y recuperando 11,27 GiB de VRAM sin cambio numérico. Además incorpora una torre de visión de 27 capas en BF16 para tareas image-text-to-text.

La cuantización se hizo con GPTQ de Hessian agrupada con Cholesky para los expertos enrutados (512 expertos por capa única), con divergencia KL de 0,048395, acuerdo top-1 del 92,95 % y ratio de perplejidad de 1,000323 frente a BF16 en secuencias retenidas. La decodificación y verificación especulativa usan W4A16 exacto (`--force-moe-decode-a16`), mientras que el prefill usa NVFP4 calibrado. Los expertos se comprimen además con CSF (`--expert-scale-compression csf`). La decodificación especulativa DFlash2 utiliza un modelo borrador de 5 capas (`incoai/Qwen3.8-Flash-Next-DFlash2`) con anchos de 1 a 8 y hasta 7 tokens de borrador por paso, con taps post-bucle `[5, 15, 33, 43, 53]` y fases RoPE en FP64 para preservar precisión de ventana deslizante más allá de 1.000.000 de tokens.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de ajuste (RLHF, DPO u otras) del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con control de esfuerzo (`reasoning_effort` con valores `"none"`, `"low"`, `"medium"` y `"xhigh"`, por defecto `"xhigh"`).
- Generación de código: la prueba de humo con `reasoning_effort="none"` produjo 342 tokens a 321,3 tok/s.
- Razonamiento matemático: prueba de humo con `reasoning_effort="low"` (70 tokens de razonamiento + 7 de salida) a 175,8 tok/s con respuesta exacta.
- Visión (image-text-to-text): encoder BF16 de 27 capas; la prueba con 64 tokens de imagen tardó 0,11 s y describió la escena correctamente.
- Contexto extremadamente largo: verificada la recuperación exacta en un test needle-in-a-haystack con 280.295 tokens de prompt.
- Decodificación especulativa DFlash2: agregado de 169 rondas con anchura 8, 669 tokens emitidos y media de 3,96 tokens por ronda a 299,1 tok/s de decodificación en GPU.
- Multilingüismo: no disponible (los idiomas soportados no se especifican).
- Tool calling / function calling y razonamiento agente multi-paso: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Atención al cliente con contexto muy largo: el modelo gestiona conversaciones multi-turno con hasta 1.000.000 de tokens de ventana y una caché KV puramente en VRAM de 1.687.552 tokens, lo que permite mantener historiales extensos sin truncar.
- Razonamiento matemático por lotes: con `reasoning_effort="low"` el modelo emite 70 tokens de razonamiento y responde en 175,8 tok/s; útil para pipelines de resolución de problemas en producción con latencia acotada.
- Generación de código en una integración de CI/CD: la prueba de humo de generación de código con `reasoning_effort="none"` y 342 tokens en 1,06 s a 321,3 tok/s muestra que el modo sin razonamiento es adecuado para tareas de autocompletado o generación de fragmentos dentro de un pipeline.
- Análisis documental con recuperación sobre corpus extenso: el test needle-in-a-haystack con 280.295 tokens de prompt en 21,13 s (13.263 tok/s de prefill+decodificación) y recuperación exacta demuestra que el modelo es apto para búsqueda de pasajes relevantes en documentos muy largos.
- Descripción y comprensión de imágenes en un servicio de streaming: la torre de visión BF16 procesa imágenes con 64 tokens en 0,11 s, lo que permite integrar descripción de escenas en servicios con baja latencia.
- Descarga y resumen de informes largos: la combinación de ventana de 1M tokens y la tabla de embeddings PLE de 26,82 GiB servida desde RAM facilita el procesamiento de informes de decenas o cientos de miles de tokens sin dividir el documento.
- Generación especulativa de alto rendimiento en inferencia interactiva: el DFlash2 con anchura 8 permite alcanzar 3,96 tokens por ronda de media, útil para aplicaciones de chat interactivo donde la latencia por token es crítica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La información proporcionada incluye mediciones de pruebas de humo, no de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.):

| Medición | Valor |
|---|---|
| Generación de código (`reasoning_effort="none"`, 342 tokens) | 321,3 tok/s end-to-end, 1,06 s |
| Razonamiento matemático (`reasoning_effort="low"`, 70+7 tokens) | 175,8 tok/s, respuesta exacta (482) |
| Razonamiento por defecto (`reasoning_effort="xhigh"`, 225+5 tokens) | 271,5 tok/s, respuesta exacta (Yes) |
| Visión multimodal (encoder BF16, 64 tokens de imagen) | 0,11 s, descripción de escena correcta |
| Needle-in-a-haystack (280.295 tokens de prompt) | 21,13 s (13.263 tok/s prefill+decodificación), recuperación exacta |
| DFlash2 agregado (169 rondas, anchura 8) | 669 tokens, 3,96 tokens/ronda, 299,1 tok/s de decodificación |

## Requisitos de hardware

- VRAM fija estimada: 68,59 GiB de GPU, más 1,19 GiB de memoria host mapeada (tabla PLE de 26,82 GiB servida desde RAM).
- Caché KV puramente en VRAM: 25,2 GiB asignados al cargar (26.368 páginas = 1.687.552 tokens KV, 148 slots de snapshot compartidos).
- GPU objetivo: NVIDIA Blackwell SM120 (`gb202`), TP=1; la medición de referencia se hizo sobre una única NVIDIA RTX PRO 6000 de 96 GB. No es compatible con GPUs consumer al uso porque el runtime solo está exportado para SM120 (`gb202`).
- No cabe en GPUs consumer estándar: el footprint de 68,59 GiB de VRAM excede cualquier tarjeta consumer actual salvo configuraciones de 96 GB como la RTX PRO 6000; no se documentan configuraciones en otras GPUs.
- Opciones de despliegue: runtime propietario Flare (`flare run timbuksu/Agnes-3.1-Pro-NVFP4-FLARE --embedding-table-storage ram`). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Tiempo de arranque: 26,0 s con page cache caliente, 32,2 s en frío.
- Concurrencia: `max_concurrency=8`, `image_concurrency=4`, `prefill_chunk_size=4096` y 104 CUDA graphs capturados.
- Latencia y throughput: 321,3 tok/s (código), 175,8 tok/s (matemáticas con razonamiento bajo), 271,5 tok/s (razonamiento por defecto), 299,1 tok/s en decodificación especulativa; 13.263 tok/s de prefill+decodificación en un prompt de 280.295 tokens.

## Comparativa con modelos similares

No disponible. La información proporcionada no documenta modelos comparables de la misma categoría con la misma combinación de MoE, visión, 1M de contexto y runtime propietario, ni ofrece datos de benchmarks frente a alternativas como para realizar una comparativa fiable.

## Limitaciones y advertencias

- Licencia `agnes-3.1-pro-license` personalizada: es necesario leer el `LICENSE` del modelo fuente (`timbuksu/Agnes-3.1-Pro-NVFP4-FLARE-src` revisión `a28148380de47dfaa50bf0cf1d12a34f238d1fba`) antes de usar el modelo en producción o comercialmente, porque no es una licencia estándar de código abierto.
- Dependencia de un runtime propietario: los pesos se distribuyen en formato nativo de Flare y no en GGUF o safetensors estándar; no se documenta compatibilidad con vLLM, llama.cpp, Ollama u otros frameworks habituales.
- Hardware muy específico: solo está exportado para NVIDIA Blackwell SM120 (`gb202`) con TP=1; no hay garantías de funcionamiento en otras arquitecturas o configuraciones.
- Memoria host intensiva: la tabla PLE de 26,82 GiB debe servirse desde RAM o disco, lo que exige una máquina con al menos ~27 GiB de memoria host disponible además de los 68,59 GiB de VRAM.
- Riesgo de alucinación: no se documenta ninguna evaluación de alucinación en la información proporcionada; el modelo debe validarse en el dominio concreto antes de confiar en sus respuestas.
- Idiomas y sesgos: no se especifican idiomas soportados ni análisis de sesgos, lo que limita la evaluación de su comportamiento fuera del inglés.
- Cuantización: aunque el autor reporta pérdidas mínimas en relación con BF16 (KL 0,048395, ratio de perplejidad 1,000323), la cuantización NVFP4/MXFP8 introduce aproximaciones que conviene verificar en tareas sensibles.
- La ficha describe mediciones del propio autor; no hay resultados de benchmarks públicos independientes que confirmen estas cifras.

## Enlaces

- Hugging Face: https://huggingface.co/timbuksu/Agnes-3.1-Pro-NVFP4-FLARE
- Modelo fuente cuantizado: https://huggingface.co/timbuksu/Agnes-3.1-Pro-NVFP4-FLARE-src
- Modelo base original: https://huggingface.co/Agnes-AI/Agnes-3.1-Pro
- Modelo borrador DFlash2: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Licencia (`LICENSE` del modelo fuente): https://huggingface.co/timbuksu/Agnes-3.1-Pro-NVFP4-FLARE-src/blob/a28148380de47dfaa50bf0cf1d12a34f238d1fba/LICENSE
