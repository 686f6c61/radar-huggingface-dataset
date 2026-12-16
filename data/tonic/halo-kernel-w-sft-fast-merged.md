# Tonic/halo-kernel-w-sft-fast-merged

## Resumen

`halo-kernel-w-sft-fast-merged` es un ajuste fino (SFT) del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario Tonic en el contexto de la competición Halo (track ft-hf, weight-space). El modelo incorpora, mediante la fusión de un adaptador LoRA denominado W (kernel-writer), la capacidad de generar kernels CUDA para primitivas GPU (softmax, activaciones GELU, LayerNorm, matmul tiled, reducciones) que compilan y pasan un benchmark reservado. Según la model card, el adaptador W obtiene pass@1 de 1.000 (24/24) frente al 0.375 (9/24) del modelo base, con una aceleración media de 3.21x en los kernels que pasan.

El interés del modelo es doble: por un lado, demuestra que un ajuste fino de bajo rango sobre un modelo de 4.000 millones de parámetros puede especializarse en una tarea de generación de código de sistemas (kernels CUDA) sin cambiar la arquitectura; por otro, forma parte de una línea de trabajo más amplia (EuskalQuant / Halo weight-space) que explora la materialización de pesos no determinista mediante modelos escritores de bits. El coste de esta especialización es una caída de 0.090 puntos en MMLU (de 0.413 a 0.323, n=300), lo que refleja un compromiso claro entre capacidad general y rendimiento en la tarea objetivo.

El modelo se distribuye en formato safetensors con la librería transformers, tiene 4.022.468.096 parámetros (aproximadamente 4.02B), un tamaño de repositorio de 8.1 GB y licencia Apache 2.0. La longitud de contexto y los idiomas soportados no están documentados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), 36 capas x 2560 de dimensión oculta |
| Parametros totales | 4.022.468.096 (~4.02B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no documentadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507, un transformer decoder-only de 36 capas y dimensión oculta 2560. Sobre esa base se entrenaron dos adaptadores LoRA con Halo SFT sobre trayectorias generadas: el adaptador W (kernel-writer), entrenado con pares (prompt, kernel de referencia + benchmark) para emitir kernels CUDA de primitivas GPU, y el adaptador F (weight-bit-writer), orientado a emitir los bits crudos de bloques de pesos a partir de coordenadas y estadísticas. Este repositorio contiene únicamente la fusión del adaptador W sobre el modelo base, por lo que el checkpoint resultante conserva la forma y el tamaño exactos del original (8.045 GB, 36 capas x 2560).

La evaluación del adaptador W se realizó sobre un conjunto reservado de kernels (24 casos, 6 semillas), compilando y cronometrando en GPU. El resultado es pass@1 de 1.000 con una aceleración media de 3.21x, frente a pass@1 de 0.375 y 0.99x del modelo base. Por familia, los mayores incrementos se observan en softmax_rows (5.73x de aceleración con pass@1 1.00, frente a 0.00/6.10x del base que falla corrección) y gelu_activation (1.00x con pass@1 1.00, frente a 0.00/0.43x del base). En el lado de texto, la perplejidad se mantiene (ratio 1.0000, 1.1080 frente a 1.1078) pero MMLU cae 0.090 (0.323 frente a 0.413). La model card indica que emparejar este modelo con F (halo-wf-materialized-v2) recupera +0.040 de MMLU.

## Capacidades

- Generación de kernels CUDA para primitivas GPU: softmax por filas, atención por cabeza, activación GELU, LayerNorm, matmul tiled y reducciones 2D.
- Generación de texto conversacional (hereda la naturaleza Instruct del modelo base Qwen3-4B-Instruct-2507).
- Razonamiento y código general, aunque degradado respecto al modelo base (MMLU -0.090).
- Soporte de tool calling / function calling: no documentado explícitamente en la información disponible; heredado potencialmente del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información disponible.
- Capacidades multilingües: no documentadas en la información disponible.
- Capacidad especial: especialización en generación de kernels CUDA con corrección verificada en benchmark reservado.

## Casos de uso

- Generación automática de kernels CUDA para operaciones de deep learning: el modelo puede recibir la descripción de una primitiva (por ejemplo, softmax por filas) y emitir un kernel CUDA compilable y correcto, con aceleraciones medidas de hasta 5.73x en softmax_rows. Es adecuado porque el adaptador W fue entrenado específicamente sobre pares prompt-kernel con benchmark.
- Optimización de kernels existentes en pipelines de entrenamiento: en lugar de escribir a mano variantes de GELU o LayerNorm, se consulta al modelo para obtener implementaciones que pasan corrección (pass@1 1.00 en gelu_activation y layernorm) y se comparan tiempos en GPU.
- Prototipado rápido de operadores GPU en investigación: investigadores que necesitan una implementación funcional de una reducción 2D o un matmul tiled pueden obtenerla en una sola generación y validarla con el harness de benchmark incluido en el repositorio de datos.
- Evaluación de técnicas de fusión de LoRA en modelos de código: el checkpoint sirve como caso de estudio reproducible para medir el compromiso entre especialización (kernels) y capacidad general (MMLU -0.090) al fusionar adaptadores.
- Materialización de variantes de modelo en el espacio de pesos: combinado con el adaptador F y el Space EuskalQuant, permite generar checkpoints alternativos a partir de bloques de pesos emitidos por el modelo, con coste estimado de 60-90 USD por modelo de 1B en 8x RTX 4090.
- Docencia y divulgación sobre ajuste fino eficiente: el modelo ilustra cómo un LoRA de bajo rango sobre un modelo de 4B puede cambiar drásticamente el rendimiento en una tarea concreta (pass@1 de 0.375 a 1.000) sin alterar la arquitectura ni el tamaño del checkpoint.

## Benchmarks y rendimiento

| Benchmark | Este modelo (W fusionado) | Modelo base (Qwen3-4B-Instruct-2507) | Delta |
|---|---|---|---|
| Kernel holdout pass@1 (24 casos, 6 semillas) | 1.000 (24/24) | 0.375 (9/24) | +0.625 |
| Aceleración media en kernels que pasan | 3.21x | 0.99x | +2.22x |
| Perplejidad (texto) | 1.1080 | 1.1078 | ratio 1.0000 |
| MMLU val QA (n=300) | 0.323 | 0.413 | -0.090 |

Desglose por familia de kernel (adaptador W frente a base):

| Familia | W pass@1 / speedup | Base pass@1 / speedup |
|---|---|---|
| softmax_rows | 1.00 / 5.73x | 0.00 / 6.10x (falla corrección) |
| attention_head | 1.00 / 1.31x | 1.00 / 0.99x |
| gelu_activation | 1.00 / 1.00x | 0.00 / 0.43x (falla corrección) |
| layernorm | 1.00 / 1.00x | 1.00 / 1.00x |
| matmul_tiled | 1.00 / 1.00x | 1.00 / 1.00x |
| sum_reduce_2d | 1.00 / 0.99x | 1.00 / 1.00x |

Fuente: `ab-eval-w-fast.json` en Tonic/halo-kernel-mt-data y JSON en Tonic/halo-demo-v1. Condiciones: mismo harness, mismo conjunto de semillas, comparación head-to-head frente al ancestro por familia.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 8-9 GB para los 4.02B parámetros más overhead de activaciones y KV cache. En cuantización de 8 bits, en torno a 4-5 GB; en 4 bits, en torno a 2.5-3 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) para inferencia en fp16 sin problemas; RTX 3090 (24 GB) igualmente viable.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) en fp16 con margen, y en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (código de ejemplo en la model card con `AutoModelForCausalLM` y `device_map="auto"`), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). vLLM, llama.cpp y Ollama no están documentados explícitamente, aunque al ser un Qwen3 estándar en safetensors deberían ser compatibles con las herramientas habituales.
- Latencia y throughput: no disponibles en la información proporcionada. La model card menciona que la materialización de un modelo de 1B completo tardó unas 12 horas en 8 pods de RTX 4090 (coste estimado de 60-90 USD), pero no se reportan cifras de inferencia para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| halo-kernel-w-sft-fast-merged (este) | 4.02B | no disponible | Kernel holdout pass@1 1.000, 3.21x; MMLU 0.323 | Apache 2.0 | Hugging Face (Tonic) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.02B | no disponible en esta ficha | Kernel holdout pass@1 0.375, 0.99x; MMLU 0.413 | Apache 2.0 | Hugging Face (Qwen) |
| Tonic/halo-wf-materialized-v2 (F, materializado) | no disponible | no disponible | Recupera +0.040 de MMLU al emparejarse con W | no disponible | Hugging Face (Tonic) |
| Tonic/halo-full-luciole1b | ~1B | no disponible | Primer modelo materializado de forma no determinista (1.282 bloques de pesos) | no disponible | Hugging Face (Tonic) |

La comparativa se limita al ecosistema Halo/EuskalQuant porque no se dispone de datos de benchmarks de otros modelos de generación de kernels CUDA de tamaño comparable en la información proporcionada.

## Limitaciones y advertencias

- La especialización en kernels CUDA degrada la capacidad general: MMLU cae 0.090 puntos (de 0.413 a 0.323, n=300) respecto al modelo base. No es recomendable como modelo de propósito general sin compensar con el adaptador F o con el modelo original.
- El benchmark de kernels es reducido (24 casos, 6 semillas) y cubre seis familias de primitivas; el rendimiento en operaciones fuera de ese conjunto no está garantizado.
- Riesgo de alucinación en código: aunque el pass@1 reportado es 1.000 en el conjunto reservado, los kernels generados deben compilarse y validarse en el entorno de destino antes de usarse en producción, ya que el modelo puede emitir código sintácticamente plausible pero incorrecto fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados en la información disponible. Al heredar el modelo base Qwen3-4B-Instruct-2507, arrastra los sesgos de dicho modelo, no evaluados en esta ficha.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados; no se puede asumir un contexto largo ni multilingüismo sin verificación empírica.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, el modelo base Qwen3-4B-Instruct-2507 tiene su propia licencia que debe respetarse al redistribuir derivados.
- Caveat de producción: el modelo se distribuye como checkpoint fusionado (no como adaptador LoRA separado); para reproducir el proceso de materialización o generar variantes propias se requiere el Space EuskalQuant y el código del repositorio halo-1.
- La model card indica que los resultados de MMLU y perplejidad provienen de evaluaciones con n=300 y harness propio; no son directamente comparables con cifras publicadas por otros autores en condiciones distintas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tonic/halo-kernel-w-sft-fast-merged
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de evaluación de kernels: https://huggingface.co/datasets/Tonic/halo-kernel-mt-data
- Dataset de demos y JSON de evaluación: https://huggingface.co/datasets/Tonic/halo-demo-v1
- Space EuskalQuant: https://huggingface.co/spaces/Tonic/euskalquant
- Space explicativo de weight-space: https://huggingface.co/spaces/Tonic/halo-weightspace
- Colección EuskalQuant: https://huggingface.co/collections/Tonic/euskalquant-halo-weight-space-assets
- Código y explainer: https://github.com/Josephrp/halo-1/tree/submission
- Explicación narrativa completa: https://github.com/Josephrp/halo-1/tree/submission/EXPLAINER.md
- Modelo relacionado (F materializado): Tonic/halo-wf-materialized-v2 (referenciado en la model card, sin URL directa en la información disponible)
- Modelo relacionado (primer materializado): Tonic/halo-full-luciole1b (referenciado en la model card, sin URL directa en la información disponible)
