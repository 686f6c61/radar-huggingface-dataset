# Sultang116/Qwen3-8B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-8B-GPTQ-W4A16-PTQ-LSS es una versión cuantizada del modelo Qwen3-8B de Alibaba Qwen, publicada por el usuario Sultang116 como parte de un conjunto controlado de checkpoints destinados al estudio del efecto de la cuantización post-entrenamiento (PTQ) en simulaciones sociales basadas en LLM. No se trata de un modelo nuevo, sino de un derivado del Qwen3-8B original en precisión bfloat16, convertido a 4 bits mediante GPTQ con cuantización solo de pesos (W4A16) y formato compressed-tensors.

El checkpoint forma parte de una cuadrícula experimental (colección PTQ-LSS) en la que todos los modelos se generan con la misma receta, datos de calibración y versiones de herramientas, variando únicamente el método (RTN, GPTQ, AWQ), el ancho de bits y el modelo base. Esto permite usar la cuantización como variable independiente en experimentos reproducibles.

Con 8.190.735.360 parámetros totales y un repositorio de 6,1 GB, el modelo está pensado para cargarse con vLLM 0.25.0 o superior y servir como referencia de calidad frente al modelo base. Su relevancia es metodológica: documenta de forma explícita la receta de cuantización, la huella de integridad del checkpoint y la degradación medida en perplejidad y MMLU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | GPTQ W4A16: pesos int4, grupo 128, simetrico, observer memoryless_minmax; activaciones en bfloat16; lm_head excluido en bfloat16 |
| Idiomas soportados | no disponible en la informacion proporcionada (calibracion en ingles C4) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-8B original, un transformer decoder-only denso de aproximadamente 8.190 millones de parámetros. Este checkpoint no introduce cambios arquitectónicos: es una cuantización post-entrenamiento del modelo base en la revisión `b968826d9c46dd6066d109eabc6255188de91218`.

La cuantización se realizó con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, aplicando GPTQ con pesos int4 agrupados de 128 en 128, simétricos, con observer `memoryless_minmax`, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. Las activaciones permanecen en bfloat16 (esquema weight-only), y la capa `lm_head` se mantiene en bfloat16 para preservar la calidad de la distribución de salida. Los datos de calibración son 128 secuencias de 2048 tokens extraídas de C4 en inglés (`en/c4-train.00000-of-01024.json.gz`), siguiendo el cargador estándar del paper de GPTQ.

El checkpoint incluye metadatos de integridad: un fingerprint `ckpt_sha` (`7a4763936f9238ac9a5845b759103d8a641cb699e2ea2df035d99320e82945d6`) calculado sobre los ficheros del checkpoint y hashes SHA-256 por fichero en `SHA256SUMS`, lo que permite verificar la reproducibilidad de los experimentos.

## Capacidades

- Generación de texto y razonamiento general, heredados del Qwen3-8B base. El autor no documenta ni evalúa capacidades específicas más allá de MMLU y perplejidad.
- Respuesta a preguntas de conocimiento (MMLU 5-shot), con una recuperación del 97,93 % respecto al modelo en bfloat16.
- Generación de código y matemáticas: capacidades propias del modelo base, no verificadas en esta ficha.
- Soporte de tool calling y function calling: no documentado en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado en la información proporcionada.
- Capacidades multilingües: no documentadas; la calibración se hizo exclusivamente con texto en inglés.
- Modo thinking: no documentado en esta ficha (el modelo base Qwen3 lo incorpora, pero no se verifica aquí).
- Capacidades de visión o audio: no disponibles en este checkpoint.

## Casos de uso

- Estudio de cuantización post-entrenamiento: servir como celda de control en experimentos que comparan GPTQ W4A16 con RTN, AWQ y el modelo bf16, midiendo el impacto en perplejidad y precisión. Es el uso previsto explícito del autor.
- Simulación social y predicción de respuestas a encuestas: el checkpoint se produjo para medir cómo la cuantización altera el comportamiento del LLM en tareas de simulación social y estimación de efectos de tratamiento; se usaría como réplica cuantizada del modelo base en dichos experimentos.
- Despliegue con vLLM en entornos con memoria limitada: al ocupar 6,1 GB en disco y pesos int4, permite servir un modelo de 8B en GPUs con menos VRAM que la versión bf16, usando `vllm serve Sultang116/Qwen3-8B-GPTQ-W4A16-PTQ-LSS`.
- Evaluación de robustez de pipelines de inferencia: útil para comprobar que herramientas como vLLM 0.25.0 cargan y generan correctamente con el formato compressed-tensors `pack-quantized`.
- Reproducibilidad de investigación: gracias a `recipe.yaml`, `agent30_build.json`, `SHA256SUMS` y `ckpt_sha`, permite replicar exactamente el proceso de cuantización en otros modelos de la misma familia.
- Benchmarking de calidad tras cuantización: comparar la recuperación de MMLU (97,93 %) y el incremento de perplejidad (+2,81 %) frente a otras técnicas de cuantización en el mismo modelo base.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Modelo | Perplejidad (WikiText-2, tokens) | Incremento de PPL | MMLU 5-shot | Recuperación MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (GPTQ W4A16) | 9,996 | +2,81 % | 0,7339 | 97,93 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, MT-Bench, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos int4 ocupan aproximadamente 4,1 GB; con overhead de activaciones, KV cache y runtime de vLLM, se recomienda un mínimo de 8-10 GB de VRAM para contextos moderados.
- GPU recomendadas: A100 (40/80 GB), H100, L40S o RTX 4090 para servir con vLLM; también cabe en GPUs consumer de 12-16 GB (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080) con contextos reducidos.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más de VRAM, siempre que el contexto y el tamaño de lote sean moderados.
- Opciones de despliegue: vLLM 0.25.0 o superior es la vía documentada y verificada. El formato compressed-tensors `pack-quantized` no es directamente compatible con llama.cpp ni con Ollama sin conversión previa a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (Qwen3-8B GPTQ W4A16) | 8,19 B | no disponible | 0,7339 | Apache-2.0 | safetensors compressed-tensors |
| Qwen/Qwen3-8B (bf16) | 8,19 B | no disponible | 0,7494 | Apache-2.0 | safetensors bf16 |
| Otras celdas de la colección PTQ-LSS (RTN, AWQ, 8 bits) | 8,19 B | no disponible | no disponible | Apache-2.0 | safetensors compressed-tensors |

La comparación más directa es con el modelo base en bf16: la cuantización W4A16 reduce el tamaño de pesos aproximadamente a la cuarta parte con una pérdida de 1,55 puntos porcentuales en MMLU y un incremento de perplejidad del 2,81 %. El autor no publica comparaciones con otros modelos de 8B de la competencia.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no está ajustado ni evaluado para usos distintos de la simulación social y el estudio de cuantización.
- Degradación medible frente a bf16: +2,81 % de perplejidad y una recuperación de MMLU del 97,93 %, lo que implica una pérdida de precisión no despreciable en tareas sensibles.
- Calibración solo en inglés (C4): el comportamiento en otros idiomas puede degradarse más que en inglés, y no se documentan idiomas soportados.
- Riesgo de alucinación: inherente al modelo base; la cuantización puede amplificarlo en tareas de conocimiento factual, aunque no se han publicado evaluaciones específicas.
- Sesgos: no documentados en la información proporcionada; se heredan los del modelo base Qwen3-8B.
- Compatibilidad limitada: el formato compressed-tensors `pack-quantized` requiere vLLM u otro runtime compatible con compressed-tensors; no es directamente utilizable en llama.cpp u Ollama.
- Licencia Apache-2.0: permite uso comercial, pero al ser un derivado del Qwen3-8B conviene revisar las condiciones del modelo base y citar adecuadamente.
- Popularidad muy baja (27 descargas, 0 likes): no hay validación comunitaria independiente de su comportamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-GPTQ-W4A16-PTQ-LSS
- Colección PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Repositorio de código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibración C4: https://huggingface.co/datasets/allenai/c4
