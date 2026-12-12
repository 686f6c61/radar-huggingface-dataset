# Sultang116/Qwen3-32B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-32B-AWQ-W4A16-PTQ-LSS es una cuantización de solo pesos (weight-only) del modelo Qwen/Qwen3-32B, publicada por el usuario Sultang116. No se trata de un modelo nuevo entrenado desde cero, sino de un checkpoint derivado que aplica cuantización AWQ a 4 bits sobre los pesos del transformer original, manteniendo las activaciones en bfloat16 (esquema W4A16). El resultado es un artefacto de aproximadamente 19,2 GB que reduce de forma sustancial el espacio en disco y la VRAM necesaria frente a los pesos en bfloat16 del modelo base.

El checkpoint forma parte de una colección controlada de experimentos (PTQ-LSS) diseñada para estudiar cómo la cuantización post-entrenamiento afecta al comportamiento de modelos de lenguaje empleados en simulación social, por ejemplo en tareas de predicción de respuestas a encuestas y de efectos de tratamiento. Todos los checkpoints de la colección se generaron desde los modelos base en bfloat16 con la misma receta, datos de calibración y versiones de herramientas, variando únicamente el método (RTN, GPTQ, AWQ), el número de bits y el modelo base.

El modelo hereda la arquitectura y las capacidades del Qwen3-32B original (32.762.123.264 parámetros), pero su propósito declarado es exclusivamente de investigación. No está ajustado ni evaluado para otros usos, y su calidad se documenta mediante perplejidad en WikiText-2: 7,950 frente a 7,608 del base en bfloat16, un incremento del 4,50%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | AWQ W4A16: pesos int4, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-32B) |
| Formato de pesos | safetensors con compressed-tensors pack-quantized; compatible con vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-32B, un transformer decoder-only denso de unos 32,7 mil millones de parámetros. Este checkpoint no entrena el modelo: aplica cuantización post-entrenamiento AWQ sobre los pesos en bfloat16 de la revisión `9216db5781bf21249d130ec9da846c4624c16137` del modelo base. Los pesos se almacenan como enteros de 4 bits con estrategia de grupo de tamaño 128 y simetría, mientras que las activaciones permanecen en bfloat16. La capa `lm_head` se excluye de la cuantización y se mantiene en bfloat16.

La calibración se realizó con C4 en inglés (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), empleando 128 secuencias de 2048 tokens extraídas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Los ajustes AWQ incluyen `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj). Las herramientas utilizadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verificó con vLLM 0.25.0 usando el kernel Marlin. Durante la calibración se aplicó un cambio solo en memoria en `AWQModifier._run_samples` (conservar únicamente `output[0]`), registrado en `agent30_build.json`.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3-32B original, aunque el autor no las reevalúa en este checkpoint.
- Código y matemáticas: presumiblemente equivalentes al base, sin evaluación específica publicada para esta cuantización.
- Tool calling y function calling: no evaluado en este checkpoint; depende del soporte del modelo base.
- Razonamiento multi-paso y uso como agente: no evaluado en este checkpoint.
- Capacidades multilingües: no documentadas para esta cuantización; los idiomas no están listados.
- Modo thinking: no se documenta en la model card de esta cuantización.
- Inferencia eficiente con vLLM: soportada explícitamente, incluido el kernel Marlin.
- Simulación social: uso previsto declarado, orientado a experimentos de predicción de respuestas a encuestas y efectos de tratamiento.

## Casos de uso

- Estudio de cuantización post-entrenamiento: el caso principal. Permite comparar el comportamiento de AWQ W4A16 frente a RTN, GPTQ y el base en bfloat16 dentro de una misma rejilla experimental, manteniendo constantes receta, calibración y herramientas.
- Simulación social con modelos de lenguaje: el checkpoint se construyó para medir cómo la cuantización altera tareas de predicción de respuestas a encuestas y de efectos de tratamiento, donde pequeñas variaciones de comportamiento pueden sesgar los resultados.
- Despliegue con vLLM en entornos con VRAM limitada: al reducir los pesos a 4 bits, permite servir un modelo de 32B en GPUs donde el bfloat16 no cabría, usando `vllm serve` con el kernel Marlin.
- Reproducibilidad de experimentos: el repositorio incluye `SHA256SUMS`, `recipe.yaml` y `agent30_build.json`, lo que facilita verificar la integridad de los ficheros y reproducir la receta exacta.
- Evaluación de degradación por cuantización: el dato de perplejidad (+4,50% en WikiText-2) sirve como referencia para decidir si el ahorro de memoria compensa la pérdida de calidad en una aplicación concreta.
- Prototipado de pipelines de inferencia: útil para validar integraciones con vLLM y compressed-tensors antes de comprometerse con un despliegue en producción sobre pesos completos.
- Benchmarking comparativo de kernels: permite medir el rendimiento del kernel Marlin con esta configuración concreta (grupo 128, simétrico, lm_head en bf16) frente a otras alternativas de cuantización.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2 raw) | Incremento de PPL |
|---|---|---|
| Qwen3-32B (bf16) | 7,608 | — |
| Qwen3-32B-AWQ-W4A16-PTQ-LSS | 7,950 | +4,50% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La perplejidad se midió sobre ventanas no solapadas de 2048 tokens del test raw de WikiText-2, siguiendo el protocolo de los papers de GPTQ y AWQ.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,2 GB en pesos cuantizados a 4 bits; en la práctica se necesita espacio adicional para el contexto KV cache y las activaciones en bfloat16, por lo que un despliegue realista requiere bastante más que esos 19,2 GB.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs profesionales de 40-80 GB (A100 40/80 GB, H100) con margen para contexto; en GPUs de consumo de 24 GB (RTX 3090/4090) el margen sería muy ajustado o insuficiente según la longitud de contexto.
- ¿Cabe en GPU de consumo? No confirmado. Los pesos solos ocupan cerca de 19,2 GB, lo que deja poco espacio para KV cache en tarjetas de 24 GB.
- Opciones de despliegue: vLLM 0.25.0 es la opción validada por el autor (`vllm serve Sultang116/Qwen3-32B-AWQ-W4A16-PTQ-LSS`), con kernel Marlin. No se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | PPL WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-32B-AWQ-W4A16-PTQ-LSS | 32,7B | no disponible | AWQ W4A16, grupo 128 | 7,950 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-32B (bf16) | 32,7B | no disponible | ninguna (bf16) | 7,608 | Apache-2.0 | Hugging Face |
| Otros checkpoints de la colección PTQ-LSS (RTN, GPTQ) | 32,7B y otros | no disponible | RTN / GPTQ, 8 y 4 bits | no disponible en esta ficha | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de terceros en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint exclusivamente de investigación: el autor declara que no está ajustado ni evaluado para otros usos distintos de la simulación social.
- Pérdida de calidad medible: +4,50% de perplejidad en WikiText-2 respecto al base en bfloat16; el impacto en tareas concretas (razonamiento, código, matemáticas) no está evaluado.
- Calibración solo en inglés (C4 en): el comportamiento en otros idiomas puede degradarse de forma no medida.
- Idiomas soportados no documentados para esta cuantización.
- Longitud de contexto no indicada en la model card del checkpoint; debe consultarse la del modelo base.
- Riesgo de alucinación: inherente al modelo base y no reevaluado tras la cuantización.
- Sesgos: no documentados para este checkpoint; hereda los del Qwen3-32B original.
- Licencia Apache-2.0 heredada, lo que permite uso comercial, pero el autor no garantiza idoneidad para producción.
- Dependencia de versiones concretas: validado con vLLM 0.25.0, compressed-tensors 0.19.0 y llm-compressor 0.14.0.1; otras versiones pueden no cargar el formato pack-quantized correctamente.
- Popularidad muy baja (25 descargas, 0 likes) y fecha de creación futura en los metadatos; conviene verificar la integridad con `SHA256SUMS` y `ckpt_sha` antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Colección PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
