# ScAGI/AGILLM-3-v21-700M-Dory4B-BF16-Looped-Reasoner

## Resumen

AGILLM-3-v21-700M-Dory4B-BF16-Looped-Reasoner es un modelo de lenguaje de 702 millones de parámetros publicado por ScAGI, orientado a generación de texto y razonamiento en inglés. Deriva de forma directa del checkpoint base `ScAGI/AGILLM-3-v21-700M-Reasoning-v3`, sobre el que se aplica un retrofit de arquitectura de transformador recurrente con bucle estilo Dory y una destilación de conocimiento supervisada por el modelo profesor Dory 2.0 4B en BF16.

La propuesta técnica principal es convertir un backbone de 24 capas (dimensión oculta 1024, 16 cabezas de atención, rango 128) en un transformador con núcleo recurrente compartido: 8 capas de preludio, 12 capas centrales reutilizadas entre 1 y 4 pasadas y 4 capas de coda, además de un refinador de salida `LoopingLMRefiner` de Simplex-25. Se publica bajo licencia Apache 2.0 en formato safetensors, con un repositorio de 1,4 GB y pesos en FP16/BF16 fusionados.

El interés actual es doble. Por un lado, demuestra una ruta de destilación y entrenamiento de bajo coste realizada íntegramente en una Jetson AGX Orin de 64 GB, con GPUs SM87 y kernels PTX/CUBIN propios verificados formalmente ("rattle"). Por otro lado, los resultados publicados del propio autor sobre conjuntos retenidos son malos (entre 8 % y 17 % en pruebas de razonamiento de 180 ítems), por lo que conviene tratarlo como una publicación experimental de investigación más que como un modelo listo para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformador recurrente con bucle estilo Dory (preludio de 8 capas + núcleo compartido de 12 capas con `K_core` pasadas + coda de 4 capas), `d=1024`, 16 cabezas, rango 128 |
| Parámetros totales | 702.046.636 (según metadatos del Hub) |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponible en los pesos publicados; el repositorio distribuye safetensors en BF16/FP16 fusionados |
| Idiomas soportados | Inglés (etiqueta `en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (dos shards: `model-00001-of-00002.safetensors` de 868.663.496 bytes y segundo fragmento de 5xx MB) |

## Arquitectura y entrenamiento

El modelo parte del backbone AGILLM-3 700M de 24 capas y lo reestructura en tres bloques: preludio (capas 0 a 7), núcleo recurrente compartido (capas 8 a 19, ejecutadas `K_core ∈ {1, 2, 3, 4}` veces, lo que da 24, 36, 48 o 60 capas efectivas sin duplicar pesos) y coda (capas 20 a 23) seguida de `core.ln`, un refinador de salida `LoopingLMRefiner` (Simplex-25, `K_ref ∈ {0..4}`) y una cabeza autorregresiva `ARHead` con los tokens `think` de apertura y cierre fusionados (IDs 128798 y 128799). Cada pasada `k ≥ 1` del núcleo aplica mezcla de entrada `(1-β_k) h_pre + β_k LN(h_prev) + cond_k`, condicionamiento por bucle y salida residual con compuerta `h_prev + γ_k (h_new - h_prev)`. Se implementa una caché KV estática por bucle con índice `slot(k, layer) = k * 12 + layer`, lo que evita reasignaciones por `torch.cat` y alias entre bucles.

La destilación usa como profesor el `NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16.gguf` sin cuantizar, ejecutado en la propia Jetson AGX Orin 64 GB. Se generaron 477 ejemplos verificados (429 de entrenamiento y 48 de desarrollo) por verificación exacta de la respuesta, con 33 descartes y 19.461 tokens a 30,92 tokens por segundo. El autor declara solapamiento nulo programático con los conjuntos de auditoría (`audit.json` de 80, `test_reason` de 180, `fresh_60` de 60 y `chat_12` de 12). El entrenamiento combinó SeqKD ponderado por confianza con logprobs del profesor, repetición de razonamiento v3 y un anclaje KL congelado a nivel de token en prosa para evitar olvido catastrófico. Se realizaron 282 pasos (600,08 s, 240.052 tokens, 400 tok/s) con 16.345.014 parámetros entrenables mediante LoRA r=24 en las 24 capas, `LoopedCoreRetrofit`, `LoopingLMRefiner` y deltas de los tokens `think`. La selección de checkpoint se hizo únicamente con el conjunto de desarrollo, en el paso 282.

## Capacidades

- Generación de texto autorregresiva en inglés.
- Razonamiento con cadena de pensamiento encapsulada en etiquetas think.
- Ajuste de profundidad de cómputo en inferencia: `K_core` de 1 a 4 y `K_ref` de 0 a 4 en caliente, lo que cambia el número de capas efectivas entre 24 y 60.
- Ejecución local en hardware embebido NVIDIA Jetson AGX Orin (SM87) con kernels PTX/CUBIN propios.
- Soporte de reanudación exacta del modelo fusionado con paridad de argmax 12/12 y diferencia máxima de logits de 0,91472.
- No consta soporte documentado de *tool calling*, agentes, visión, audio ni capacidades multilingües más allá del inglés.
- No consta un modo de pensamiento separado distinto de las etiquetas `think`.

## Casos de uso

- Investigación de arquitecturas recurrentes: el modelo permite probar de forma reproducible cómo escala la precisión al variar `K_core` entre 1 y 4 con pesos constantes, útil para estudiar la relación entre profundidad efectiva y calidad.
- Destilación de bajo presupuesto en hardware de borde: sirve como ejemplo metodológico de SeqKD desde un profesor de 4B a un estudiante de 700M ejecutado íntegramente en una Jetson AGX Orin sin coste de nube.
- Pruebas de técnicas de ajuste: los LoRA r=24 y el `LoopingLMRefiner` permiten experimentar con entrenamiento de bajo rango sobre un backbone congelado sin reproducción completa del preentrenamiento.
- Validación formal de kernels GPU: los kernels `rattle_sm87` con pruebas en AnTT (0 rechazos, 3/3 mutantes negativos rechazados) funcionan como banco de pruebas para verificación de fusión FMA, seguridad OOB e inyectividad de ranuras KV.
- Despliegue en borde con presupuesto energético reducido: 702 M de parámetros en safetensors fusionados y un decode publicado de 15,14 tok/s (K_core=1) a 6,44 tok/s (K_core=4) en Jetson Orin encaja en escenarios de demostración interactiva local.
- Generación de texto corto en inglés con época de razonamiento ligera: adecuado para prototipos de chat o completado que requieran cadena de pensamiento, siempre aceptando la tasa de acierto baja publicada (alrededor del 13 % en 180 ítems de razonamiento).
- Evaluación comparativa de recuperación de rendimiento tras cuantización o pérdida de precisión: la paridad de logits y el argmax exacto permiten medir cuánto degrada una exportación FP16.

## Benchmarks y rendimiento

Resultados de benchmark publicados por el autor (conjuntos retenidos).

| Variante / Profundidad | Razonamiento (180 ítems) | Etiquetas think bien formadas | NLL dev Dory-4B no visto (PPL) | NLL prosa retenida (Top-1) | Decode en Jetson Orin |
|---|---|---|---|---|---|
| Base Reasoning-v3 (`K_core=1`, 24 capas, `K_ref=2`) | 30/180 (16,67 %) | 97,78 % | 6,3831 (PPL 591,774) | 7,7456 (45/256) | 15,67 tok/s |
| `K_core=1` (24 capas efectivas, `K_ref=2`) | 24/180 (13,33 %) | 96,67 % | 4,1088 (PPL 60,875) | 5,4305 (61/256) | 15,14 tok/s |
| `K_core=2` (36 capas, `K_ref=2`) | 26/180 (14,44 %) | 96,11 % | 4,0993 (PPL 60,296) | 5,441 (60/256) | 10,54 tok/s |
| `K_core=3` (48 capas, `K_ref=2`) | 23/180 (12,78 %) | 93,33 % | 4,0967 (PPL 60,139) | 5,4629 (57/256) | 8,04 tok/s |
| `K_core=4` (60 capas, `K_ref=2`) | 15/180 (8,33 %) | 92,22 % | 4,1378 (PPL 62,662) | 5,5444 (56/256) | 6,44 tok/s |
| Destilado con bucle (`K_core=2`, 36 capas, `K_ref=4`) | 17/180 (9,44 %) | 95,0 % | — | — | — |

Suites adicionales retenidas y sin solapamiento:

| Suite | Base Reasoning-v3 (`K_core=1`) | Destilado con bucle (`K_core=2`, 36 capas) |
|---|---|---|
| `audit.json` (80) directo | 5/80 (6,25 %) | 10/80 (12,5 %) |
| `audit.json` (80) CoT con etiquetas think | 10/80 (12,5 %) | 9/80 (11,25 %, K1: 9/80) |
| `fresh_60` CoT con etiquetas think (sin solapamiento) | 10/60 (16,67 %) | 7/60 (11,67 %) |
| `fresh_60` directo (sin solapamiento) | 1/60 (1,67 %) | 2/60 (3,33 %) |

Kernels `rattle_sm87` en Jetson Orin SM87 con tensor de activación de 8 MB:

| Kernel | PyTorch eager | Rattle SM87 CUBIN | Aceleración | Diferencia máxima absoluta |
|---|---|---|---|---|
| `rattle_sm87_euler_lerp_f32` (Simplex-25 modo 6) | 0,64 ms | 0,329 ms | 1,95× | 0,00e+00 |
| `rattle_sm87_fused_loop_mix_bias_f32` (mezcla de bucle del núcleo Dory) | 0,9547 ms | 0,3311 ms | 2,88× | 4,77e-07 |
| `rattle_sm87_gated_residual_f32` (salida del núcleo recurrente) | 0,7804 ms | 0,3238 ms | 2,41× | 2,38e-07 |

Estos datos son los únicos publicados en la información disponible; no se reportan MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 702 M de parámetros totales en BF16/FP16 el peso ocupa aproximadamente 1,4 GB, por lo que el requisito real de memoria es bajo (el tamaño del repositorio es de 1,4 GB).
- GPU recomendadas: Jetson AGX Orin 64 GB (SM87) es el hardware de referencia del autor, con soporte explícito de BF16 Tensor Cores Ampere; el entrenamiento y la evaluación se ejecutaron en esa plataforma.
- GPU de consumo: con 702 M de parámetros y pesos FP16 de ~1,4 GB es previsible que quepa en GPUs de consumo como RTX 4090 o inferiores con 8 GB o más, aunque no hay datos publicados que lo confirmen.
- Opciones de despliegue: el autor publica kernels PTX/CUBIN propios (`rattle_sm87_looped.ptx` / `.sm87.cubin`) y una demo interactiva con recarga en caliente en Jetson AGX Orin; no consta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 15,14 tok/s con `K_core=1`, 10,54 tok/s con `K_core=2`, 8,04 tok/s con `K_core=3` y 6,44 tok/s con `K_core=4` en Jetson Orin; la línea base v3 alcanza 15,67 tok/s. En entrenamiento se reportan 400,0 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Razonamiento (180 ítems) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AGILLM-3-v21-700M-Dory4B-BF16-Looped-Reasoner (este) | 702 M | No disponible | 17/180 (9,44 %) con `K_core=2` / 24/180 (13,33 %) con `K_core=1` | Apache 2.0 | Hugging Face (safetensors) |
| AGILLM-3-v21-700M-Reasoning-v3 (base) | ~700 M | No disponible | 30/180 (16,67 %) | Apache 2.0 (heredada del base) | Hugging Face |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 (profesor) | ~4 B (BF16) | No disponible | No disponible | No disponible en la información proporcionada | GGUF disponible como profesor |

No se dispone de datos de benchmark de terceros ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los resultados publicados son bajos: la mejor variante alcanza 13,33 % en el conjunto de razonamiento de 180 ítems y solo 1,67 % a 3,33 % en `fresh_60` directo, lo que implica un riesgo alto de respuestas incorrectas y alucinaciones.
- El modelo solo está etiquetado en inglés; no hay evidencia de capacidad multilingüe.
- Aumentar la profundidad del bucle no mejora la calidad: `K_core=4` reduce la precisión al 8,33 % y hace caer el rendimiento a 6,44 tok/s.
- La destilación empeora el razonamiento en el conjunto de 180 ítems (de 30/180 a 17/180) pese a mejorar la NLL y la perplejidad, lo que apunta a una fidelidad superior a la distribución del profesor sin mejora efectiva en la tarea.
- El entrenamiento se realizó con solo 282 pasos y 240.052 tokens; la cobertura de datos es muy limitada y de dominio reducido.
- La evaluación se llevó a cabo con conjuntos internos del autor (`audit.json`, `test_reason`, `fresh_60`, `chat_12`), sin comparación con benchmarks estándar de la comunidad.
- Aunque la licencia es Apache 2.0 y permite uso comercial, no hay validación independiente de calidad ni de seguridad, por lo que conviene no desplegarlo en producción sin evaluaciones propias.
- Los kernels PTX/CUBIN propios están diseñados para SM87; su uso fuera de Jetson AGX Orin o arquitecturas equivalentes no está garantizado.
- La longitud de contexto no está documentada, lo que impide planificar tareas de ventana larga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ScAGI/AGILLM-3-v21-700M-Dory4B-BF16-Looped-Reasoner
- Modelo base: https://huggingface.co/ScAGI/AGILLM-3-v21-700M-Reasoning-v3
- Demo interactiva en Jetson AGX Orin 64 GB: https://scagi.v6.army/dory-700m/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
