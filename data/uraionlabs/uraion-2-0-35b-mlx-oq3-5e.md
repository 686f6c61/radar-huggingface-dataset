# UraionLabs/Uraion-2.0-35B-MLX-oQ3.5e

## Resumen

Uraion 2.0 35B MLX oQ3.5e es una cuantización de precisión mixta en formato MLX del modelo Uraion-2.0-35B, desarrollado por UraionLabs. Está pensada para ejecutarse en Apple Silicon (Mac con memoria unificada) mediante el runtime oMLX/MLX, con un peso total en disco de 31,83 GB y 4,48 bits por peso (BPW) efectivos. La cuantización se generó directamente desde el checkpoint BF16 sin cuantizar usando la cuantización por matriz de importancia `oQe` de oMLX 0.8.10.dev2 (`group_size=64`, bfloat16, calibración BF16 por capas en streaming).

El modelo base es un MoE de 35B parámetros con 3B activos (35B-A3B) de la familia Qwen4, con arquitectura DeltaNet y ventana de contexto de 1M tokens. Está orientado a código, ingeniería de software, agentes, tool calling, razonamiento y matemáticas, con un modo de razonamiento conciso que reduce el consumo de tokens de thinking. La ficha actual cubre la build oQ3.5e, una de las nueve variantes cuantizadas de la familia.

La relevancia de esta build reside en el equilibrio entre tamaño y fidelidad: con 31,83 GB en disco y unos 19,02 GB residentes con la tabla PLE mapeada en SSD, se puede ejecutar en Macs de 32 GB de memoria unificada, con una divergencia Top-1% del 11,90% y un incremento de perplejidad del +1,08% respecto al BF16 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con DeltaNet, transformer híbrido |
| Parametros totales | 35B (etiqueta 35b-a3b; recuento sin verificar) |
| Parametros activos | 3B (etiqueta 35b-a3b) |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | oQ3.5e (precisión mixta, imatrix, group_size=64, 4,48 BPW efectivos) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 31,83 GB en disco |

## Arquitectura y entrenamiento

El modelo base Uraion-2.0-35B emplea una arquitectura MoE de la familia Qwen4 con mecanismo DeltaNet y una ventana de contexto de 1M tokens. La build oQ3.5e es una cuantización de precisión mixta realizada con la herramienta `oQe` de oMLX 0.8.10.dev2, que utiliza una matriz de importancia (imatrix) calculada con calibración BF16 en streaming por capas, con `group_size=64` y pesos en bfloat16. El resultado son 31,83 GB de pesos en disco, 19,02 GB residentes cuando la tabla PLE se mapea en SSD mediante `qwen4_ple_ssd_offload`, y 4,48 BPW efectivos.

La fidelidad de la cuantización se evaluó sobre un conjunto fijo y público de 64 secuencias de 512 tokens (32.704 posiciones de predicción del siguiente token) extraído de WikiText-2 test, MBPP test y MMLU STEM test, comparando contra logits de referencia BF16 en float32. Para esta build, la divergencia Top-1% es del 11,90%, la KLD media es de 0,1252 nats y el incremento de perplejidad es del +1,08% respecto a la referencia (PPL de referencia: 4,872). No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo de pensamiento conciso (etiquetas think) y reducción del consumo de tokens de razonamiento (según la model card del modelo base, −39,5% en tareas evaluadas).
- Generación de código y tareas de ingeniería de software (SWE).
- Razonamiento matemático y científico (GPQA, HumanEval, MMLU STEM según las etiquetas del repositorio).
- Tool calling y function calling.
- Uso como agente y razonamiento multi-paso (agentic coding).
- Contexto largo de hasta 1M tokens.
- Ejecución local en Apple Silicon con memoria unificada (privacidad de datos).
- Soporte en runtime oMLX/MLX y mlx-lm/mlx-vlm.

## Casos de uso

- Asistente de programación local en Mac: el modelo se ejecuta con MLX en Apple Silicon y permite autocompletado, refactorización y revisión de código sin enviar datos a la nube, gracias a sus 35B parámetros totales y 1M de contexto.
- Agente de ingeniería de software en pipelines de CI/CD: el soporte de tool calling y razonamiento multi-paso permite integrar el modelo en flujos de resolución de incidencias y generación de parches, con un modo de razonamiento conciso que ahorra tokens.
- Atención al cliente multi-turno con contexto largo: la ventana de 1M tokens permite mantener conversaciones extensas con historial de tickets y documentación adjunta sin truncar.
- Análisis de repositorios completos: la ventana de 1M tokens permite cargar un repositorio mediano y responder preguntas sobre arquitectura, dependencias y errores.
- Generación de código en producción con function calling: el modelo puede invocar APIs y herramientas externas dentro de pipelines automatizados, reduciendo el coste de inferencia gracias a los 3B parámetros activos.
- Razonamiento matemático y científico en local: útil para investigadores que necesitan ejecutar tareas de matemáticas (GPQA, MMLU STEM) en un Mac sin conexión.
- Prototipado de agentes privados: adecuado para desarrolladores que necesitan un agente local con razonamiento y tool calling en un entorno sin acceso a internet.

## Benchmarks y rendimiento

Los benchmarks del modelo base se midieron con `llama.cpp b13733` sobre `UD-IQ4_XS` + delta float32 exacto, en una NVIDIA L4 de 24 GB, con `temperature = 0.0`, `seed = 42`, `reasoning_effort = high`, 1 muestra por ítem, `max_tokens = 6144` en un turno y 4.096 por turno en SWE. No se volvieron a ejecutar sobre esta build MLX.

| Benchmark (referencia del padre) | Items | Uraion 2.0 35B | Qwen4-35B-A3B | Delta tokens de thinking |
|---|---:|---:|---:|---:|
| Overall multi-dominio held-out | 500 | 85,2% (426/500) | 80,8% (404/500) | −39,5% |

Métricas de fidelidad de cuantización de esta build (oQ3.5e):

| Métrica | Valor |
|---|---:|
| Size (GB) | 31,83 |
| BPW | 4,48 |
| Mean KLD | 0,1252 |
| Top-1% Div. | 11,90% |
| ΔPPL | +1,08% |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 19,02 GB residentes con `qwen4_ple_ssd_offload` (tabla PLE mapeada en SSD) y 31,83 GB de pesos en disco; se recomienda 32 GB+ de memoria unificada para macOS y KV cache.
- GPU recomendadas: Apple Silicon (M-series) con Metal y memoria unificada; no está pensado para GPUs NVIDIA o AMD.
- Cabe en Macs de 32 GB de memoria unificada o superiores.
- Opciones de despliegue: oMLX (runtime recomendado), MLX, mlx-lm y mlx-vlm.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uraion 2.0 35B MLX oQ3.5e | 35B (3B activos) | 1M | 85,2% overall (referencia del padre) | Apache 2.0 | MLX (Hugging Face) |
| Uraion 2.0 35B MLX oQ4e | 35B (3B activos) | 1M | KLD 0,0563, ΔPPL +0,53% | Apache 2.0 | MLX (Hugging Face) |
| Uraion 2.0 35B GGUF | 35B (3B activos) | 1M | No disponible | Apache 2.0 | GGUF (Hugging Face) |
| Qwen4-35B-A3B | 35B (3B activos) | 1M | 80,8% overall | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en castellano no está garantizado.
- La cuantización oQ3.5e introduce una divergencia Top-1% del 11,90% y un aumento de perplejidad del +1,08% respecto al BF16, por lo que puede degradar tareas sensibles a precisión.
- Sacrifica fidelidad frente a oQ4e (KLD 0,0563 vs 0,1252); oQ4e es el punto de partida recomendado según la model card.
- Requiere mapeo de la tabla PLE en SSD (`qwen4_ple_ssd_offload`) para mantenerse en 19,02 GB residentes; sin él, la memoria necesaria aumenta.
- Exclusivo para Apple Silicon / Metal; no funciona en GPUs NVIDIA (para eso existe la variante GGUF).
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación para esta build.
- El estado del modelo es experimental según las etiquetas del repositorio.
- Los benchmarks del padre se midieron sobre una cuantización GGUF en hardware distinto, por lo que su rendimiento en MLX oQ3.5e no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base y del repositorio.

## Enlaces

- Repositorio del modelo: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3.5e
- Modelo base BF16: https://huggingface.co/UraionLabs/Uraion-2.0-35B
- Repositorio GGUF: https://huggingface.co/UraionLabs/Uraion-2.0-35B-GGUF
- Colección Uraion-2.0: https://huggingface.co/collections/UraionLabs/uraion-20-6b369436e4e58d34941122d7
- Licencia: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3.5e/blob/main/LICENSE
- Información de cuantización: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3.5e/blob/main/quantization_info.json
- Fidelidad de cuantización: https://huggingface.co/UraionLabs/Uraion-2.0-35B-MLX-oQ3.5e/blob/main/quant_fidelity.json
- Web de Uraion Labs: https://uraionlabs.com/
