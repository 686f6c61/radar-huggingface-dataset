# Sultang116/Qwen3-8B-AWQ-W3A16-PTQ-LSS

## Resumen

Qwen3-8B-AWQ-W3A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-8B, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion de solo pesos (weight-only) mediante AWQ a 3 bits, manteniendo las activaciones en bfloat16 (esquema W3A16). El modelo base Qwen3-8B, desarrollado por Alibaba Qwen, es un transformer denso de aproximadamente 8.190 millones de parametros con licencia Apache-2.0.

El objetivo de este checkpoint no es el uso general, sino servir como material de un estudio academico (paper bajo revision) sobre como la cuantizacion post-entrenamiento afecta al comportamiento de modelos usados en simulacion social, en tareas como prediccion de respuestas a encuestas y estimacion de efectos de tratamiento. Forma parte de una extension de anchos de bit (W6A16, W3A16, W2A16) de los checkpoints principales W8A16 y W4A16.

La relevancia de esta ficha es doble: por un lado documenta una tecnica concreta de cuantizacion extrema (3 bits) sobre un modelo de 8B; por otro, cuantifica con rigor el coste en calidad que implica, con un aumento de perplejidad del 41,45 % y una recuperacion de MMLU del 83,42 % respecto al modelo base en bfloat16. El repositorio ocupa 5,2 GB y esta pensado para ejecutarse con vLLM 0.25.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado con AWQ weight-only |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | W3A16 (pesos int de 3 bits, grupo de tamano 128, simetrico; activaciones bfloat16) |
| Idiomas soportados | no disponible en la informacion proporcionada (calibracion en ingles C4) |
| Licencia | apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors, compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo base Qwen3-8B es un transformer denso de aproximadamente 8.190 millones de parametros. Sobre el se aplica una cuantizacion AWQ de solo pesos: los pesos se almacenan como enteros de 3 bits con estrategia de grupo (group size 128) y esquema simetrico, usando el observador `memoryless_minmax`. Las activaciones no se cuantizan y permanecen en bfloat16. La capa `lm_head` se excluye de la cuantizacion y se conserva en bfloat16.

El proceso de calibracion uso `llm-compressor 0.14.0.1` y `compressed-tensors 0.19.0`, con datos de C4 en ingles (128 secuencias de 2048 tokens, ventanas aleatorias de 2048 tokens siguiendo el cargador C4 del paper de GPTQ). Los ajustes AWQ incluyen `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto entre capas de normalizacion y proyecciones q/k/v, o_proj, gate/up y down_proj. No se realizo entrenamiento adicional ni ajuste fino: es una cuantizacion post-entrenamiento (PTQ). Durante la calibracion se aplico un cambio solo en memoria en `AWQModifier._run_samples`, registrado en `agent38_build.json`.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-8B, degradados por la cuantizacion a 3 bits.
- Generacion de codigo y matematicas (capacidades del modelo base, con perdida de calidad medible).
- Soporte de tool calling / function calling (heredado del modelo base; no validado en este checkpoint).
- Razonamiento multi-paso y uso en agentes (heredado; no evaluado en este checkpoint).
- Capacidades multilingues del modelo base (no documentadas especificamente para este checkpoint).
- Modo thinking del modelo base Qwen3 (etiquetas think), sujeto a la degradacion por cuantizacion.
- No se documentan capacidades de vision ni audio en la informacion proporcionada.

## Casos de uso

- Investigacion en cuantizacion post-entrenamiento: el proposito declarado del checkpoint es medir como la cuantizacion weight-only (RTN, GPTQ, AWQ a 8, 6, 4, 3 y 2 bits) altera el comportamiento de LLM en simulacion social. Se usaria como una de las condiciones experimentales frente al modelo bf16.
- Simulacion social y prediccion de respuestas a encuestas: el checkpoint sirve para comparar la fidelidad de las respuestas generadas por el modelo cuantizado frente al base en tareas de survey-response, midiendo el desplazamiento inducido por la cuantizacion.
- Estimacion de efectos de tratamiento: dentro del mismo estudio, para evaluar si la cuantizacion a 3 bits preserva la capacidad de razonamiento causal necesaria en la prediccion de treatment effects.
- Despliegue con vLLM en entornos con memoria limitada: al ocupar 5,2 GB, permite servir un modelo de 8B en GPUs con menos VRAM que el checkpoint bf16, usando `vllm serve Sultang116/Qwen3-8B-AWQ-W3A16-PTQ-LSS`.
- Pruebas de robustez de kernels de cuantizacion: con este ancho de bit vLLM selecciona `HummingLinearKernel` para compressed-tensors WNA16 (el kernel Marlin solo soporta 4 y 8 bits), por lo que sirve para validar esa ruta de ejecucion.
- Reproducibilidad de experimentos: el repositorio incluye `recipe.yaml`, `agent38_build.json` y `SHA256SUMS` con huellas por fichero y `ckpt_sha`, lo que permite reproducir y verificar el build en un pipeline de investigacion.

## Benchmarks y rendimiento

Datos publicados en la model card (perplejidad de tokens sobre WikiText-2 raw test, ventanas no solapadas de 2048 tokens; MMLU 5-shot):

| Modelo | PPL de tokens | Aumento de PPL | MMLU | Recuperacion de MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| este modelo (W3A16) | 13,752 | +41,45 % | 0,6251 | 83,42 % |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 5,2 GB, por lo que los pesos en 3 bits caben en torno a 5-6 GB; a ello hay que sumar la cache KV y el overhead del runtime de vLLM, que dependen de la longitud de contexto y del batch.
- GPU recomendadas: cualquier GPU con al menos 8-12 GB de VRAM para contextos moderados; A100 y H100 para mayor throughput y contextos largos.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas (por ejemplo, RTX 3060 Ti, RTX 3070, RTX 4060 Ti, RTX 4070 y superiores), siempre que la cache KV quepa en la VRAM restante.
- Opciones de despliegue: vLLM 0.25.0 es el runtime documentado; con este ancho de bit se selecciona `HummingLinearKernel` para compressed-tensors WNA16. No se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | PPL WikiText-2 | MMLU | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-8B (bf16) | ~8,19B | ninguna | no disponible | 9,722 | 0,7494 | Apache-2.0 |
| Qwen3-8B-AWQ-W3A16-PTQ-LSS | ~8,19B | W3A16 (AWQ) | no disponible | 13,752 | 0,6251 | Apache-2.0 |
| Checkpoints W8A16 / W4A16 del mismo estudio | ~8,19B | W8A16 / W4A16 | no disponible | no disponible | no disponible | Apache-2.0 |

No se dispone de datos de perplejidad ni MMLU de los checkpoints W8A16 y W4A16 en la informacion proporcionada; la model card solo indica que este W3A16 forma parte de su extension de anchos de bit.

## Limitaciones y advertencias

- Degradacion de calidad significativa: +41,45 % de perplejidad y recuperacion de MMLU del 83,42 % respecto al bf16; no es adecuado como sustituto directo del modelo base en tareas sensibles a la precision.
- Checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para otros usos distintos de la simulacion social. No debe usarse en produccion sin evaluacion propia.
- Sesgos: no documentados para este checkpoint; hereda los del modelo base, no evaluados aqui.
- Riesgo de alucinacion: no medido en la informacion disponible; previsiblemente mayor que en el modelo bf16 por la cuantizacion a 3 bits.
- Idiomas: la calibracion se realizo solo con C4 en ingles; el comportamiento multilingue no esta validado y puede degradarse de forma desigual.
- Licencia: Apache-2.0, heredada del modelo base, permite uso comercial, pero la falta de evaluacion fuera del estudio desaconseja su uso en produccion.
- Runtime: requiere vLLM 0.25.0 y la ruta `HummingLinearKernel`; el kernel Marlin no soporta 3 bits, lo que limita las alternativas de despliegue.
- Fecha de creacion del repositorio (2026-12-08) posterior a la fecha de referencia habitual; conviene verificar la integridad con `SHA256SUMS` y `ckpt_sha` antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-AWQ-W3A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio (anonimo, en revision): https://anonymous.4open.science/r/ptq-lss-6112
