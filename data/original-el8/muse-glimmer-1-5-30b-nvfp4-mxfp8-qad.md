# original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD

## Resumen

Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD es un checkpoint de cuantización mixta con destilación consciente de la cuantización (QAD) publicado por el usuario original-el8 sobre el modelo base meta-models/Muse-Glimmer-1.5-30B. El objetivo es preservar el comportamiento del modelo BF16 original bajo ejecución nativa FP4/FP8 en Tensor Cores Blackwell, manteniendo calidad multimodal y de tool calling. Se trata de un modelo multimodal image-text-to-text con 52 bloques de atención y 50 bloques de encoder de visión.

El checkpoint se exporta en formato ModelOpt MIXED_PRECISION con 2.572 tensores en 5 shards y un peso total de 20,39 GB (18,99 GiB). Los MLP de texto (20,73B parámetros) usan NVFP4 W4A4, mientras que los bloques de atención (4,43B) y el encoder de visión (1,92B) se mantienen en MXFP8. Incluye escalas de calibración FP8 para KV cache en las 52 capas del decoder.

Es relevante ahora porque permite ejecutar un modelo de 30B con capacidades multimodales y contexto de hasta 1M tokens en GPUs de consumo de 24-32 GB (incluida RTX 5090), con soporte nativo en SGLang v0.5.23 y escalado de decodificación especulativa DFlash-2. El estado del proyecto es work-in-progress (step-00010590, 361,60M tokens de destilación acumulados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (52 bloques de atención con gated attention + 52 MLP densos + 50 bloques de encoder de visión) |
| Parametros totales | ~30B (según modelo base; desglose en checkpoint: 20,73B MLP + 4,43B atención + 1,92B visión + 1,35B embeddings + 1,35B lm_head + ~0,01B projector/norms) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Hasta 1M+ tokens en FP8 KV cache; ~780K en BF16 KV (con 32 GB de GPU) |
| Tipos de cuantizacion | W4A4 NVFP4 (MLP, embeddings), MXFP8 (atención, visión), FP8 per-tensor (lm_head), BF16 (patch embedding, projector, norms), FP8 e4m3 KV cache calibrado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (ModelOpt MIXED_PRECISION, 2.572 tensores en 5 shards) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con 52 bloques de atención con gated attention, 52 MLP densos y un encoder de visión de 50 bloques. El checkpoint aplica cuantización consciente de la destilación (QAD) usando la herramienta local-inference-lab/quatrain, con el modelo BF16 original como profesor. Los MLP de texto se cuantizan a W4A4 NVFP4 (group_size=16, escalas estáticas row-max-p99999, escalas gate/up compartidas), mientras que atención y visión se mantienen en MXFP8 (group_size=32, F8_E4M3 con escalas E8M0) para preservar calidad multimodal y tool calling.

El entrenamiento de destilación acumula 361,60M tokens en step-00010590 sobre cinco corpus disjuntos: razonamiento general e instrucciones (32.000 documentos, 90,53M tokens), trayectorias multi-turno de tool calling derivadas de nvidia/Nemotron-Agentic-v1 (dos corpus de ~15M tokens cada uno), programación Python competitiva y razonamiento STEM (3.907 documentos, 15M tokens) y texto crudo sin plantilla (35.744 documentos, 15M tokens). Se optimiza con Adafactor usando divergencia KL de vocabulario completo, MSE de estados ocultos, total variation de núcleo top_p=0.95 y pérdidas de log-odds para la etiqueta think y EOS (peso 0,35). La calibración estática usa 15,02M tokens agrupados para escalas de activación y KV cache.

## Capacidades

- Generación de texto conversacional y razonamiento multi-turno con modo thinking (etiquetas think).
- Comprensión de imágenes (pipeline image-text-to-text) mediante encoder de visión de 50 bloques.
- Tool calling y function calling nativo mediante etiquetas atem:function_calls.
- Razonamiento agéntico multi-paso con trayectorias de tool calling.
- Programación Python competitiva y razonamiento STEM.
- Contexto extenso: hasta 1M+ tokens con KV cache FP8 calibrado.
- Decodificación especulativa DFlash-2 con escalado completo.
- KV cache FP8 e4m3 calibrado por capa con k_scale y v_scale embebidos en el checkpoint.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, documentos) y contexto de hasta 1M tokens, manteniendo coherencia gracias a la KV cache FP8 calibrada.
- Agentes autónomos con tool calling: las trayectorias de destilación sobre Nemotron-Agentic-v1 permiten invocar funciones en cadenas multi-paso, adecuado para automatización de flujos con APIs externas.
- Asistente de programación y STEM: entrenado sobre rollouts de Python competitivo y razonamiento STEM, útil para generación de código, depuración y resolución de problemas matemáticos.
- Despliegue en estación de trabajo con RTX 5090: con 18,99 GiB de pesos cabe en 32 GB dejando ~10,2 GiB para KV cache, permitiendo inferencia local de un modelo 30B multimodal con contexto largo.
- Servicio de inferencia en producción con SGLang: soporte nativo en lmsysorg/sglang:v0.5.23 con verificación en NVIDIA GB300, TP1 y contexto de 262.144 tokens.
- Análisis de documentos extensos con needles: verificado en pruebas de needles de 16K a 128K con effort=medium, adecuado para extracción de información en documentos largos.
- Investigación en cuantización: checkpoint de referencia para estudiar QAD con precisión mixta NVFP4/MXFP8 y su impacto en fidelidad de razonamiento.

## Benchmarks y rendimiento

Evaluación offline teacher-forcing frente al profesor BF16 (W4A4 estático):

| Corpus retenido | Métrica | Este checkpoint (20,39 GB) | Rama v2-23.7gb (23,67 GB) | Muse-Glimmer-1.5-30B-NVFP4 (Meta, 17,4 GB) |
|---|---|---|---|---|
| eval-400 (1,10M tok) | Full-vocab KLD (↓) | 0,04748 (-46,7% vs Meta) | 0,04693 | 0,08900 |
| eval-400 | Nucleus TV top_p=0.95 (↓) | 0,05906 | 0,05874 | 0,07510 |
| eval-400 | Top-1 Agreement (↑) | 93,30% | 93,35% | 91,09% |
| eval-400 | EOM log-odds etiqueta think (↓) | 0,000237 (-96,9% vs Meta) | 0,000433 | 0,00764 |
| tools-eval-200 (649K tok) | Full-vocab KLD (↓) | 0,09606 (-77,5% vs Meta) | 0,10401 | 0,42775 |
| tools-eval-200 | Nucleus TV top_p=0.95 (↓) | 0,06972 | 0,07261 | 0,14998 |
| tools-eval-200 | Top-1 Agreement (↑) | 92,35% | 92,14% | 82,07% |
| tools-eval-200 | EOM log-odds etiqueta think (↓) | 0,00114 (-97,4% vs Meta) | 0,00254 | 0,04399 |

Verificación en servicio real (lmsysorg/sglang:v0.5.23, NVIDIA GB300, TP1, contexto 262.144): la model card reporta resultados de NLL/PPL en modo KV cache FP8 y BF16, needles de 16K a 128K con effort=medium y 22 casos de tool calling nativo, aunque la tabla queda truncada en la información disponible.

## Requisitos de hardware

- VRAM estimada: 18,99 GiB de pesos; en GPU de 32 GB quedan ~10,2 GiB para KV cache.
- GPU recomendadas: NVIDIA Blackwell (GB300 verificado en SGLang), RTX 5090 32 GB para ejecución local.
- Cabe en GPU de consumo: sí, en RTX 5090 32 GB; en GPUs de 24 GB el margen para KV cache se reduce considerablemente.
- Opciones de despliegue: lmsysorg/sglang:v0.5.23 (verificado, con soporte nativo de KV cache FP8 y DFlash-2); otras opciones no disponibles en la información.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (KLD eval-400) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (QAD NVFP4/MXFP8) | ~30B (20,39 GB pesos) | 1M+ (FP8 KV) / ~780K (BF16 KV) | 0,04748 | Apache 2.0 | Hugging Face (244 descargas) |
| Rama v2-23.7gb (QAD, BF16 embeddings/head) | ~30B (23,67 GB pesos) | No disponible | 0,04693 | Apache 2.0 | Rama en Hugging Face |
| Muse-Glimmer-1.5-30B-NVFP4 (Meta) | ~30B (17,4 GB pesos) | No disponible | 0,08900 | No disponible | Hugging Face |
| Muse-Glimmer-1.5-30B (BF16 base) | ~30B | No disponible | Referencia (profesor) | No disponible | meta-models/Muse-Glimmer-1.5-30B |

## Limitaciones y advertencias

- Estado work-in-progress (step-00010590): el checkpoint puede cambiar y no está finalizado.
- El recuento de parámetros no está verificado; no se debe inferir tamaño de pesos o VRAM a partir de él.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe.
- La tabla de verificación en servicio real está truncada en la información disponible; faltan resultados completos de NLL/PPL y needles.
- Riesgo de alucinación inherente a modelos de lenguaje; la cuantización W4A4 puede amplificar desviaciones en dominios no cubiertos por la destilación.
- La fidelidad se ha medido en corpus de razonamiento general y tool calling; el rendimiento en otros dominios no está verificado.
- Requiere hardware Blackwell para aprovechar NVFP4/MXFP8 nativos; en GPUs sin soporte FP4 el rendimiento y la compatibilidad pueden degradarse.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los corpus de destilación (Nemotron-Agentic-v1) pueden tener términos adicionales no detallados.

## Enlaces

- Hugging Face: https://huggingface.co/original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD
- Rama v2-23.7gb: https://huggingface.co/original-el8/Muse-Glimmer-1.5-30B-NVFP4-MXFP8-QAD/tree/v2-23.7gb
- Herramienta quatrain: https://github.com/local-inference-lab/quatrain
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Corpus de tool calling: https://huggingface.co/nvidia/Nemotron-Agentic-v1
- SGLang: https://github.com/sgl-project/sglang
