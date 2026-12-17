# Xylolabs/Tess-4.5-26B-A3B-MLX

## Resumen

Tess-4.5-26B-A3B-MLX es una cuantización en formato MLX del modelo Tess-4.5-26B-A3B de migtissera, publicada por Xylolabs con el objetivo de ejecutar el modelo en Apple Silicon con un consumo de memoria reducido. Se trata de un transformer de tipo Mixture of Experts (MoE) con 26.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B, lo que permite una inferencia mucho más ligera que un modelo denso equivalente.

La relevancia de esta ficha radica en que es una versión optimizada específicamente para el stack MLX de Apple, con cuantización mixta NVFP4/MXFP8 en las capas de expertos y pesos bf16 o 8-bit en el resto. El repositorio ocupa 37,7 GB e incluye dos variantes, `native` (19,59 GB) y `q8` (18,12 GB), lo que facilita su despliegue en equipos con memoria unificada de 24-32 GB.

La arquitectura subyacente se identifica como `inkling2_loop`, derivada de thinkingmachines/Inkling-2-Mini, y requiere una rama no fusionada de mlx-lm (PR 2086) para su carga. La licencia es Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE, arquitectura `inkling2_loop` (derivada de Inkling-2-Mini) |
| Parametros totales | 26B (segun nomenclatura 26B-A3B) |
| Parametros activos | 3B (segun nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (capas 0-19 de expertos), MXFP8 (capas 20-23), bf16 en `native`; 8-bit affine grupo 64 en `q8` para atención, embeddings y LM head; visión en bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), dos carpetas: `native` y `q8` |

## Arquitectura y entrenamiento

El modelo base Tess-4.5-26B-A3B emplea una arquitectura MoE con 26.000 millones de parámetros totales y 3.000 millones activos por token. La variante publicada por Xylolabs se apoya en la arquitectura `inkling2_loop` presente en thinkingmachines/Inkling-2-Mini, implementada en mlx-lm mediante el PR 2086 (rama `inkling2-mini`). La cuantización es mixta: las capas de expertos 0-19 usan NVFP4, las capas 20-23 usan MXFP8, y el resto de componentes (atención, embeddings, LM head) permanecen en bf16 en la variante `native` o en 8-bit affine con grupo 64 en la variante `q8`. Los pesos de visión se mantienen en bf16 en ambas variantes.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta cuantización no documenta innovaciones adicionales más allá de la propia técnica de cuantización y del pipeline de evaluación de fidelidad frente a los pesos F32 (divergencia KL media y acuerdo top-1 sobre WikiText-2, chat y texto retenido).

## Capacidades

- Generación de texto en inglés con arquitectura MoE de activación dispersa (3B activos por token).
- Razonamiento y conversación multi-turno en inglés.
- Capacidad multimodal de visión: la model card menciona pesos de visión en bf16 dentro de las variantes, lo que indica soporte para entrada de imágenes, aunque no se detallan las tareas concretas.
- Ejecución nativa en Apple Silicon mediante MLX.
- No se documenta soporte explícito de tool calling, function calling ni modo agente en la información disponible.
- No se documenta modo de razonamiento extendido (etiquetas think) ni capacidades de audio.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el modelo puede ejecutarse con mlx-lm en equipos con 24-32 GB de memoria unificada gracias a las variantes de 18-19 GB, lo que lo hace adecuado para desarrollo y prototipado sin GPU dedicada.
- Asistentes conversacionales en inglés de uso personal o interno: la ventana de contexto no está documentada, pero el modelo está orientado a generación de texto conversacional.
- Evaluación de cuantizaciones: el repositorio incluye métricas de KL y acuerdo top-1 frente a F32, útil para investigadores que comparan técnicas de cuantización (NVFP4, MXFP8, 8-bit affine) en modelos MoE.
- Procesamiento de documentos con imágenes: la presencia de pesos de visión en bf16 permite tareas de descripción o extracción de información visual en inglés, siempre que la rama de mlx-lm instalada soporte el pipeline multimodal.
- Experimentación con arquitecturas MoE en MLX: la implementación `inkling2_loop` sirve como referencia para desarrolladores que quieran portar o adaptar modelos MoE a Apple Silicon.
- Despliegue en entornos con restricciones de memoria: la variante `q8` (18,12 GB) reduce el huella frente a `native` (19,59 GB) con una pérdida de fidelidad medida (KL 0,0030 frente a 0,0025 en WikiText-2), adecuada cuando la memoria es el factor limitante.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de cuantización (no benchmarks de tareas como MMLU o HumanEval):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs native | 19,59 GB | 0,0025 | 97,98% | 0,0102 | 97,51% | 0,0024 | 98,07% |
| Xylolabs Q8 | 18,12 GB | 0,0030 | 97,73% | 0,0131 | 97,30% | 0,0027 | 97,87% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 18,12 GB (variante `q8`) a 19,59 GB (variante `native`) solo para pesos; hay que añadir la memoria de activaciones y KV cache, por lo que se recomienda al menos 24-32 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M-series) con memoria unificada suficiente; el formato MLX está pensado para chips Apple. No se documenta soporte para GPU NVIDIA/AMD en esta variante.
- Cabe en consumer GPU: sí, en Mac con 24 GB o más de memoria unificada; no está pensado para GPUs de consumo NVIDIA en formato MLX.
- Opciones de despliegue: mlx-lm desde la rama `inkling2-mini` del PR 2086 (no fusionada), con `mlx_lm.generate`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-MLX (esta ficha) | 26B totales / 3B activos | no disponible | KL 0,0025-0,0030 vs F32; sin benchmarks de tareas | Apache-2.0 | Hugging Face, formato MLX |
| migtissera/Tess-4.5-26B-A3B | 26B totales / 3B activos | no disponible | no disponible | Apache-2.0 (segun modelo base) | Hugging Face, formato original |
| thinkingmachines/Inkling-2-Mini | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita a los modelos referenciados en la model card; no se dispone de datos de rendimiento ni de contexto de los modelos base para una comparación cuantitativa.

## Limitaciones y advertencias

- Solo soporta inglés según el campo `language`; no se documenta multilingüismo.
- La arquitectura `inkling2_loop` requiere una rama no fusionada de mlx-lm (PR 2086), lo que implica riesgo de cambios incompatibles y falta de soporte estable en producción.
- No hay benchmarks de tareas publicados, por lo que el rendimiento real en razonamiento, código o matemáticas no está verificado.
- La cuantización introduce pérdida de fidelidad medible frente a F32 (KL hasta 0,0131 en chat para la variante Q8), relevante en tareas sensibles a la precisión.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de Inkling-2-Mini, cuya licencia no está documentada en la información disponible.
- El tamaño del repo (37,7 GB) incluye ambas variantes; descargar solo una carpeta reduce el consumo.
- No se documenta soporte de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Tess-4.5-26B-A3B-MLX
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- PR de mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2086
- Rama de instalación: https://github.com/jundot/mlx-lm@inkling2-mini
- Repositorio de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
