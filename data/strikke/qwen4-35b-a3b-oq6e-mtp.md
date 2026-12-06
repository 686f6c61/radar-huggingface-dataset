# strikke/Qwen4-35B-A3B-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-mtp es una cuantización comunitaria en formato MLX del modelo oficial Qwen/Qwen4-35B-A3B, desarrollada por el usuario strikke mediante la herramienta oMLX 0.8.5 con el esquema oQ6e (nivel 6, asignación de precisión mixta guiada por imatrix). El modelo base es un transformer de tipo mezcla de expertos (MoE) con capacidades multimodales de imagen-texto, publicado por Alibaba Qwen bajo licencia Apache-2.0. Esta versión cuantizada conserva la torre de visión, la cabeza MTP (multi-token prediction) y la tabla PLE n-gram separada, lo que permite su uso con offload a SSD en equipos Apple Silicon.

La relevancia de esta ficha radica en que ofrece un punto de entrada práctico para ejecutar un MoE de gran tamaño en hardware de consumo Apple: 6,86 bits por peso efectivos sobre 56,82 mil millones de parámetros, con un peso en disco de 45,4 GiB y soporte de prefill con activaciones INT8 (A8). Es una cuantización de mayor fidelidad que su hermana oQ4e (unos 13,5 GB más grande y +1,9 bits por peso), pensada para escenarios donde la precisión importa más que el ahorro de memoria.

No se dispone de información sobre la longitud de contexto oficial del modelo base en la documentación proporcionada, por lo que se indica como no disponible en la tabla de especificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), tipo `qwen4_moe`, con torre de visión y cabeza MTP (Lightning MTP, profundidad 3) |
| Parametros totales | 56.823.261.843 (56,82 B) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 B activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e (6 bits mixto con asignación guiada por imatrix): affine 6-bit grupo 32/64, affine 8-bit grupo 64/128, BF16 en torre de visión; media efectiva 6,86 bits/peso |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | safetensors (10 shards), librería mlx; tokenizer compatible sin `trust_remote_code` |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con capacidades multimodales de imagen-texto, identificado con `model_type: qwen4_moe`. Incluye una torre de visión (mantenida en BF16 en esta cuantización) y una cabeza de predicción multi-token (MTP) de tipo Lightning con profundidad 3, que permite decodificación especulativa y aceleración de la generación. La cuantización conserva además una tabla PLE n-gram separada, diseñada para offload a SSD mediante mmap en el runtime oMLX.

La distribución de bits es explícita: 20,48 B parámetros en n-gram affine 6-bit (grupo 32, 7,00 bits/peso efectivos), 33,02 B en affine 6-bit (grupo 64, 6,50 bits/peso) para expertos enrutados y atención/GDN, 2,73 B en affine 8-bit (grupo 64, 8,50 bits/peso) para embeddings, lm_head, hyper-connections y compuertas, 0,13 B en affine 8-bit (grupo 128) para el MLP del experto compartido, y 0,47 B en BF16 para la torre de visión. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF/DPO del modelo base en la documentación proporcionada.

## Capacidades

- Generación de texto conversacional y multimodal (image-text-to-text), con torre de visión integrada.
- Razonamiento con modo de pensamiento (thinking mode) activable, con presupuesto configurable de tokens.
- Razonamiento matemático y resolución de problemas (GSM8K) con buen rendimiento en modo thinking.
- Predicción multi-token (MTP) para decodificación especulativa y mayor throughput.
- Soporte de prefill con activaciones INT8 (A8) para acelerar la fase de prefill.
- Capacidades multilingües (inglés, chino y multilingüe en general).
- Compatible con API OpenAI a través del runtime oMLX.
- Cuantización de KV cache configurable (turboquant_kv con esquema affine8 a 8 bits).

## Casos de uso

- Asistencia conversacional local en Apple Silicon: el modelo puede gestionar diálogos multi-turno con modo thinking activable, aprovechando la cuantización de 6,86 bits/peso para caber en equipos con 64 GB de memoria unificada.
- Análisis de imágenes y documentos: al conservar la torre de visión en BF16, permite tareas de image-text-to-text como descripción de imágenes, extracción de información de capturas o respuesta a preguntas sobre documentos visuales.
- Razonamiento matemático y resolución de problemas: con el modo thinking activado alcanza un 98 % en GSM8K en el harness del autor, adecuado para tutoría o verificación de cálculos.
- Prototipado de agentes con API compatible OpenAI: el runtime oMLX expone un endpoint OpenAI-compatible, lo que facilita integrar el modelo en pipelines existentes de agentes y tool calling.
- Investigación en cuantización y evaluación de MoE: la distribución de bits documentada y los benchmarks con 100 muestras por suite permiten reproducir y comparar el efecto de la cuantización frente a BF16 o a la variante oQ4e.
- Despliegue en estaciones de trabajo Apple para tareas de generación de texto de alta calidad sin depender de la nube, con offload de la tabla PLE a SSD para liberar memoria unificada.
- Evaluación comparativa de fidelidad de cuantización: útil para equipos que necesitan decidir entre oQ4e (más ligero) y oQ6e (mayor fidelidad) según su presupuesto de memoria.

## Benchmarks y rendimiento

Resultados del harness de precisión de oMLX del autor (100 muestras sembradas por suite, greedy determinista, batch 1, MTP + A8 activados, máquina M5 Pro de 64 GB):

| Suite | Thinking off | Tiempo | Thinking on | Tiempo |
|---|---:|---:|---:|---:|
| MMLU | 69,0 % | 1m 23s | 89,0 % | 8m 04s |
| HellaSwag | 93,0 % | 0m 36s | 94,0 % | 3m 10s |
| ARC-Challenge | 87,0 % | 0m 38s | 96,0 % | 1m 37s |
| WinoGrande | 77,0 % | 0m 36s | 92,0 % | 6m 13s |
| GSM8K | 96,0 % | 3m 57s | 98,0 % | 6m 31s |
| TruthfulQA | 82,0 % | 0m 36s | 93,0 % | 8m 55s |
| Media | 84,0 % | 7m 46s | 93,7 % | 34m 30s |

El autor advierte de una varianza de ±3-4 pp por el tamaño muestral reducido (n=100) y señala que la variante oQ4e medida con 500 muestras obtuvo 85,0 % off / 93,6 % on, equivalente dentro del ruido. No se han publicado resultados de benchmarks del modelo base BF16 en la información disponible.

## Requisitos de hardware

- Memoria: 45,4 GiB en disco (48,72 GB en bytes de tensores); requiere Apple Silicon con memoria unificada suficiente para cargar los pesos y el KV cache. El autor reporta ejecución en un M5 Pro de 64 GB.
- GPU: exclusivamente Apple Silicon (MLX ≥ 0.29); no compatible con CUDA ni con GPUs NVIDIA.
- No cabe en GPUs de consumo tipo RTX 4090, ya que el runtime es MLX y no hay backend CUDA para este formato.
- Despliegue: runtime oMLX ≥ 0.8.5 (runtime Qwen4 `qwen4_moe`, Lightning MTP, prefill A8); `mlx-lm`/`mlx-vlm` upstream no pueden cargar Qwen4 todavía.
- Ajustes recomendados: `enable_thinking: true`, `mtp_enabled: true`, `mtp_adaptive_max_depth: 3`, `qwen4_ple_ssd_offload: true`, `a8_prefill_enabled: true`, `a8_prefill_min_tokens: 128`, `turboquant_kv_enabled: true` con esquema `affine8` a 8 bits.
- Latencia y throughput: los tiempos de benchmark del autor (media de 7m 46s con thinking off y 34m 30s con thinking on sobre 600 muestras en 6 suites) dan una idea orientativa del rendimiento en un M5 Pro de 64 GB, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-mtp (este) | 56,82 B | no disponible | 6,86 bits/peso, MLX | Apache-2.0 | Hugging Face, requiere oMLX |
| strikke/Qwen4-35B-A3B-oQ4e-mtp | mismo base | no disponible | ~4,96 bits/peso (13,5 GB menos) | Apache-2.0 | Hugging Face, requiere oMLX |
| Qwen/Qwen4-35B-A3B (BF16) | 56,82 B | no disponible | BF16 | Apache-2.0 | Hugging Face, modelo oficial |

La comparación con modelos de otros fabricantes de tamaño y categoría similares no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización comunitaria, no una publicación oficial de Qwen; el autor lo advierte explícitamente.
- Mayor número de bits reduce el error de cuantización frente a oQ4e, pero no hace el modelo sin pérdidas; el razonamiento de cola larga puede diferir del BF16.
- Requiere el runtime oMLX ≥ 0.8.5; `mlx-lm`/`mlx-vlm` upstream no cargan Qwen4 todavía, lo que limita la portabilidad.
- Exclusivo de Apple Silicon; no hay soporte CUDA ni despliegue en GPUs NVIDIA.
- La torre de visión se mantiene en BF16, lo que añade ~0,94 GB de pesos no cuantizados.
- Varianza de los benchmarks de ±3-4 pp por usar solo 100 muestras por suite; las cifras deben tomarse como orientativas.
- Riesgo de alucinación inherente al modelo base; no se documentan sesgos específicos en la información disponible.
- La licencia Apache-2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los términos del modelo oficial Qwen4-35B-A3B.
- El tokenizer carga sin `trust_remote_code`, pero el modelo en sí requiere el remapeo de `qwen4_moe` al runtime oMLX.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strikke/Qwen4-35B-A3B-oQ6e-mtp
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante hermana oQ4e: https://huggingface.co/strikke/Qwen4-35B-A3B-oQ4e-mtp
- Herramienta oMLX: https://github.com/jundot/omlx
