# Xylolabs/Ornith-1.5-9B-MLX-6bit

## Resumen

Ornith-1.5-9B-MLX-6bit es una cuantización en 6 bits del modelo denso Ornith-1.5-9B (desarrollado por ornith-ai) realizada por Xylolabs mediante OBS/GPTQ para el runtime MLX de Apple. El modelo base pertenece a la familia Ornith-1.5, un proyecto de modelos fundacionales entrenados mediante un bucle de auto-mejora end-to-end que optimiza conjuntamente la generación de tareas, la construcción de scaffolds y los rollouts de solución mediante aprendizaje por refuerzo. Ornith-1.5 se construye sobre Qwen3.5 y Gemma4 con preentrenamiento continuado, mid-training y post-training adicionales.

El modelo tiene 9B parámetros en arquitectura densa, lo que lo sitúa en el rango de despliegue en una sola GPU, y esta variante cuantizada ocupa 7,566 GB en disco (frente a 9,805 GB en 8 bits y 5,431 GB en 4 bits). Su relevancia práctica radica en que permite ejecutar un modelo de 9B en hardware Apple Silicon con una pérdida de calidad mínima: la divergencia KL media frente a la referencia BF16 es de 0,005471 en WikiText-2 y 0,003193 en chat, con una tasa de acuerdo top-1 superior al 96 % en las tres evaluaciones publicadas.

La ficha se centra en la variante cuantizada MLX-6bit, que incluye además un drafter MTP en 8 bits (290 MB) para decodificación especulativa en oMLX >= 0.8.6rc1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso con atención híbrida (self-attention y GatedDeltaNet/linear attention), según los grupos de capas del mapa de precisión; familia Qwen3.5 |
| Parámetros totales | 9B (modelo base Ornith-1.5-9B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | 6-bit affine con group_size=64 (OBS/GPTQ); el repo incluye también un drafter MTP en 8 bits |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); repo de 7,6 GB |

## Arquitectura y entrenamiento

El modelo base Ornith-1.5-9B es un transformer denso de 9B parámetros construido sobre Qwen3.5 y Gemma4, con preentrenamiento continuado, mid-training y post-training adicionales respecto a Ornith-1.0. La innovación principal de la familia Ornith-1.5 es el bucle de auto-mejora: en lugar de depender de un conjunto fijo de tareas curadas por humanos y harnesses diseñados manualmente, el sistema genera continuamente nuevas tareas de entrenamiento, descubre estrategias efectivas para resolverlas y mejora la política mediante aprendizaje por refuerzo. El mapa de precisión de esta cuantización revela que el modelo combina capas de self-attention clásicas (`q,k,v,o_proj`) con capas de `linear_attn` (GatedDeltaNet), lo que indica una arquitectura híbrida de atención.

La cuantización MLX-6bit aplica 6-bit affine con group_size=64 a los embeddings, el `lm_head` (untied), las proyecciones de atención y las proyecciones MLP (`gate, up, down`). Los pesos de normalización y los parámetros de GatedDeltaNet (`A_log`, `dt_bias`, `conv1d`) se mantienen en BF16/FP32. La conversión se realizó con OBS/GPTQ sobre el checkpoint `489cb97981b8` del modelo base. El 20 de diciembre de 2026 se añadió un drafter MTP en 8 bits (290 MB, 29 tensores `language_model.mtp.*`) para decodificación especulativa en oMLX.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`, tag `conversational`).
- Razonamiento y resolución de tareas, reforzado mediante RL sobre tareas generadas automáticamente.
- Decodificación especulativa mediante MTP (multi-token prediction) en oMLX >= 0.8.6rc1, activable con `mtp_enabled = true`.
- Ejecución en Apple Silicon a través de MLX (`mlx-lm`) y del servidor oMLX.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y visión: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo cabe en 7,566 GB y se ejecuta con `mlx_lm.generate` o `omlx serve`, lo que permite prototipar y desplegar un modelo de 9B sin GPU dedicada.
- Asistentes conversacionales de escritorio: el tag `conversational` y la baja divergencia KL en chat (0,003193, top-1 97,86 %) lo hacen adecuado para chat multi-turno en aplicaciones locales.
- Generación de texto en pipelines de procesamiento por lotes: la cuantización de 6 bits reduce el tamaño un 23 % respecto a 8 bits (7,566 GB frente a 9,805 GB) manteniendo más del 96 % de acuerdo top-1, útil cuando la memoria es limitada.
- Decodificación especulativa de baja latencia: con el drafter MTP de 290 MB incluido en el repo, oMLX puede acelerar la generación en entornos Apple Silicon.
- Evaluación e investigación de técnicas de cuantización: el repo publica métricas KL, top-1 y answer check frente a BF16, lo que lo convierte en una referencia reproducible para comparar esquemas OBS/GPTQ en MLX.
- Despliegue en dispositivos con restricciones de memoria: al ser un modelo denso de 9B en 6 bits, es una opción intermedia entre la variante 4-bit (5,431 GB, con mayor pérdida: KL 0,046265 en WikiText-2) y la 8-bit (9,805 GB).
- Fine-tuning o adaptación posterior: la licencia MIT y el formato safetensors facilitan su uso como punto de partida en flujos de trabajo sobre MLX.

## Benchmarks y rendimiento

Métricas de cuantización publicadas por Xylolabs frente a la referencia PyTorch BF16 (8-bit evaluado en fp16) en WikiText-2 (80x512), chat en texto plano (37x512) y prosa held-out (40x512). Answer check con decodificación greedy en `mlx-lm` (BF16 = 6/7).

| Cuantización | Tamaño (GB) | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 7,566 | 0,005471 | 96,83 % | 0,003193 | 97,86 % | 0,004809 | 97,25 % | 6/7 |
| Xylolabs MLX 8-bit | 9,805 | 0,002737 | 97,41 % | 0,001107 | 98,42 % | 0,001484 | 98,12 % | no disponible |
| Xylolabs MLX 4-bit | 5,431 | 0,046265 | 90,18 % | 0,032751 | 92,47 % | 0,046145 | 90,61 % | 6/7 |

La model card del modelo base menciona una tabla comparativa con Ornith-1.0-9B, Qwen3.5-9B, Qwen3.6-35B-A3B y Gemma-4-31B, pero los valores numéricos de esa tabla no están incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 7,6 GB; los pesos de 6 bits suman 7,566 GB, más 290 MB del drafter MTP opcional.
- Hardware objetivo: Apple Silicon (MLX). El modelo está pensado para despliegue en una sola GPU y, según el modelo base, existe una variante Mobile para dispositivos móviles.
- GPU consumer: no está orientado a CUDA; para GPUs NVIDIA habría que usar otras variantes del modelo base (no disponibles en esta información).
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`) y oMLX (`omlx serve --model-dir ./models`), con MTP especulativo en oMLX >= 0.8.6rc1.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-6bit (este) | 9B denso | No disponible | MIT | MLX safetensors, 6-bit | 7,566 GB; KL WikiText-2 0,005471 |
| Ornith-1.5-9B-MLX-8bit | 9B denso | No disponible | MIT | MLX safetensors, 8-bit | 9,805 GB; KL WikiText-2 0,002737 |
| Ornith-1.5-9B-MLX-4bit | 9B denso | No disponible | MIT | MLX safetensors, 4-bit | 5,431 GB; KL WikiText-2 0,046265 |
| Ornith-1.5-9B (base) | 9B denso | No disponible | No disponible | No disponible | Referencia BF16 para las métricas KL |

La model card del modelo base cita como comparables Ornith-1.0-9B, Qwen3.5-9B, Qwen3.6-35B-A3B y Gemma-4-31B, pero sin datos numéricos disponibles en esta información.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad medible: la KL en WikiText-2 pasa de 0,002737 (8-bit) a 0,005471 (6-bit), y el acuerdo top-1 baja de 97,41 % a 96,83 %.
- El answer check greedy es 6/7, igual que en 4-bit y por debajo del BF16 de referencia en esa prueba; no hay garantía de paridad exacta con el modelo original.
- El modelo está empaquetado exclusivamente para MLX; no es directamente utilizable en vLLM, llama.cpp, Ollama ni TGI sin reconvertir los pesos.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni sesgos conocidos; deben verificarse antes de usar en producción.
- Riesgo de alucinación: no cuantificado en la información disponible.
- La licencia MIT permite uso comercial, pero el modelo base es de un tercero (ornith-ai) y conviene revisar sus términos originales.
- El drafter MTP requiere oMLX >= 0.8.6rc1; en versiones anteriores no se puede usar la decodificación especulativa.
- El recuento de parámetros del repo no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
- Repositorio de herramientas de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
