# Pearcenator/NemoChonk-Nano-95B-IQ8R-4.71bpw-Radiance

## Resumen

NemoChonk-Nano-95B-IQ8R-4.71bpw-Radiance es una cuantización comunitaria del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral 5 Nano Preview), publicada por el usuario Pearcenator. Se distribuye en un contenedor propio `.rad` de 58,98 GB (54,93 GiB) con 4,71 bits por peso sobre 100,16 B de parámetros totales, y está diseñada específicamente para servir el modelo en topología tensor-parallel de 4 GPUs RDNA4 (`gfx1201`) mediante el stack Radiance v2.13.0 + TP4-Lab sobre ROCm.

El modelo base es un transformer MoE con mezcla de expertos enrutados (512 expertos) y alrededor de 6,7 B de parámetros activos, además de una torre de visión Pixtral de 30 capas y un módulo MTP (multi-token prediction) para decodificación especulativa. La cuantización híbrida combina expertos nativos MXFP4 sin retocar, un tronco rotado IQ8R (grupos de 256 y 128), cabeza LM en int8 y normas, embeddings y visión en BF16.

La relevancia de esta ficha es de nicho pero concreta: es una de las pocas recetas verificadas para ejecutar un MoE de ~100 B con contexto de 512K y visión sobre GPUs AMD de consumo/prosumer (R9700 de 32 GB), con métricas de fidelidad frente al oráculo BF16 publicadas (KLD 0,008149 nats, 94,25 % de acuerdo top-1) y cifras de rendimiento bajo un límite estricto de 210 W por tarjeta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (texto + visión Pixtral de 30 capas) con módulo MTP; 512 expertos enrutados |
| Parametros totales | 100,16 B (95,2 B activos+MoE sin MTP; 100,16 B con MTP y visión) |
| Parametros activos | ~6,7 B |
| Longitud de contexto | Hasta 524.288 tokens (512K) con KV cache FP8 en la configuración de referencia |
| Tipos de cuantizacion | IQ8R (tronco y MTP, grupo 256 y grupo 128 rotado en `gdp_out`), MXFP4 nativo (expertos enrutados), int8 grupo 128 (cabeza LM), BF16 (normas, embeddings, visión); formato propietario `.rad` a 4,71 bpw |
| Idiomas soportados | No disponible (vocabulario Tekken v15 de 262.144 tokens; sin lista explícita de idiomas) |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como `other` en HF) |
| Formato de pesos | Contenedor `.rad` (Radiance), 58.977.361.920 bytes; incluye `SHA256SUMS.txt`, `nemochonk-draft-vocab.txt`, receta de conversión, chat template y presets TP2/TP4 |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Libreria / hardware objetivo | radiance; ROCm 10.1 / Clang 24, ABI 53, RDNA4 `gfx1201` (Radeon AI PRO R9700) |
| Pipeline HF | image-text-to-text |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral con 95,2 B de parámetros activos+MeO y 100,16 B totales al añadir el módulo MTP y la torre de visión Pixtral. Los expertos enrutados (512 en total) se mantienen en su formato nativo MXFP4 (46,22 GiB, el 84,2 % del contenedor), mientras que el tronco compartido y el MTP se cuantizan a IQ8R con rotación de grupos: el caso crítico es `gdp_out` (`K = 1.536`), que en TP4 se reparte a `K / 4 = 384` por tarjeta y no es divisible por 256, por lo que se aplica grupo 128 para mantener activa la multiplicación matricial WMMA `i8a8h` en TP1, TP2 y TP4. Las normas, embeddings y la torre de visión se conservan en BF16 (4,76 GiB).

La decodificación especulativa se apoya en el módulo MTP del modelo base, alimentado por una lista de vocabulario *draft* de 65.536 IDs ordenados por frecuencia (de los cuales 49.152 se usan por defecto en servicio), lo que reduce las lecturas de la cabeza MTP unas 10,7 veces sin pérdida en la verificación del tronco. El reparto de expertos es por anchura (`expert-split: width`), con una fusión `ar_wres_wrn` de 4 rangos diseñada para determinismo en cola única.

No se dispone en la información aportada de datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO o método de entrenamiento de la visión). La verificación de la cuantización se hizo contra un oráculo BF16 nativo sobre 539 posiciones de 16 documentos reservados y con el vocabulario completo de 262.144 tokens.

## Capacidades

- Generación de texto conversacional y de prosa.
- Razonamiento multi-paso con niveles de esfuerzo configurables (`low`, `high`, `max` en la plantilla `mistrallarge5.jinja`, con mapeo de los valores habituales de clientes OpenAI).
- Generación y edición de código (`file_edit`, `code`) y matemáticas.
- Llamada a herramientas: se ha verificado el formato estructurado `[TOOL_CALLS]`.
- Comprensión de imágenes: pipeline image-text-to-text con torre Pixtral de 30 capas; se ha verificado el reconocimiento de imágenes.
- Decodificación especulativa mediante MTP con vocabulario *draft* reducido y verificación sin pérdida en el tronco.
- Ventana de contexto de hasta 512K tokens con caché KV en FP8 y caché de prefijos de 16 GiB.
- Capacidades multilingües: no disponibles en la información aportada (solo se conoce el tamaño del vocabulario Tekken v15, 262.144 tokens).
- Determinismo de salida en TP4: 300/300 respuestas greedy idénticas bit a bit y coincidencia exacta entre `spec 3/4` y `spec 0`.

## Casos de uso

- Servicio de chat de contexto largo en infraestructura AMD: con 512K tokens de ventana y KV cache FP8, permite mantener conversaciones o analizar documentos completos (contratos, informes, incidencias) sin truncar el contexto, en 4 GPUs R9700 con alrededor de 13 GiB de pesos por tarjeta.
- Asistente de edición de código en producción: las métricas de decodificación del autor muestran 426,7 tok/s en `file_edit` y 426,5 tok/s en `json` en 4x R9700, y el modelo admite tool calling estructurado `[TOOL_CALLS]`, lo que permite integrarlo en pipelines de revisión y parcheo automático de código.
- Procesamiento de documentos con OCR y visión: al ser image-text-to-text con Pixtral, se puede usar para extraer información de capturas, formularios o páginas escaneadas; la torre de visión reside en RAM para liberar VRAM.
- Atención al cliente automatizada: combinación de tool calling, 512K de contexto y concurrencia verificada (943,6 tok/s agregados con c=8, 48/48 peticiones correctas) permite atender múltiples sesiones simultáneas con acceso a herramientas internas.
- Resumen y análisis de repositorios o documentación extensa: el alto rendimiento de prefill en frío a 64K (12.784,8 tok/s) hace viable ingerir ficheros grandes por petición y resumirlos (390,5 tok/s en la tarea `summarization`).
- Puestos de trabajo de investigación con GPU AMD de consumo/prosumer: es una de las pocas rutas verificadas para ejecutar un MoE de ~100 B en 2x o 4x R9700 (colocación `all_vram` o `expert_tiered` con 128 GB de RAM), con un límite de 210 W por tarjeta.
- Evaluación de cuantizaciones y reproducibilidad: el repositorio incluye receta de conversión, checksums y comparativa frente al oráculo BF16, útil como referencia para validar cuantizaciones MoE en gfx1201.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la información disponible. Los datos publicados son métricas de fidelidad de la cuantización y de rendimiento del motor:

**Fidelidad frente al oráculo BF16 (539 posiciones, 16 documentos, vocabulario 262.144)**

| Métrica | Valor | Umbral |
|---|---|---|
| KLD media | 0,008149 nats | PASS <= 0,035 |
| Acuerdo top-1 | 94,25 % | — |
| Perplejidad | 14,2059 vs 14,0727 (1,0095x) | — |
| Determinismo greedy TP4 | 300/300 respuestas idénticas | — |

**Rendimiento en Radiance v2.13.0 + TP4-Lab (ROCm 10.1, BetterBench 26.12.2.2, 4x R9700 TP4, 210 W, 512K ctx)**

| Métrica | Valor |
|---|---|
| Decodificación ponderada combinada | 377,5 tok/s |
| Por tarea | `file_edit` 426,7; `json` 426,5; `math` 395,7; `code` 392,7; `summarization` 390,5; `reasoning` 326,7; `prose` 324,5; `chat` 324,2 tok/s |
| Latencia | TTFT p50 41,1 ms; stream update p50 7,0 ms, p99 9,3 ms |
| Concurrencia | c=4: 747,2 tok/s; c=8: 943,6 tok/s agregados (48/48 OK) |
| Prefill en frío | 64K: 12.784,8 tok/s (2K 10.471,6; 8K 12.577,9; 16K 12.842,4; 32K 12.874,5) |

## Requisitos de hardware

- VRAM: el contenedor ocupa 54,93 GiB. En configuración `all_vram` con 4x R9700 de 32 GB, aproximadamente 13,0 GiB de pesos por tarjeta con la visión en RAM y caché KV FP8 a 512K.
- GPUs objetivo: Radeon AI PRO R9700 (32 GB, RDNA4 `gfx1201`). Configuración alternativa en 2x R9700 + 128 GB de RAM con `expert_tiered`.
- GPU de consumo: sí cabe en GPUs AMD RDNA4 de 32 GB (R9700); no hay datos de ejecución en GPUs NVIDIA ni de consumo inferior en la información disponible.
- Software: Radiance v2.13.0 + TP4-Lab, ROCm 10.1, Clang 24, ABI 53. No se mencionan soporte en vLLM, llama.cpp, Ollama o TGI; el formato `.rad` es específico de Radiance.
- Ajustes recomendados por el autor: `mistrallarge5.shortcut-overlap: "off"` y `mistrallarge5.weight-prefetch: "off"` en multi-GPU RDNA4 para evitar bloqueos de arbitraje MES; `reasoning-effort-map` para evitar errores HTTP 400 con clientes OpenAI.
- Rendimiento estimado: ver sección de benchmarks (377,5 tok/s en decodificación, TTFT p50 de 41,1 ms, hasta 943,6 tok/s agregados con c=8 en 4x R9700 a 210 W).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad / formato | Rendimiento publicado |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-IQ8R-4.71bpw-Radiance | 100,16 B totales, ~6,7 B activos | 512K (524.288 t) | mistral-5-ecosystem-open-weight-license | Contenedor `.rad` (58,98 GB), hardware AMD RDNA4 | KLD 0,008149; 377,5 tok/s en 4x R9700 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 100,16 B totales con MTP y visión; ~6,7 B activos | No disponible en la información aportada | Licencia Mistral (no disponible el detalle) | Pesos originales en Hugging Face | No disponible |
| Otras cuantizaciones GGUF de MoE de ~100 B | Variable según receta (habitualmente 4-8 bpw) | Según runtime (llama.cpp) | Según licencia base | GGUF, ecosistema llama.cpp | No disponible en la información aportada |

No se dispone de datos de modelos comparables adicionales (por ejemplo, familias Qwen3 MoE o DeepSeek) en la información proporcionada; la comparación se limita al modelo base y a cuantizaciones genéricas.

## Limitaciones y advertencias

- Licencia `mistral-5-ecosystem-open-weight-license`: es una licencia "other" de Mistral, no una licencia permisiva estándar; conviene revisar `LICENSE.md` antes de cualquier uso comercial.
- Hardware muy específico: el contenedor `.rad` depende de Radiance v2.13.0, ROCm 10.1 y RDNA4 (`gfx1201`); no se documenta compatibilidad con CUDA, Apple Silicon u otros backends.
- Requiere topología TP4 (o TP2 con `expert_tiered` y 128 GB de RAM); con 4x R9700 hay que fijar `shortcut-overlap: "off"` y `weight-prefetch: "off"` para evitar bloqueos.
- Idiomas soportados no documentados: no hay lista explícita de idiomas ni evaluación multilingüe publicada.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad; los benchmarks publicados miden fidelidad de cuantización y rendimiento, no calidad de respuesta frente al modelo base.
- Restricción de la plantilla de chat: `mistrallarge5.jinja` solo acepta `low`, `high` o `max` en `reasoning_effort`; los clientes OpenAI con otros valores devuelven HTTP 400 si no se configura `reasoning-effort-map`.
- Repositorio comunitario (autor Pearcenator, 0 likes en el momento de la consulta): el soporte y las actualizaciones dependen de un único mantenedor.
- La verificación de la cuantización se limita a 539 posiciones de 16 documentos; fuera de ese conjunto el comportamiento puede diferir del oráculo BF16.

## Enlaces

- Hugging Face: https://huggingface.co/Pearcenator/NemoChonk-Nano-95B-IQ8R-4.71bpw-Radiance
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio del motor: https://github.com/Pearcenator/RadianceTP4-Lab
- Checksums: `SHA256SUMS.txt` en el repositorio de Hugging Face
- Configuración de referencia: `configs/nemochonk-nano-tp4-allvram.yaml` en el repositorio de GitHub
