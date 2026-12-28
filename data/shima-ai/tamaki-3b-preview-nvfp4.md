# shima-ai/Tamaki-3B-Preview-NVFP4

## Resumen
Tamaki-3B Preview NVFP4 es la variante cuantizada a 4 bits (NVFP4, solo pesos) del modelo de razonamiento Tamaki-3B v1.0 de Shima AI, un modelo de ~2.792 millones de parámetros derivado de Nanbeige4.3-3B. Su objetivo es reducir el coste de memoria de la caché KV en contextos largos: mediante atención de ventana deslizante híbrida (W=4096, S=256) y compartición de KV entre bucles, pasa de 24,75 GiB a 5,68 GiB en q4_0 con 512K de contexto, una reducción de 4,4×. La variante NVFP4 añade una cuantización de pesos de solo 4 bits con escala dinámica por tensor vía torchao, ocupando 3,57 GiB en disco y 4,55 GiB de VRAM. Es relevante ahora porque permite inferencia de contexto largo (hasta 128K en BF16, y potencialmente más en cuantizado) en GPU de consumo de 16 GB como la RTX 5060 Ti, y porque su receta de entrenamiento (destilación on-policy anti-colapso más LoRA-GRPO) se ejecutó íntegramente en una única GPU de consumo. Licencia Apache-2.0 y pesos en safetensors con código personalizado (`trust_remote_code`).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con atención de ventana deslizante híbrida (W=4096, S=256) y compartición de KV entre bucles (loop-KV sharing), derivada de Nanbeige4.3-3B (44 capas lógicas en bucle) |
| Parámetros totales | 2.792.168.448 (~2,79B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 128K verificado en BF16; evaluación RULER a 32K/64K/128K; caché KV diseñada para 512K |
| Tipos de cuantización | NVFP4 weight-only con escala dinámica por tensor (torchao `NVFP4WeightOnlyConfig`); variantes FP8 e INT4 disponibles por separado; base en BF16 |
| Idiomas soportados | Inglés y chino (metadatos del Hub: en, zh; la model card declara solo en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 7,6 GB; pesos NVFP4 3,57 GiB en disco) |

## Arquitectura y entrenamiento
El modelo parte de Nanbeige4.3-3B, un transformer de 44 capas lógicas organizadas en bucle, y aplica una configuración de caché KV denominada `10G_loopshare_8KV`: 8 cabezas KV, 10 slots globales únicos (índices [1, 2, 6, 8, 9, 10, 11, 15, 38, 39]), 23 slots de ventana deslizante (W=4096, S=256) y 11 slots compartidos entre bucles (bucle 1 reutiliza slots del bucle 0: 24←2, 26←4, 27←5, 28←6, 29←7, 30←8, 31←9, 32←10, 33←11, 34←12, 35←13). El resultado es una caché KV de 5,68 GiB en q4_0 a 512K frente a 24,75 GiB del modelo base, permitiendo inferencia B=1 a 128K en BF16 con 13,26 GiB de pico en una RTX 5060 Ti de 16 GB. Esta variante concreta añade cuantización NVFP4 de solo pesos con escala dinámica por tensor mediante torchao, pensada para GPU NVIDIA Blackwell.

El entrenamiento consta de tres fases: etapas 1 y 2 de autodestilación offline (caché de profesor Top-32) y online en A100, produciendo S2v2 (RULER 91,7%, JSON/XML 50/50 válido); etapa 3A v2 de destilación on-policy con 15M de tokens totales y receta anti-colapso (Teacher Top-K Local Support Matching con K=64, híbrido rKL/fKL con fkl_weight=0.20, trunc_weight=0.0, unclosed_weight=0.25, enmascarado de colas repetitivas y Muon sin momento con `adjust_lr_fn="match_rms_adamw"`); y fase 3B de LoRA-GRPO en BF16 sobre GPU de consumo (144 pasos, 6,01M de tokens de rollout, LoRA r=32 α=64 con 47,9M de parámetros entrenables, β=0,03, G=8, B=4, longitud de secuencia 8208), con pico de 14,1/16,3 GiB en una RTX 5060 Ti.

## Capacidades
- Generación de texto y razonamiento en modo thinking (temperatura 0,6, top_p=0,95, top_k=20 en las evaluaciones).
- Razonamiento matemático y científico de competición (evaluado en AIME 2026 y GPQA-Diamond).
- Contexto largo con recuperación multi-needle, seguimiento de variables y claves frecuentes (RULER a 32K, 64K y 128K).
- Salidas estructuradas JSON/XML (validación 50/50 en S2v2 según la model card).
- Capacidad multilingüe limitada a inglés y chino.
- No se documenta soporte de tool calling, function calling, agentes ni visión en la información disponible.

## Casos de uso
- Análisis de documentos extensos: con 128K de contexto verificado y una caché KV de 5,68 GiB a 512K en q4_0, el modelo puede procesar contratos, informes o expedientes completos en una sola pasada sin troceado, algo viable en una GPU de 16 GB.
- Asistente de razonamiento matemático en local: los resultados AIME y GPQA lo sitúan como alternativa ejecutable en equipos de consumo para tutoría o verificación de problemas, usando el modo thinking con presupuesto de tokens controlado.
- Recuperación sobre corpus técnicos (multi-needle): el rendimiento RULER de 95,6% global a 32K-128K lo hace adecuado para preguntas y respuestas sobre bases de documentación largas donde las respuestas están dispersas.
- Generación y validación de salidas estructuradas: su entrenamiento con datos JSON/XML permite integrarlo en pipelines que requieren respuestas parseables, con la cautela de validar el esquema en producción.
- Despliegue en estaciones de trabajo con GPU Blackwell: la variante NVFP4 reduce el peso a 3,57 GiB en disco y 4,55 GiB de VRAM, permitiendo servir el modelo junto a otros procesos en la misma GPU.
- Investigación sobre eficiencia de KV cache: sirve como referencia reproducible para estudiar compartición de KV entre bucles y ventana deslizante, con receta de entrenamiento completa documentada.
- Prototipado de modelos de razonamiento en una sola GPU: la receta LoRA-GRPO cabe en 16 GB, útil para experimentos académicos de ajuste con RL a bajo coste.

## Benchmarks y rendimiento

| Modelo | Parámetros | KV @ 512K (q4_0) | GPQA-Diamond | AIME 2026 |
|---|---:|---:|---:|---:|
| Nanbeige4.3-3B (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% |
| Spark X2.6-4B | 4B | — | 77,10% | 89,30% |
| MiniCPM5-2B | 2B | — | 70,20% | 86,50% |
| Qwen3-4B-Thinking-2507 | 4B | — | 65,80% | 81,30% (AIME25) |
| LFM3-1.7B | 1,7B | — | 63,37% | 68,33% |
| Tamaki-3B v1.0 (raw, con límites) | 3B | 5,68 GiB (10G) | 57,07% (113/198 @16K) | 33,33% (10/30 @48K) |
| Tamaki-3B v1.0 (solo completados) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% trunc.) | 66,67% (10/15; 50,0% trunc.) |

Progresión RULER (3 tareas: multi_needle, var_tracking, frequent_key):

| Versión | 32K | 64K | 128K | Global |
|---|---:|---:|---:|---:|
| Preview | — | — | 58,3% ± 14,2% (7/12) | 58,3% ± 14,2% |
| S2v2 | 100,0% (6/6) | 83,3% ± 15,2% (5/6) | 100,0% (6/6) | 94,4% ± 5,4% |
| S3v2 12M | 100,0% (15/15) | 80,0% ± 10,3% (12/15) | — | 90,0% ± 5,5% |
| Tamaki-3B v1.0 | 100,0% (15/15) | 86,7% ± 8,8% (13/15) | 100,0% (15/15) | 95,6% ± 3,1% |

Velocidad de decodificación medida en RTX 5060 Ti 16 GB en BF16 (512p+256g): B=1 26,8 tok/s (8,37 GiB), B=4 93,7 tok/s (10,08 GiB), B=8 163,6 tok/s (12,39 GiB). Los benchmarks de GPQA y AIME corresponden a la versión BF16 v1.0; no se publican mediciones específicas del impacto de NVFP4 en precisión.

## Requisitos de hardware
- VRAM en NVFP4: 4,55 GiB para pesos; el repo ocupa 7,6 GB en disco (pesos cuantizados 3,57 GiB).
- GPU obligatoria para NVFP4: NVIDIA Blackwell con soporte torchao; no funciona en arquitecturas anteriores con este formato.
- Caben en GPU de consumo: la versión BF16 ya cabe en 16 GB para B=1 a 128K (13,26 GiB de pico en RTX 5060 Ti); NVFP4 reduce el peso a menos de 5 GiB de VRAM, dejando margen para la caché KV.
- Opciones de despliegue: transformers con `torchao` y `trust_remote_code=True`; no se documentan soporte en vLLM, llama.cpp, Ollama ni TGI.
- Throughput documentado (BF16, RTX 5060 Ti): 26,8 tok/s B=1, hasta 163,6 tok/s B=8; latencia no desglosada.
- Entrenamiento de referencia: LoRA-GRPO en BF16 en una RTX 5060 Ti con pico de 14,1/16,3 GiB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Relevancia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tamaki-3B Preview NVFP4 | ~2,79B | 128K verificado (caché para 512K) | GPQA 69,53% / AIME 66,67% (solo completados) | Apache-2.0 | Hugging Face (14 descargas) |
| Nanbeige4.3-3B | 3B | No disponible | GPQA 89,40% / AIME 95,08% | No disponible | Hugging Face |
| Qwen3-4B-Thinking-2507 | 4B | No disponible | GPQA 65,80% / AIME25 81,30% | No disponible | Hugging Face |
| MiniCPM5-2B | 2B | No disponible | GPQA 70,20% / AIME 86,50% | No disponible | Hugging Face |

Frente al modelo base, Tamaki sacrifica precisión (en especial por truncamientos con presupuesto de tokens limitado) a cambio de una caché KV 4,4× menor, lo que permite contexto largo en GPU de consumo. Frente a Qwen3-4B-Thinking-2507 y MiniCPM5-2B queda por debajo en tasas brutas cuando se aplican límites estrictos de completación, pero es el único de la lista con diseño explícito de compartición de KV y formato NVFP4 publicado.

## Limitaciones y advertencias
- Riesgo alto de truncamiento con presupuesto de tokens insuficiente: 35,4% en GPQA y 50,0% en AIME con los límites de la evaluación; las puntuaciones brutas caen a 57,07% y 33,33% respectivamente.
- Degradación clara respecto al modelo base en razonamiento (GPQA 89,40% → 69,53%; AIME 95,08% → 66,67% en solo completados).
- El modelo es de tipo preview y la variante NVFP4 no publica evaluación propia de precisión tras cuantizar; no hay garantía de paridad con BF16.
- Requiere NVIDIA Blackwell y torchao para el formato NVFP4; sin soporte verificado en llama.cpp, Ollama, vLLM o TGI, lo que limita despliegues estándar.
- Idiomas limitados a inglés y chino; el castellano no está soportado explícitamente.
- Riesgo de alucinación en contexto largo: aunque RULER ronda el 95%, con presupuestos de tokens amplios se observó que 0/6 trazas más allá de 48K recuperaron una respuesta correcta en AIME.
- Licencia Apache-2.0 permisiva para uso comercial, pero la naturaleza preview y la ausencia de benchmarks del NVFP4 implican validación propia antes de producción.
- Sesgos conocidos: no disponibles.

## Enlaces
- Hugging Face: https://huggingface.co/shima-ai/Tamaki-3B-Preview-NVFP4
- Modelo base BF16: https://huggingface.co/shima-ai/Tamaki-3B
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Variante INT4: https://huggingface.co/shima-ai/Tamaki-3B-INT4
- Variante NVFP4 alternativa: https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Modelo origen: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo comparable: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
