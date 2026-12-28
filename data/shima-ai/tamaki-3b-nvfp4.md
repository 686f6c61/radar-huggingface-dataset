# shima-ai/Tamaki-3B-NVFP4

## Resumen

Tamaki-3B-NVFP4 es la variante cuantizada en NVFP4 de Tamaki-3B v1.0, un modelo de razonamiento de pesos abiertos desarrollado por Shima AI (Alfi Willianz y Faiz Kautsar) a partir de Nanbeige/Nanbeige4.3-3B. El modelo original comprime en 4,4× la caché KV de las 44 capas lógicas del modelo base (de 24,75 GiB a 5,68 GiB en q4_0 con contexto de 512K) mediante atención de ventana deslizante híbrida (W=4096, S=256), compartición de KV entre bucles y destilación on-policy anti-colapso, seguida de LoRA-GRPO en BF16 entrenado en una única RTX 5060 Ti de 16 GB.

Esta variante concretamente aplica cuantización weight-only NVFP4 con escala dinámica por tensor (`NVFP4WeightOnlyConfig` de torchao), ocupando 3,57 GiB en disco y 4,55 GiB de VRAM, y requiere torchao compilado para GPU NVIDIA Blackwell. Cuenta con 2.792.168.448 parámetros (~2,8B), contexto declarado de hasta 512K y licencia Apache-2.0, lo que la hace relevante para despliegues de razonamiento de contexto largo en hardware de consumo.

La ficha describe la variante NVFP4; los pesos BF16 originales y las evaluaciones completas se publican en el repo Tamaki-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bucleado (looped) con atención de ventana deslizante híbrida (W=4096, S=256) y compartición de KV entre bucles (loop-KV sharing); código personalizado, requiere trust_remote_code |
| Parametros totales | 2.792.168.448 (~2,8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512K (evaluado en RULER a 32K / 64K / 128K); la caché KV a 512K en q4_0 ocupa 5,68 GiB en el modelo original |
| Tipos de cuantizacion | NVFP4 weight-only (FP4) con escala dinámica por tensor vía torchao; variantes adicionales del modelo: BF16, FP8, INT4 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 7,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, un transformer con 44 capas lógicas en configuración de bucle. Tamaki-3B v1.0 reduce la caché KV a 10 slots globales únicos [1, 2, 6, 8, 9, 10, 11, 15, 38, 39], 23 slots de ventana deslizante (W=4096, S=256) y 11 slots compartidos entre bucles (Loop 1 ← Loop 0: 24←2, 26←4, 27←5, 28←6, 29←7, 30←8, 31←9, 32←10, 33←11, 34←12, 35←13). Esta configuración (`10G_loopshare_8KV`) recorta la KV en 4,4× frente al modelo stock y permite inferencia full BF16 con B=1 a 128K en una RTX 5060 Ti de 16 GB (13,26 GiB de pico).

El entrenamiento se organiza en tres fases: (1) destilación offline con caché top-32 del profesor y destilación online en A100, produciendo S2v2 (50/50 JSON/XML válidos, RULER 91,7%); (2) Stage 3A v2, destilación on-policy anti-colapso con 15M de tokens totales, Teacher Top-K Local Support Matching (K=64), combinación híbrida rKL/fKL (fkl_weight=0,20), trunc_weight=0,0, unclosed_weight=0,25, enmascarado de colas de repetición y Muon sin momento; (3) Phase 3B, LoRA-GRPO en BF16 sobre GPU de consumo durante 144 pasos y 6,01M tokens de rollout, con LoRA de rango 32 (r=32, α=64, 47,9M parámetros entrenables, β=0,03, G=8, B=4, longitud de secuencia 8208), con pico de 14,1/16,3 GiB de VRAM en una RTX 5060 Ti.

## Capacidades

- Generación de texto y razonamiento en modo thinking (etiquetas think), con configuración recomendada T=0,6, top_p=0,95, top_k=20.
- Razonamiento matemático y científico de tipo competición (AIME 2026, GPQA-Diamond).
- Contexto largo con excelente rendimiento en RULER (32K: 100,0%, 64K: 86,7%, 128K: 100,0%; media 95,6%).
- Generación estructurada: salidas JSON/XML (50/50 válidas tras Stage 2).
- Plantilla de chat conversacional vía apply_chat_template de transformers.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible.
- Multilingüismo: limitado a inglés.

## Casos de uso

- Razonamiento matemático asistido en entornos educativos o de investigación: el modelo aplica modo thinking y ha sido evaluado en AIME 2026, por lo que puede resolver problemas de competición paso a paso con presupuestos de generación acotados.
- Análisis de documentos largos con contexto extendido: con ventana de hasta 512K y una KV de 5,68 GiB en q4_0 (en la versión original), puede procesar informes extensos, libros técnicos o expedientes completos en una sola pasada.
- Despliegue local de inferencia en hardware de consumo: la variante NVFP4 ocupa 4,55 GiB de VRAM, encaja en GPU Blackwell de gama media-baja y permite pruebas de razonamiento sin infraestructura de servidor.
- Generación de salidas estructuradas (JSON/XML): el entrenamiento de destilación valida el 50% de salidas en ambos formatos, útil para pipelines de extracción de datos y generación de configuraciones.
- Evaluación comparativa de técnicas de compresión de KV: el checkpoint documenta exactamente la configuración `10G_loopshare_8KV` y la receta de entrenamiento, sirviendo como referencia reproducible para investigación sobre atención eficiente.
- Prototipado de agentes con contexto largo: la combinación de plantilla conversacional y ventanas extensas permite mantener historiales largos en prototipos multi-turno, aunque el soporte de herramientas no está confirmado.
- Evaluación de cuantización FP4 en Blackwell: el repo permite medir el impacto de NVFP4 weight-only con torchao frente a las variantes FP8, INT4 y BF16 del mismo modelo.

## Benchmarks y rendimiento

Los resultados del modelo original Tamaki-3B v1.0 (`10G_loopshare_8KV`, reducción de KV 4,4×) se muestran a continuación; esta variante NVFP4 no publica benchmarks propios en la información disponible.

| Modelo | Parametros | KV @ 512K (q4_0) | GPQA-Diamond | AIME 2026 | RULER (32K / 64K / 128K) |
|---|---:|---:|---:|---:|---|
| Nanbeige4.3-3B (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% | no disponible |
| Spark X2.6-4B | 4B | no disponible | 77,10% | 89,30% | no disponible |
| MiniCPM5-2B | 2B | no disponible | 70,20% | 86,50% | no disponible |
| Qwen3-4B-Thinking-2507 | 4B | no disponible | 65,80% | 81,30% (AIME25) | no disponible |
| LFM3-1.7B | 1,7B | no disponible | 63,37% | 68,33% | no disponible |
| Tamaki-3B v1.0 (raw, capped) | 3B | 5,68 GiB (10G) | 57,07% (113/198 @16K) | 33,33% (10/30 @48K) | 100,0% / 86,7% / 100,0% (media 95,6%) |
| Tamaki-3B v1.0 (finished only) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% trunc) | 66,67% (10/15; 50,0% trunc) | 100,0% / 86,7% / 100,0% (media 95,6%) |

Notas de la evaluación: RULER se midió a longitudes tokenizadas exactas (32.768 / 65.536 / 131.072 tokens, 5 ensayos por tarea, 43/45 = 95,6%); los 128K se ejecutaron en BF16 completo en una RTX 5060 Ti de 16 GB (15/15 = 100,0%). En el seguimiento de AIME parcial a 128K, un ítem truncado (idx=5) se resolvió en 4.001 tokens (11/30 = 36,67%) y 0/6 trazas por encima de 48K recuperaron la respuesta correcta. Las puntuaciones de línea base provienen de las model cards oficiales de Nanbeige4.3-3B y Qwen3-4B-Thinking-2507 con presupuestos de thinking completos, mientras que Tamaki se limitó a GPQA-198 @16K y AIME-30 @48K.

## Requisitos de hardware

- VRAM de esta variante NVFP4: 4,55 GiB (pesos en 3,57 GiB en disco). Requiere torchao y GPU NVIDIA Blackwell (la versión cuantizada en FP4 no está soportada en arquitecturas anteriores).
- Para la versión original en BF16: 8,37 GiB con B=1 (512p+256g), 10,08 GiB con B=4 y 12,39 GiB con B=8 en RTX 5060 Ti; contexto de 128K a B=1 en 13,26 GiB.
- GPU recomendadas: NVIDIA Blackwell para NVFP4; RTX 5060 Ti de 16 GB como referencia de entrenamiento e inferencia del modelo base; A100 para destilación online según el autor.
- Cabe en GPU de consumo: sí, la variante NVFP4 (4,55 GiB) encaja en cualquier Blackwell con 8-16 GB; la BF16 encaja en RTX 5060 Ti de 16 GB.
- Opciones de despliegue: transformers con `trust_remote_code=True` y torchao (único método documentado); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento local (BF16, RTX 5060 Ti 16 GB, 512p+256g): 26,8 tok/s con B=1, 93,7 tok/s con B=4 y 163,6 tok/s con B=8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | GPQA-Diamond | AIME 2026 | Disponibilidad |
|---|---|---|---|---|---|---|
| Tamaki-3B-NVFP4 | ~2,8B | hasta 512K | Apache-2.0 | no disponible en NVFP4 (variante BF16: 57,07% raw / 69,53% finished) | 33,33% raw / 66,67% finished | Hugging Face |
| Nanbeige4.3-3B (base) | 3B | 512K (24,75 GiB KV q4_0) | no disponible | 89,40% | 95,08% | Hugging Face |
| Qwen3-4B-Thinking-2507 | 4B | no disponible | no disponible | 65,80% | 81,30% (AIME25) | Hugging Face |
| Spark X2.6-4B | 4B | no disponible | no disponible | 77,10% | 89,30% | no disponible |
| MiniCPM5-2B | 2B | no disponible | no disponible | 70,20% | 86,50% | no disponible |

La ventaja diferencial de Tamaki-3B es la reducción de 4,4× en la caché KV y su capacidad de operar a 128K en 16 GB, a costa de una caída de precisión en GPQA y AIME frente a su modelo base y frente a Qwen3-4B-Thinking-2507.

## Limitaciones y advertencias

- El autor declara explícitamente que el modelo no alcanza la paridad del Nanbeige4.3-3B stock con 44 capas de KV; se posiciona en la frontera de Pareto de 3B-4B con KV 4,4× menor.
- Alto porcentaje de truncamiento en las evaluaciones (35,4% en GPQA y 50,0% en AIME con límites de tokens estrictos), lo que indica que las respuestas en modo thinking pueden no cerrarse dentro de los presupuestos habituales.
- La variante NVFP4 exige torchao compilado para NVIDIA Blackwell; no es portable a GPUs anteriores ni a despliegues CPU.
- Solo cubre inglés; no hay declaración de soporte multilingüe.
- No se documenta soporte de tool calling, function calling ni agentes, por lo que cualquier uso en ese sentido requiere validación propia.
- Riesgo de alucinación: como todo modelo de razonamiento de 3B, sus resultados en datos de competición son sensiblemente inferiores a modelos base más grandes; no debe usarse como fuente de verdad en dominios especializados sin verificación.
- Licencia Apache-2.0: permite uso comercial sin restricciones especiales documentadas; conviene revisar la licencia del modelo base Nanbeige4.3-3B (no disponible en la información proporcionada) para confirmar compatibilidad.
- Requiere `trust_remote_code=True` (código personalizado), como cualquier modelo con arquitectura no estándar.
- El repositorio tiene 14 descargas y 0 likes en el momento de la consulta; la comunidad es muy reducida y falta validación externa.

## Enlaces

- Hugging Face (esta variante): https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Variante BF16: https://huggingface.co/shima-ai/Tamaki-3B
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Variante INT4: https://huggingface.co/shima-ai/Tamaki-3B-INT4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Qwen3-4B-Thinking-2507 (referencia): https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- ORCID de Alfi Willianz: https://orcid.org/0009-0006-9200-4050
- ORCID de Faiz Kautsar: https://orcid.org/0009-0006-2146-3989
- Repositorio de código, paper o demo: no disponible
