# ProCreations/Qwen4-35B-A3B-NVFP4-W4A8

## Resumen

Qwen4-35B-A3B-NVFP4-W4A8 es una cuantización de alta fidelidad del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario ProCreations. Emplea la receta W4A8_NVFP4_FP8 de NVIDIA ModelOpt: pesos de los expertos enrutados en NVFP4 (bloques de 16 elementos con escala E4M3 y escala global FP32) y activaciones en FP8-E4M3. El objetivo es reducir el error de cuantización de activaciones en torno a un 89% respecto a una cuantización W4A4 NVFP4 convencional, manteniendo un peso en VRAM de 26,4 GB (24,6 GiB).

El modelo base es un MoE de la familia Qwen4 con 39.858.509.680 parámetros totales y 3B activos por token (según la nomenclatura A3B del nombre). Incluye una tabla PLE (n-gram) en FP8 de 20,5 GB almacenada en disco o RAM de host, además del spine en BF16 preservado sin pérdida, MTP y torre de visión. El repositorio completo ocupa 46,9 GB.

La relevancia de esta ficha es doble: por un lado, documenta una receta de cuantización poco habitual (W4A8 con NVFP4 en pesos, no soportada por vLLM o SGLang estándar), y por otro, ofrece métricas de divergencia KL frente al BF16 y frente a otras cuantizaciones del mismo modelo base, lo que permite evaluar el coste real de la compresión en calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), con MTP y torre de visión; spine en BF16 |
| Parametros totales | 39.858.509.680 (39,86 B) |
| Parametros activos | 3 B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | no disponible (se evalúa a 8K en las métricas de KLD) |
| Tipos de cuantizacion | W4A8_NVFP4_FP8: pesos NVFP4 (E2M1, group_size=16, escalas E4M3 + escala global FP32) y activaciones FP8-E4M3; tabla PLE en FP8-E4M3; spine, MTP y visión en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (41 entradas cuantizadas: 40 capas MoE W4A8 + 1 PLE FP8) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 40 capas MoE enrutadas (30.720 proyecciones de experto en total) y aproximadamente 3B parámetros activos por token sobre un total de 39,86B. Incluye un módulo MTP (multi-token prediction) y una torre de visión, ambos preservados en BF16 sin pérdida en esta cuantización. La tabla PLE (n-gram) se exporta en FP8-E4M3 con 128 shards.

La cuantización se realizó con ModelOpt 0.48.0 usando optimización local_hessian y fp8_scale_sweep sobre las 40 capas MoE, calibrada con 192 secuencias de 2048 tokens multidisciplinares más secuencias autodestiladas desde BF16. Las 30.720 escalas de activación input_scale se calibraron directamente desde el amax de activaciones MoE en BF16 dividido entre 448,0 sobre 128 secuencias de calibración. La verificación end-to-end desde los safetensors exportados reporta un coseno de 0,9960 entre los pesos NVFP4 desempaquetados y los BF16 originales. No se detalla la composición del dataset de preentrenamiento del modelo base ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento general, con evaluación específica en dominios de matemáticas, código y long context.
- Codificación agéntica: las métricas de KLD incluyen un dominio específico de agentic coding, lo que sugiere soporte para flujos de agente multi-paso.
- Razonamiento matemático evaluado de forma explícita en las métricas de calibración.
- Capacidad de visión, ya que la torre de visión se preserva en BF16.
- Predicción multi-token (MTP) preservada, útil para decodificación especulativa.
- Procesamiento de contexto largo (evaluado a 8K con top1_agree de 97,15% frente a BF16).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de agentes de código en producción con TensorRT-LLM: el formato W4A8_NVFP4_FP8 está pensado para kernels GEMM W4A8 personalizados, y la KLD de 0,01865 en agentic coding lo hace adecuado para pipelines de generación y revisión de código donde la fidelidad respecto a BF16 es crítica.
- Razonamiento matemático asistido: con una KLD de 0,01552 en math reasoning, puede emplearse en herramientas de resolución de problemas paso a paso o tutoría matemática donde se requiere estabilidad numérica en la cadena de razonamiento.
- Procesamiento de documentos largos: la evaluación a 8K con top1_agree de 97,15% respalda su uso en resumen y extracción sobre contratos, informes o artículos extensos.
- Servicio de inferencia con presupuesto de VRAM ajustado: 24,6 GiB de pesos permiten servir el modelo en una GPU de 48 GB o en dos de 24 GB, con la tabla PLE de 19,1 GiB en RAM de host o disco.
- Análisis multimodal de imágenes: al conservarse la torre de visión en BF16, puede emplearse en tareas de descripción, OCR o respuesta visual siempre que el runtime soporte el formato.
- Evaluación comparativa de cuantizaciones: sirve como referencia interna para medir el impacto de W4A8 frente a W4A4 NVFP4, FP8 oficial o EXL3 en un mismo modelo base, usando las KLD publicadas.
- Generación especulativa con MTP: el módulo MTP preservado permite decodificación especulativa en runtimes que lo soporten, reduciendo latencia en cargas interactivas.

## Benchmarks y rendimiento

Los datos publicados son métricas de divergencia KL frente al modelo BF16 de referencia y una tasa de acierto en 48 prompts, no benchmarks estándar tipo MMLU o HumanEval.

| Checkpoint | Formato | Pesos (VRAM) | Agentic KLD ↓ | Coding KLD ↓ | Math KLD ↓ | General KLD ↓ | LongCtx 8K KLD ↓ | Media 4 dominios KLD ↓ | Acierto 48 prompts ↑ | Longitud de token vs BF16 |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B | BF16 (ref) | 72,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) | 1,000× |
| Qwen4-35B-A3B-FP8 | FP8 oficial | 39,7 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) | 1,048× |
| RadixArk NVFP4 | NVFP4 (W4A4) | 26,4 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) | 1,042× |
| ProCreations NVFP4 | NVFP4 (W4A4) | 26,4 GB | 0,02797 | 0,02855 | 0,02324 | 0,07763 | 0,01948 | 0,03935 | 58,33% (28/48) | 0,997× |
| ProCreations NVFP4-BF16Top4 | NVFP4 + 4 capas BF16 | 31,0 GB | 0,02677 | 0,02710 | 0,02387 | 0,07598 | 0,01896 | 0,03843 | 56,25% (27/48) | 1,063× |
| ProCreations NVFP4-W4A8 (este) | W4A8_NVFP4_FP8 | 26,4 GB | 0,01865 | 0,01902 | 0,01552 | 0,06633 | 0,01284 | 0,02988 | 52,08%* (25/48) | 0,782×* |
| ProCreations EXL3-3.05bpw | EXL3 3.05bpw | 17,3 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) | 1,010× |
| ProCreations EXL3-4.5bpw | EXL3 4.5bpw | 23,3 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) | 1,087× |
| ProCreations EXL3-5.05bpw | EXL3 5.05bpw | 25,4 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) | 1,026× |
| ProCreations EXL3-6.05bpw | EXL3 6.05bpw | 29,4 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) | 1,051× |

El asterisco en la fila W4A8 indica que el autor marca esos valores como condicionados al soporte del runtime; el acierto de 52,08% es inferior al 58,33% de otras cuantizaciones de 4 bits y la longitud de token cae a 0,782× respecto a BF16.

## Requisitos de hardware

- VRAM para pesos: 26,4 GB (24,6 GiB) en GPU; la tabla PLE de 20,5 GB (19,1 GiB) reside en disco o RAM de host.
- Repositorio completo en disco: 46,9 GB.
- GPU recomendadas: H100 (80 GB) o A100 (80 GB) para servicio en una sola GPU con margen para KV cache y contexto largo; también válido en GPUs de 48 GB (L40S, RTX 6000 Ada) y en configuraciones multi-GPU de 24 GB.
- GPU de consumo: una RTX 4090 de 24 GB no puede alojar los 24,6 GiB de pesos junto con el resto de buffers; sería necesario repartir en dos GPUs o recurrir a una cuantización de menor huella como EXL3-3.05bpw (16,1 GiB).
- Despliegue: TensorRT-LLM o kernels GEMM W4A8 personalizados (NVFP4 × FP8). No es compatible con vLLM o SGLang estándar, que esperan W4A4 NVFP4; para esos runtimes el autor remite a sus variantes NVFP4 y NVFP4-BF16Top4.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / calidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProCreations NVFP4-W4A8 (este) | 39,86 B totales, 3 B activos | no disponible (evaluado a 8K) | W4A8_NVFP4_FP8, media KLD 0,02988 | Apache-2.0 | Hugging Face, requiere TRT-LLM |
| ProCreations NVFP4 | 39,86 B totales, 3 B activos | no disponible | NVFP4 W4A4, media KLD 0,03935 | Apache-2.0 | Hugging Face, compatible vLLM/SGLang |
| ProCreations EXL3-4.5bpw | 39,86 B totales, 3 B activos | no disponible | EXL3 4.5bpw, media KLD 0,02174, 21,7 GiB | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 (oficial) | 39,86 B totales, 3 B activos | no disponible | FP8, media KLD 0,02188, 37,0 GiB | Apache-2.0 | Hugging Face |

Frente a la referencia FP8 oficial, este W4A8 ocupa un 33% menos de VRAM pero duplica aproximadamente la KLD media (0,02988 frente a 0,02188). Frente a la variante NVFP4 W4A4 del mismo autor, reduce la KLD media un 24% con idéntica huella de pesos. Las variantes EXL3 de 4,5 bpw o superior logran mejor fidelidad, aunque con mayor uso de VRAM y un runtime distinto.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en vLLM ni SGLang estándar; requiere TensorRT-LLM o kernels W4A8 personalizados, lo que limita su portabilidad.
- El acierto en 48 prompts cae al 52,08% (25/48) frente al 58,33% de otras cuantizaciones de 4 bits, y la longitud de token es 0,782× la de BF16, lo que puede indicar respuestas más cortas o truncadas en algunos casos.
- La KLD en dominio general (0,06633) es la más alta de todos los dominios medidos, muy por encima de coding o math; conviene validar tareas de instrucción general antes de producción.
- Dependencia de la tabla PLE: 19,1 GiB adicionales en host o disco deben gestionarse correctamente; un fallo de carga degrada la calidad de forma no documentada.
- No se han publicado datos de sesgos, alucinación ni comportamiento multilingüe en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero las condiciones del modelo base Qwen4-35B-A3B deben verificarse por separado.
- Modelo con 78 descargas y 0 likes en el momento de la consulta: ecosistema de validación comunitaria muy reducido.
- No hay información sobre el contexto máximo real soportado por el modelo base ni sobre el rendimiento en tareas de tool calling o agentes más allá de las métricas KLD.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-W4A8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 W4A4 (compatible vLLM/SGLang): https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Variante NVFP4-BF16Top4: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4
- Variante EXL3-3.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3-4.5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3-5.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3-6.05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
