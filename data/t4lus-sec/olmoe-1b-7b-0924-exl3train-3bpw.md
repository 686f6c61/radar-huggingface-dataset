# t4lus-sec/OLMoE-1B-7B-0924-exl3train-3bpw

## Resumen

OLMoE-1B-7B-0924-exl3train-3bpw es un checkpoint cuantizado a 3,0 bits por peso (bpw) en formato EXL3 (ExLlamaV3) del modelo MoE OLMoE-1B-7B-0924 de Ai2 (Allen Institute for AI), publicado por el usuario t4lus-sec. Se ha generado mediante la herramienta exl3train, que entrena directamente los pesos trellis EXL3 (codebook `mul1`) sin adaptadores intermedios: las actualizaciones se consolidan en el propio formato cuantizado, de modo que en inferencia no hay sobrecoste de LoRA/PEFT.

El modelo base es un transformer de mezcla de expertos (MoE) con 1.694.107.648 parámetros totales según los metadatos del Hub (la denominación comercial "1B-7B" indica aproximadamente 1,3B activos sobre 6,9B totales en el modelo original) y 16 capas, 64 expertos enrutados por capa y contexto nativo de 4.096 tokens. Esta variante reduce el repositorio a 3,4 GB (3,16 GiB en un único shard safetensors) manteniendo en BF16 todos los tensores no expertos (embeddings, lm_head, atención, layernorms y router).

Su relevancia es práctica: permite ejecutar un MoE de 7B en GPUs de consumo con un footprint de memoria reducido, y documenta un flujo de ajuste fino (SFT sobre GSM8K) realizado íntegramente sobre pesos cuantizados EXL3, algo poco habitual y útil para quien quiera adaptar modelos ya cuantizados sin volver a cuantizar desde BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con mezcla de expertos (MoE), 16 capas, 64 expertos enrutados por capa |
| Parametros totales | 1.694.107.648 (metadatos del Hub) |
| Parametros activos | no disponible (modelo base OLMoE-1B-7B: aproximadamente 1,3B) |
| Longitud de contexto | no disponible en la ficha (modelo base: 4.096 tokens) |
| Tipos de cuantizacion | EXL3 3,0 bpw, codebook `mul1`, layout trellis 16x16 con escalas Sylvester H_128 (`suh`/`svh`); resto de tensores en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1 shard, 3,16 GiB, 12.435 tensores, 3.072 grupos EXL3); requiere runtime ExLlamaV3 / exllamav3 |
| Libreria | exllamav3 |
| Modelo base | allenai/OLMoE-1B-7B-0924 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura OLMoE: un transformer decoder-only con atención multi-cabeza estándar y capas MLP de mezcla de expertos con 64 expertos enrutados y enrutador top-k (top-8 en el OLMoE original). En esta variante, solo las matrices de los expertos enrutados (`gate_proj`, `up_proj`, `down_proj` de los 64 expertos en cada una de las 16 capas, 3.072 matrices en total) están cuantizadas a 3,0 bpw en formato EXL3: cada matriz se almacena como un flujo de bits circular trellis `I16` de forma `[K/16, N/16, 48]`, acompañado de escalas y signos Sylvester `suh` (F16, longitud K) y `svh` (F16, longitud N) y un marcador `mul1` (I32, `0x83DCD12D`). La reconstrucción es `W = diag(suh) @ H_128 @ W_q @ H_128 @ diag(svh)`. Todos los tensores no expertos (embeddings, `lm_head`, atención, layernorms, router) permanecen en BF16 sin tocar.

El ajuste se realizó con exl3train sobre SFT determinista de `openai/gsm8k`: 60 pasos, batch 4, secuencia 512, semilla 42, learning rate 3e-4, configuración `direct_exl3_3.0_reloramuon`, con commit final ORSC a trellis EXL3 puros sin adaptadores (`lora_b == 0.0`). La verificación reportada muestra una caída de NLL en GSM8K retenido de 1,5214 (paso 0) a 0,6857 tras recargar desde disco (perplejidad de 4,578 a 1,985), y una auditoría de carga de 3.072/3.072 grupos EXL3 correctos con diferencia máxima absoluta de 1,79e-07 entre el decodificador CPU puro y el reconstructor CUDA. No se documenta en la ficha el número de tokens de preentrenamiento del modelo base ni detalles de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en el modelo base OLMoE (no verificado específicamente en esta cuantización salvo el smoke test de aritmética).
- Aritmética básica y resolución de problemas matemáticos de primaria: el SFT sobre GSM8K está orientado a este dominio; el smoke test greedy ("17 multiplied by 6 equals" → " 36.") confirma funcionamiento tras recarga.
- Razonamiento multi-paso en el modelo base, sujeto a la degradación propia de una cuantización de 3 bits.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles (modelo puramente textual).
- Ejecución en runtime ExLlamaV3 con decodificación sobre pesos trellis EXL3 directamente en GPU.

## Casos de uso

- Inferencia local en GPU de consumo: con 3,16 GiB de pesos, el modelo cabe holgadamente en GPUs de 8-12 GB de VRAM (RTX 3060 Ti, RTX 4060, RTX 4070) usando ExLlamaV3, lo que permite desplegar un MoE de 7B en equipos domésticos o estaciones de trabajo modestas.
- Ajuste fino sobre modelos ya cuantizados: exl3train permite entrenar directamente los trellis EXL3 sin pasar por BF16 ni mantener adaptadores, útil para equipos con VRAM limitada que quieran especializar un modelo cuantizado en un dominio concreto (como se hizo aquí con GSM8K).
- Prototipado de asistentes matemáticos de primaria: el checkpoint está ajustado en GSM8K, por lo que sirve como base para demos de resolución de problemas aritméticos verbales en entornos educativos o de validación de pipelines.
- Investigación en cuantización y entrenamiento de precisión reducida: el repositorio documenta métricas de NLL, perplejidad y auditoría de reconstrucción tensor a tensor, lo que lo convierte en material de referencia para estudiar el impacto del entrenamiento directo en trellis de 3 bits.
- Benchmarking de runtimes de inferencia: al ser un MoE cuantizado con layout EXL3 estándar, es útil para comparar latencia y throughput entre ExLlamaV3 y otras implementaciones, y para validar cargadores propios (como la auditoría `exl3_load.zig` reportada).
- Servicios de generación de texto de bajo coste: para tareas de texto general donde no se requiera máxima calidad, el tamaño reducido y la licencia Apache 2.0 permiten desplegarlo en servidores con GPUs de gama media sin costes de licencia.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible son métricas de entrenamiento y verificación sobre GSM8K retenido (9.133 tokens), no benchmarks estándar de evaluación:

| Metrica | NLL | Perplejidad | Notas |
|---|---:|---:|---|
| Paso 0 (EXL3 3,0 bpw base, antes de entrenar) | 1,5214 | 4,578 | GSM8K retenido |
| Final nativo (pre-commit final) | 0,6823 | 1,978 | `train_digest=4b6166e1b778cef4` |
| Post-commit directo EXL3 (`lora_b == 0.0`) | 0,6859 | 1,985 | Sin sobrecoste de adaptador (798,2 ms) |
| Recargado desde disco (dequant EXL3 `mul1` puro) | 0,6857 | 1,985 | Verificado extremo a extremo desde `.safetensors` |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K accuracy) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,5-4,5 GB con los pesos de 3,16 GiB más caché KV y overhead del runtime; el contexto de 4.096 tokens del modelo base añade poco.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA y al menos 6-8 GB de VRAM; RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100 y H100 son adecuadas, con las de gama alta ofreciendo mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores.
- Opciones de despliegue: ExLlamaV3 (librería nativa del formato, obligatoria para leer los trellis EXL3); no es compatible directamente con llama.cpp, Ollama ni TGI sin reconversión a otro formato.
- Latencia y throughput: no disponibles de forma sistemática; la ficha reporta 798,2 ms para el commit final sin adaptador, sin especificar GPU ni longitud de secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OLMoE-1B-7B-0924-exl3train-3bpw (este) | 1,69B en metadatos (base ~6,9B totales, ~1,3B activos) | no disponible (base 4.096) | EXL3 3,0 bpw + BF16 en no expertos | Apache 2.0 | Hugging Face, runtime ExLlamaV3 |
| allenai/OLMoE-1B-7B-0924 (base) | ~6,9B totales, ~1,3B activos | 4.096 | BF16 | Apache 2.0 | Hugging Face, transformers |
| Mixtral 8x7B (referencia MoE) | ~46,7B totales, ~12,9B activos | 32.768 | BF16 / GGUF / EXL2 | Apache 2.0 | Hugging Face, múltiples runtimes |
| Qwen2-7B (referencia densa) | ~7,6B | 131.072 | BF16 / GGUF / AWQ | Apache 2.0 | Hugging Face, múltiples runtimes |

La comparativa se basa en datos públicos de los modelos base; no hay benchmarks de esta cuantización frente a las alternativas en la información disponible.

## Limitaciones y advertencias

- Cuantización agresiva de 3,0 bpw solo en expertos: aunque los tensores no expertos quedan en BF16, la pérdida de precisión en las 3.072 matrices de expertos puede degradar tareas fuera del dominio de ajuste (GSM8K); no hay evaluación general publicada.
- El ajuste SFT de 60 pasos sobre GSM8K puede inducir sobreajuste al formato de ese dataset y reducir la generalidad del modelo base.
- Riesgo de alucinación: inherente a modelos de este tamaño, agravado por la cuantización y no cuantificado en la ficha.
- Idiomas soportados no documentados; el modelo base OLMoE está entrenado principalmente en inglés, por lo que el rendimiento en castellano no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base allenai/OLMoE-1B-7B-0924 (también Apache 2.0 según los metadatos).
- Dependencia de ExLlamaV3: el formato trellis EXL3 con codebook `mul1` no es portable a llama.cpp, Ollama ni TGI sin reconversión; esto limita las opciones de despliegue.
- Repositorio con muy poca tracción (22 descargas, 0 likes) y publicado por un autor individual: no hay garantía de mantenimiento ni de soporte.
- La fecha de creación indicada en los metadatos (2026-12-21) es posterior a la fecha habitual de publicación de OLMoE; conviene verificar la integridad del repositorio antes de usarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/t4lus-sec/OLMoE-1B-7B-0924-exl3train-3bpw
- Modelo base: https://huggingface.co/allenai/OLMoE-1B-7B-0924
- Herramienta exl3train: https://github.com/t4lus-sec/exl3train
- Dataset de ajuste: https://huggingface.co/datasets/openai/gsm8k
