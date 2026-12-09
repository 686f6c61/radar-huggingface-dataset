# Sultang116/Llama-3.1-70B-Instruct-AWQ-W4A16-PTQ-LSS

## Resumen

Este checkpoint es una cuantización AWQ de solo pesos (W4A16) del modelo meta-llama/Llama-3.1-70B-Instruct, publicada por el usuario Sultang116 como parte de un estudio sobre el impacto de la cuantización post-entrenamiento (PTQ) en simulaciones sociales basadas en LLM. No es un modelo nuevo: es una variante comprimida del Llama 3.1 70B Instruct de Meta, orientada exclusivamente a investigación experimental, no a uso en producción general.

El modelo forma parte de una colección controlada ("PTQ-LSS") en la que se varía únicamente el método de cuantización (RTN, GPTQ, AWQ), el número de bits y el modelo base, manteniendo constante la receta, los datos de calibración y las versiones de herramientas. Esta reproducibilidad metodológica es el principal valor del checkpoint: permite aislar la cuantización como variable independiente en experimentos.

La relevancia es limitada y muy específica. Con solo 8 descargas y 0 likes en el momento de la consulta, y con un aumento de perplejidad del +18,57 % respecto al modelo base en bf16, no es un artefacto pensado para despliegues reales, sino una celda de una matriz experimental. La ficha siguiente lo describe con honestidad sobre sus fines y sus limitaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados con AWQ |
| Parametros totales | 11.193.820.256 (según safetensors del repo; el modelo base Llama 3.1 70B tiene ~70B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el base Llama 3.1 soporta 128K, pero no se confirma aquí) |
| Tipos de cuantizacion | AWQ W4A16: pesos int4, grupo de 128, simétrico, observer `memoryless_minmax`; activaciones en bf16; `lm_head` excluido en bf16 |
| Idiomas soportados | no disponible (calibración solo en inglés C4; el base es multilingüe) |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors, formato compressed-tensors `pack-quantized`; compatible con vLLM y kernel Marlin |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 70B Instruct: un transformer decoder-only denso de Meta, sin mezcla de expertos. Este checkpoint no entrena el modelo desde cero ni hace fine-tuning: aplica cuantización post-entrenamiento AWQ de solo pesos a 4 bits, manteniendo las activaciones en bfloat16. La receta AWQ usa `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm → q/k/v, v_proj → o_proj, post_attention_layernorm → gate/up, up_proj → down_proj), documentados en `recipe.yaml`.

La calibración se realizó con C4 en inglés (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens en ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verificó la carga y generación con vLLM 0.25.0 usando el kernel Marlin. El autor documenta además un cambio solo en memoria durante la calibración (`AWQModifier._run_samples` conserva únicamente `output[0]`), registrado en `agent30_build.json`, que no altera los valores de retorno. No hay RLHF ni DPO adicionales en este checkpoint: hereda el alineamiento del Instruct base.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del Llama 3.1 70B Instruct base.
- Seguimiento de instrucciones y diálogo multi-turno (capacidad del base, no reevaluada en este checkpoint).
- Generación de código y matemáticas (capacidad del base, no reevaluada aquí).
- Soporte de tool calling / function calling (capacidad del base, no verificada en esta cuantización).
- Capacidades multilingües del base Llama 3.1 (no obstante, la calibración AWQ se hizo solo en inglés, lo que puede degradar más el rendimiento en otros idiomas).
- No se documentan capacidades de visión, audio ni modo thinking en esta ficha.

## Casos de uso

- Estudio de cuantización como variable independiente: usar este checkpoint junto con las otras celdas de la colección PTQ-LSS para medir cómo AWQ W4A16 altera el comportamiento frente a RTN, GPTQ y bf16 en tareas de simulación social.
- Predicción de respuestas a encuestas: el autor lo emplea para tareas de survey-response, comparando la distribución de respuestas del modelo cuantizado con la del base en bf16.
- Estimación de efectos de tratamiento: experimentos de treatment-effect prediction donde se evalúa si la cuantización introduce sesgos sistemáticos en las conclusiones.
- Reproducibilidad metodológica: servir como referencia verificable (con `ckpt_sha` y `SHA256SUMS`) para replicar experimentos de PTQ en otras máquinas.
- Despliegue de bajo coste en investigación: al reducir los pesos a 4 bits, permite ejecutar un 70B en hardware más modesto que el bf16, útil para laboratorios con GPUs limitadas.
- Validación de pipelines vLLM + Marlin: probar la carga y generación con vLLM 0.25.0 y kernel Marlin en configuraciones de paralelismo (el autor usó PP=2 con Ray en dos NVIDIA GB10).

## Benchmarks y rendimiento

El único dato publicado en la model card es la perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Token PPL | Aumento de PPL |
|---|---|---|
| Llama-3.1-70B-Instruct (bf16) | 3,778 | — |
| Este modelo (AWQ W4A16) | 4,479 | +18,57 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 39,5 GB, por lo que se necesita al menos ~40 GB de VRAM para cargar los pesos en int4 (más overhead de KV cache y activaciones).
- GPU recomendadas: A100 80GB, H100 80GB, o configuraciones multi-GPU. El autor usó dos NVIDIA GB10 con pipeline parallelism (PP=2, Ray).
- Cabe en consumer GPU: no en una sola RTX 4090 (24 GB); requeriría al menos dos GPUs de 24 GB o una de 48 GB+.
- Opciones de despliegue: vLLM (verificado con la versión 0.25.0 y kernel Marlin); llama.cpp y Ollama no están confirmados para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | PPL (WikiText-2) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (AWQ W4A16) | ~70B (pesos int4) | no disponible | 4,479 | Llama 3.1 Community | Hugging Face |
| Llama-3.1-70B-Instruct (bf16) | ~70B | 128K | 3,778 | Llama 3.1 Community | Hugging Face (Meta) |
| Otras celdas PTQ-LSS (RTN/GPTQ) | ~70B | no disponible | no disponible | Llama 3.1 Community | Colección PTQ-LSS |

No se dispone de datos de benchmarks de tareas para comparar con alternativas como GPTQ o RTN del mismo base; la comparación se limita a la perplejidad publicada.

## Limitaciones y advertencias

- Checkpoint exclusivamente de investigación: el autor indica que no está ajustado ni evaluado para otros usos distintos de la simulación social.
- Degradación medible: +18,57 % de perplejidad frente al bf16, lo que implica pérdida de calidad en generación.
- Calibración solo en inglés (C4): el rendimiento en otros idiomas puede degradarse más que en inglés.
- Riesgo de alucinación: inherente al base Llama 3.1 70B, potencialmente amplificado por la cuantización.
- Sesgos: heredados del base y de los datos de calibración C4; no se documenta mitigación específica.
- Restricciones de licencia: Llama 3.1 Community License, con política de uso aceptable (Acceptable Use Policy) que debe respetarse para uso comercial.
- Baja tracción: 8 descargas y 0 likes; no hay evidencia de validación por terceros.
- El número de parámetros reportado por safetensors (11,2B) no coincide con el tamaño nominal del base (70B), probablemente por el empaquetado int4; conviene verificar la integridad con `ckpt_sha` antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-70B-Instruct-AWQ-W4A16-PTQ-LSS
- Colección PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-70B-Instruct
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Política de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
