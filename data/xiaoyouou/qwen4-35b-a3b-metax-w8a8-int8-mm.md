# XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM

## Resumen

Qwen4-35B-A3B-MetaX-W8A8-INT8-MM es una cuantización W8A8 INT8 del modelo oficial Qwen/Qwen4-35B-A3B, publicada por el usuario XiaoYouou. Se trata de una conversión de los pesos BF16 originales a formato `compressed-tensors` INT8, manteniendo en BF16 las capas sensibles (torre visual, atención, cabezas de enrutamiento, embeddings y cabezas de predicción multi-token). El resultado es un modelo multimodal de arquitectura MoE con un contexto nativo de 1.048.576 tokens, optimizado y verificado en hardware MetaX C550 de 64 GiB con el stack de inferencia FlagOS vLLM.

El modelo base Qwen4-35B-A3B es un MoE que activa aproximadamente 3B parámetros por token sobre un total declarado de 35B; el recuento real de parámetros en los safetensors del repositorio es de 56.823.261.843. La cuantización reduce el peso en disco de 105,84 GiB (BF16) a 78,95 GiB repartidos en 33 shards, con una SNR media de cuantización de 40,38 dB.

Su relevancia es doble: por un lado demuestra que es posible servir un modelo multimodal de contexto millón en GPUs de 64 GiB mediante cuantización selectiva y offload de CPU; por otro, documenta de forma inusualmente detallada el rendimiento real (TTFT, throughput, aceptación de decodificación especulativa) en un acelerador poco habitual como el MetaX C550, lo que lo convierte en una referencia útil para despliegues en hardware no NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención híbrida (lineal y dispersa), torre visual y cabezas MTP |
| Parametros totales | 56.823.261.843 (recuento real en safetensors); el autor declara 35B |
| Parametros activos | ~3B (declarado por el autor, no verificado) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W8A8 INT8 (`compressed-tensors`): pesos simétricos por canal estáticos, activaciones dinámicas por token; capas sensibles en BF16 |
| Idiomas soportados | Chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 78,95 GiB en total) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con atención híbrida que combina capas de atención lineal, atención dispersa (QSA) e índices de recuperación, además de una torre visual completa y cabezas de predicción multi-token (MTP). El repositorio no documenta el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO); esa información correspondería a la model card oficial de Qwen/Qwen4-35B-A3B, que no forma parte de la información disponible.

La innovación de esta publicación es la receta de cuantización. Solo se cuantizan las capas lineales de los expertos enrutados (`gate_proj`, `up_proj`, `down_proj`) en 36 de las 40 capas, que representan el 88,7% del peso residente en memoria. El factor de recorte se busca mediante una búsqueda en rejilla sobre alpha en [0,80, 1,00] para minimizar el error cuadrático medio (`mse_opt`). Se preservan en BF16 la torre visual (333 tensores), las capas 0, 6, 7 y 22, todas las capas de atención, los expertos compartidos, el enrutador, los embeddings, `lm_head`, el módulo Engram PLE (38,19 GiB, con soporte de offload a CPU) y las cabezas MTP (1,60 GiB). El modelo conserva la decodificación especulativa nativa con MTP-2.

## Capacidades

- Generación de texto y razonamiento multi-step, incluyendo cadenas de pensamiento matemáticas.
- Generación de código (Python verificado en las pruebas del autor) y soporte de tool calling estructurado con `qwen3_coder`.
- Comprensión multimodal de imagen y texto: la torre visual se mantiene íntegra en BF16 y soporta peticiones con decenas de imágenes mezcladas con texto largo.
- Contexto nativo de 1M tokens, con recuperación verificada en pruebas de aguja en pajar hasta 931.260 tokens.
- Capacidades de agente: llamadas a herramientas en paralelo, formato JSON estructurado y razonamiento con `reasoning_effort` configurable.
- Decodificación especulativa MTP-2 integrada (aceptación media de 2,385 tokens por paso).
- Multilingüe limitado a chino e inglés.

## Casos de uso

- Análisis de documentación extensa con imágenes intercaladas: el modelo procesa peticiones de 184K tokens con 42 imágenes en una sola pasada (TTFT de 54,10 s en el hardware probado), adecuado para auditoría de informes técnicos o expedientes con figuras.
- Agentes de atención al cliente con contexto largo: la ventana de 1M tokens permite mantener historiales completos de conversación y catálogos de producto sin truncar, con tool calling estructurado para consultas a sistemas internos.
- Generación de código en pipelines de integración: el soporte de `qwen3_coder` y la tasa de JSON válido del 100% en las pruebas del autor permiten integrarlo en flujos de CI/CD para generación y revisión automatizada de parches.
- Recuperación sobre corpus masivos sin RAG: con 931K tokens de contexto verificado en NIAH, se puede cargar un corpus completo y hacer preguntas directas sin infraestructura de recuperación.
- Despliegue en infraestructura MetaX: es una de las pocas recetas verificadas para servir un MoE multimodal de 1M de contexto en 2× C550 con 20,23 GiB por GPU, útil en entornos con requisitos de soberanía tecnológica.
- Transcripción y resumen de reuniones con material visual: combinación de audio transcrito (texto) y capturas de diapositivas dentro de la misma ventana de contexto.
- Servicio de alto rendimiento en 8× C550: la configuración de 4 instancias TP=2 con MTP-2 alcanza 25,24 RPM y 69,3 TPS de salida con 64 peticiones concurrentes en las pruebas del autor.

## Benchmarks y rendimiento

Los datos publicados son mediciones de inferencia en MetaX C550 (64 GiB) con FlagOS vLLM, no benchmarks académicos de calidad.

| Prueba | Entrada | TTFT | Prefill / Decode | Resultado |
|---|---:|---:|---:|---|
| NIAH 342K | 342.308 tok | 106,71 s | 3.208 tok/s | Encontrado |
| NIAH 931K | 931.260 tok | 379,90 s | 2.451 tok/s | Encontrado |
| Multimodal 52K + 45 imágenes | 51.820 tok | 10,55 s | 4.911 / 56,2 tok/s | HTTP 200 |
| Multimodal 184K + 42 imágenes | 183.038 tok | 54,10 s | 3.384 / 55,6 tok/s | HTTP 200 |

| Tarea (TP=2) | MTP=0 | MTP=2 | Aceleración |
|---|---:|---:|---:|
| Pregunta corta | 42,8 tok/s | 76,6 tok/s | 1,79× |
| Cadena matemática | 42,8 tok/s | 158,3 tok/s | 3,70× |
| Tool calling | 48,7 tok/s | 88,6 tok/s | 1,82× |
| Código Python | ~43–56 tok/s | 99,8 tok/s | ~1,8–2,3× |

Aceptación de MTP-2: 86,5% en posición 0 y 52,0% en posición 1 (2,385 tokens por paso). En tool calling, 20/20 peticiones con HTTP 200, tool_calls parseados y JSON válido. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: 20,23 GiB por GPU con TP=2 y offload de Engram a CPU; 21,23 GiB por GPU con MTP-2 activo. Sin offload, el peso residente es considerablemente mayor (el módulo Engram PLE solo pesa 38,19 GiB).
- GPU verificadas: MetaX C550 de 64 GiB. No hay datos de funcionamiento en GPUs NVIDIA, AMD o consumer.
- GPU de consumo: no disponible; el repositorio no documenta despliegue en RTX 4090 ni similares, y el stack está atado a FlagOS vLLM.
- Despliegue: vLLM con el fork FlagOS, configuración TP=2, `--engram-config '{"cpu_offload":true}'` y `--gpu-memory-utilization` entre 0,84 (producción) y 0,90 (máximo).
- KV cache: 2.821.469 tokens por grupo TP=2 con MTP-2 al 0,90; 2.485.630 tokens al 0,84. Un nodo de 8× C550 permite 4 instancias TP=2 con 9,94M–11,29M tokens de KV en L1.
- Memoria de host: unos 438 GiB de 1 TiB con una instancia de 160 GiB de L2 en memoria fijada.
- Throughput agregado medido: 25,24 RPM, 1.029.678 tokens de entrada por minuto y 69,3 TPS de salida con 64 peticiones concurrentes.
- Otras opciones (llama.cpp, Ollama, TGI): no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Hardware verificado |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-MetaX-W8A8-INT8-MM | 56,8B reales (~3B activos) | 1M | Imagen y texto | Apache 2.0 | MetaX C550 |
| Qwen/Qwen4-35B-A3B (base) | 35B declarados (~3B activos) | 1M | Imagen y texto | Apache 2.0 | No disponible en esta ficha |
| Otras cuantizaciones del mismo base | No disponible | 1M | Imagen y texto | Apache 2.0 | No disponible |

No se dispone de datos de benchmarks de calidad que permitan comparar el rendimiento del modelo con alternativas de la misma categoría. La comparación disponible se limita a la receta de cuantización y al hardware verificado.

## Limitaciones y advertencias

- Idiomas: solo chino e inglés declarados; el rendimiento en castellano no está verificado y probablemente sea inferior.
- La cuantización INT8 introduce una pérdida media de señal de 40,38 dB de SNR (error relativo L2 del 0,957%); no se han publicado evaluaciones de calidad downstream que cuantifiquen el impacto real.
- El modelo está atado al stack FlagOS vLLM y al hardware MetaX C550; no hay garantías de funcionamiento en otras plataformas.
- El offload de Engram a CPU añade dependencia de la memoria de host y de su ancho de banda; sin él, los requisitos de VRAM crecen de forma significativa.
- Riesgo de alucinación inherente a los modelos generativos; el autor no publica evaluaciones de fidelidad factual.
- El repositorio tiene 108 descargas y 1 like, con fecha de creación en diciembre de 2026; es un artefacto reciente y con poca validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base; conviene verificar la model card oficial de Qwen/Qwen4-35B-A3B.
- El contexto de 1M requiere KV cache muy grande; a máxima ocupación el autor recomienda dejar unos 2,5 GiB de margen por GPU para evitar errores de memoria.
- No se han publicado resultados de benchmarks académicos que permitan comparar su calidad con el modelo base sin cuantizar.

## Enlaces

- Hugging Face: https://huggingface.co/XiaoYouou/Qwen4-35B-A3B-MetaX-W8A8-INT8-MM
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
