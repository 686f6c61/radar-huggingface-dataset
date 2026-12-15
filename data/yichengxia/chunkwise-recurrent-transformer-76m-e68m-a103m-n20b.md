# YichengXia/Chunkwise-Recurrent-Transformer-76M-E68M-A103M-N20B

## Resumen

Chunkwise-Recurrent-Transformer-76M-E68M-A103M-N20B es un par de checkpoints de investigación (brazo de control y brazo post-loop) para la arquitectura Loom-YAM v3 con K = 2, desarrollados por YichengXia y entrenados desde cero en PyTorch/CUDA nativo con kernels Triton. El objetivo del proyecto es comparar dos estrategias de escritura de la caché KV en un transformer con Multi-Query Attention (MQA): First-Need MQA (escritura temprana) frente a Post-Loop MQA (escritura diferida tras el bucle recurrente por chunks), manteniendo FLOPs y número de parámetros emparejados entre ambos brazos.

El modelo tiene 76,2 M de parámetros únicos entrenables (d_model = 512, d_ff = 1280, 12 capas físicas, vocabulario de salida de 16.384 tokens sin atar), de los cuales 67,8 M deben residir en VRAM y 102,7 M se activan por token al incluir la segunda pasada del bucle sobre los bloques B1..B3. Además, el sistema depende de una tabla de búsqueda externa congelada de tipo Engram/PLE de 20,48 B de parámetros (10,13 GiB en NF4) extraída de Qwen/Qwen4-35B-A3B-FP8.

Su relevancia es experimental: no es un modelo de propósito general, sino un artefacto reproducible para estudiar si diferir la escritura de la caché KV al final del bucle recurrente mejora el modelado de dependencias de largo alcance sin cambiar el coste computacional. Los resultados emparejados muestran una mejora estadísticamente significativa en la ventana global (t ≥ 256) y en el régimen de largo alcance (t ≥ 1024), con un throughput hasta un 4,8 % superior en el brazo post-loop con chunking W = 256.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MQA, bucle recurrente por chunks (Loom-YAM v3, K = 2) y tabla externa Engram/PLE congelada |
| Parametros totales | 76.224.832 (12 capas físicas, d_model = 512, d_ff = 1280, V_out = 16.384 sin atar) |
| Parametros activos | 102.713.608 por token (incluye la segunda pasada K = 2 sobre B1..B3; 94,33 M excluyendo tok_emb) |
| Longitud de contexto | 2.048 tokens (T = 2048 en evaluación; ventana de entrenamiento Sección 6) |
| Tipos de cuantizacion | Pesos del modelo en BF16 (matrices 2D) y FP32 (normas, sesgos, convs, sinks); tabla Engram externa en NF4_g32 + UE5M3 (10,13 GiB) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (mixed precision, ~153 MB por checkpoint) + config.json + tokenizer JSON |

## Arquitectura y entrenamiento

Loom-YAM v3 es un transformer con Multi-Query Attention que aplica un bucle recurrente de K = 2 pasadas sobre un subconjunto de bloques (B1..B3) y procesa la secuencia por chunks. La innovación central evaluada en este repo es el punto de escritura de la caché KV: el brazo `control/` usa First-Need MQA con `kv_write_after_exec_blocks = (0, 1, 2, 3, 6, 6)`, mientras que el brazo `post_loop/` usa Post-Loop MQA con `kv_write_after_exec_blocks = (6, 6, 6, 6, 6, 6)`, es decir, difiere todas las escrituras al final del bucle. Ambos brazos están emparejados en FLOPs y parámetros.

El entrenamiento se realizó desde cero en PyTorch/CUDA nativo con kernels Triton propios, usando 163,84 M de tokens de la Sección 6 por brazo. El optimizador empleado es Muon (según las etiquetas del repo). El modelo incorpora una tabla de búsqueda externa congelada de tipo Engram/PLE de 160.003.584 × 128 entradas (20,48 B de parámetros) extraída de Qwen/Qwen4-35B-A3B-FP8, que no se redistribuye en el repo y debe generarse localmente con el script `scripts/prep_qwen4_donor.py`. El tokenizador es un subconjunto BPE sin pérdida de 16.384 tokens derivado por poda de frecuencia del tokenizador donante de Qwen4.

## Capacidades

- Modelado de lenguaje autorregresivo en inglés con ventana de 2.048 tokens.
- Razonamiento sobre dependencias de largo alcance mediante MQA global y bucle recurrente K = 2.
- Recuperación de información en contexto (passkey retrieval de 5 dígitos a T = 2048, con 84,4 % de precisión exacta en ambos brazos).
- Procesamiento por chunks (W = 256, M = 8) para reducir el working set FP32 en L2 durante el entrenamiento.
- Soporte de cuantización mixta BF16/FP32 en los pesos y NF4 en la tabla Engram externa.
- No dispone de tool calling, function calling, modo de razonamiento extendido, visión, audio ni capacidades de agente; es un checkpoint de investigación para experimentos de arquitectura.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Investigación en arquitecturas recurrentes: comparar First-Need MQA frente a Post-Loop MQA en condiciones emparejadas de FLOPs y parámetros para estudiar el efecto de diferir la escritura de la caché KV en el modelado de largo alcance.
- Reproducción de experimentos de ablación: los dos checkpoints incluidos (`control/` y `post_loop/`) permiten replicar la evaluación emparejada sobre ventanas de validación de la Sección 6 (n = 512, T = 2048) y las sondas passkey (n = 64).
- Desarrollo de kernels Triton: el repo sirve como banco de pruebas para kernels de atención MQA con chunking y para la integración de tablas Engram/PLE en NF4.
- Estudio de eficiencia de memoria en L2: el brazo post-loop con W = 256 reduce el working set FP32 de 1,07 GB a 134 MB, útil para analizar cuellos de botella de memoria en GPUs Blackwell.
- Evaluación de recuperación en contexto: las sondas passkey a T = 2048 permiten medir la degradación de la atención global en función de la distancia t.
- Docencia y formación: ejemplo reproducible de entrenamiento desde cero con tokenizador podado, tabla externa congelada y evaluación estadística emparejada (t-test).

## Benchmarks y rendimiento

Evaluación emparejada sobre n = 512 ventanas de validación de la Sección 6 (1,05 M de tokens, T = 2048) y n = 64 sondas passkey de 5 dígitos en chunk 0:

| Banda / Sonda | `control/` (0,1,2,3,6,6) | `post_loop/` (6,6,6,6,6,6) | Delta emparejado (Post - Ctrl) | t-test emparejado |
|---|---:|---:|---:|---:|
| Local t < 256 (control negativo SWA) | 3,29069 | 3,29201 | +0,00133 ± 0,00177 | t = +0,75, p = 0,454 (nulo) |
| Global 0-2048 | 2,99718 | 2,99585 | -0,00133 ± 0,00068 | t = -1,94, p = 0,053 |
| Global MQA t >= 256 | 2,95525 | 2,95354 | -0,00171 ± 0,00074 | t = -2,31, p = 0,0215 |
| Largo alcance t >= 1024 | 2,92444 | 2,92152 | -0,00293 ± 0,00094 | t = -3,11, p = 0,00196 |
| Passkey T = 2048 (n = 64) | 84,4 % (NLL 0,2274) | 84,4 % (NLL 0,3087) | 0,0 % acc, +0,0813 NLL | Precisión exacta empatada |

Throughput con B = 64 × 2048 = 131K tokens por paso en una RTX PRO 6000 Blackwell:

| Configuracion | Throughput | Tiempo por paso | VRAM |
|---|---:|---:|---:|
| Control nativo full-T (M = 1, sin chunking) | 40.003 tok/s | 3,28 s | 64,6 GB |
| Post-Loop MQA con chunking W = 256 (M = 8) | 42.007-44.276 tok/s | 2,96-3,12 s | 67,6 GB |

El brazo post-loop es hasta un 4,8 % más rápido en批次 grande de entrenamiento gracias a un working set FP32 en L2 8× menor (134 MB frente a 1,07 GB).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del modelo ocupan ~153 MB en safetensors (BF16/FP32 mixto); el requisito dominante es la tabla Engram externa congelada de 10,13 GiB en NF4, que debe generarse localmente.
- VRAM total práctica: ~11-12 GB para cargar el modelo más la tabla Engram en NF4, más overhead de activaciones para T = 2048.
- GPU recomendadas: RTX PRO 6000 Blackwell (usada en las mediciones de throughput, 64,6-67,6 GB con batch de entrenamiento B = 64 × 2048); para inferencia cabe en GPUs consumer de 16 GB o superiores (RTX 4080/4090, RTX 5080/5090) si se dispone de la tabla Engram en NF4.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB o más, siempre que la tabla Engram se cargue en NF4.
- Opciones de despliegue: carga directa en PyTorch con safetensors y los módulos `yam_v3_cuda.model` del repositorio de GitHub; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 40.003-44.276 tok/s en entrenamiento con B = 64 × 2048 en RTX PRO 6000 Blackwell; no se han publicado cifras de latencia de inferencia.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información disponible. Los únicos puntos de referencia son los dos brazos internos del propio proyecto (`control/` y `post_loop/`), emparejados en FLOPs y parámetros, y la tabla Engram externa derivada de Qwen/Qwen4-35B-A3B-FP8, que no es un modelo comparable sino un donante de pesos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Chunkwise-Recurrent-Transformer-76M (control) | 76,2 M (102,7 M activos) | 2.048 | Apache-2.0 | Hugging Face |
| Chunkwise-Recurrent-Transformer-76M (post-loop) | 76,2 M (102,7 M activos) | 2.048 | Apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de investigación: no está destinado a producción ni a uso general; su propósito es la ablación arquitectónica entre First-Need MQA y Post-Loop MQA.
- Ventana de contexto limitada a 2.048 tokens; no se ha validado más allá de T = 2048.
- Solo inglés; no hay soporte multilingüe.
- Dependencia crítica de una tabla Engram externa de 10,13 GiB en NF4 extraída de Qwen/Qwen4-35B-A3B-FP8, que no se redistribuye en el repo y debe generarse localmente; sin ella el modelo no es funcional.
- Riesgo de alucinación no evaluado; no se han publicado métricas de fidelidad factual ni de seguridad.
- Sesgos conocidos: no disponibles; el entrenamiento se realizó sobre un dataset no descrito en detalle (Sección 6, 163,84 M de tokens por brazo).
- La mejora del brazo post-loop en la banda global 0-2048 es marginal (p = 0,053), aunque significativa en t >= 256 (p = 0,0215) y t >= 1024 (p = 0,00196); la precisión passkey es idéntica (84,4 %) pero con peor NLL en post-loop (0,3087 frente a 0,2274).
- Licencia Apache-2.0 permite uso comercial, pero la tabla Engram derivada de Qwen4 puede estar sujeta a las condiciones de la licencia del modelo donante; verificar antes de uso comercial.
- Sin soporte documentado para motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI); la carga requiere los módulos CUDA/Triton del repositorio de GitHub.
- El throughput medido corresponde a entrenamiento con batch grande en Blackwell; no hay datos de latencia de inferencia en GPUs consumer.

## Enlaces

- Hugging Face: https://huggingface.co/YichengXia/Chunkwise-Recurrent-Transformer-76M-E68M-A103M-N20B
- Repositorio de código y kernels Triton: https://github.com/xiayicheng3-code/Chunkwise_Recurrent_Transformer
- Proyecto hermano Yet_Another_Model: https://github.com/xiayicheng3-code/Yet_Another_Model
- Proyecto hermano LoomPythia-2.8B-Splice: https://huggingface.co/YichengXia/LoomPythia-2.8B-Splice
- Modelo donante de la tabla Engram: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
