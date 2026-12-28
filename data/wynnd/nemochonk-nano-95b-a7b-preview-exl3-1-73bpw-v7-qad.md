# WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD

## Resumen

NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD es una cuantización de precisión extrema (1,73 bits por peso en los expertos enrutados) del modelo MoE multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview, realizada por el usuario WynnD con la librería exllamav3 (formato EXL3). El objetivo declarado es servir un modelo de 95,2B parámetros totales y 6,7B activos en una única RTX 3090 de 24 GiB (TP1), preservando contexto nativo de 1M tokens, decodificación especulativa MTP-3 y la torre de visión Pixtral.

La cuantización combina una asignación global MCKP amortiguada de tres niveles (1,50 / 1,75 / 2,00 bpw) con "dead-pair zeroing" sin pérdida, QAD (quantization-aware distillation) con backbone en BF16 y una re-cuantización posterior a 5,0 bpw de las capas densas y del `lm_head`. Los embeddings se mantienen en BF16 sin pérdida (1,50 GiB) en RAM de host, fuera de la VRAM.

Es relevante porque demuestra que un MoE de ~95B con visión y contexto de 1M puede caber en una GPU de consumo de 24 GiB con pérdida de calidad medida (KLD en FP64 frente al profesor MXFP4) y con la cabeza MTP-3 funcional, lo que abre la inferencia local de modelos de esa escala a hardware de gama alta de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido transformer (modelo base NemoChonk-Nano, familia Mistral 5) con torre de visión Pixtral y cabeza MTP-3 |
| Parametros totales | 95,2B (modelo base) |
| Parametros activos | 6,7B (modelo base) |
| Longitud de contexto | 1M tokens nativos (según model card) |
| Tipos de cuantizacion | EXL3: 1,73 bpw en expertos enrutados (3 niveles: 1,50/1,75/2,00 bpw, con expertos 1-bit a 1,25 bpw); 5,0 bpw en backbone denso y `lm_head`; 16,0 bpw BF16 en `embed_tokens`; 2,0 bpw en cabeza MTP-3; 6,0 bpw en torre de visión |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other") |
| Formato de pesos | safetensors (EXL3, librería exllamav3); repo de 26,4 GB, safetensors en disco 24,47 GiB |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts híbrido de 95,2B parámetros totales con 6,7B activos por token, con contexto nativo de 1M tokens, torre de visión Pixtral y cabeza de decodificación especulativa MTP-3. La cuantización EXL3 se aplica sobre el profesor nativo MXFP4 (mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF) mediante una asignación global MCKP amortiguada de tres niveles (1,50 / 1,75 / 2,00 bpw) con ponderación `prob^0.30`, más "dead-pair zeroing" sin pérdida que bloquea 1.272.835 canales muertos en 7.263 expertos.

El proceso incluye QAD (quantization-aware distillation) de 1,00 epoch con backbone en BF16: 20,97M tokens reales, 316 pasos (96 + 220), KL de router `rtr16` en 28 capas y máscara de pares muertos. Tras el QAD se re-cuantizan las 312 capas lineales densas y el `lm_head` a 5,0 bpw usando Hessianos FP64 de 64 secuencias. Los embeddings se conservan en BF16 sin pérdida (1,50 GiB) mapeados en RAM de host (0,00 GiB de VRAM), y se preservan la torre de visión Pixtral (6,0 bpw, 1,19 GiB) y la cabeza MTP-3 (2,0 bpw, 0,81 GiB, con los 9 campos `mtp_*` de configuración y `mtp_bits: 2`).

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno en 10 idiomas.
- Razonamiento matemático y de dominio científico (el autor reporta GPQA Diamond y LiveCodeBench).
- Generación de código (LiveCodeBench-60 a 64K de contexto: 51/60, 85,0%).
- Capacidades multimodales de imagen a texto: torre de visión Pixtral preservada a 6,0 bpw.
- Contexto largo: hasta 1M tokens nativos; el autor reporta pruebas a ~136K y 64K.
- Decodificación especulativa MTP-3 preservada (aceptación media de 1,6334 tokens en GPQA-198).
- No se menciona soporte explícito de tool calling, function calling ni modo agente en la información disponible.
- No se menciona modo "thinking" ni etiquetas think en la model card.

## Casos de uso

- Inferencia local en una RTX 3090 de 24 GiB: el modelo está diseñado específicamente para servir en TP1 con una sola GPU de consumo, gracias a la cuantización a 1,73 bpw y a los embeddings en RAM de host.
- Análisis de documentos largos: con contexto nativo de 1M tokens (probado a ~136K en la tarea Estonia y a 48K en LAVD), es adecuado para resumir o consultar expedientes extensos en una sola pasada.
- Asistente de código en local: con 85,0% en LiveCodeBench-60 a 64K, puede usarse en entornos sin conexión para revisión y generación de código.
- Razonamiento científico y técnico: GPQA Diamond al 88,38% (175/198) permite usarlo como asistente de preguntas de biología, química y física en entornos educativos o de investigación.
- Procesamiento de imagen a texto: la torre Pixtral preservada permite extraer información de capturas, diagramas o documentos escaneados.
- Atención al cliente multilingüe: soporta 10 idiomas (en, fr, de, es, pt, it, ja, ko, ru, zh) y conversación multi-turno con contexto largo.
- Evaluación de cuantizaciones: el repo incluye telemetría QAD pública y métricas KLD en FP64, útil para investigadores que comparan técnicas de cuantización extrema.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| 8K Asst KLD (FP64) | 0,02723 nats | 94,81% Asst Top-1, 97,31% retención; -23,2% vs V5 |
| 8K All-Token KLD (FP64) | 0,10001 nats | -18,1% vs V5 |
| GPQA Diamond Assistant KLD (24 ítems, FP64) | 0,06611 nats | -15,4% vs V5 (0,07813) |
| GPQA Diamond (198 ítems, live) | 175/198 (88,38%) | IC 95% Wilson 83,2–92,1%; Biología 63,2%, Química 87,1%, Física 95,3% |
| LiveCodeBench-60 (64K) | 51/60 (85,0%) | Hard 75,0% (27/36), Medium 100,0% (24/24) |
| Estonia (~136K ctx, 30 runs) | 30/30 (100,0%) | media 1.500 tokens |
| LAVD (48K chars, 10 runs) | 10/10 (100,0% exacto) | media 9.768 tokens |
| Aceptación MTP-3 (198 ítems) | 1,6334 tokens medios | techo del profesor: 1,6429 |

Comparativa interna de la serie (datos del autor):

| Versión | Routed BPW | 8K All / Asst KLD | GPQA FP64 KLD | GPQA-198 live | LCB-60 |
|---|---:|---:|---:|---:|---:|
| V5 | 1,78 uniforme | 0,1222 / 0,0355 | 0,0781 | 180/198 (90,91%) | 49/60 (81,7%) |
| V6 | 1,66 MCKP 4 niveles | no disponible | no disponible | no disponible | no disponible |
| V7 (este) | 1,73 MCKP 3 niveles | 0,10001 / 0,02723 | 0,06611 | 175/198 (88,38%) | 51/60 (85,0%) |

El autor señala que la diferencia de GPQA-198 entre V5 y V7 no es estadísticamente significativa (McNemar p = 0,3593), mientras que la KLD en FP64 sí mejora un 15,4%.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 24,47 GiB en safetensors en disco; los embeddings BF16 (1,50 GiB) se mapean en RAM de host, y la suma de expertos enrutados, backbone denso, `lm_head`, torre de visión (1,19 GiB) y MTP-3 (0,81 GiB) está dimensionada por el autor para caber en 24 GiB de VRAM.
- GPU objetivo: una sola RTX 3090 (24 GiB, `ga102-tp1`, TP1). El autor publica un núcleo Flare precompilado y firmado con Ed25519 para esa GPU.
- No se documenta el comportamiento en A100, H100 ni otras consumer GPU; no disponible.
- Despliegue: librería exllamav3 (formato EXL3). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma explícita; las pruebas live reportan medias de tokens generados (1.500 en Estonia, 9.768 en LAVD) sin tiempos por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD | 95,2B totales / 6,7B activos (cuantizado a 1,73 bpw) | 1M nativo | GPQA-198 88,38%; LCB-60 85,0%; KLD 8K 0,02723 | Mistral 5 Ecosystem Open-Weight | Hugging Face (WynnD) |
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD (V5) | 95,2B / 6,7B (1,78 bpw uniforme) | 1M nativo | GPQA-198 90,91%; LCB-60 81,7%; KLD 8K 0,0355 | Mistral 5 Ecosystem Open-Weight | Hugging Face (WynnD) |
| NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD (V8) | 95,2B / 6,7B (1,73 bpw) | 1M nativo | GPQA FP64 KLD 0,05855; Física 97,7% | Mistral 5 Ecosystem Open-Weight | Hugging Face (WynnD) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1M nativo | Referencia sin cuantizar | Mistral 5 Ecosystem Open-Weight | Hugging Face |

## Limitaciones y advertencias

- Cuantización a 1,73 bpw: la pérdida de calidad, aunque medida con KLD, es real; el propio autor reporta degradación en dominios como prosa (KLD 0,12868 en 8K All) y `ds_rollouts` (0,04530).
- La diferencia en GPQA-198 frente a V5 (175/198 vs 180/198) no es significativa según McNemar (p = 0,3593), pero el resultado live es inferior en términos absolutos.
- Licencia "mistral-5-ecosystem-open-weight-license" con etiqueta "other": es necesario revisar los términos en LICENSE.md antes de uso comercial.
- Dependencia de exllamav3 y de un núcleo Flare específico para RTX 3090 (`ga102-tp1`); no se documenta portabilidad a otras GPUs ni a otros motores de inferencia.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de fidelidad o tasas de alucinación en la información disponible.
- Sesgos: no se han documentado sesgos conocidos del modelo base ni de la cuantización.
- Idiomas: se listan 10 idiomas, pero no se reportan métricas por idioma; el rendimiento en idiomas distintos del inglés no está verificado.
- Contexto: aunque se declara 1M nativo, las pruebas live reportadas llegan a ~136K; el rendimiento más allá de esa longitud no está verificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Profesor MXFP4: https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-HF
- Núcleo Flare RTX 3090: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v7-QAD-FLARE-ga102
- Versión V8 EidoCal: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.73bpw-v8-EidoCal-QAD
- Versión V5: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.78bpw-QAD
- Versión V6: https://huggingface.co/WynnD/NemoChonk-Nano-95B-A7B-Preview-exl3-1.66bpw-QAD
- Telemetría QAD: https://qad.wynndrahorad.com/nemochonk-v7/
