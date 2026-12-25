# original-el8/GLM-5.4-NVFP4-FLARE

## Resumen

GLM-5.4-NVFP4-FLARE es un paquete de pesos preparado por el usuario `original-el8` para el runtime nativo Flare (implementado en Rust), basado en la cuantización NVFP4 `RadixArk/GLM-5.4-NVFP4`, que a su vez deriva del modelo `zai-org/GLM-5.4` de Zhipu AI. Incluye el núcleo de inferencia compilado en CUDA, grafos de ejecución capturados y pesos de un borrador especulativo DFlash2 de 5 capas, además de una torre de visión BF16 de 24 capas para imágenes y vídeo MP4.

El modelo emplea la arquitectura `GlmLoopForConditionalGeneration` con 754.000 millones de parámetros, 78 capas físicas y 106 capas efectivas (con capas en bucle) y mezcla de expertos (MoE) cuantizada en NVFP4. Su rasgo más destacable es una ventana de contexto nativa de 1.048.576 tokens gestionada con caché KV en FP8 (MLA D576 más FP8 IndexShare), repartida entre 203.840 tokens en VRAM y 844.736 en RAM del host.

Es relevante ahora porque muestra el estado del arte en despliegue de modelos de más de 700.000 millones de parámetros en un único acelerador NVIDIA GB300 (SM 10.3) con memoria HBM3e y LPDDR5X de Grace, alcanzando un prefill de hasta 8.486 tok/s a 32K y decodificación de hasta 105,1 tok/s en concurrencia 4. La contrapartida es que el paquete es exclusivo del runtime Flare y no puede cargarse directamente en Transformers, vLLM, SGLang ni llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `GlmLoopForConditionalGeneration` (MoE con 78 capas físicas y 106 efectivas, capas en bucle), más torre de visión BF16 de 24 capas |
| Parametros totales | 754.000 millones (754B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (203.840 en VRAM + 844.736 en RAM del host) |
| Tipos de cuantizacion | NVFP4 con CSF de 4 bits en línea (`csf_tma_v2`) para pesos MoE; MXFP8 para densas, MLA y `lm_head`; FP8 para caché KV (D576 MLA + IndexShare) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | Pesos nativos del runtime Flare (kernel CUDA compilados y grafos CUDA capturados), repartidos en 112 ficheros, 383,42 GiB en disco; no compatible con safetensors/GGUF estándar |

Periodo de contexto adicional: chunk de prefill de 8.192 tokens y hasta 4 peticiones concurrentes (`gb300-tp1`, una sola GPU, `sm_103`).

## Arquitectura y entrenamiento

El núcleo del modelo es una arquitectura MoE con capas en bucle (`GlmLoopForConditionalGeneration`), con 78 capas físicas que se ejecutan como 106 capas efectivas. Los pesos MoE se almacenan en NVFP4 con un esquema CSF de 4 bits en línea sin pérdida (`csf_tma_v2`). 28 capas en bucle están fijadas en HBM completa y 47 capas dinámicas residen en dos pools globales elásticos de HBM que se rellenan en el arranque desde la RAM de Grace mediante un mover persistente de 8 SM y el enlace NVLink-C2C; en concreto, 3.936 expertos calibrados (aproximadamente 79,96 GB) se transmiten al inicio sin esperas RCU. Las capas densas, la atención MLA y la cabeza `lm_head` usan MXFP8 en SM 10.3.

La decodificación especulativa la proporciona un borrador DFlash2 de 5 capas con anchuras 1, 2, 4 y 8 y capacidad de 16 tokens. La parte multimodal la aporta una torre de visión BF16 de 24 capas mapeada en RAM del host de Grace, que procesa imágenes y vídeo MP4 decodificado con NVDEC usando 3D MRoPE. No se proporciona información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto, razonamiento, matemáticas y código (perfiles STEM, negocio, redacción y programación medidos explícitamente).
- Comprensión multimodal de imágenes y vídeo MP4 (pipeline `image-text-to-text`, torre de visión de 24 capas BF16 con 3D MRoPE).
- Ventana de contexto de un millón de tokens con recuperación de aguja en paja verificada (21/21 en 128K).
- Decodificación especulativa con DFlash2 (anchos 1, 2, 4, 8), que mejora el throughput de decodificación.
- Servicio de inferencia con concurrencia de hasta 4 peticiones y chunk de prefill de 8.192 tokens.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (no se documenta en la información proporcionada).

## Casos de uso

- Análisis de repositorios completos: el contexto de 1.048.576 tokens permite introducir árboles de código enteros y realizar tareas de resumen, auditoría o localización de referencias cruzadas sin trocear el corpus.
- Atención al cliente con memoria de conversación prolongada: la ventana de un millón de tokens admite sesiones multi-turno de larga duración o con historiales extensos sin resúmenes intermedios, gracias al reparto VRAM/RAM de la caché KV FP8.
- Análisis de vídeo y documentación visual: la torre de visión BF16 con decodificación NVDEC permite procesar directa y eficientemente secuencias MP4, útil en inspección de calidad industrial, moderación de contenido o generación de descripciones con marca temporal.
- Asistente de programación en producción: con 85,1 tok/s sostenidos en un flujo de codificación y hasta 94,8 tok/s agregados a concurrencia 4, es viable en IDE con autocompletado y generación de pruebas.
- Razonamiento documental de tipo búsqueda de aguja en paja: el rendimiento medido (21/21 agujas a 128K) lo hace apropiado para búsqueda de información en contratos, expedientes legales o conjuntos de normas extensos.
- Inferencia empresarial de alto rendimiento: el inicio en frío de 18,0 s y el prefill de 7.920-8.486 tok/s a 8K/32K permiten servir cargas interactivas con latencias bajas una vez cargado el modelo.
- Generación de informes de negocio y contenido STEM: los perfiles medidos (101,8 tok/s en negocio, 96,5 en STEM a concurrencia 4) son adecuados para pipelines batch de generación de documentación técnica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los datos medidos que sí constan son de rendimiento de inferencia en un único GB300 con `flare run`:

| Metrica | Valor medido |
|---|---|
| Carga en frío de pesos | 15,3 s |
| Inicio total hasta `/health` | 18,0 s |
| Prefill (chunk 8.192) a 8K | 7.920 tok/s |
| Prefill a 32K | 8.486 tok/s |
| Prefill a 128K | 7.888 tok/s (21/21 agujas) |
| Decode prosa (C1 / C2 / C4) | 56,2 / 83,9 / 105,1 tok/s (pico 3 s de 131,0 tok/s) |
| Decode STEM (C1 / C2 / C4) | 62,2 / 79,0 / 96,5 tok/s |
| Decode negocio (C1 / C2 / C4) | 64,4 / 80,9 / 101,8 tok/s |
| Decode código (C1 / C2 / C4) | 56,9 / 70,9 / 94,8 tok/s (85,1 tok/s sostenido mono-flujo) |

## Requisitos de hardware

- VRAM: el paquete requiere aproximadamente 250 GiB de HBM3e en un único NVIDIA GB300 (Grace-Blackwell, SM 10.3), más memoria LPDDR5X de Grace para los pools elásticos y la torre de visión. No hay variantes cuantizadas adicionales publicadas en la información disponible.
- GPU recomendadas: exclusivamente NVIDIA GB300 en configuración `gb300-tp1` (una sola GPU). No queda documentada compatibilidad con otras GPU SM 10.3 ni inferiores.
- ¿Cabe en GPU de consumo? No: el tamaño del paquete (383,42 GiB en disco) y el requisito de SM 10.3 lo descartan para RTX 4090, RTX 5090 o similares.
- Despliegue: solo mediante el runtime Flare (`flare download`, `flare run`), que descarga automáticamente la revisión `gb300` y verifica firmas contra `publisher.json`. No es cargable en Transformers, vLLM, SGLang ni llama.cpp.
- Almacenamiento: al menos unos 395 GiB libres en disco para la descarga.
- Latencia y throughput medidos: prefill de 7.920-8.486 tok/s (8K-32K), decodificación de 56,2-64,4 tok/s en mono-flujo y hasta 105,1 tok/s agregados con concurrencia 4, con picos de 131,0 tok/s en ventana de 3 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Rendimiento medido |
|---|---|---|---|---|---|
| GLM-5.4-NVFP4-FLARE | 754B | 1.048.576 tokens | MIT | Nativo Flare (no safetensors/GGUF), solo GB300 | Hasta 105,1 tok/s decode C4; 8.486 tok/s prefill 32K |
| RadixArk/GLM-5.4-NVFP4 | No disponible | No disponible | No disponible | Cuantización NVFP4 base para el paquete FLARE | No disponible |
| zai-org/GLM-5.4 | No disponible | No disponible | MIT (heredada) | Pesos originales del autor | No disponible |

La información disponible solo documenta la relación de derivación entre los tres modelos (FLARE empaqueta la cuantización NVFP4 de Zhipu AI), no datos suficientes para una comparativa numérica con terceros de la misma categoría.

## Limitaciones y advertencias

- Exclusividad de hardware y software: solo funciona en NVIDIA GB300 (SM 10.3) y solo bajo el runtime Flare; no es ejecutable en Transformers, vLLM, SGLang, llama.cpp ni en GPUs de generación anterior.
- Tamaño prohibitivo: 383,42 GiB en disco (112 ficheros, shard máximo de 6,40 GB) y cerca de 250 GiB de HBM3e más RAM de host mapeada; no hay opciones cuantizadas de menor huella.
- Rendimiento y fiabilidad del autor: el repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que se recomienda validar los pesos de forma independiente antes de un uso en producción.
- Idiomas soportados: no disponibles; la model card no documenta cobertura lingüística.
- Sesgos y alucinaciones: no se ha publicado información sobre sesgos, tasas de alucinación ni evaluaciones de seguridad; al ser un modelo de 754B sin datos de evaluación de calidad accesibles, el riesgo de alucinación debe considerarse no cuantificado.
- Licencia MIT heredada de `zai-org/GLM-5.4` y `RadixArk/GLM-5.4-NVFP4`, con permiso de uso comercial, pero sujeta a las condiciones de los modelos base.
- Sin datos de entrenamiento documentados (tokens, composición, RLHF/DPO): la trazabilidad del modelo base es limitada desde esta ficha.
- Concurrencia máxima de 4 peticiones y chunk de prefill de 8.192 tokens: puede ser una restricción en despliegues de alta concurrencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/original-el8/GLM-5.4-NVFP4-FLARE
- Modelo base (cuantización NVFP4): https://huggingface.co/RadixArk/GLM-5.4-NVFP4
- Modelo original: https://huggingface.co/zai-org/GLM-5.4
- Runtime Flare: https://github.com/local-inference-lab/flare
- Licencia MIT: https://huggingface.co/original-el8/GLM-5.4-NVFP4-FLARE/blob/main/LICENSE
