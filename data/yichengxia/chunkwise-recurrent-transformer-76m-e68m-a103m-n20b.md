# YichengXia/Chunkwise-Recurrent-Transformer-76M-E68M-A103M-N20B

## Resumen

Chunkwise-Recurrent-Transformer-76M-E68M-A103M-N20B es un par de checkpoints de investigación (control y post-loop) de la familia Loom-YAM v3 con K = 2, desarrollados por YichengXia y entrenados desde cero en PyTorch/CUDA nativo con kernels Triton. El objetivo no es ofrecer un modelo de producción, sino aislar experimentalmente el efecto de escribir las claves y valores (KV) de MQA en el bucle recurrente de forma diferida ("post-loop") frente a hacerlo en la primera pasada ("first-need"), manteniendo igualados tanto los FLOPs como el número de parámetros.

El modelo combina atención MQA con un núcleo recurrente por chunks, una tabla externa congelada tipo PLE/Engram de 20,48B de entradas extraída de Qwen/Qwen4-35B-A3B-FP8, y entrenamiento con el optimizador Muon. El backbone es compacto (76,2M de parámetros únicos, 67,8M residentes en VRAM, 102,7M activados por token), lo que lo convierte en una pieza útil para estudiar mecanismos de memoria global en contextos de 2048 tokens sin costes de entrenamiento prohibitivos.

Su relevancia actual es metodológica: publica una comparación A/B emparejada con tests estadísticos sobre ventanas de validación y sondas de passkey, además de mediciones de throughput reales en una RTX PRO 6000 Blackwell, algo poco habitual en checkpoints de este tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atención MQA y núcleo recurrente por chunks (chunkwise-recurrent), capas duales vector/matriz tipo Loom, inspirada en Mamba-3 y Loom Attention |
| Parametros totales | 76.224.832 (12 capas físicas, d_model = 512, d_ff = 1280, V_out = 16.384 sin pesos atados) |
| Parametros activos | 102.713.608 por token contando la pasada del bucle K = 2 sobre B1..B3 (+26,49M en el núcleo recurrentado); 67.836.224 residentes en VRAM excluyendo token embedding |
| Longitud de contexto | 2048 tokens (T = 2048 en evaluación; SWA local para t < 256) |
| Tipos de cuantizacion | Pesos publicados en BF16 (matrices 2D) y FP32 (normas, biases, convs y sinks 1D); la tabla Engram externa se prepara en NF4_g32 + UE5M3 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (mixed precision, ~153 MB por checkpoint), config.json por brazo, tokenizer BPE JSON |

## Arquitectura y entrenamiento

El modelo es un transformer de 12 capas con d_model de 512 y d_ff de 1280, que incorpora atención MQA (multi-query attention) y un mecanismo de recurrencia por chunks con K = 2 iteraciones sobre los bloques B1..B3. La atención local por debajo de 256 tokens actúa como ventana deslizante (SWA) y sirve como control negativo del experimento. El vocabulario de salida es de 16.384 tokens (BPE sin pérdida, podado por frecuencia) emparejado con el tokenizador donante de Qwen/Qwen4-35B-A3B-FP8. Una tabla externa congelada de 20.480.458.752 entradas (160.003.584 × 128, en NF4_g32 + UE5M3, 10,13 GiB) aporta memoria tipo PLE/Engram y no se redistribuye en el repositorio.

Los dos brazos se diferencian únicamente en `kv_write_after_exec_blocks`: el control usa (0, 1, 2, 3, 6, 6) ("first-need MQA") y el post-loop usa (6, 6, 6, 6, 6, 6). El entrenamiento se realizó desde cero con 163,84M de tokens de la Sección 6 por brazo, usando el optimizador Muon y kernels Triton propios. No se documenta en la información disponible el uso de RLHF, DPO ni fases de alineación posteriores.

## Capacidades

- Generación de texto en inglés con ventana de 2048 tokens.
- Recuperación de información a largo plazo dentro del contexto: la sonda passkey de 5 dígitos a T = 2048 alcanza un 84,4 % de exactitud en ambos brazos.
- Razonamiento de memoria global frente a local: el brazo post-loop reduce la NLL de forma estadísticamente significativa en la banda t ≥ 256 (p = 0,0215) y en t ≥ 1024 (p = 0,00196).
- Capacidad de ejecución por chunks (W = 256, M = 8) como modo de inferencia alternativo al paso completo de T.
- No se documentan capacidades de tool calling, function calling, uso de agentes, visión, audio ni modo de razonamiento con etiquetas think.

## Casos de uso

- Estudio académico de mecanismos de memoria: el par control/post-loop permite aislar el efecto de diferir la escritura de KV en atención multi-query con FLOPs y parámetros igualados, algo útil para grupos que investigan recurrencia y estado.
- Reproducción de experimentos de atención lineal y chunkwise: el repositorio incluye kernels Triton y configuración exacta, de modo que un laboratorio puede reentrenar los brazos y verificar las diferencias de NLL reportadas (t = -2,31 en la banda global).
- Banco de pruebas de sondas passkey: el modelo rinde un 84,4 % de exactitud a T = 2048, por lo que sirve como línea base ligera para comparar arquitecturas recurrentes en tareas de recuperación de clave.
- Análisis de eficiencia de memoria L2: el brazo post-loop reduce el working set del stream M en FP32 de 1,07 GB a 134 MB, lo que permite estudiar el impacto del tamaño de chunk en el throughput (de 40.003 a 42.007–44.276 tok/s en una RTX PRO 6000).
- Validación de optimizadores: al entrenarse con Muon desde cero, el checkpoint es un caso de referencia para comparar Muon frente a AdamW en modelos por debajo de 100M de parámetros.
- Investigación sobre tablas de embedding externas: el uso de una PLE/Engram congelada de 20,48B de entradas extraída de Qwen4 permite estudiar el efecto de memorias externas de gran tamaño con un backbone pequeño y entrenable.

## Benchmarks y rendimiento

| Banda / Sonda | control/ (0,1,2,3,6,6) | post_loop/ (6,6,6,6,6,6) | Delta emparejado (Post - Ctrl) | Test t emparejado |
|---|---:|---:|---:|---:|
| Local t < 256 (control negativo SWA) | 3,29069 | 3,29201 | +0,00133 ± 0,00177 | t = +0,75, p = 0,454 (nulo) |
| Global 0-2048 | 2,99718 | 2,99585 | -0,00133 ± 0,00068 | t = -1,94, p = 0,053 |
| Global MQA (t >= 256) | 2,95525 | 2,95354 | -0,00171 ± 0,00074 | t = -2,31, p = 0,0215 |
| Largo alcance (t >= 1024) | 2,92444 | 2,92152 | -0,00293 ± 0,00094 | t = -3,11, p = 0,00196 |
| Passkey T = 2048 (n = 64) | 84,4 % (NLL 0,2274) | 84,4 % (NLL 0,3087) | 0,0 % acc, +0,0813 NLL | Igualdad exacta |

Evaluación sobre n = 512 ventanas de validación retenidas de la Sección 6 (1,05M de tokens, T = 2048) y n = 64 sondas passkey de 5 dígitos en chunk 0. No se reportan MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- VRAM del modelo en BF16/FP32 mixto: 67,8M de parámetros residentes más el estado de inferencia; el repositorio pesa 0,3 GB.
- VRAM adicional para la tabla Engram externa: 10,13 GiB en NF4_g32 + UE5M3, generada localmente desde Qwen/Qwen4-35B-A3B-FP8 en CPU.
- Medición real de entrenamiento: 64,6 GB de VRAM con el control en T completo (M = 1) y 67,6 GB con el brazo post-loop en chunks W = 256 (M = 8), sobre 1× RTX PRO 6000 Blackwell con batch de 64 × 2048.
- Throughput medido: 40.003 tok/s en el control (3,28 s/step) y 42.007–44.276 tok/s en post-loop (2,96–3,12 s/step), es decir, un 4,8 % más rápido (0,952×) frente al control.
- Cabe en GPU de consumo (RTX 4090 y similares) si se gestiona la tabla Engram de forma externa; los requisitos concretos de despliegue en consumo no están documentados.
- Despliegue: el autor solo documenta carga directa en PyTorch con safetensors y kernels CUDA/Triton propios. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---:|---|---|
| Chunkwise-Recurrent-Transformer 76M (este) | 76,2M totales / 102,7M activos | 2048 | Apache 2.0 | HF (bajo la autoría de YichengXia) |
| Loom-YAM-v4-60M-E51M-A86M-N20B | 60M totales / 86M activos | No disponible | No disponible en la información disponible | HF (misma familia) |
| LoomPythia-2.8B-Splice | 2,8B | No disponible | No disponible en la información disponible | HF (misma familia) |
| Modelos estándar de ~70M (tipo GPT-2/Pythia-70M) | ~70M | 1024–2048 | Variable según modelo | Ampliamente disponible |

No se dispone de comparativas de rendimiento frente a Mamba, RWKV u otros modelos recurrentes en la información suministrada.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un modelo alineado: no se documenta ajuste por instrucciones, RLHF ni DPO.
- Sesgos y calidad lingüística: entrenamiento exclusivamente en inglés y con solo 163,84M de tokens por brazo, muy lejos de recetas de producción.
- Riesgo de alucinación no cuantificado; el passkey del 84,4 % a T = 2048 indica que la recuperación de información exacta falla en alrededor de uno de cada seis casos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no está pensado para ello y carece de garantías de calidad.
- El repositorio no incluye la tabla Engram de 10,13 GiB; hay que generarla localmente con scripts/prep_qwen4_donor.py a partir de Qwen/Qwen4-35B-A3B-FP8, y las condiciones de licencia de la tabla derivada dependen del modelo donante y no están documentadas.
- El modelo depende de kernels CUDA/Triton propios (yam_v3_cuda), por lo que la inferencia fuera de ese ecosistema puede requerir adaptación.
- Detectado en el checkpoint: la precisión de passkey es igual en ambos brazos (84,4 %), pero la NLL empeora en post-loop (0,3087 frente a 0,2274), un caveat de calibración que conviene tener en cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/YichengXia/Chunkwise-Recurrent-Transformer-76M-E68M-A103M-N20B
- GitHub (PyTorch/CUDA + Triton v3 K=2): https://github.com/xiayicheng3-code/Chunkwise_Recurrent_Transformer
- GitHub (JAX/TPU v1–v4 y runtime independiente): https://github.com/xiayicheng3-code/Yet_Another_Model
- GitHub (serie Splice): https://github.com/xiayicheng3-code/LoomPythia-2.8B-Splice
- Modelo hermano Loom-YAM-v4-60M: https://huggingface.co/YichengXia/Loom-YAM-v4-60M-E51M-A86M-N20B
- Modelo hermano LoomPythia-2.8B-Splice: https://huggingface.co/YichengXia/LoomPythia-2.8B-Splice
- Modelo del que se extrae la tabla Engram: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Dataset donante (8k): https://huggingface.co/datasets/YichengXia/qwen4-donor-8k
- Dataset de la familia: https://huggingface.co/datasets/YichengXia/loom-yam-v4-data
- Paper de Loom Attention: https://arxiv.org/abs/2611.30634
- Resto de referencias arXiv etiquetadas en el repositorio: 2603.15569, 2405.05254, 2405.12981, 2410.17897, 2309.00071, 2603.09078, 2601.07372, 2501.16975, 2309.17453, 2002.09402, 2203.07852, 2405.10637, 2501.06425, 2603.15031, 2604.01220, 2604.21215, 2606.08347, 2608.08888, 2608.18486, 2602.03560, 2609.26368, 2610.07591, 2610.33360, 2610.38331, 2611.13378, 2611.34923, 2611.39694, 2612.13385, 2502.16982, 2404.06395, 2307.08691, 2305.14314, 2305.16300, 2402.01032, 2312.04927, 2504.13161, 2506.05209, 2502.02737
