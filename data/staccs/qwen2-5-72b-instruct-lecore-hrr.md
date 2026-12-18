# staccs/Qwen2.5-72B-Instruct-lecore-hrr

## Resumen

`staccs/Qwen2.5-72B-Instruct-lecore-hrr` es un experimento de investigación publicado en Hugging Face por el usuario `staccs` que propone sustituir la atención completa de `Qwen/Qwen2.5-72B-Instruct` por un mecanismo híbrido de ventana deslizante (W=256) más un estado recurrente basado en representaciones reducidas holográficas (HRR) con compuertas. El objetivo es conseguir memoria de decodificación O(1) respecto a la longitud de contexto, en lugar de una caché KV que crece linealmente.

El repositorio no contiene pesos del modelo base ni checkpoints convertidos: solo incluye `hrr_gates.pt` (5,4 MB con los parámetros entrenados de las compuertas), código de entrenamiento e inferencia (`hrr_swa.py`, `gated_scan_triton.py`, `bigjob.py`) y un registro de entrenamiento. La destilación se hizo sobre 450 pasos y 0,92 M de tokens, con una pérdida KD mediana de 0,0683 en los últimos 10 pasos registrados.

El propio autor declara que el modelo no es utilizable todavía: la recuperación de passkeys falla y la puerta `forward-reads-circuit` está en estado `fail`. Es relevante como artefacto de investigación sobre atención de memoria constante, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen2 (`Qwen2ForCausalLM`) con atención sustituida por ventana deslizante (W=256) + estado recurrente HRR con compuertas |
| Parametros totales | 72B (heredados del modelo base; no se incluyen pesos en el repo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el mecanismo propuesto es de memoria constante, pero no se especifica el contexto máximo efectivo) |
| Tipos de cuantizacion | no disponible (la model card menciona "HRR gates" como tipo de cuantización, sin más detalle) |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (formato declarado del modelo base); el repo solo contiene `hrr_gates.pt` en PyTorch |

## Arquitectura y entrenamiento

La propuesta sustituye cada capa de atención completa de Qwen2.5-72B-Instruct por `HRRSWAAttention(old, cfg, window=256)`, que combina una softmax de ventana deslizante fija de 256 tokens con un estado recurrente HRR (holographic reduced representation) controlado por compuertas. El estado de atención resultante ocupa 3,3 MB independientemente de la longitud de contexto, según el autor. El kernel de escaneo con compuertas está implementado en Triton (`gated_scan_triton.py`) y se reporta como 10 veces más rápido que el bucle en Python, reduciendo el uso de memoria de 75 GB a 42 GB durante el entrenamiento.

El entrenamiento es una destilación pura: se carga una copia del modelo base, se congela como profesor con su atención original y se entrenan únicamente los nuevos parámetros HRR (theta, beta, hnorm, mix). Se registran 450 pasos, 0,92 M de tokens vistos, 384 tok/s de throughput y 40,1 minutos de tiempo total. La pérdida KD mínima alcanzada es 0,0364 y la mediana de los últimos 10 pasos registrados es 0,0683. El autor advierte que la pérdida es ruidosa entre pasos y que la mediana es la métrica comparable. No se modifican los pesos del modelo base.

## Capacidades

- Generación de texto en inglés (heredada del modelo base, aunque el swap de atención no está validado).
- Razonamiento, código y matemáticas: capacidades teóricas del base Qwen2.5-72B-Instruct, no verificadas en este checkpoint.
- Tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no verificado; la recuperación de passkeys falla según el autor.
- Capacidades multilingües: limitadas a inglés según la model card.
- Memoria de atención constante (3,3 MB) independiente del contexto: única capacidad técnica verificada.
- Modo de pensamiento (etiquetas think), visión o audio: no disponible.

## Casos de uso

- Investigación sobre atención de memoria constante: el repositorio sirve como base reproducible para estudiar el compromiso entre memoria O(1) y calidad, comparando la pérdida de destilación frente a la atención completa del modelo base.
- Experimentos de destilación de atención: el código `bigjob.py` y `hrr_swa.py` permiten replicar el pipeline profesor-alumno sobre otros modelos Qwen2 con ventana deslizante configurable.
- Evaluación de kernels Triton: `gated_scan_triton.py` puede reutilizarse para medir rendimiento de escaneos con compuertas en GPUs con soporte Triton.
- Benchmarking de operadores HRR: el par de referencia `staccs/lecore-303m-rerun` permite comparar softmax frente a HRR con compuertas en un modelo pequeño (303M) antes de escalar.
- Estudio de fallos de recuperación de información: el fallo documentado en passkey recall es un caso de análisis para entender qué información se pierde al comprimir la caché KV en un estado recurrente.
- Prototipado de inferencia de contexto largo en entornos con VRAM limitada: si el mecanismo se validara, permitiría decodificar secuencias largas sin crecimiento de caché KV; hoy es solo una hipótesis de trabajo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible para este checkpoint. El autor reporta métricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Pasos | 450 |
| Tokens vistos | 0,92 M |
| Throughput | 384 tok/s |
| Tiempo total | 40,1 min |
| Perdida KD (mediana últimos 10 pasos) | 0,0683 |
| Perdida KD (mínima) | 0,0364 |

Como referencia del operador HRR en un modelo pequeño (`staccs/lecore-303m-rerun`, 303M parámetros, 1B tokens), el autor reporta que gated-HRR empeora la pérdida de validación un 41,5% respecto a softmax (4,5138 frente a 3,1902; 6,5120 frente a 4,6025 bits/byte).

## Requisitos de hardware

- VRAM para inferencia: no disponible para este checkpoint, porque no hay pesos convertidos en el repositorio. El modelo base Qwen2.5-72B-Instruct en bf16 requiere aproximadamente 144 GB de VRAM; en cuantización de 4 bits, del orden de 40-45 GB.
- GPU recomendadas: para el base en bf16, múltiples A100 80GB o H100 80GB; para cuantización de 4 bits, una A100 80GB o dos RTX 4090 de 24 GB.
- Cabe en GPU de consumo: el base en cuantización de 4 bits puede caber en una RTX 4090 de 24 GB solo con cuantizaciones agresivas y offloading; no hay pesos GGUF publicados en este repo.
- Opciones de despliegue: no disponible para este checkpoint. El código usa PyTorch y Triton; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el entrenamiento reporta 384 tok/s; no hay mediciones de inferencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Mecanismo de atención | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|
| `staccs/Qwen2.5-72B-Instruct-lecore-hrr` | 72B (base) | no disponible | SWA (W=256) + HRR con compuertas | other | No (solo compuertas) |
| `Qwen/Qwen2.5-72B-Instruct` | 72B | 128K tokens (según documentación de Qwen) | Atención completa con RoPE | Qwen License | Sí (safetensors, GGUF) |
| `staccs/lecore-303m-rerun` | 303M | no disponible | Softmax vs gated-HRR (comparativa) | no disponible | Sí (experimento pequeño) |

No se dispone de otros modelos comparables con el mismo mecanismo HRR en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene pesos del modelo convertido: no se puede ejecutar como modelo de generación de texto.
- La puerta `forward-reads-circuit` está en estado `fail`; el autor declara explícitamente que "no es un modelo utilizable todavía".
- La recuperación de passkeys falla, lo que indica pérdida de información relevante en la compresión del estado de atención.
- El operador HRR con compuertas empeora la pérdida de validación un 41,5% frente a softmax en el experimento de 303M, según el propio autor.
- El entrenamiento es muy corto (0,92 M de tokens, 450 pasos), insuficiente para converger.
- Licencia "other": no se especifican términos de uso comercial; hay que consultar el repositorio del modelo base Qwen2.5-72B-Instruct para las restricciones heredadas.
- Solo se declara soporte de inglés.
- El repositorio incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra, según la model card.
- Las afirmaciones de la model card anterior sobre circuitos SHA-256, QWork/1 o Leanify/1 están retiradas por el autor para este commit.
- Riesgo de alucinación: no evaluado; el modelo base Qwen2.5-72B-Instruct tiene riesgos conocidos de alucinación, agravados por la destilación incompleta.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Qwen2.5-72B-Instruct-lecore-hrr
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-72B-Instruct
- Experimento de referencia HRR en 303M: https://huggingface.co/staccs/lecore-303m-rerun
- Experimento HRR sobre GPT-2: https://huggingface.co/staccs/lecore-hrr-gpt2
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor: https://fullstacc.fun
