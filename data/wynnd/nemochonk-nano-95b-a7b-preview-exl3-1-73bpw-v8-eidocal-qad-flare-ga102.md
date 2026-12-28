# WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD-FLARE-ga102

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD-FLARE-ga102 es una compilación cuantizada y empaquetada para el runtime Flare del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, un modelo Mixture of Experts (MoE) híbrido de Mistral con 95,2B parámetros totales y 6,7B activos por token. El autor de la compilación es WynnD, que aplica cuantización EXL3 a 1,73 bits por peso (bpw) con calibración QAD de 17 dominios y multilingüe, y genera un core firmado con Ed25519 orientado específicamente a GPUs Ampere de 24 GiB (GA102, sm_86).

El objetivo técnico es servir un MoE de 95B con contexto nativo de 1M tokens en una única RTX 3090 de 24 GiB, mediante embeddings BF16 fijados en RAM del host (1,50 GiB), decodificación especulativa MTP-3 y una política de cuantización de tres niveles con zeroing de pares muertos. Es relevante porque demuestra que un modelo de esa escala puede ejecutarse en hardware de consumo con contexto de un millón de tokens, algo habitualmente reservado a clústeres multi-GPU.

La ficha describe únicamente la compilación cuantizada; el modelo base y sus capacidades originales se documentan en el repositorio de mistralai.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido (transformer Mixture of Experts), según etiquetas del modelo base |
| Parámetros totales | 95,2B (95B en el nombre del modelo base) |
| Parámetros activos | 6,7B (A7B) |
| Longitud de contexto | 1M tokens nativos (`--kv-cache-extend 1M`) |
| Tipos de cuantización | EXL3 a 1,73 bpw, 3 niveles MCKP con amortiguación, dead-pair zeroing, QAD (quantization-aware distillation) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | safetensors (core Flare firmado con Ed25519, publisher.json) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts híbrido de Mistral con 95,2B parámetros totales y 6,7B activos por token, lo que permite un coste de inferencia por token equivalente a un modelo denso de ~7B mientras se conserva la capacidad de un modelo de ~95B. La compilación de WynnD no reentrena el modelo: aplica cuantización post-entrenamiento EXL3 a 1,73 bpw sobre el checkpoint fuente `WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD`, con calibración QAD sobre un conjunto de 21M tokens en BF16 de 17 dominios y multilingüe (dataset `eidonix/eidocal-ptq` v1.1.0, mezcla `mix_E` con BOS limpio).

La innovación técnica destacable de esta compilación es el empaquetado Flare para GA102 (sm_86) con `ga102-tp1`, `max_concurrency=2`, `prefill_chunk_size=512` y `mtp_draft_tokens=3`. Emplea decodificación especulativa MTP-3 (multi-token prediction con 3 tokens de borrador), embeddings BF16 fijados en RAM del host (1,50 GiB) para liberar VRAM, y una política de cuantización de tres niveles MCKP amortiguada con eliminación de pares muertos (dead-pair zeroing). La telemetría MTP-3 publicada sobre 198 ejecuciones de GPQA Diamond (788.947 rondas de borrador) reporta tasas de aceptación de 71,64% en d=1, 46,54% en d=2 y 26,33% en d=3, con profundidad media ofrecida de 1,197, aceptada de 0,788 y ratio accept/offer del 65,85%.

## Capacidades

- Generación de texto en 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh).
- Razonamiento de dominio científico: la model card evalúa GPQA Diamond (física, biología, química), con 175/198 (88,38%) en configuración C=2.
- Contexto largo nativo de 1M tokens, útil para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa MTP-3 integrada en el runtime Flare, que acelera la generación en hardware Ampere.
- Capacidades de tool calling, function calling, agentes y razonamiento multi-paso: no disponibles en la información proporcionada (no se documentan en esta compilación).
- Capacidades de visión o audio: no disponibles en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos largos en una sola GPU: con 1M tokens de contexto nativo, el modelo puede ingerir informes técnicos, contratos o bases de código completas en una RTX 3090 sin fragmentar el contexto, algo imposible con modelos de contexto corto en hardware de consumo.
- Asistente científico en física y química: los resultados de GPQA Diamond (88,38% global, 97,7% en física) lo hacen adecuado para resolución de preguntas de nivel doctorado en ciencias, con verificación humana en producción.
- Atención al cliente multilingüe automatizada: soporta 10 idiomas y conversaciones multi-turno con contexto extenso, útil para centralizar historiales de cliente largos sin truncamiento.
- Generación de código asistida en entornos con GPU única: el modelo puede integrarse en pipelines de desarrollo con la API de Flare en un servidor con RTX 3090, aunque el tool calling no está documentado en esta compilación y debe validarse antes de usarlo en agentes.
- Despliegue on-premise con requisitos de soberanía de datos: al caber en una sola GPU de 24 GiB, permite ejecutar un MoE de 95B en instalaciones locales sin salida a la nube, relevante para sectores regulados.
- Investigación en cuantización extrema: la compilación sirve como referencia reproducible para estudiar el impacto de EXL3 a 1,73 bpw con QAD, comparando KLD frente a los checkpoints V5 y V7 publicados por el mismo autor.
- Prototipado de agentes con contexto de 1M tokens: aunque el soporte de agentes no está documentado, el contexto largo permite mantener estado de tarea extenso en un único prompt, útil para experimentos de razonamiento multi-paso en laboratorio.

## Benchmarks y rendimiento

| Métrica / Benchmark | V8 (esta compilación) | V7 | V5 | Notas |
|---|---:|---:|---:|---|
| KLD FP64 en GPQA (24 ítems, asistente) | 0,05855 (-25,1% vs V5) | 0,06611 (-15,4%) | 0,07814 | Mejor KLD de la serie; física 0,03477 (-40,6% vs V5) |
| GPQA Original-MTP τ(s) (198 ítems, neutral) | 1,6353 (high_H 1,0052) | 1,6334 (1,0027) | 1,6187 | Mejor cuantización frente a Mistral 5 MTP sin cuantizar (profesor 1,6429) |
| GPQA Diamond (198/198, C=2) | 175/198 (88,38%) | 175/198 (88,38%) | 180/198 (90,91%) | Física 84/86 (97,7%), biología 68,4%, química 83,9%; media 7.129 tokens (-12,5% vs V7); McNemar p=0,3323 frente a V5 |
| KLD FP64 asistente en 8K | 0,03147 (-11,3% vs V5) | 0,02723 | 0,03549 | Mejora a V7 en razonamiento 8K (0,01741 vs 0,01789); sacrifica prosa (4% de la mezcla QAD) por 17 dominios y multilingüismo |

Los datos proceden de la model card del autor y corresponden a ejecuciones verificadas en una única RTX 3090 de 24 GiB. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: cabe en 24 GiB (RTX 3090, RTX 3090 Ti, RTX A6000) con el core `ga102-tp1`; los embeddings BF16 (1,50 GiB) se fijan en RAM del host para no consumir VRAM.
- GPU recomendadas: NVIDIA GA102 (sm_86) de 24 GiB o más; el core está compilado específicamente para esa arquitectura.
- Cabe en GPU de consumo: sí, en RTX 3090 y RTX 3090 Ti; no se documenta compatibilidad con otras arquitecturas en la información disponible.
- Opciones de despliegue: runtime Flare (`flare models download` y `flare run --kv-cache-extend 1M`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta compilación.
- Latencia y throughput: no disponibles de forma directa; la telemetría MTP-3 reporta aceptación de borradores del 65,85% y profundidad media aceptada de 0,788, pero no se publican tokens por segundo.
- Configuración del runtime: `max_concurrency=2`, `prefill_chunk_size=512`, `mtp_draft_tokens=3`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview V8 (esta compilación) | 95,2B totales / 6,7B activos | 1M | GPQA Diamond 88,38%; KLD GPQA 0,05855 | mistral-5-ecosystem-open-weight-license | Hugging Face (repo de 25,0 GB) |
| NemoChonk-Nano-95B-A7B-Preview V7 | 95,2B totales / 6,7B activos | 1M (según etiquetas del autor) | GPQA Diamond 88,38%; KLD GPQA 0,06611; mejor KLD en 8K (0,02723) | mistral-5-ecosystem-open-weight-license | Hugging Face (checkpoint hermano) |
| NemoChonk-Nano-95B-A7B-Preview V5 | 95,2B totales / 6,7B activos | no disponible | GPQA Diamond 90,91%; KLD GPQA 0,07814 | mistral-5-ecosystem-open-weight-license | Hugging Face (checkpoint de referencia) |

La comparativa se limita a las variantes del mismo modelo base publicadas por el autor; no se dispone de datos de modelos alternativos de otros desarrolladores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 1,73 bpw introduce pérdida de fidelidad frente al modelo sin cuantizar: el KLD en GPQA es 0,05855 y la puntuación GPQA Diamond es inferior a la de V5 (88,38% frente a 90,91%), aunque la diferencia no es estadísticamente significativa según McNemar (p=0,3323).
- El modelo está compilado exclusivamente para GA102 (sm_86); no funcionará en GPUs de otras arquitecturas sin recompilación.
- El soporte de tool calling, agentes, visión y audio no está documentado en esta compilación; no debe asumirse en producción sin validación previa.
- Licencia `mistral-5-ecosystem-open-weight-license` (license: other): las condiciones de uso comercial deben revisarse en LICENSE.md antes de desplegar.
- El recuento de parámetros no está verificado por la plataforma; no deben inferirse tamaños de pesos ni VRAM a partir de él, solo de la documentación del autor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 27 de diciembre de 2026; se trata de una publicación reciente sin validación comunitaria.
- Riesgo de alucinación inherente a modelos de lenguaje generativos; no se han publicado tasas de alucinación específicas en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD-FLARE-ga102
- Checkpoint fuente EXL3: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD
- Core hermano V7: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD-FLARE-ga102
- Dataset de calibración: https://huggingface.co/datasets/eidonix/eidocal-ptq
- Archivo de telemetría QAD: https://qad.wynndrahorad.com/nemochonk-v8/
