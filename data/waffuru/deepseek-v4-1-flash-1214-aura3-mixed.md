# Waffuru/DeepSeek-V4.1-Flash-1214-AURA3-Mixed

## Resumen

DeepSeek-V4.1-Flash-1214-AURA3-Mixed es una cuantización de precisión mixta (formato `aura3-mixed`, con niveles G6 y G7) del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214` de DeepSeek-AI, publicada por el usuario Waffuru mediante su herramienta `wbutter`. El objetivo de esta versión es reducir el peso del modelo de 510,29 GB a 252,11 GB (2,61 bits por peso efectivos) manteniendo en mayor precisión las capas más sensibles, de modo que el modelo pueda ejecutarse en estaciones con memoria unificada de 64 GB o superior mediante streaming desde SSD.

El modelo base es un transformer de arquitectura MoE (Mixture of Experts) con atención MLA dispersa, matrices de hiperconexión (mHC), expertos compartidos y tablas de búsqueda Engram. La versión cuantizada conserva en BF16/F32 las embeddings, el LM head, las normas RMS, los routers y las matrices de hiperconexión, mientras que los 15.360 expertos enrutados y las tablas Engram se almacenan en G6 (2,25 bpw) o G7 (3,25 bpw) según su sensibilidad.

Su relevancia radica en que demuestra que un modelo MoE de gran tamaño puede ejecutarse en hardware de consumo (Apple Silicon de 64 GB) con velocidades de 2,3 a 2,8 tokens por segundo, algo inviable con el checkpoint original en FP8/MXFP4. La licencia MIT del modelo base se mantiene en esta derivada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención MLA dispersa, mHC, shared experts y tablas Engram |
| Parametros totales | no disponible (el recuento no está verificado; no se infiere del tamaño de pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada (los ejemplos de ejecución usan `--max-context 16384`) |
| Tipos de cuantizacion | AURA v3 mixta: G6 (2,25 bpw) y G7 (3,25 bpw); embeddings, LM head, normas RMS, routers y mHC en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards), librería `wbutter`; empaquetado opcional `experts.mpack` |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE con atención MLA (Multi-head Latent Attention) dispersa, que comprime el KV cache, junto con matrices de hiperconexión (mHC), expertos compartidos (`shared_experts`) y tablas de búsqueda Engram en las capas 1 y 14. La cuantización AURA v3 distribuye la precisión de forma no uniforme: las capas de expertos enrutados exteriores (capas 0, 1, 38 y 39), los expertos `mtp.{0..2}`, el tronco denso de atención, los `shared_experts`, `engram.wkv` y ambas tablas Engram se mantienen en G7 (3,25 bpw); las capas de expertos intermedias (2 a 37) usan G6 (2,25 bpw). En total se cuantizan 40.630 tensores (36.864 en G6 y 3.766 en G7) y se preservan 756 tensores en BF16/F32.

La cuantización incluye un `routing_profile.json` de 8,8 MB precalculado para prefetch de expertos mediante cadenas de Markov y calentamiento del conjunto caliente. El SNR medio de reconstrucción es de 8,11 dB. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base. La torre de visión y el aligner se preservan en BF16/F32 (0,97 GB) y se omiten en ejecución solo de texto.

## Capacidades

- Generación de texto conversacional y modo chat (`--mode chat`).
- Razonamiento y matemáticas básicas: los ejemplos de benchmark incluyen cálculo aritmético con pasos (17 × 23).
- Generación de código: el benchmark incluye la escritura de una función Python para comprobar si un árbol binario está balanceado.
- Capacidad multimodal potencial: la torre de visión y el aligner están preservados en el checkpoint, aunque no se documenta su uso en la model card.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.
- Ejecución con streaming de expertos y tablas Engram desde SSD, con prefetch configurable (`BUTTER_MOE_PREFETCH`, `BUTTER_ENGRAM_PREFETCH`).
- Ejecución distribuida con tensor parallelism (`--tp 2`) en clústeres de dos nodos.

## Casos de uso

- Inferencia local en Apple Silicon de 64 GB: el modelo puede ejecutarse en un M1/M2/M3/M4 Max manteniendo el tronco residente (5,64 GiB) y una caché de expertos de 32 GiB en memoria unificada, con streaming de expertos fríos y tablas Engram desde NVMe. Es adecuado porque el checkpoint cuantizado cabe en 47-48 GB de huella pico medida.
- Servicio de chat de larga duración en estaciones de trabajo: con `--max-context 16384` y caché de expertos de 175 GB en un Ultra de 256 GB, el modelo mantiene todos los expertos residentes y solo transmite las tablas Engram desde SSD (aproximadamente 4,3 ms por token de latencia adicional).
- Generación de código asistida en entornos sin GPU dedicada: el benchmark demuestra generación de funciones Python a 2,31 tok/s en M1 Max, suficiente para asistencia interactiva no crítica.
- Procesamiento por lotes en clústeres de dos DGX Spark (2 × 128 GB): el tensor parallelism con `--tp 2` reparte expertos y shards Engram entre nodos, útil para experimentación con modelos MoE grandes en infraestructura de memoria unificada.
- Investigación sobre cuantización mixta de MoE: el `routing_profile.json` y la separación G6/G7 por capas permiten estudiar el impacto de la precisión en capas sensibles frente a intermedias.
- Evaluación de estrategias de streaming desde SSD: el modelo sirve como banco de pruebas para medir latencia de prefetch de expertos y tablas de búsqueda en distintos tamaños de caché (16, 24, 32 o 175 GB).

## Benchmarks y rendimiento

Resultados medidos por el autor en Apple M1 Max con 64 GB de memoria unificada (`wbutter generate --mode chat --greedy --max-tokens 64 --max-context 512`, streaming de expertos y Engram desde SSD):

| Prompt | Baseline (`f32`) | Optimizado (`f16` + residual F32) | Huella pico (baseline → optimizado) |
|---|---|---|---|
| "Explain what a hash table is in two sentences." | 0,77 tok/s (83,45 s) | 2,47 tok/s (25,87 s, 3,22×) | 65,05 GB → 47,77 GB |
| "Write a Python function to check if a binary tree is balanced." | 0,69 tok/s (92,41 s) | 2,31 tok/s (27,71 s, 3,34×) | 64,04 GB → 46,97 GB |
| "What is 17 * 23? Show your steps briefly." | 1,17 tok/s (33,45 s) | 2,84 tok/s (17,59 s, 2,44×) | 64,51 GB → 46,59 GB |

No se registraron swaps en ninguna ejecución. El tiempo de carga en frío a caliente fue de 7,8 s a 14,3 s, incluyendo el precalentamiento del 50 % superior del conjunto caliente de expertos MoE en GPU. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: tronco residente de 5,64 GiB; expertos enrutados de 165,20 GB; tablas Engram de 79,87 GB; torre de visión de 0,97 GB. Total del checkpoint: 252,11 GB.
- Apple Silicon de 64 GB (M1/M2/M3/M4 Max): ejecución viable con streaming desde SSD y caché de expertos de 16-32 GiB; huella pico medida de 46,6-47,8 GB.
- Apple Silicon Ultra de 256 GB (M3/M5 Ultra): todos los expertos residentes (aproximadamente 171 GB con tronco) y Engram en streaming; con 512 GB se pueden mantener también las tablas Engram residentes (`BUTTER_ENGRAM_RESIDENT=1`).
- Clúster de dos NVIDIA DGX Spark (2 × 128 GB): tensor parallelism con `--tp 2` y `BUTTER_MOE_CACHE_GB=96`.
- GPU de consumo (RTX 4090, etc.): no disponible; el modelo no cabe en VRAM de 24 GB y requiere streaming desde SSD o memoria del sistema.
- Opciones de despliegue: únicamente la librería `wbutter` documentada por el autor; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,31-2,84 tok/s en M1 Max de 64 GB con streaming; coste de streaming de Engram de aproximadamente 4,3 ms/token en Ultra de 256 GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-AURA3-Mixed | no disponible (MoE, 15.360 expertos enrutados) | no disponible (ejemplos a 16K) | 2,31-2,84 tok/s en M1 Max 64 GB | MIT | Hugging Face, 77 descargas |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (original) | no disponible | no disponible | no disponible | MIT | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | MIT | no disponible |

No se dispone de datos de modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros no está verificado y no debe inferirse del tamaño de pesos.
- El SNR medio de reconstrucción es de 8,11 dB, lo que indica pérdida de fidelidad respecto al modelo original; no se documenta el impacto en calidad de generación.
- El rendimiento medido (2-3 tok/s) es bajo para aplicaciones interactivas en tiempo real; es adecuado para uso experimental o por lotes.
- La ejecución requiere streaming desde SSD con alineación de página (16 KiB en Apple Silicon, 4 KiB en x86_64/Linux) y empaquetado previo con `wbutter pack-moe`.
- La torre de visión está preservada pero no se documenta su uso ni su calidad.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgo de alucinación más allá de lo inherente al modelo base.
- La licencia MIT del modelo base se mantiene, pero el software `wbutter` tiene su propia licencia no especificada en la información disponible.
- El checkpoint se actualizó el 15 de diciembre de 2026 y tiene solo 77 descargas y 0 likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Waffuru/DeepSeek-V4.1-Flash-1214-AURA3-Mixed
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Licencia MIT: https://huggingface.co/Waffuru/DeepSeek-V4.1-Flash-1214-AURA3-Mixed/blob/main/LICENSE
