# Theunixroot/Qwen3-0.6B-Base-PowerRetention-Hybrid-3to1

## Resumen

`Qwen3-0.6B-Base-PowerRetention-Hybrid-3to1` es un artefacto de investigación publicado por Theunixroot que toma el modelo base `Qwen/Qwen3-0.6B-Base` (596 millones de parámetros) y sustituye 21 de sus 28 capas de atención softmax por mezcladores de estado fijo basados en Power Retention. Las 7 capas restantes (índices 3, 7, 11, 15, 19, 23 y 27) conservan atención softmax con caché KV, lo que da lugar a una arquitectura híbrida en proporción 3:1 entre mezcladores lineales y atención cuadrática.

Forma parte de una comparativa controlada de cuatro variantes (dos 100 % Power Retention, dos 100 % Gated DeltaNet y sus respectivos híbridos 3:1) entrenadas todas con el mismo presupuesto de 40 millones de tokens sobre longcrawl64. El objetivo es medir cómo se degrada la recuperación de información en contexto largo al reemplazar atención por estado fijo, y cuánto se recupera al mantener una fracción de capas softmax.

El autor lo declara explícitamente como un artefacto de reproducibilidad, no como un modelo utilizable para chat o razonamiento: rinde claramente peor que el base en tareas cortas y en matemáticas, aunque mejora la memoria de inferencia a 128K (4349 MiB de caché frente a 14340 MiB del original) y mantiene un throughput casi constante entre 32K y 128K (32,6 y 32,9 tok/s en H100).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 21 capas Power Retention (estado fijo) + 7 capas softmax con KV cache (capas 3, 7, 11, 15, 19, 23, 27); MLPs, embeddings y norms originales de Qwen3-0.6B-Base |
| Parametros totales | 596.222.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Entrenado con ventanas de 8K-16K; evaluado hasta 32K; soporta 64K-128K en inferencia con degradación de recuperación |
| Tipos de cuantizacion | no disponible de forma oficial; el autor reporta mediciones con INT4 g128 + INT8 en GTX 1050 de 2 GB |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,2 GB), requiere `trust_remote_code=True` |
| Modelo base | Qwen/Qwen3-0.6B-Base (finetune) |
| Pesos nuevos | `g_proj` en las capas convertidas; las proyecciones de atención se reutilizan |

## Arquitectura y entrenamiento

La arquitectura parte de Qwen3-0.6B-Base y reemplaza la atención softmax por Power Retention en 21 de las 28 capas. Power Retention es un mecanismo de retención con decaimiento que mantiene un estado de tamaño fijo en lugar de una caché KV que crece con la secuencia, lo que da complejidad subcuadrática. Al conservar 7 capas softmax se mantiene una caché KV equivalente a una cuarta parte de la del modelo original, lo que permite recuperación real de información en el contexto (a diferencia de las variantes 100 % estado fijo, que solo aciertan en profundidad 1.0 por recencia).

El protocolo de entrenamiento es idéntico para las cuatro variantes: destilación capa por capa de cada mezclador contra la atención original sobre WikiText-2 con secuencias de 128 tokens, seguida de una fase llamada Metamorphosis con divergencia KL hacia el modelo base congelado (profesor) más entropía cruzada, en bloques de 1024 tokens. Se ejecutaron 1221 pasos × 32768 tokens = 40.009.728 tokens de longcrawl64 (shards 0-7), semilla 0, learning rate 3e-4 con decaimiento coseno (mínimo 0,1, warmup 50); los pasos 977-1221 se hicieron a contexto de 16K. El entrenamiento consumió 1,93 horas de GPU en una NVIDIA H100 PCIe de 80 GB (Scaleway), 116 minutos en total.

## Capacidades

- Generación de texto autoregresiva en inglés (pipeline `text-generation`), aunque el autor advierte que no es un modelo usable de chat.
- Recuperación de información en contexto largo parcial: 42 % de acierto medio en passkey y 67 % en NIAH sobre 2K-32K; 50 % / 78 % en profundidades 0,25-0,75.
- Razonamiento matemático muy limitado: 0 % estricto y 2 % flexible en GSM8K (primeros 100 problemas).
- Comprensión de sentido común degradada: HellaSwag 35 %, ARC-Easy 44 %, PIQA 60 % (frente a 54 %, 66 % y 70 % del base).
- No soporta tool calling ni function calling de forma documentada.
- No soporta modo de razonamiento ni etiquetas think: es un modelo base, no instruct.
- Capacidades multilingües: no disponibles (el entrenamiento se hizo sobre longcrawl64, en inglés).
- Capacidad especial: decodificación con estado fijo en 21 capas, que reduce la memoria de caché a 128K de 14340 MiB a 4349 MiB.

## Casos de uso

- Reproducción de experimentos de atención lineal: el modelo existe para validar la comparativa controlada entre Power Retention, Gated DeltaNet y sus híbridos 3:1 bajo el mismo presupuesto de 40 M tokens; se usaría junto al JSON de métricas en `metrics/fase1_comparativa.json`.
- Investigación sobre compromiso memoria-recuperación: permite medir cuántas capas softmax hacen falta para recuperar needles en el centro del contexto (las 100 % estado fijo dan 0 % en profundidades 0,25-0,75; este híbrido da 50 % / 78 %).
- Estudio de escalado de contexto en hardware limitado: con INT4 g128 + INT8 cabe en una GTX 1050 de 2 GB hasta 4K de contexto (1377 MiB de pico) y decodifica a 1,83 tok/s, útil para caracterizar el límite de memoria de arquitecturas híbridas.
- Benchmarking de kernels de atención lineal: sirve como banco de pruebas para implementaciones de Power Retention (el autor dejó fuera optimizaciones como φ(Q)·S en Tensor Cores o CUDA Graphs para mantener la comparabilidad).
- Análisis de degradación por ventana corta: los modelos convertidos rinden mal en los primeros ~64 tokens (PPL 197 en tokens 0-64 frente a 22,5 en tokens 512-1024 sobre WikiText-2), lo que lo hace útil para estudiar el efecto de prompts cortos en mezcladores de estado fijo.
- Docencia y divulgación sobre arquitecturas subcuadráticas: un modelo de 0,6 B con código de modelado incluido en el repo y licencia Apache 2.0 facilita explicar en clase la diferencia entre caché KV y estado recurrente.

## Benchmarks y rendimiento

| Metrica | Qwen3-0.6B-Base | pr_100 | gdn_100 | pr_hybrid_3_1 | gdn_hybrid_3_1 |
|---|---:|---:|---:|---:|---:|
| PPL held-out durante entrenamiento (inicial -> final) | n/a | 920 -> 17,2 | 108 -> 24,1 | 40 -> 12,5 | 89 -> 12,8 |
| PPL eval a 1K / 8K / 32K (sin caché) | 17,0 / 12,0 / 11,4 | 30,8 / 25,3 / 27,5 | 34,7 / 29,3 / 32,5 | 27,1 / 19,5 / 20,0 | 27,1 / 19,8 / 19,8 |
| Passkey / NIAH, media 2K-32K | 100 % / 100 % | 20 % / 12 % | 2 % / 0 % | 42 % / 67 % | 93 % / 90 % |
| Passkey / NIAH en profundidades 0,25-0,75 | 100 % / 100 % | 0 % / 0 % | 0 % / 0 % | 50 % / 78 % | 89 % / 94 % |
| Passkey / NIAH en profundidad 1,0 | 100 % / 100 % | 100 % / 58 % | 8 % / 0 % | 58 % / 100 % | 100 % / 100 % |
| HellaSwag acc_norm / ARC-Easy acc / PIQA acc_norm | 54 % / 66 % / 70 % | 34 % / 47 % / 62 % | 33 % / 48 % / 61 % | 35 % / 44 % / 60 % | 35 % / 48 % / 61 % |
| GSM8K (primeros 100), estricto / flexible | 52 % / 52 % | 0 % / 1 % | 0 % / 3 % | 0 % / 2 % | 0 % / 0 % |
| Decodificación H100 a 32K / 128K (tok/s) | 56,2 / 31,6 | 31,0 / 30,8 | 39,6 / 39,6 | 32,6 / 32,9 | 42,4 / 41,4 |
| Caché H100 a 128K | 14340 MiB | 1019 MiB | 14 MiB | 4349 MiB | 3595 MiB |
| Memoria pico H100 a 128K (prefill en una llamada) | 18899 MiB | 5579 MiB | 13072 MiB | 8909 MiB | 16137 MiB |
| GTX 1050 2 GB (INT4 g128 + INT8): contexto máximo / pico | OOM por encima de 4K (923 MiB a 4K) | 64K / 1551 MiB | 64K / 489 MiB | OOM por encima de 4K (1377 MiB a 4K) | OOM por encima de 16K (1003 MiB a 16K) |
| GTX 1050 2 GB decodificación a contexto máximo (tok/s) | 0,83 | 3,04 | 3,15 | 1,83 | 0,84 |

Notas de medición: needles de 5 profundidades × 3 claves a 2K, 8K, 16K y 32K (semilla 7 para passkey, 11 para NIAH). La PPL de entrenamiento y la PPL de evaluación por longitud usan textos y longitudes distintos y no son comparables entre sí. En los primeros 1024 tokens de WikiText-2, `pr_hybrid_3_1` obtiene PPL 197 en los tokens 0-64 y 22,5 en los tokens 512-1024 (`metrics/short_context_check.json`, CPU).

## Requisitos de hardware

- VRAM para inferencia en BF16/FP16: el repo pesa 1,2 GB, por lo que el modelo completo ocupa en torno a 1,2-1,5 GB de pesos más la caché KV de 7 capas; a 128K en H100 la caché medida es de 4349 MiB y el pico de prefill en una sola llamada es de 8909 MiB.
- GPU recomendadas: NVIDIA H100 PCIe 80 GB (entorno de referencia del autor), A100 y GPUs de datacenter equivalentes para contexto largo; en consumer, RTX 4090 o RTX 3090 manejan sin problema el modelo con cuantización.
- Cabe en consumer GPU: sí. En GTX 1050 de 2 GB con INT4 g128 + INT8 funciona hasta 4K de contexto con 1377 MiB de pico (por encima de 4K hay OOM). Las variantes 100 % estado fijo llegan a 64K en esa misma GPU.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` es el único backend documentado; requiere un fork parcheado de `m-a-n-i-f-e-s-t/retention` (los parches están en `retention_fork/` del repo). No hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: en H100, 32,6 tok/s a 32K y 32,9 tok/s a 128K (prácticamente constante gracias al estado fijo); en GTX 1050 a contexto máximo, 1,83 tok/s. El modelo base rinde 56,2 / 31,6 tok/s en las mismas condiciones, así que este híbrido es más lento a 32K pero mucho más estable al crecer el contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Passkey / NIAH (2K-32K) | PPL eval 32K | Caché H100 128K | Licencia |
|---|---:|---|---|---:|---:|---|
| Qwen3-0.6B-Base (original) | 596 M | 32K+ | 100 % / 100 % | 11,4 | 14340 MiB | Apache 2.0 |
| pr_100 (100 % Power Retention) | 596 M | 64K en 2 GB | 20 % / 12 % | 27,5 | 1019 MiB | Apache 2.0 |
| gdn_100 (100 % Gated DeltaNet) | 596 M | 64K en 2 GB | 2 % / 0 % | 32,5 | 14 MiB | Apache 2.0 |
| pr_hybrid_3_1 (este modelo) | 596 M | 32K evaluado, 4K en 2 GB | 42 % / 67 % | 20,0 | 4349 MiB | Apache 2.0 |
| gdn_hybrid_3_1 | 596 M | 32K evaluado, 16K en 2 GB | 93 % / 90 % | 19,8 | 3595 MiB | Apache 2.0 |

Frente a los 100 % estado fijo, este híbrido recupera parcialmente la capacidad de recuperación en el centro del contexto (0 % a 50 % / 78 %) a cambio de 4,3 GB de caché a 128K. Frente a su hermano `gdn_hybrid_3_1`, pierde claramente en recuperación (42 % / 67 % frente a 93 % / 90 %) y en throughput en H100 (32,6 frente a 42,4 tok/s), aunque gana en PPL de entrenamiento (12,5 frente a 12,8).

## Limitaciones y advertencias

- El propio autor lo declara un artefacto de investigación y no un modelo usable de chat o razonamiento; no debe desplegarse en producción como sustituto de Qwen3-0.6B-Base.
- Alucinación y degeneración con prompts cortos: en los primeros ~64 tokens la PPL es de 197 frente a 22,5 en los tokens 512-1024; un prompt de 5 tokens puede producir texto degenerado. Hay que darle contexto de 8K-16K.
- Recuperación incompleta: nunca acierta en profundidad 0 (inicio del contexto) y a 32K solo acierta en profundidad 1,0; la media en profundidades 0,25-0,75 es del 50 % en passkey y 78 % en NIAH.
- Razonamiento matemático nulo: 0 % estricto y 2 % flexible en GSM8K (primeros 100 problemas), frente al 52 % del base.
- Tareas cortas degradadas entre 8 y 22 puntos en HellaSwag, ARC-Easy y PIQA respecto al base.
- Sesgos conocidos: no disponibles; el modelo no se ha evaluado en sesgos ni en idiomas distintos del inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-0.6B-Base y el fork de retention deben cumplir sus propias licencias.
- Caveats de producción: requiere `trust_remote_code=True` y un fork parcheado de `m-a-n-i-f-e-s-t/retention`; no hay soporte en vLLM, llama.cpp ni Ollama; las métricas provienen de una sola semilla, 40 M tokens, 0,6 B de parámetros, 8 secuencias held-out y 3 needles por celda.
- La columna del modelo base no es un control reentrenado con los mismos 40 M tokens, por lo que la comparación con el original no aísla el efecto del presupuesto de entrenamiento.
- Las optimizaciones de kernel conocidas (φ(Q)·S en Tensor Cores, BF16, GQA nativo, chunked prefill, CUDA Graphs) se dejaron fuera deliberadamente, de modo que el throughput reportado no representa el máximo alcanzable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-PowerRetention-Hybrid-3to1
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Variante 100 % Power Retention: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-PowerRetention-100
- Variante 100 % Gated DeltaNet: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-100
- Variante híbrida Gated DeltaNet 3:1: https://huggingface.co/Theunixroot/Qwen3-0.6B-Base-GatedDeltaNet-Hybrid-3to1
- Fork de retention necesario para ejecutar el modelo: https://github.com/m-a-n-i-f-e-s-t/retention (los parches están en `retention_fork/` del repo del modelo)
