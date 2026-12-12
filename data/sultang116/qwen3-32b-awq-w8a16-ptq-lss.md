# Sultang116/Qwen3-32B-AWQ-W8A16-PTQ-LSS

## Resumen

Qwen3-32B-AWQ-W8A16-PTQ-LSS es una cuantización AWQ de solo pesos (W8A16) del modelo Qwen/Qwen3-32B, publicada por el usuario Sultang116. No se trata de un modelo nuevo, sino de un checkpoint derivado cuyo objetivo es servir como celda de un experimento controlado sobre el impacto de la cuantización post-entrenamiento (PTQ) en simulaciones sociales basadas en LLM. Forma parte de la colección PTQ-LSS, donde todos los checkpoints se generan desde los modelos base en bfloat16 con la misma receta, datos de calibración y versiones de herramientas, variando únicamente el método (RTN, GPTQ, AWQ), el número de bits y el modelo base.

La relevancia de esta ficha es doble: por un lado, documenta una técnica de compresión (AWQ 8 bits con activaciones en bf16) que reduce el peso del modelo respecto al bf16 original manteniendo la calidad; por otro, ejemplifica una práctica metodológica rigurosa para estudios de cuantización, con fingerprint del checkpoint, hashes por fichero y receta reproducible. El modelo base Qwen3-32B es un transformer denso de la familia Qwen3, aunque los detalles de arquitectura, contexto e idiomas no se detallan en la información proporcionada.

El checkpoint está pensado exclusivamente para investigación y no ha sido ajustado ni evaluado para otros usos. Su licencia Apache-2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-32B; detalles no disponibles) |
| Parametros totales | 9.601.701.760 (según safetensors del checkpoint cuantizado) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | AWQ W8A16: pesos int8, grupo de 128, simétrico, observer memoryless_minmax; activaciones bf16; lm_head en bf16 |
| Idiomas soportados | No disponibles (calibración en inglés C4) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con compressed-tensors `pack-quantized`; librería vllm |

## Arquitectura y entrenamiento

El checkpoint es una cuantización de solo pesos del Qwen3-32B original. La receta AWQ emplea pesos de 8 bits enteros con estrategia de grupo (group size 128), simetría y observer `memoryless_minmax`, con `duo_scaling: true` y `n_grid: 20`. Las activaciones permanecen en bfloat16 y la capa `lm_head` se mantiene en bf16 para preservar la calidad de la proyección final. El formato de almacenamiento es `pack-quantized` de compressed-tensors, y se ha verificado su carga y generación con vLLM 0.25.0 usando el kernel Marlin.

La calibración se realizó con datos C4 en inglés (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraídas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. El checkpoint incluye un fingerprint (`ckpt_sha`) y hashes SHA-256 por fichero para verificar integridad. No se dispone de información sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la documentación proporcionada.

## Capacidades

Las capacidades específicas del modelo base Qwen3-32B no se detallan en la información disponible. A partir de la naturaleza del checkpoint y de la información proporcionada, cabe señalar:

- Generación de texto autoregresiva, heredada del modelo base Qwen3-32B.
- Inferencia con vLLM mediante el kernel Marlin, verificada en la versión 0.25.0.
- Compatibilidad con el ecosistema compressed-tensors para carga de pesos cuantizados.
- Capacidades multilingües, de razonamiento, código o tool calling: no disponibles en la documentación de este checkpoint (dependen del modelo base, no evaluadas aquí).
- Uso previsto: simulación social y predicción de respuestas a encuestas y efectos de tratamiento, en el marco de un estudio comparativo de cuantización.

## Casos de uso

- Estudio de cuantización controlada: servir como celda AWQ 8 bits dentro de la colección PTQ-LSS para comparar el efecto de RTN, GPTQ y AWQ a 8 y 4 bits sobre tareas de simulación social, usando el bf16 como referencia.
- Predicción de respuestas a encuestas: emplear el modelo para generar respuestas sintéticas de agentes en encuestas, comparando la distribución obtenida con la del modelo bf16 para medir la degradación inducida por la cuantización.
- Estimación de efectos de tratamiento en simulaciones: usar el checkpoint como generador de resultados contrafactuales en experimentos de simulación social, aprovechando que su perplejidad en WikiText-2 es prácticamente idéntica a la del bf16 (7.607 frente a 7.608).
- Despliegue de bajo coste en investigación: servir el modelo con vLLM en una GPU única para experimentos a gran escala donde el ahorro de memoria del int8 permite mayor paralelismo o lotes más grandes.
- Reproducibilidad metodológica: reutilizar la receta (`recipe.yaml`), los datos de calibración y el fingerprint del checkpoint como base para replicar el experimento o auditar los resultados.
- Validación de pipelines de cuantización: usar el checkpoint como caso de prueba para verificar que una infraestructura de serving (vLLM + Marlin + compressed-tensors) carga correctamente pesos W8A16 y produce salidas coherentes.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw) | Incremento de PPL |
|---|---|---|
| Qwen3-32B (bf16) | 7.608 | — |
| Este modelo (AWQ W8A16) | 7.607 | -0.01% |

La perplejidad se midió sobre el test raw de WikiText-2 con ventanas no solapadas de 2048 tokens, siguiendo la metodología de los papers de GPTQ y AWQ. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 34,8 GB, por lo que se necesita al menos una GPU con 40 GB de memoria para cargar los pesos completos con overhead de activaciones y caché KV.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB. En GPUs consumer de 24 GB (RTX 4090) no cabe el checkpoint completo en una sola unidad.
- Cabe en consumer GPU: no en una sola RTX 4090; requeriría reparto entre varias GPUs o una cuantización adicional a 4 bits.
- Opciones de despliegue: vLLM (verificado con 0.25.0 y kernel Marlin), mediante `vllm serve Sultang116/Qwen3-32B-AWQ-W8A16-PTQ-LSS` o la API `LLM` de vLLM. No se documenta soporte para llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AWQ W8A16) | 9.601.701.760 (safetensors) | No disponible | AWQ int8, grupo 128, W8A16 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-32B (bf16) | No disponible en la información | No disponible | bf16 | Apache-2.0 | Hugging Face |
| Otros checkpoints PTQ-LSS (RTN, GPTQ a 8 y 4 bits) | Variable según celda | No disponible | RTN / GPTQ / AWQ | Apache-2.0 | Colección PTQ-LSS |

No se dispone de datos de benchmarks comparativos con modelos de la misma categoría distintos de los de la propia colección.

## Limitaciones y advertencias

- Checkpoint de investigación: no ha sido ajustado ni evaluado para usos distintos de la simulación social; su uso en producción no está validado.
- Calibración únicamente en inglés (C4): el comportamiento en otros idiomas puede degradarse respecto al bf16, aunque no se aportan mediciones.
- Sesgos y alucinaciones: no se documentan análisis específicos; hereda los sesgos del modelo base Qwen3-32B, no evaluados en esta ficha.
- La perplejidad prácticamente idéntica al bf16 en WikiText-2 no garantiza el mismo comportamiento en tareas de razonamiento, código o generación larga; la evaluación se limita a PPL.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor declara el checkpoint como no evaluado para producción.
- Integridad: el fingerprint `ckpt_sha` se calculó sobre el fichero de build original, no sobre el `agent30_build.json` subido (que difiere solo en rutas absolutas); conviene verificar los hashes con `SHA256SUMS`.
- No se especifican longitud de contexto ni idiomas soportados en la model card, lo que limita la planificación de despliegues con requisitos de contexto largo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-AWQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Colección PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
