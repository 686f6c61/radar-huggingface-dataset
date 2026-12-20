# thestashthai/Ling-3.0-tiny-NVFP4-Basalt

## Resumen

Ling-3.0-tiny-NVFP4-Basalt es un pack de cuantización en un único fichero (`.basalt` v2) del modelo `inclusionAI/Ling-3.0-tiny`, publicado por el usuario `thestashthai`. No es un modelo entrenado desde cero, sino una conversión de precisión mixta pensada para el runtime de inferencia Basalt sobre GPU NVIDIA SM120 (Blackwell): los expertos enrutados del MoE se almacenan en NVFP4 nativo y las capas densas, KDA, expertos compartidos y `lm_head` en FP8 E4M3FN con escala por fila.

El modelo base es un transformer híbrido (`bailing_hybrid`) de 7,9B parámetros totales y 1,3B activos por token, con 24 capas (18 de atención lineal KDA y 6 de MLA con compuerta), 128 expertos enrutados top-8 más un experto compartido por capa, vocabulario de 157.184 tokens y 131.072 tokens de contexto máximo. La relevancia de este pack radica en que reduce el checkpoint a 4,82 GiB por variante y ofrece dos ficheros: uno con cuantización post-entrenamiento pura ("stock") y otro con un adaptador LoRA de curación QAT entrenado con 2M de tokens ("healed") que mejora la fidelidad frente al BF16 original.

La licencia es MIT, lo que facilita el uso comercial, aunque el despliegue está restringido al runtime Basalt y a GPUs Blackwell SM120.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido `bailing_hybrid`: 18 capas KDA (atención lineal) + 6 capas Gated MLA; MoE con 128 expertos enrutados top-8 y 1 experto compartido |
| Parametros totales | 7,9B |
| Parametros activos | 1,3B por token |
| Longitud de contexto | 131.072 tokens (`rope_theta=6.000.000,0`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, E2M1 con escalas de bloque UE4M3 de 16 elementos), FP8 E4M3FN con escala por fila (capas densas, KDA, expertos compartidos, `lm_head`), BF16 (embeddings y proyecciones de atención), FP32 (normas, router, escalas) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.basalt` v2 (fichero único standalone de 5.177.932.429 / 5.177.932.431 bytes, 4,82 GiB) |

## Arquitectura y entrenamiento

El modelo base `inclusionAI/Ling-3.0-tiny` combina 24 capas con `layer_group_size=4` y `first_k_dense_replace=1`. La capa 0 es un MLP SwiGLU denso (`intermediate_size=4608`); las capas 1 a 23 son MoE con 128 expertos enrutados (`top-8`, `noaux_tc`, `n_group=8`, `topk_group=4`, `routed_scaling_factor=2.5`, `moe_intermediate_size=512`) más un experto compartido de dimensión 512. Las capas KDA (0, 1, 2, 4, 5, 6...) implementan atención lineal; las capas MLA con compuerta son las 3, 7, 11, 15, 19 y 23, con `n_head=16`, `q_lora_rank=256`, `kv_lora_rank=512`, `qk_nope_head_dim=128`, `qk_rope_head_dim=64` y `v_head_dim=128`. `rms_norm_eps=1e-6`.

La cuantización distribuye la precisión en tres niveles: 2.944 blobs NVFP4 para los expertos enrutados (8.832 matrices, 3.907.041.280 bytes), 181 matrices FP8 E4M3FN con escala por fila (`amax / 448,0`, recortada a [-448,0, 448,0]) y 55 tensores en BF16 para embeddings y proyecciones de atención. La variante "healed" añade un adaptador de curación QAT de 15.579.136 parámetros (244 tensores FP32 fusionados a escala 1,0 antes del redondeo): LoRA de rango 64 en proyecciones MLA (6 capas), LoRA de rango 64 en expertos compartidos (23 capas, `down_lr_mult=4.0`) y delta de bajo rango 16 en los gates del router (23 capas). El entrenamiento usó 2.005.895 tokens en 360 pasos (`accum=2`, `pack_len=4096`, 15.143 ejemplos), con `lr=2e-4`, warmup del 5 %, objetivo mixto CE (`ce_w=1.0`) + destilación desde `Ling-3.0-flash` (`kd_w=1.0`) + anclaje KL en BF16 (`anchor_w=0.1` cada 5 pasos). El coste fue de 2.894 tok/s de media y 7,96 GB de VRAM pico en una RTX 5070. No se dispone de datos sobre el entrenamiento original del modelo base (composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en modo estándar y con etiquetas think (`thinking off`/`on` evaluados por separado en la model card).
- Programación y matemáticas: la evaluación held-out cubre grupos `code`, `math` y `prose`.
- Soporte de tool calling / function calling: el grupo `tools` aparece en la evaluación de deriva KLD.
- Capacidades de agente multi-paso: no documentadas explícitamente, aunque el contexto de 131.072 tokens y el soporte de herramientas lo permiten.
- Capacidades multilingües: no disponibles; el tokenizador BPE de 157.184 tokens incluye un pre-tokenizador regex de Ling, pero no se detallan idiomas.
- Capacidades especiales: modo de pensamiento (etiquetas think), atención lineal KDA para eficiencia en contextos largos, MoE con 128 expertos.

## Casos de uso

- Despliegue de bajo coste en GPU Blackwell: el pack de 4,82 GiB permite servir un MoE de 7,9B con solo 1,3B activos por token en GPUs SM120 con VRAM moderada, reduciendo el ancho de banda de memoria frente a un checkpoint BF16.
- Generación de código asistida: la evaluación held-out `code-off`/`code-on` (NLL 0,2112–0,2621 en la variante healed a 250K) indica buen comportamiento en código; el modelo puede integrarse en editores o pipelines de revisión con contexto largo.
- Atención al cliente multi-turno: con 131.072 tokens de contexto y atención lineal KDA en 18 de las 24 capas, el coste de memoria crece de forma más contenida en conversaciones largas.
- Procesamiento de documentos extensos: resumen y extracción sobre ficheros de decenas de miles de tokens aprovechando la ventana de 131K y el vocabulario de 157.184 tokens.
- Evaluación comparativa de cuantización: las dos variantes (stock y healed) permiten medir el impacto de la curación QAT con métricas publicadas (KLD 0,07275 stock frente a 0,08813 healed frente al BF16, y NLL 0,4155 → 0,3875 en held-out).
- Investigación sobre MoE y atención híbrida: el modelo expone 128 expertos top-8 con `noaux_tc` y escalado 2,5, útil para estudiar enrutamiento y eficiencia de expertos.
- Razonamiento con modo think: la evaluación separa `math-off`/`math-on` y `prose-off`/`prose-on`, lo que permite activar el modo de pensamiento solo en consultas que lo requieran.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card solo reporta métricas internas de fidelidad de cuantización:

| Metrica | Stock sin curar | Healed @ 250K | Healed @ 1M | Healed final (2M) |
|---|---:|---:|---:|---:|
| KLD medio vs BF16 (`anchor-drift.pt`) | 0,07275 | 0,09448 | 0,09260 | 0,08813 |
| KLD `code` | 0,04333 | 0,05718 | 0,06065 | 0,05898 |
| KLD `tools` | 0,11096 | 0,12347 | 0,12426 | 0,11342 |
| KLD `wiki` | 0,06396 | 0,10280 | 0,09291 | 0,09199 |
| Held-out NLL (240 items) | 0,4155 | 0,3955 | 0,3897 | 0,3875 |
| Held-out KL | 0,3071 | 0,2808 | 0,2751 | 0,2725 |
| Held-out Top-1 | 86,93 % | 87,20 % | no disponible | 87,44 % |

NLL por grupo en held-out (stock → healed final): `code-off` 0,2269 → 0,2112; `code-on` 0,2722 → 0,2621; `math-off` 0,1988 → 0,1798; `math-on` 0,2351 → 0,2194; `prose-off` 1,0102 → 0,9818; `prose-on` 0,7637 → 0,7228. La variante healed mejora NLL, KL y Top-1 frente al stock, pero empeora la deriva KLD media frente al BF16 (0,08813 frente a 0,07275).

## Requisitos de hardware

- VRAM de inferencia: el fichero pesa 4,82 GiB; con overhead de activaciones y KV cache se estima un consumo superior a 6 GB, pero no hay cifra oficial de inferencia publicada.
- GPU recomendadas: NVIDIA SM120 (Blackwell), requisito explícito del runtime Basalt y del formato NVFP4. No se documenta compatibilidad con Ampere, Ada ni Hopper.
- GPU de consumo: el entrenamiento de curación se realizó en una RTX 5070 con 7,96 GB de VRAM pico, lo que sugiere que la inferencia cabe en GPUs Blackwell de gama media; no hay datos de otras series.
- Opciones de despliegue: runtime Basalt (librería `basalt`). No se mencionan vLLM, llama.cpp, Ollama ni TGI; el formato `.basalt` v2 es propietario del runtime.
- Latencia y throughput: no disponibles para inferencia. Solo se reporta 2.894 tok/s de media durante el entrenamiento en RTX 5070.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-NVFP4-Basalt (este) | 7,9B totales / 1,3B activos | 131.072 | NVFP4 + FP8 + BF16 en `.basalt` v2 | MIT | Hugging Face, runtime Basalt |
| inclusionAI/Ling-3.0-tiny (base) | 7,9B totales / 1,3B activos | 131.072 | BF16 (checkpoint HF) | no disponible en la información | Hugging Face |
| Ling-3.0-flash | no disponible | no disponible | no disponible | no disponible | usado como profesor de destilación |

No se dispone de datos suficientes para comparar rendimiento con modelos alternativos de la misma categoría (MoE de ~8B con atención híbrida).

## Limitaciones y advertencias

- Restricción de hardware: el formato NVFP4 y el runtime Basalt exigen GPU NVIDIA SM120 (Blackwell); no es portable a otras arquitecturas sin reconvertir.
- Dependencia de runtime propietario: el fichero `.basalt` v2 no es un formato estándar (safetensors, GGUF); requiere la librería Basalt.
- La variante healed empeora la deriva KLD frente al BF16 stock (0,08813 frente a 0,07275), aunque mejore NLL y Top-1 en held-out; hay que elegir según la métrica objetivo.
- Idiomas soportados no documentados: no se puede asumir cobertura multilingüe más allá de lo que el modelo base ofrezca.
- Riesgo de alucinación no evaluado: las métricas publicadas son de fidelidad de cuantización, no de calidad factual.
- El repositorio tiene 0 descargas y 0 likes y fue creado el 2026-12-20; es una publicación muy reciente sin validación comunitaria.
- La licencia MIT se declara en el pack, pero la licencia del modelo base `inclusionAI/Ling-3.0-tiny` no aparece en la información disponible; conviene verificarla antes de uso comercial.
- El modelo base no documenta composición de datos ni proceso de alineación (RLHF/DPO), por lo que no se pueden evaluar sesgos conocidos.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/thestashthai/Ling-3.0-tiny-NVFP4-Basalt
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
