# Sultang116/Qwen3-8B-AWQ-W3A16-PTQ-LSS

## Resumen

Qwen3-8B-AWQ-W3A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-8B, publicado por el usuario Sultang116 (repositorio anónimo asociado a un paper en revisión). Se trata de una cuantización de solo pesos en 3 bits (W3A16) mediante AWQ, generada con llm-compressor y empaquetada en formato compressed-tensors para su ejecución con vLLM. El objetivo declarado no es ofrecer un modelo de producción, sino servir como una celda de un grid experimental controlado que mide cómo la cuantización post-entrenamiento afecta al comportamiento de LLMs en tareas de simulación social.

El modelo base es Qwen3-8B, un transformer denso de 8.190.735.360 parámetros con licencia Apache-2.0. La cuantización reduce el peso del repositorio a 5,2 GB, lo que permite desplegarlo en GPUs de consumo con menos VRAM que el modelo en bfloat16, a costa de una degradación medible de la perplejidad (+41,45% en WikiText-2) y de la precisión en MMLU (recuperación del 83,42% respecto a bf16).

La relevancia de esta ficha es doble: por un lado, documenta un punto extremo del eje de cuantización (3 bits) que rara vez se publica con métricas de calidad explícitas; por otro, advierte de que se trata de un artefacto de investigación no evaluado para usos generales, con una receta reproducible y huellas de integridad verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantización weight-only W3A16 |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantización | AWQ 3-bit entero, grupo de tamaño 128, simétrico, observer memoryless_minmax; activaciones en bfloat16; `lm_head` excluido y mantenido en bfloat16 |
| Idiomas soportados | no disponible (los datos de calibración son C4 en inglés) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen3-8B original: un transformer denso decoder-only. Sobre esa base se aplica una cuantización post-entrenamiento AWQ de solo pesos a 3 bits enteros, con escala por grupo de 128 elementos, simetría y observer memoryless_minmax. Las activaciones permanecen en bfloat16, y la capa `lm_head` se excluye de la cuantización para preservar la calidad de la proyección final. El resultado se almacena en el formato `pack-quantized` de compressed-tensors.

La calibración usó C4 en inglés (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraídas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Los ajustes de AWQ incluyen `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm → q/k/v, v_proj → o_proj, post_attention_layernorm → gate/up, up_proj → down_proj). Durante la calibración se aplicó un cambio en memoria (`AWQModifier._run_samples` conserva solo `output[0]`), registrado en `agent38_build.json`. Las herramientas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0; la inferencia requiere vLLM 0.25.0, que para este ancho de bits selecciona `HummingLinearKernel` (el kernel Marlin de los checkpoints W8A16/W4A16 solo soporta 4 y 8 bits).

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3-8B, sujetos a la degradación introducida por la cuantización a 3 bits.
- Conocimiento multilingüe del modelo base, aunque no verificado en este checkpoint y con calibración exclusivamente en inglés.
- Ejecución compatible con vLLM mediante `vllm serve` o la API `LLM` de Python.
- No se documentan en la model card capacidades de tool calling, agentes, visión, audio ni modo thinking para este checkpoint concreto; deben asumirse las del modelo base, sin garantía de que sobrevivan a la cuantización.
- Uso previsto limitado a investigación sobre cuantización y simulación social (predicción de respuestas a encuestas y de efectos de tratamiento).

## Casos de uso

- Estudio de robustez de la cuantización: usar el checkpoint como celda W3A16 dentro del grid PTQ-LSS para medir la caída de calidad frente a bf16, W8A16, W6A16, W4A16 y W2A16 con la misma receta y datos de calibración.
- Simulación social con presupuesto de VRAM reducido: ejecutar experimentos de predicción de respuestas a encuestas donde el modelo actúa como agente encuestado, aprovechando los 5,2 GB de pesos para desplegar varias instancias en una sola GPU.
- Predicción de efectos de tratamiento: emplear el modelo para estimar respuestas contrafactuales en diseños experimentales, comparando los resultados con los del modelo bf16 para cuantificar el sesgo introducido por la cuantización.
- Reproducción de resultados: verificar el fingerprint `ckpt_sha` y los hashes de `SHA256SUMS` para garantizar que los experimentos se ejecutan sobre los mismos pesos.
- Despliegue de bajo coste en GPUs de consumo: servir el modelo con vLLM en una RTX 4090 o similar para tareas de generación de texto no críticas donde la pérdida de precisión sea aceptable.
- Docencia y experimentación con compressed-tensors: servir como ejemplo práctico de cómo empaquetar y ejecutar un checkpoint AWQ W3A16 con `HummingLinearKernel` en vLLM 0.25.0.

## Benchmarks y rendimiento

Los únicos datos publicados son perplejidad de tokens en WikiText-2 raw (ventanas no solapadas de 2048 tokens) y precisión MMLU 5-shot, comparados con el modelo base en bfloat16 en la misma revisión.

| Modelo | Perplejidad de tokens | Incremento de perplejidad | MMLU | Recuperación MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (W3A16) | 13,752 | +41,45% | 0,6251 | 83,42% |

No se han publicado resultados de HumanEval, GSM8K ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,2 GB de pesos más overhead de activaciones, caché KV y runtime de vLLM; en la práctica, entre 7 y 10 GB para contextos moderados (estimación, no dato publicado).
- GPU recomendadas: A100, H100 o L40S para producción; RTX 4090, RTX 3090 o GPUs con 12-16 GB para uso individual.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 y previsiblemente en GPUs de 12 GB con contexto limitado.
- Opciones de despliegue: vLLM 0.25.0 es el runtime documentado y el que activa `HummingLinearKernel`; no se documenta soporte para llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este modelo (W3A16) | 8,19 B | AWQ 3-bit | no disponible | 0,6251 | Apache-2.0 | Hugging Face (34 descargas) |
| Qwen3-8B (bf16) | 8,19 B | ninguna | no disponible | 0,7494 | Apache-2.0 | Hugging Face (oficial) |
| Otros checkpoints de la colección PTQ-LSS | 8,19 B | W8A16, W6A16, W4A16, W2A16 (RTN/GPTQ/AWQ) | no disponible | no disponible por checkpoint | Apache-2.0 | Hugging Face (colección) |

La comparación relevante es interna a la colección PTQ-LSS, ya que la model card no ofrece comparaciones con otras familias de modelos.

## Limitaciones y advertencias

- Degradación de calidad significativa: +41,45% de perplejidad en WikiText-2 y recuperación de solo el 83,42% de MMLU respecto a bf16; no es apto para tareas que exijan la precisión del modelo base.
- Artefacto de investigación: el autor declara explícitamente que no está ajustado ni evaluado para usos distintos de la simulación social; el paper está en revisión.
- Calibración solo en inglés (C4 en inglés): el comportamiento en castellano u otros idiomas no está verificado y puede degradarse más que en inglés.
- Riesgo de alucinación heredado de Qwen3-8B, potencialmente amplificado por la cuantización a 3 bits.
- Sesgos del modelo base no evaluados en este checkpoint.
- Dependencia estricta de vLLM 0.25.0 y del kernel `HummingLinearKernel`; otros runtimes pueden no cargar el formato `pack-quantized` correctamente.
- Licencia Apache-2.0 permite uso comercial, pero el autor no lo recomienda ni lo ha evaluado para producción.
- Repositorio con muy poca tracción (34 descargas, 0 likes) y creado en diciembre de 2026; sin mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-AWQ-W3A16-PTQ-LSS
- Colección PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Modelo base Qwen/Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Código del paper (repositorio anónimo): https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibración allenai/c4: https://huggingface.co/datasets/allenai/c4
