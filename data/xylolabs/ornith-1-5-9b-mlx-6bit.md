# Xylolabs/Ornith-1.5-9B-MLX-6bit

## Resumen

Ornith-1.5-9B-MLX-6bit es una cuantizacion en 6 bits del modelo ornith-ai/Ornith-1.5-9B, preparada por Xylolabs para su ejecucion con MLX, la libreria de computacion de Apple para su silicio M-series. El modelo base es un transformer denso de 9.000 millones de parametros disenado para despliegue eficiente en una sola GPU (o en dispositivos Apple via MLX) y desarrollado por Ornith AI como continuacion de Ornith-1.0, que a su vez parte de Qwen3.5 y Gemma4 con pretraining y post-training adicionales.

La relevancia de esta variante reside en la cuantizacion de 6 bits con group_size=64 aplicada mediante OBS/GPTQ, que reduce el peso del checkpoint a 7,566 GB manteniendo una divergencia KL de 0,005471 frente a la referencia PyTorch BF16 en WikiText-2 (80x512) y una tasa de concordancia top-1 del 96,83%. Incluye un drafter MTP de 291 MB (`model-mtp.safetensors`) que habilita decodificacion especulativa en `oMLX >= 0.8.6rc1`, y va licenciada bajo MIT, lo que permite uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con capas GatedDeltaNet (hibrido attention/linear attention, segun los tensores de precision) |
| Parametros totales | 9B (nominal, segun el nombre del modelo); no disponible el recuento exacto verificado |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit affine (group_size=64) en pesos de proyeccion; BF16/FP32 en pesos de normalizacion y parametros de GatedDeltaNet; variantes MLX 4-bit y 8-bit publicadas por separado |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), 7,566 GB; drafter MTP adicional de 290 MB en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 9B con una combinacion de atencion estandar y capas con mecanismo GatedDeltaNet, un tipo de linear attention (segun los tensores `GatedDeltaNet A_log/dt_bias/conv1d` listados en el mapa de precision, que se mantienen en BF16/FP32). El checkpoint original de Ornith-1.5-9B se desarrollo a partir de Ornith-1.0, que era a su vez una continuacion de Qwen3.5 y Gemma4 con pretraining continuo, mid-training y post-training adicional. Segun la model card del modelo base, Ornith-1.5 amplia un ciclo de auto-mejora end-to-end que optimiza conjuntamente generacion de tareas, construccion de scaffolds y rollouts de solucion mediante aprendizaje por refuerzo, en lugar de usar un conjunto fijo de tareas curadas por humanos.

Esta variante MLX no es un reentrenamiento: es una cuantizacion de los pesos `489cb97981b8` mediante OBS/GPTQ con 6 bits affine y group_size=64, manteniendo afinada la precision de los pesos de normalizacion y de los parametros especificos de GatedDeltaNet. Se publica junto a versiones 4-bit y 8-bit y a un drafter MTP de 290 MB con 29 tensores `language_model.mtp.*` para decodificacion especulativa.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tipo `conversational`).
- Codigo, razonamiento y tareas de resolucion de problemas mejoradas respecto a Ornith-1.0 mediante RL y generacion automatica de tareas (segun la model card del modelo base).
- Soporte de tool calling / function calling y agentes multi-paso: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: idiomas no disponibles.
- Decodificacion especulativa mediante MTP drafter opcional en `oMLX >= 0.8.6rc1` (`mtp_enabled = true`).
- Capacidades de vision o audio: no disponible.

## Casos de uso

- Despliegue local en Mac con Apple Silicon: el formato MLX y el tamano de 7,5 GB permiten ejecutar el modelo en portatiles con memoria unificada de 16 GB o superior, integrado con `mlx-lm` o `oMLX`.
- Asistentes conversacionales de codigo en entorno de desarrollo: el modelo base se entrena con foco en codigo y razonamiento; la cuantizacion 6-bit conserva el 96,83% de concordancia top-1 respecto a BF16, adecuada para autocompletado y revision en IDE.
- Servicios de generacion de texto de baja latencia en una sola GPU: con 7,6 GB de pesos cabe en GPUs consumer y se puede servir via `mlx-lm` o `oMLX`, con decodificacion especulativa MTP para reducir la latencia por token.
- Experimentacion academica de agentes auto-mejorantes: el modelo base incorpora optimizacion por RL de generacion de tareas y scaffolds, y esta variante reduce costes de inferencia para evaluar politicas y rollouts.
- Prototipado rapido de pipelines de razonamiento: el checkpoint de 6 bits preserva el 97,86% de concordancia top-1 en chat frente a BF16, suficiente para evaluar sobre datos de conversacion antes de pasar a la version 8-bit.
- Educacion y pruebas de concepto en entornos sin GPU dedicada: MLX funciona en CPU y GPU de Apple Silicon, lo que permite portar prototipos a hardware portatil.

## Benchmarks y rendimiento

Resultados de la cuantizacion frente a la referencia PyTorch BF16 (8-bit evaluado en `fp16`) en `mlx-lm` con decodificacion greedy:

| Precision | Tamano (GB) | WikiText-2 KL | Top-1 WikiText-2 | Chat KL | Top-1 chat | Held-out KL | Top-1 held-out | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit (esta) | 7,566 | 0,005471 | 96,83% | 0,003193 | 97,86% | 0,004809 | 97,25% | 6/7 |
| MLX 8-bit | 9,805 | 0,002737 | 97,41% | 0,001107 | 98,42% | 0,001484 | 98,12% | no disponible |
| MLX 4-bit | 5,431 | 0,046265 | 90,18% | 0,032751 | 92,47% | 0,046145 | 90,61% | 6/7 |

La referencia BF16 obtiene 6/7 en el answer check. La model card del modelo base menciona una tabla comparativa con Ornith-1.0-9B, Qwen3.5-9B, Qwen3.6-35B-A3B y Gemma-4-31B, pero los valores numericos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- Tamano del checkpoint: 7,566 GB en disco; inferencia viable en memoria unificada de 16 GB o superior en Apple Silicon (pesos mas KV cache y overhead de MLX).
- GPU recomendadas para el modelo base en PyTorch: no disponible en la informacion; el modelo base es de 9B denso en BF16, lo que requiere aproximadamente 18-20 GB de VRAM (estimacion por los parametros), fuera de GPU consumer de 24 GB en BF16 pero dentro de A100, H100 o RTX 4090 en cuantizaciones de menor precision.
- Cabe en GPU consumer: la variante MLX 6-bit esta pensada para Apple Silicon; en GPU NVIDIA, segun la informacion, no hay conversiones listadas.
- Despliegue: `mlx-lm` (`mlx_lm.generate`) y `oMLX >= 0.8.6rc1` con MTP; vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles; el drafter MTP habilita decodificacion especulativa para mejorar la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-9B-MLX-6bit | 9B denso | no disponible | MIT | Top-1 96,83% en WikiText-2 (frente a BF16) | HF, MLX |
| Ornith-1.5-9B-MLX-8bit | 9B denso | no disponible | MIT | Top-1 97,41%; 9,805 GB | HF, MLX |
| Ornith-1.5-9B-MLX-4bit | 9B denso | no disponible | MIT | Top-1 90,18%; 5,431 GB | HF, MLX |
| Qwen3.5-9B (mencionado como base) | 9B denso | no disponible | no disponible | no disponible | no disponible |

La model card del modelo base incluye una comparativa frente a Ornith-1.0-9B, Qwen3.5-9B, Qwen3.6-35B-A3B y Gemma-4-31B, pero no se aportan cifras numericas en la informacion disponible.

## Limitaciones y advertencias

- Solo ejecutable en MLX; no hay conversiones GGUF ni safetensors estandar publicadas en la informacion, lo que limita su uso fuera de Apple Silicon.
- La cuantizacion introduce perdida de fidelidad: la KL media en WikiText-2 es de 0,005471 frente a 0,002737 en 8-bit y 0,046265 en 4-bit; el answer check es 6/7, uno menos que BF16.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de seguridad, sesgos ni toxicidad en la informacion proporcionada.
- La ventana de contexto y los idiomas soportados no estan documentados en esta ficha; no se puede valorar el rendimiento en documentos largos o lenguas distintas del ingles.
- La licencia MIT permite uso comercial sin restricciones, pero es la del modelo base; no hay restricciones adicionales documentadas.
- El drafter MTP solo funciona en `oMLX >= 0.8.6rc1`; en `mlx-lm` estandar la decodificacion especulativa no esta habilitada.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-6bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Variante 8-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ornith-1.5-9B-MLX-4bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-mlx-6bit/
- MLX-LM: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Ornith-1.5: https://ornith.ai/ornith_1_5.html
