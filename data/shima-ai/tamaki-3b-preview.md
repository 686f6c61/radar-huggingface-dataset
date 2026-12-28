# shima-ai/Tamaki-3B-Preview

## Resumen

Tamaki-3B Preview es un modelo de razonamiento de pesos abiertos desarrollado por Shima AI, construido como destilación con compresión de la caché KV del modelo base Nanbeige/Nanbeige4.3-3B (aproximadamente 4.170 millones de parámetros reales en los pesos del Hub, etiquetado comercialmente como 3B). Su principal innovación es reducir la memoria de la caché KV en un factor de 4,4× (de 24,75 GiB a 5,68 GiB en cuantización q4_0 con contexto de 512K) mediante atención de ventana deslizante híbrida (W=4096, S=256) y compartición de caché KV entre bucles.

El modelo está pensado para despliegue local en GPU de consumo: cabe en una RTX 5060 Ti de 16 GB con inferencia completa en BF16 a 128K de contexto (13,26 GiB de VRAM pico) y alcanza 26,8 tok/s a batch 1 y 163,6 tok/s a batch 8. Se distribuye con licencia Apache-2.0 y soporta inglés y chino, con enfoque en razonamiento de contexto largo y conversación.

Su relevancia actual radica en que demuestra una vía práctica de entrenamiento (destilación on-policy y LoRA-GRPO en BF16) íntegramente sobre hardware de consumo, además de ofrecer múltiples variantes de cuantización (BF16, FP8, INT4, NVFP4) para reducir la barrera de entrada en despliegues de razonamiento con ventanas de contexto muy amplias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención de ventana deslizante híbrida y compartición de KV entre bucles (configuración 10G_loopshare_8KV, 44 capas lógicas heredadas de Nanbeige4.3-3B) |
| Parametros totales | 4.169.800.704 (según metadatos del Hub; denominación comercial 3B) |
| Parametros activos | No es un modelo MoE: no aplica |
| Longitud de contexto | Hasta 512K según diseño de caché KV; evaluado a 32K, 64K y 128K |
| Tipos de cuantizacion | BF16 nativo; variantes publicadas FP8, INT4 y NVFP4; caché KV medida en q4_0 |
| Idiomas soportados | Inglés (en) y chino (zh); la model card declarada lista solo "en" |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería transformers, con custom_code y trust_remote_code) |

## Arquitectura y entrenamiento

El modelo parte de Nanbeige4.3-3B, cuya arquitectura de 44 capas lógicas con bucle presenta un coste de caché KV de 44 slots globales (24,75 GiB a 512K en q4_0). Tamaki-3B Preview reconfigura esa caché a 10 slots globales únicos, 23 slots de ventana deslizante (W=4096, S=256) y 11 slots compartidos entre bucles (Loop 1 reutiliza KV de Loop 0), logrando la reducción de 4,4× en memoria. Los slots globales únicos son [1, 2, 6, 8, 9, 10, 11, 15, 38, 39] y el mapeo de compartición incluye pares como 24←2, 26←4, 27←5 hasta 35←13.

El entrenamiento se organizó en tres fases: (1) destilación offline y online desde el modelo profesor (caché Top-32 y destilación online en A100, con resultados de 91,7% en RULER); (2) destilación on-policy anti-colapso (Stage 3A v2, 15M de tokens) con Teacher Top-K Local Support Matching (K=64), combinación híbrida rKL/fKL (fkl_weight=0,20), trunc_weight=0,0, unclosed_weight=0,25, enmascarado de colas de repetición y optimizador Muon sin momento (adjust_lr_fn="match_rms_adamw"); y (3) LoRA-GRPO en BF16 sobre GPU de consumo (144 pasos, 6,01M de tokens de rollout, LoRA de rango 32 con alfa=64 y 47,9M de parámetros entrenables, G=8, B=4, longitud de secuencia 8208, picos de 14,1/16,3 GiB de VRAM en una RTX 5060 Ti). El model card indica que el entrenamiento utiliza etiquetas think para el modo de razonamiento.

## Capacidades

- Generación de texto y razonamiento en modo extendido con etiquetas think, con recomendación de muestreo T=0,6, top_p=0,95 y top_k=20.
- Contexto largo: evaluado con exactitud en tareas RULER (multi_needle, var_tracking, frequent_key) a 32K, 64K y 128K.
- Capacidades conversacionales multipasso orientadas a asistente, según los tags del repositorio.
- Multilingüe limitado a inglés y chino.
- El repositorio no documenta soporte explícito de tool calling, function calling, capacidades de agente ni visión. No disponible.

## Casos de uso

- Razonamiento local en estaciones de trabajo de consumo: ejecutar el modelo en BF16 a 128K de contexto en una RTX 5060 Ti de 16 GB permite resolver problemas matemáticos o de lógica con ventanas amplias sin depender de GPU de centro de datos.
- Procesamiento de documentos extensos en inglés o chino: la caché KV reducida a 5,68 GiB a 512K en q4_0 facilita indexar contratos, informes o repositorios de texto largo cuyas longitudes superan la ventana estándar de modelos 3B–4B.
- Asistentes conversacionales con memoria larga: el diseño de compartición de KV entre bucles mantiene el historial de conversaciones prolongadas a un coste de memoria gestionable, con rendimiento medido de 26,8 tok/s a batch 1.
- Despliegue de bajo presupuesto en cuantización de 4 y 8 bits: las variantes INT4, FP8 y NVFP4 del ecosistema Tamaki están orientadas a servidores de inferencia modestos que necesitan razonamiento con 32K–128K de contexto.
- Evaluación de investigación en destilación on-policy: el repositorio documenta en detalle el recetario de entrenamiento (GRPO, rKL/fKL, Muon), lo que lo hace útil como referencia reproducible para otros grupos.
- Servicios de inferencia con batch moderado: con 93,7 tok/s a batch 4 y 163,6 tok/s a batch 8, el modelo puede servir como backend de clasificación o resumen de textos largos en un único acelerador de 16 GB.

## Benchmarks y rendimiento

Los resultados publicados en la model card comparan a Tamaki-3B v1.0 con el modelo base y modelos de razonamiento de hasta 4B. Se evalúa en modo thinking con límites de finalización estrictos (GPQA @16K, AIME @48K). Los resultados "raw, capped" cuentan los truncamientos como fallos; los "finished only" solo consideran las respuestas que terminaron dentro del límite.

| Modelo | Parametros | KV @ 512K (q4_0) | GPQA-Diamond | AIME 2026 |
|---|---|---|---|---|
| Nanbeige4.3-3B (base) | 3B | 24,75 GiB (44G) | 89,40% | 95,08% |
| Spark X2.6-4B | 4B | No disponible | 77,10% | 89,30% |
| MiniCPM5-2B | 2B | No disponible | 70,20% | 86,50% |
| Qwen3-4B-Thinking-2507 | 4B | No disponible | 65,80% | 81,30% (AIME25) |
| LFM3-1.7B | 1,7B | No disponible | 63,37% | 68,33% |
| Tamaki-3B v1.0 (raw, capped) | 3B | 5,68 GiB (10G) | 57,07% (113/198 @16K) | 33,33% (10/30 @48K) |
| Tamaki-3B v1.0 (finished only) | 3B | 5,68 GiB (10G) | 69,53% (89/128; 35,4% trunc.) | 66,67% (10/15; 50,0% trunc.) |

Progresión en RULER a contexto largo (3 tareas, exactitud con error estándar binomial):

| Version | 32K | 64K | 128K | Overall |
|---|---|---|---|---|
| Preview (S1 step_1600) | — | — | 58,3% ± 14,2% (7/12) | 58,3% ± 14,2% (7/12) |
| S2v2 (online distill) | 100,0% ± 0,0% (6/6) | 83,3% ± 15,2% (5/6) | 100,0% ± 0,0% (6/6) | 94,4% ± 5,4% (17/18) |
| S3v2 12M (step_0000458) | 100,0% ± 0,0% (15/15) | 80,0% ± 10,3% (12/15) | — | 90,0% ± 5,5% (27/30) |
| Tamaki-3B v1.0 | 100,0% ± 0,0% (15/15) | 86,7% ± 8,8% (13/15) | 100,0% ± 0,0% (15/15) | 95,6% ± 3,1% (43/45) |

Nota del autor: en un seguimiento parcial de AIME @128K sobre 7 ítems truncados, 1 ítem (idx=5) se resolvió en 4.001 tokens (11/30 = 36,67%), mientras que 0/6 trazas de más de 48K recuperaron respuesta correcta.

## Requisitos de hardware

- Inferencia BF16 a 128K en una RTX 5060 Ti de 16 GB: 13,26 GiB de VRAM pico con batch 1.
- Configuración de prueba de decodificación local (RTX 5060 Ti de 16 GB, BF16, 512p+256g): batch 1 con 8,37 GiB a 26,8 tok/s; batch 4 con 10,08 GiB a 93,7 tok/s; batch 8 con 12,39 GiB a 163,6 tok/s.
- GPU de consumo compatibles: RTX 5060 Ti de 16 GB es el entorno de referencia; RTX 4090 o GPUs con 24 GB dan margen para contextos mayores o cuantizaciones FP8.
- GPU de centro de datos: A100 y H100 no se citan para inferencia del modelo, solo se usó A100 en la destilación online.
- Entrenamiento: LoRA-GRPO en BF16 ejecutado en una RTX 5060 Ti con picos de 14,1/16,3 GiB, con flags --free-engine-before-backward y --max-ref-sol-chars 12000.
- Opciones de despliegue: la model card solo documenta transformers con trust_remote_code y torch.bfloat16. No se mencionan vLLM, llama.cpp, Ollama ni TGI. No disponible.
- Variantes de cuantización disponibles para ajustar los requisitos: INT4, FP8 y NVFP4 del mismo autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KV @ 512K (q4_0) | GPQA-Diamond (finished) | AIME 2026 (finished) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| Tamaki-3B v1.0 | 3B (4,17B reales en Hub) | Hasta 512K; evaluado a 128K | 5,68 GiB (10G) | 69,53% (35,4% trunc. @16K) | 66,67% (50,0% trunc. @48K) | Apache-2.0 | HF: shima-ai/Tamaki-3B y variantes FP8/INT4/NVFP4 |
| Nanbeige4.3-3B (base) | 3B | No disponible en la ficha | 24,75 GiB (44G) | 89,40% | 95,08% | No disponible en la ficha | HF: Nanbeige/Nanbeige4.3-3B |
| Qwen3-4B-Thinking-2507 | 4B | No disponible en la ficha | No disponible | 65,80% | 81,30% (AIME25) | No disponible en la ficha | HF: Qwen/Qwen3-4B-Thinking-2507 |
| Spark X2.6-4B | 4B | No disponible en la ficha | No disponible | 77,10% | 89,30% | No disponible en la ficha | Disponibilidad no especificada en la ficha |
| MiniCPM5-2B | 2B | No disponible en la ficha | No disponible | 70,20% | 86,50% | No disponible en la ficha | Disponibilidad no especificada en la ficha |
| LFM3-1.7B | 1,7B | No disponible en la ficha | No disponible | 63,37% | 68,33% | No disponible en la ficha | Disponibilidad no especificada en la ficha |

La ventaja competitiva de Tamaki-3B Preview es la memoria de caché KV (4,4× menor que el base) más que la capacidad de razonamiento bruta: sacrifica puntuación absoluta frente al Nanbeige4.3-3B base y se sitúa en el rango intermedio entre modelos de 2B y 4B en las cifras finished only, con el matiz de las altas tasas de truncamiento.

## Limitaciones y advertencias

- No declara paridad con el Nanbeige4.3-3B de 44 capas de KV; se posiciona como alternativa compacta de la frontera Pareto 3B–4B con 4,4× menos caché.
- Truncamiento como principal carencia: 35,4% de truncamientos en GPQA @16K y 50,0% en AIME @48K. Las puntuaciones brutas con límites (57,07% y 33,33%) son muy inferiores a las finished only.
- Riesgo de alucinación no cuantificado en la documentación; como todo razonador 3B, las trazas largas y las derivaciones matemáticas pueden degradar la precisión si se truncan.
- Cobertura lingüística limitada a inglés y chino; no hay evaluación en castellano ni en otros idiomas. No se recomienda su uso como asistente en español sin validación previa.
- La model card declara language: en pero los tags del Hub incluyen zh; existe una discrepancia menor que conviene verificar empíricamente.
- Requiere trust_remote_code y custom_code de transformers; hay que auditar el código remoto antes de desplegarlo en producción.
- Licencia Apache-2.0 permite uso comercial, pero no se detallan obligaciones de atribución más allá de las estándar de la licencia.
- La variante publicada en esta consulta es la Preview; el autor remite a shima-ai/Tamaki-3B (BF16) y a variantes FP8/INT4/NVFP4, por lo que se aconseja revisar qué artefacto corresponde a cada repositorio antes de integrarlo.
- Rendimiento medido únicamente en una RTX 5060 Ti de 16 GB; no hay datos de throughput en GPU de centro de datos.

## Enlaces

- Hugging Face: https://huggingface.co/shima-ai/Tamaki-3B-Preview
- Variante BF16: https://huggingface.co/shima-ai/Tamaki-3B
- Variante FP8: https://huggingface.co/shima-ai/Tamaki-3B-FP8
- Variante INT4: https://huggingface.co/shima-ai/Tamaki-3B-INT4
- Variante NVFP4: https://huggingface.co/shima-ai/Tamaki-3B-NVFP4
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Modelo comparable citado en benchmarks: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
