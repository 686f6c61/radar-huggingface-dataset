# shima-ai/Tamaki-3B

## Resumen

Tamaki-3B v1.0 es un modelo de razonamiento de pesos abiertos desarrollado por Shima AI, construido como fine-tuning del modelo base Nanbeige/Nanbeige4.3-3B. Su principal contribución es la compresión de la caché KV del modelo base (44 capas lógicas con bucle) en un factor de 4,4 veces, pasando de 24,75 GiB a 5,68 GiB en cuantización `q4_0` a 512K de contexto, mediante atención de ventana deslizante híbrida (W=4096, S=256), compartición de KV entre bucles y destilación on-policy anti-colapso.

El modelo está entrenado con LoRA-GRPO en BF16 completo sobre una única GPU de consumo RTX 5060 Ti de 16 GB, lo que lo convierte en una propuesta inusual: un modelo de razonamiento de 3B con contexto largo (hasta 128K en inferencia BF16) que cabe en hardware de consumo. Los parámetros de pesos completos reportados en los metadatos del Hub son 4.169.800.704 (aproximadamente 4,17B), aunque la nomenclatura del modelo es "3B" y la model card lo describe como un modelo compacto en la frontera Pareto de razonamiento de 3B–4B.

Es relevante ahora porque demuestra que es viable comprimir la caché KV de un modelo con bucles en más de cuatro veces sin perder demasiada calidad en tareas de razonamiento, y porque se distribuye con licencia Apache-2.0 y variantes en BF16, FP8, INT4 y NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas lógicas en bucle, atención de ventana deslizante híbrida y compartición de KV entre bucles (loop-KV sharing) |
| Parametros totales | 4.169.800.704 (según metadatos del Hub; nomenclatura "3B") |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 128K en inferencia BF16 (evaluado con RULER a 32K, 64K y 128K); contexto de referencia de 512K para el cálculo de caché KV |
| Tipos de cuantizacion | BF16 (repo principal), FP8, INT4, NVFP4 (variantes publicadas); caché KV en `q4_0` |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, con `custom_code` y `trust_remote_code`) |

## Arquitectura y entrenamiento

La arquitectura parte de Nanbeige4.3-3B, un transformer con 44 capas lógicas organizadas en bucles. Tamaki-3B v1.0 introduce la configuración `10G_loopshare_8KV`: 8 cabezas de KV, 10 slots globales únicos (índices `[1, 2, 6, 8, 9, 10, 11, 15, 38, 39]`), 23 slots de ventana deslizante (W=4096, S=256) y 11 slots compartidos entre bucles (`24←2, 26←4, 27←5, 28←6, 29←7, 30←8, 31←9, 32←10, 33←11, 34←12, 35←13`). El resultado es una caché KV de 5,68 GiB a 512K en `q4_0`, frente a los 24,75 GiB del modelo base.

El entrenamiento se organiza en tres fases. Las etapas 1 y 2 combinan destilación offline (caché de profesor Top-32) y destilación online en A100, produciendo el checkpoint `S2v2` (50/50 válidos en JSON/XML, RULER 91,7%). La etapa 3A v2 aplica destilación on-policy con 15M de tokens totales y receta anti-colapso: matching de soporte local Top-K del profesor (K=64), combinación híbrida de rKL y fKL (`fkl_weight=0.20`), `trunc_weight=0.0`, `unclosed_weight=0.25`, enmascaramiento de colas de repetición y Muon con momento cero (`adjust_lr_fn="match_rms_adamw"`). La fase 3B es un LoRA-GRPO en BF16 sobre GPU de consumo (144 pasos, 6,01M de tokens de rollout), con LoRA de rango 32 (`r=32, α=64`, 47,9M de parámetros entrenables, `β=0.03`, `G=8`, `B=4`, longitud de secuencia 8208), con un pico de 14,1/16,3 GiB de VRAM en una RTX 5060 Ti.

## Capacidades

- Generación de texto conversacional con modo de razonamiento (thinking mode), configurado con `T=0.6`, `top_p=0.95`, `top_k=20`.
- Razonamiento matemático y científico avanzado: evaluado en GPQA-Diamond y AIME 2026.
- Contexto largo: evaluación RULER a 32K, 64K y 128K con tareas `multi_needle`, `var_tracking` y `frequent_key`.
- Salidas estructuradas: la destilación de las etapas 1–2 se validó con un 50/50 de validez en JSON/XML.
- Gestión eficiente de memoria mediante ventana deslizante y compartición de KV entre bucles, que reduce la caché KV 4,4 veces.
- Capacidad de ejecutarse en GPU de consumo de 16 GB con inferencia BF16 a 128K (13,26 GiB de VRAM pico en B=1).
- No se documentan explícitamente tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Razonamiento matemático en entornos con VRAM limitada: el modelo resuelve problemas de competición (AIME) con un presupuesto de hasta 48K tokens de finalización y cabe en una GPU de 16 GB; es adecuado para laboratorios o desarrolladores individuales que quieren razonamiento de nivel 3B–4B sin cluster.
- Procesamiento de documentos largos: con 128K de contexto en BF16 y una caché KV 4,4 veces menor, puede analizar contratos, informes o repositorios extensos en una sola pasada sobre una RTX 5060 Ti.
- Despliegue de asistente conversacional local: el modelo es de 3B–4B, con licencia Apache-2.0 y velocidad de 26,8 tok/s en B=1 (8,37 GiB) hasta 163,6 tok/s en B=8 (12,39 GiB), lo que permite servir varios usuarios concurrentes en hardware de consumo.
- Evaluación e investigación sobre compresión de KV: es un caso de estudio reproducible para investigadores que quieran analizar el impacto de la ventana deslizante y la compartición de KV en modelos con bucles, con checkpoints y recetas documentadas.
- Generación de salidas JSON/XML: la destilación de las etapas 1–2 entrenó la validez de formatos estructurados al 50/50, por lo que sirve para pipelines que requieren respuestas parseables, siempre validando la salida.
- Inferencia por lotes en una sola GPU: con B=4 (93,7 tok/s) y B=8 (163,6 tok/s) en RTX 5060 Ti, es apto para batch offline de generación de texto o anonimización/etiquetado de corpus en inglés.
- Pruebas de concepto de modelos de razonamiento en español: aunque el modelo solo declara inglés, la arquitectura puede servir de base para experimentos de adaptación, pero no hay soporte multilingüe documentado.

## Benchmarks y rendimiento

| Modelo | Params | KV @ 512K (`q4_0`) | GPQA-Diamond | AIME 2026 |
|---|---:|---:|---:|---:|
| Nanbeige4.3-3B (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% |
| Spark X2.6-4B | 4B | — | 77,10% | 89,30% |
| MiniCPM5-2B | 2B | — | 70,20% | 86,50% |
| Qwen3-4B-Thinking-2507 | 4B | — | 65,80% | 81,30% (AIME25) |
| LFM3-1.7B | 1,7B | — | 63,37% | 68,33% |
| Tamaki-3B v1.0 (bruto, con límite) | 3B | 5,68 GiB (10G) | 57,07% (113/198 @16K) | 33,33% (10/30 @48K) |
| Tamaki-3B v1.0 (solo terminados) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% truncados) | 66,67% (10/15; 50,0% truncados) |

Progresión RULER por versión (3 tareas, error estándar binomial):

| Versión | 32K | 64K | 128K | Global |
|---|---:|---:|---:|---:|
| Preview (`S1 step_1600`) | — | — | 58,3% ± 14,2% (7/12) | 58,3% ± 14,2% (7/12) |
| S2v2 (destilación online) | 100,0% ± 0,0% (6/6) | 83,3% ± 15,2% (5/6) | 100,0% ± 0,0% (6/6) | 94,4% ± 5,4% (17/18) |
| S3v2 12M (`step_0000458`) | 100,0% ± 0,0% (15/15) | 80,0% ± 10,3% (12/15) | — | 90,0% ± 5,5% (27/30) |
| Tamaki-3B v1.0 | 100,0% ± 0,0% (15/15) | 86,7% ± 8,8% (13/15) | 100,0% ± 0,0% (15/15) | 95,6% ± 3,1% (43/45) |

Nota: en una prueba parcial de AIME `@128K`, de 7 ítems truncados, 1 se resolvió en 4.001 tokens (`11/30` = 36,67%) y 0 de 6 trazas más allá de 48K recuperaron la respuesta correcta.

## Requisitos de hardware

- Inferencia BF16 a 512K: caché KV de 5,68 GiB en `q4_0`; a 128K en BF16, pico de 13,26 GiB en B=1 sobre RTX 5060 Ti de 16 GB.
- Velocidad local (RTX 5060 Ti 16 GB, BF16, 512p+256g): B=1 a 26,8 tok/s (8,37 GiB), B=4 a 93,7 tok/s (10,08 GiB), B=8 a 163,6 tok/s (12,39 GiB).
- GPU recomendadas: RTX 5060 Ti de 16 GB para inferencia a 128K y para el entrenamiento LoRA-GRPO (pico de 14,1/16,3 GiB); el modelo base se entrenó con destilación online en A100, pero no se detalla la configuración.
- Cabe en GPU de consumo de 16 GB (RTX 5060 Ti), presumiblemente también en RTX 4090/4080; no se especifican otras GPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; la model card no menciona vLLM, llama.cpp, Ollama ni TGI, por lo que estos no están documentados y se consideran no disponibles.
- Variantes de cuantización: FP8, INT4 y NVFP4 en repositorios separados, que reducen el requisito de VRAM respecto a BF16, aunque no se publican cifras de VRAM para esas variantes en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | KV @ 512K (`q4_0`) | GPQA-Diamond | AIME 2026 | Licencia |
|---|---:|---:|---:|---:|---|
| Nanbeige4.3-3B (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% | No disponible en la información |
| Tamaki-3B v1.0 | 3B (4,17B según Hub) | 5,68 GiB (10G) | 57,07% bruto / 69,53% terminados | 33,33% bruto / 66,67% terminados | Apache-2.0 |
| Qwen3-4B-Thinking-2507 | 4B | — | 65,80% | 81,30% (AIME25) | No disponible en la información |
| MiniCPM5-2B | 2B | — | 70,20% | 86,50% | No disponible en la información |
| Spark X2.6-4B | 4B | — | 77,10% | 89,30% | No disponible en la información |

Tamaki-3B v1.0 no reclama paridad con su base Nanbeige4.3-3B: se posiciona en la frontera Pareto de razonamiento compacto de 3B–4B con una caché KV 4,4 veces menor. En RULER (contexto largo) alcanza un 95,6% global frente al 90,0% de `S3v2 12M` y el 94,4% de `S2v2`, aunque esas son versiones del propio desarrollo.

## Limitaciones y advertencias

- No reclama paridad con Nanbeige4.3-3B de 44 capas de KV completo; la compresión de caché tiene un coste en calidad (GPQA-Diamond 57,07% bruto frente a 89,40% del base).
- La truncación es la principal brecha: 35,4% en GPQA a `@16K` y 50,0% en AIME a `@48K`, lo que indica que el modelo agota el presupuesto de tokens antes de terminar el razonamiento en muchas preguntas.
- Riesgo de alucinación y de repetición: la receta de entrenamiento incluye enmascaramiento de colas de repetición y `unclosed_weight`, lo que sugiere que los colapsos y las repeticiones son un fallo conocido durante el entrenamiento y pueden reaparecer en inferencia.
- Solo declara inglés; no hay soporte multilingüe documentado.
- Licencia Apache-2.0 permite uso comercial, pero las variantes FP8, INT4 y NVFP4 no tienen detalles de licencia en la información disponible.
- Requiere `trust_remote_code=True` por código personalizado, lo que implica revisar el código antes de ejecutarlo en producción.
- Los parámetros de metadatos del Hub (4.169.800.704) no coinciden con la nomenclatura "3B" y la model card no explica la discrepancia.
- La model card no documenta tool calling, function calling ni uso en agentes; no debe asumirse su disponibilidad en producción.
- El roadmap estaba cortado en la información proporcionada ("Planned..."), por lo que se desconocen los siguientes pasos anunciados.

## Enlaces

- Modelo principal en Hugging Face: https://huggingface.co/shima-ai/Tamaki-3B
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Variante INT4: https://huggingface.co/shima-ai/Tamaki-3B-INT4
- Variante NVFP4: https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Referencia comparativa: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- No se encontraron papers, blogs, repositorios ni demos adicionales en la información proporcionada.
