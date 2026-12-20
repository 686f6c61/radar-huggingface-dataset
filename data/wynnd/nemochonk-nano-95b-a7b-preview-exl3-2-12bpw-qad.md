# WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-2.12bpw-QAD

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3-2.12bpw-QAD es una cuantización refinada mediante destilación consciente de cuantización (QAD) del modelo Mistral NemoChonk-Nano-95B-A7B-Preview, un transformer híbrido MoE de 95,2B parámetros totales con 6,7B activos. La ha desarrollado WynnD a partir de la cuantización EXL3 de turboderp (`sc_2.12bpw`) y de la versión MXFP4 nativa de mrfakename usada como profesor.

El modelo resuelve un problema muy concreto: recuperar calidad de predicción en cuantizaciones de muy bajo bitrate (2,12 bits por peso) sin aumentar el tamaño en disco ni el coste de inferencia. Mediante QAD de dos oleadas sobre 1,02M de tokens empaquetados, reduce la divergencia KL out-of-distribution exacta en FP64 frente al profesor MXFP4 un 22,47% y mejora la coincidencia top-1 de tokens en 1,88 puntos porcentuales, manteniendo idéntico el footprint de VRAM y la velocidad.

Es relevante porque permite ejecutar un modelo MoE de ~95B con ventana de contexto de hasta 1M tokens, capacidades multimodales (torre de visión Pixtral) y decodificación especulativa MTP-3 en GPUs de 24-32 GiB, algo imposible con los pesos en precisión nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (32 capas recurrentes Gated DeltaProduct + 8 capas de DeepSeek Sparse Attention MQA) |
| Parametros totales | 95,2B (según model card; metadatos del Hub: 14.134.355.679 pesos en el checkpoint cuantizado) |
| Parametros activos | 6,7B (MoE con 512 expertos enrutados, 28 capas MoE) |
| Longitud de contexto | Hasta 1M tokens (con `EXL3_SPARSE_KV_SYSMEM=1` para el pool KV Sparse MQA en RAM) |
| Tipos de cuantizacion | EXL3 2,12 bpw (`sc_2.12bpw`, codebook `mul1`); expertos `w1`/`w2` a 2,0 bpw, backbone denso/atención a 4,0-6,0 bpw, `lm_head` a 3,0 bpw, torre de visión a 6,0 bpw, cabeza MTP-3 a 2,0 bpw |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (4 shards, ~26,4 GiB) para ExLlamaV3 (`exllamav3 >= 1.7.5`) |

## Arquitectura y entrenamiento

El tronco de texto combina 40 capas híbridas: 32 capas recurrentes Gated DeltaProduct y 8 capas de DeepSeek Sparse Attention con MQA. Incluye 28 capas MoE con 512 expertos enrutados y un backbone denso/atención compartido. Se preserva una cabeza especulativa MTP-3 (2,0 bpw, 0,81 GiB) y una torre de visión Pixtral (6,0 bpw, 1,19 GiB), ambas byte-idénticas a la cuantización original de turboderp.

El refinamiento QAD se aplica solo a escalas (scale-only) en dos oleadas sobre 1,02M de tokens empaquetados, destilando contra el profesor MXFP4 nativo. Las rejillas trellis, la torre de visión, los embeddings y la cabeza MTP-3 permanecen congelados y verificados por hash (63.032/63.032 tensores protegidos byte-idénticos). El resultado reduce la divergencia KL exacta en FP64 de 0,158016 a 0,122517 nats (-22,47%) y sube la coincidencia top-1 del 85,95% al 87,83% (+1,88 pp), sin cambios en tamaño en disco, VRAM ni velocidad de inferencia.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens).
- Razonamiento y código, con soporte de decodificación especulativa MTP-3 para acelerar la generación.
- Capacidades multimodales image-text-to-text mediante la torre de visión Pixtral preservada.
- Soporte multilingüe en 10 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Arquitectura híbrida recurrente + atención dispersa, adecuada para cargas de contexto largo con coste KV reducido.
- Compatibilidad con el runtime ExLlamaV3 (v1.7.5+) en GPUs NVIDIA Ampere `sm_86` hasta Blackwell `sm_120`.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Asistente conversacional local de contexto largo: el modelo gestiona diálogos multi-turno con hasta 1M tokens activando `EXL3_SPARSE_KV_SYSMEM=1`, lo que permite mantener historiales extensos o documentos completos en contexto sin agotar la VRAM.
- Generación de código en estación de trabajo: con 6,7B parámetros activos y decodificación especulativa MTP-3, ofrece latencia baja en GPUs de 24-32 GiB, adecuado para autocompletado y refactorización asistida en local.
- Análisis de documentos con imágenes: la torre de visión Pixtral a 6,0 bpw permite extraer información de capturas, diagramas o PDFs escaneados en flujos image-text-to-text.
- Procesamiento de corpus multilingües: cubre 10 idiomas (incluido español) para tareas de resumen, traducción y clasificación sin cambiar de modelo.
- Investigación en cuantización de bajo bitrate: el checkpoint sirve como referencia reproducible de QAD scale-only con métricas KL y top-1 frente al profesor MXFP4.
- Despliegue en servidores con GPU de 48-96 GiB: cabe completamente en VRAM con MTP-3 y visión fijada, ofreciendo throughput estable para servicios de inferencia internos.
- Evaluación comparativa de arquitecturas híbridas MoE: útil para estudiar el comportamiento de capas Gated DeltaProduct frente a atención dispersa en tareas de razonamiento largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de rendimiento reportados son métricas de destilación frente al profesor MXFP4:

| Metrica | Stock `sc_2.12bpw` | QAD 2-Wave | Cambio |
|---|---:|---:|---:|
| Divergencia KL exacta FP64 (nats) | 0,158016 | 0,122517 | -22,47% |
| Coincidencia top-1 de tokens | 85,95% | 87,83% | +1,88 pp |

## Requisitos de hardware

- VRAM estimada: ~26,1 GiB con pesos completos en GPU, MTP-3, visión fijada y contexto de 2K; ~25,5 GiB si se activa `EXL3_EMBED_STREAM=1` (streaming de 0,57 GiB de `embed_tokens` desde RAM).
- GPU recomendadas: RTX 5090 (32 GiB), GPUs de 48 GiB y de 96 GiB para carga completa en VRAM.
- En GPU de 24 GiB (RTX 3090 / RTX 4090): requiere `EXL3_MOE_CPU_SPLIT` con offload parcial de expertos a RAM del host, quedando por debajo de 24,0 GiB.
- Contexto largo (hasta 1M tokens): activar `EXL3_SPARSE_KV_SYSMEM=1` para ubicar el pool KV Sparse MQA en RAM del host, manteniendo indexadores y estados recurrentes GDP en VRAM.
- Opciones de despliegue: ExLlamaV3 (`exllamav3 >= 1.7.5`) es el runtime soportado; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; la model card indica que la velocidad de inferencia es idéntica a la cuantización stock `sc_2.12bpw`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-2.12bpw-QAD | 95,2B totales / 6,7B activos | Hasta 1M | EXL3 2,12 bpw + QAD | Mistral 5 Ecosystem Open-Weight | Refinamiento QAD del stock |
| turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3 (`sc_2.12bpw`) | 95,2B / 6,7B | Hasta 1M | EXL3 2,12 bpw | Mistral 5 Ecosystem Open-Weight | Base de la cuantización; mismo footprint |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B / 6,7B | Hasta 1M | Pesos nativos | Mistral 5 Ecosystem Open-Weight | Modelo original sin cuantizar |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF | 95,2B / 6,7B | Hasta 1M | MXFP4 | Mistral 5 Ecosystem Open-Weight | Profesor usado en la destilación |

## Limitaciones y advertencias

- Cuantización de muy bajo bitrate (2,12 bpw): aunque QAD reduce la divergencia frente al profesor, persiste una pérdida de calidad respecto a los pesos nativos; no apta para decisiones críticas sin validación específica de la tarea.
- La model card declara explícitamente que no está destinada a uso en producción de alta criticidad ni en sistemas de seguridad crítica.
- Hereda todas las restricciones legales y de uso de la Mistral 5 Ecosystem Open-Weight License; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks de veracidad ni de seguridad publicados.
- El contexto de 1M tokens requiere offload del pool KV a RAM del host, lo que puede degradar la latencia en configuraciones con memoria del sistema limitada.
- Dependencia estricta del runtime ExLlamaV3 v1.7.5+ y de GPUs NVIDIA Ampere o superiores; no hay soporte documentado para otros backends.
- El uso de MTP-3 con capas recurrentes GDP exige `max_history >= 3` en la caché; configuraciones incorrectas pueden producir degradación.
- No se documenta soporte de tool calling ni de modo thinking, lo que limita su uso directo en pipelines de agentes sin capas intermedias.

## Enlaces

- Hugging Face: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-2.12bpw-QAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantización EXL3 de partida: https://huggingface.co/turboderp/NemoChonk-Nano-95B-A7B-Preview-exl3
- Profesor MXFP4: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Autor de la cuantización: https://huggingface.co/WynnD
- Licencia: LICENSE.md en el repositorio del modelo
