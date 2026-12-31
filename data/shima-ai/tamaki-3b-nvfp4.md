# shima-ai/Tamaki-3B-NVFP4

## Resumen

Tamaki-3B-NVFP4 es la variante cuantizada en NVFP4 (FP4 de 4 bits con escala dinámica por tensor mediante `torchao`) de Tamaki-3B v1.0, un modelo de razonamiento de pesos abiertos desarrollado por Shima AI. Parte de `Nanbeige/Nanbeige4.3-3B` y aplica una arquitectura de caché KV comprimida (denominada `10G_loopshare_8KV`) que reduce la caché KV en un factor de 4,4× respecto al modelo base: de 24,75 GiB a 5,68 GiB en `q4_0` con contexto de 512K. El modelo tiene 2.792.168.448 parámetros.

La relevancia de esta variante está en el despliegue: los pesos NVFP4 ocupan 3,57 GiB en disco y unos 4,55 GiB de VRAM, lo que permite inferencia de contexto largo en GPUs de consumo. El modelo base en BF16 ejecuta contexto de 128K con B=1 en una única RTX 5060 Ti de 16 GB (13,26 GiB de pico). Está orientado a razonamiento de múltiples pasos, contexto largo y generación conversacional en inglés.

La ficha se centra en la variante NVFP4, pero los datos de entrenamiento, benchmarks y rendimiento proceden de la model card del proyecto Tamaki-3B, ya que la variante cuantizada remite al modelo base para las evaluaciones completas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención de ventana deslizante híbrida (W=4096, S=256), capas lógicas en bucle (44 capas lógicas) y compartición de KV entre bucles (loop-KV sharing) |
| Parámetros totales | 2.792.168.448 (aproximadamente 2,79B) |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | Hasta 512K (evaluado con RULER a 32K, 64K y 128K) |
| Tipos de cuantización | NVFP4 weight-only con escala dinámica por tensor (`torchao` `NVFP4WeightOnlyConfig`); variantes FP8, INT4 y BF16 publicadas por separado |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code=True` y `torchao`) |

## Arquitectura y entrenamiento

El modelo deriva de `Nanbeige/Nanbeige4.3-3B` y conserva 44 capas lógicas en bucle, pero reorganiza la caché KV: de las 44 ranuras globales del modelo original pasa a 10 ranuras globales únicas, 23 ranuras de ventana deslizante y 11 ranuras compartidas entre bucles. Las ranuras globales únicas son `[1, 2, 6, 8, 9, 10, 11, 15, 38, 39]`, y la compartición entre bucles (`Loop 1 ← Loop 0`) mapea 24←2, 26←4, 27←5, 28←6, 29←7, 30←8, 31←9, 32←10, 33←11, 34←12 y 35←13. El resultado es una reducción de 4,4× en la caché KV a 512K.

El entrenamiento consta de tres fases documentadas. Las etapas 1 y 2 aplican destilación offline y online: caché de profesor Top-32 con destilación en A100, produciendo `S2v2` (50/50 válido en JSON/XML, RULER del 91,7%). La etapa 3A v2 es destilación on-policy con 15M de tokens totales y una receta anti-colapso que combina Teacher Top-K Local Support Matching (K=64), rKL/fKL híbrido (`fkl_weight=0.20`), `trunc_weight=0.0`, `unclosed_weight=0.25`, enmascarado de colas repetitivas y Muon sin momento (`adjust_lr_fn="match_rms_adamw"`). La fase 3B es LoRA-GRPO en BF16 sobre una RTX 5060 Ti de 16 GB: LoRA de rango 32 (r=32, α=64, 47,9M de parámetros entrenables, β=0,03, G=8, B=4, longitud de secuencia 8208), con un pico de 14,1/16,3 GiB de VRAM durante 144 pasos y 6,01M de tokens de rollout.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat (`apply_chat_template`).
- Razonamiento de múltiples pasos en modo thinking, con etiquetas think gestionadas por la plantilla de chat.
- Contexto largo verificado hasta 128K en evaluaciones exactas de longitud (RULER), con arquitectura preparada para 512K.
- Razonamiento matemático y científico: evaluado en AIME 2026 y GPQA-Diamond.
- Seguimiento de instrucciones con contexto extenso: tareas de tipo multi-needle, var_tracking y frequent_key.
- Generación de salidas estructuradas JSON/XML (se reporta un 50/50 de validez en la etapa S2v2).
- No se documenta soporte de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Razonamiento matemático asistido: el modelo está entrenado con GRPO y destilación de profesor para problemas de tipo AIME y GPQA. En un asistente de resolución de problemas se usaría en modo thinking con temperatura 0,6 y top_p 0,95, aceptando que las trazas largas pueden truncarse si no se amplía el presupuesto de tokens.
- Análisis de documentos extensos: con ventana de hasta 512K y 5,68 GiB de caché KV en `q4_0`, permite cargar contratos, informes o expedientes completos y hacer preguntas de recuperación de claves dispersas (multi-needle), terreno donde el modelo obtiene el 100% en RULER a 32K y 128K.
- Despliegue en GPU de consumo: los 4,55 GiB de VRAM de la variante NVFP4 permiten ejecutar un modelo de 2,79B con contexto largo en tarjetas de 16 GB o menos, habilitando prototipos locales de asistentes de razonamiento sin infraestructura de servidor.
- Generación de salidas estructuradas para pipelines de datos: el modelo produce JSON/XML y puede integrarse en procesos de extracción de entidades o etiquetado automático, validando el esquema aguas abajo.
- Investigación sobre compresión de caché KV: la arquitectura `10G_loopshare_8KV` sirve como referencia reproducible para estudiar el equilibrio entre reducción de memoria y calidad en tareas de contexto largo (por ejemplo, comparando RULER entre 64K y 128K).
- Evaluación comparativa de cuantización: al existir variantes BF16, FP8, INT4 y NVFP4 del mismo modelo, se puede medir el impacto de cada formato en precisión y velocidad sobre el mismo conjunto de tareas.
- Servicio conversacional de baja latencia en lote: con B=8 en BF16 se miden 163,6 tok/s en una RTX 5060 Ti, lo que permite atender varias sesiones concurrentes en un único dispositivo.

## Benchmarks y rendimiento

Resultados publicados para Tamaki-3B v1.0 (modo thinking, T=0,6, top_p=0,95, top_k=20) frente al base Nanbeige4.3-3B y modelos de razonamiento de 4B o menos. Las puntuaciones del modelo base y de Qwen3-4B-Thinking-2507 proceden de sus model cards oficiales.

| Modelo | Parámetros | KV @ 512K (`q4_0`) | GPQA-Diamond | AIME 2026 |
|---|---:|---:|---:|---:|
| Nanbeige4.3-3B (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% |
| Spark X2.6-4B | 4B | — | 77,10% | 89,30% |
| MiniCPM5-2B | 2B | — | 70,20% | 86,50% |
| Qwen3-4B-Thinking-2507 | 4B | — | 65,80% | 81,30% (AIME25) |
| LFM3-1.7B | 1,7B | — | 63,37% | 68,33% |
| Tamaki-3B v1.0 (bruto, con límites) | 3B | 5,68 GiB (10G) | 57,07% (113/198 @16K) | 33,33% (10/30 @48K) |
| Tamaki-3B v1.0 (solo completados) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% truncado) | 66,67% (10/15; 50,0% truncado) |

Progresión en RULER de longitud exacta (tres tareas: multi_needle, var_tracking, frequent_key), con error estándar binomial:

| Versión | 32K | 64K | 128K | Global |
|---|---:|---:|---:|---:|
| Preview (`S1 step_1600`) | — | — | 58,3% ± 14,2% (7/12) | 58,3% ± 14,2% (7/12) |
| `S2v2` (destilación online) | 100,0% ± 0,0% (6/6) | 83,3% ± 15,2% (5/6) | 100,0% ± 0,0% (6/6) | 94,4% ± 5,4% (17/18) |
| `S3v2 12M` (`step_0000458`) | 100,0% ± 0,0% (15/15) | 80,0% ± 10,3% (12/15) | — | 90,0% ± 5,5% (27/30) |
| Tamaki-3B v1.0 | 100,0% ± 0,0% (15/15) | 86,7% ± 8,8% (13/15) | 100,0% ± 0,0% (15/15) | 95,6% ± 3,1% (43/45) |

Velocidad de decodificación local medida en RTX 5060 Ti 16 GB en BF16 con configuración 512p+256g:

| Batch | Velocidad | VRAM |
|---|---:|---:|
| B=1 | 26,8 tok/s | 8,37 GiB |
| B=4 | 93,7 tok/s | 10,08 GiB |
| B=8 | 163,6 tok/s | 12,39 GiB |

No hay benchmarks específicos publicados para la variante NVFP4; las cifras anteriores corresponden al proyecto Tamaki-3B y al modelo base.

## Requisitos de hardware

- VRAM para la variante NVFP4: 4,55 GiB según la model card, con 3,57 GiB de pesos en disco. Cabe en GPUs de consumo de 8 GB o más.
- GPU recomendadas para NVFP4: NVIDIA Blackwell, requisito de `torchao` para ejecutar el formato FP4. En arquitecturas anteriores el formato no es ejecutable de forma nativa.
- El modelo base en BF16 requiere 13,26 GiB de pico para B=1 con 128K de contexto y cabe en una RTX 5060 Ti de 16 GB. Con la caché KV en `q4_0` a 512K, la caché ocupa 5,68 GiB.
- Despliegue: la model card documenta `transformers` con `torchao` y `trust_remote_code=True`. No se reportan integraciones verificadas con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento en BF16 sobre RTX 5060 Ti: 26,8 tok/s con B=1, 93,7 tok/s con B=4 y 163,6 tok/s con B=8. No se publica latencia medida para la variante NVFP4.
- Entrenamiento: el LoRA-GRPO se ejecutó en una única RTX 5060 Ti de 16 GB con un pico de 14,1/16,3 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA-Diamond | AIME | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Tamaki-3B-NVFP4 | 2,79B | hasta 512K (evaluado a 128K) | 57,07% bruto / 69,53% completados | 33,33% bruto / 66,67% completados | Apache-2.0 | Hugging Face, safetensors NVFP4 |
| Nanbeige4.3-3B | 3B | no disponible en la información | 89,40% | 95,08% | no disponible | Hugging Face, base BF16 |
| Qwen3-4B-Thinking-2507 | 4B | no disponible en la información | 65,80% | 81,30% (AIME25) | no disponible | Hugging Face |
| Spark X2.6-4B | 4B | no disponible en la información | 77,10% | 89,30% | no disponible | no disponible |

La comparativa está limitada por la ausencia de datos de contexto y licencia de los modelos de referencia en la información proporcionada. Tamaki-3B destaca en eficiencia de caché KV (4,4× de reducción), pero queda por debajo de Nanbeige4.3-3B y de Spark X2.6-4B en razonamiento científico y matemático con límites de finalización estrictos.

## Limitaciones y advertencias

- Brecha de rendimiento frente al modelo base: en GPQA-Diamond, Tamaki-3B v1.0 obtiene 57,07% bruto frente al 89,40% de Nanbeige4.3-3B, y en AIME 2026 el 33,33% frente al 95,08%. La compresión de caché KV tiene un coste medible en tareas de razonamiento.
- Tasa de truncado elevada: el 35,4% de las trazas de GPQA y el 50,0% de las de AIME no finalizan dentro de los límites usados (@16K y @48K). En la reevaluación de 7 elementos de AIME truncados a 128K, solo 1 recuperó la respuesta correcta (11/30, 36,67%).
- Solo inglés: el modelo declara únicamente `en` como idioma soportado.
- Requisito de hardware específico para NVFP4: `torchao` está compilado para GPUs NVIDIA Blackwell. En GPUs no Blackwell la variante NVFP4 no es utilizable de forma nativa.
- Código personalizado: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio y revisar su contenido antes de usarlo en producción.
- Riesgo de alucinación no medido: no se publican evaluaciones de factualidad ni de tasa de alucinación en la información disponible.
- Sesgos conocidos: no se documentan análisis de sesgo en la model card.
- Licencia Apache-2.0: permite uso comercial con las obligaciones estándar de la licencia (conservación de avisos y del texto de licencia). No se indica ninguna restricción adicional en la información disponible.
- Advertencia de producción: las cifras de benchmarks corresponden al modelo base en BF16, no a la variante NVFP4, por lo que la precisión efectiva tras la cuantización no está verificada de forma independiente.

## Enlaces

- Hugging Face (variante NVFP4): https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Modelo base en BF16: https://huggingface.co/shima-ai/Tamaki-3B
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Variante INT4: https://huggingface.co/shima-ai/Tamaki-3B-INT4
- Modelo base original: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Qwen3-4B-Thinking-2507 (referencia de benchmarks): https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
