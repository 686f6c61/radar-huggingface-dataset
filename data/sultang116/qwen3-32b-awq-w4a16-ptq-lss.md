# Sultang116/Qwen3-32B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-32B-AWQ-W4A16-PTQ-LSS es una cuantización de solo pesos (weight-only, W4A16) del modelo Qwen/Qwen3-32B, publicada por el usuario Sultang116. El checkpoint se ha generado con AWQ (Activation-aware Weight Quantization) mediante llm-compressor 0.14.0.1 y se distribuye en el formato `pack-quantized` de compressed-tensors, listo para cargarse en vLLM. No es un modelo nuevo: es un derivado cuantizado del Qwen3-32B original, con los pesos de las capas lineales en enteros de 4 bits y activaciones en bfloat16.

La relevancia de esta publicación es acotada y muy específica: el autor la creó como artefacto de investigación para estudiar cómo la cuantización post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de modelos usados en simulación social, concretamente en tareas de predicción de respuestas a encuestas y de efectos de tratamiento. No está ajustado ni evaluado para otros usos, y la propia model card lo declara explícitamente como checkpoint de investigación.

El modelo hereda la arquitectura y capacidades de Qwen3-32B (transformer denso de 32.762.123.264 parámetros según safetensors, con licencia Apache-2.0), pero con un peso en disco de unos 19,2 GB gracias a la cuantización a 4 bits. El contexto, los idiomas y el pipeline no se detallan en la información disponible de esta ficha, por lo que se remiten al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen/Qwen3-32B); pesos lineales cuantizados con AWQ |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | AWQ W4A16: pesos int4, group size 128, simetrico, observer `memoryless_minmax`; activaciones bfloat16; `lm_head` excluido (bfloat16) |
| Idiomas soportados | no disponible (heredados del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; compatible con vLLM (kernel Marlin) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización post-entrenamiento del Qwen3-32B, un transformer denso de aproximadamente 32,8 mil millones de parámetros. La cuantización aplica AWQ con pesos de 4 bits en formato entero, agrupados de 128 en 128, simétricos y con observer `memoryless_minmax`. Las activaciones se mantienen en bfloat16 (A16), de modo que solo se comprimen los pesos. La capa `lm_head` queda excluida de la cuantización y se conserva en bfloat16. El almacenamiento usa el formato `pack-quantized` de compressed-tensors 0.19.0.

El proceso de calibración usó C4 en inglés (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens tomadas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Los ajustes de AWQ incluyen `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm → q/k/v, v_proj → o_proj, post_attention_layernorm → gate/up, up_proj → down_proj). Durante la calibración se aplicó un cambio en memoria (`AWQModifier._run_samples` conserva solo `output[0]`, sin alterar los valores de retorno), documentado en `agent30_build.json`. La receta exacta está en `recipe.yaml` y los metadatos de construcción en `agent30_build.json`.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del Qwen3-32B base, aunque el autor no las evalúa ni las garantiza en esta versión cuantizada.
- Código y matemáticas: presumiblemente presentes por herencia del modelo base; no verificadas en esta ficha.
- Tool calling / function calling: no documentado en la información disponible para este checkpoint.
- Agentes y razonamiento multi-paso: no documentado; el autor lo orienta a simulación social, no a agentes.
- Capacidades multilingües: no disponibles en la ficha; el modelo base es multilingüe, pero la calibración se hizo solo con C4 en inglés.
- Capacidades especiales (thinking mode, visión, audio): no documentadas para este checkpoint.
- Inferencia eficiente: compatible con vLLM 0.25.0 y kernel Marlin, lo que permite servir el modelo con memoria reducida.

## Casos de uso

- Investigación sobre cuantización post-entrenamiento: el caso de uso declarado por el autor. Sirve para medir cómo AWQ W4A16 altera el comportamiento del Qwen3-32B en tareas de simulación social (predicción de respuestas a encuestas y de efectos de tratamiento) frente al modelo en bfloat16.
- Reproducción de estudios de PTQ: el checkpoint incluye `recipe.yaml`, `agent30_build.json`, `SHA256SUMS` y un fingerprint `ckpt_sha`, lo que permite reproducir y auditar la receta de cuantización en un pipeline de investigación.
- Servicio de inferencia con memoria reducida: al ocupar unos 19,2 GB en disco y usar pesos int4, puede desplegarse con `vllm serve` en GPUs donde el Qwen3-32B en bfloat16 no cabría, manteniendo un aumento de perplejidad medido de solo +4,50 % en WikiText-2.
- Comparación de métodos de cuantización: útil como punto de referencia AWQ frente a RTN y GPTQ a 4 y 8 bits dentro de un mismo estudio, ya que el autor lo generó junto a esas variantes.
- Prototipado de tareas de generación de texto en inglés: dado que la calibración usó C4 en inglés, es razonable usarlo en prototipos en ese idioma, siempre validando la calidad frente al modelo base.
- Evaluación de robustez de kernels: sirve para probar la carga y generación con vLLM 0.25.0 y el kernel Marlin en un entorno controlado, verificando la integridad de los pesos mediante los hashes SHA-256.

## Benchmarks y rendimiento

El autor solo publica perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Qwen3-32B (bf16) | 7,608 | — |
| Este modelo (AWQ W4A16) | 7,950 | +4,50 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 19,2 GB en int4; con overhead de activaciones, KV cache y contexto, se recomienda al menos 24 GB de VRAM para contextos moderados.
- GPU recomendadas: A100 (40/80 GB), H100, L40S y RTX 4090 (24 GB) para contextos cortos o moderados.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen ajustado; en GPUs de 16 GB no es viable sin reducir contexto.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor); llama.cpp, Ollama y TGI no están documentados para este formato `pack-quantized`.
- Latencia y throughput: no disponibles; el formato W4A16 con Marlin reduce el ancho de banda de memoria frente a bf16, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-32B AWQ W4A16) | 32,76 B | no disponible | AWQ int4, W4A16 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-32B (bf16) | 32,76 B | no disponible en esta ficha | bf16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-32B (GPTQ, RTN) | 32,76 B | no disponible | int4/int8 | Apache-2.0 | no disponible en esta busqueda |

## Limitaciones y advertencias

- Checkpoint de investigación: el autor declara explícitamente que no está ajustado ni evaluado para usos distintos de la simulación social; no debe asumirse calidad equivalente al modelo base en otras tareas.
- Pérdida de calidad medible: +4,50 % de perplejidad en WikiText-2 respecto a bf16; en tareas sensibles puede ampliarse la degradación.
- Calibración solo en inglés (C4): el comportamiento en otros idiomas no está validado y puede degradarse más que en inglés.
- Sesgos y alucinaciones: no evaluados en esta ficha; hereda los del Qwen3-32B base, no documentados aquí.
- Licencia: Apache-2.0 heredada del modelo base; permite uso comercial, pero el autor no garantiza idoneidad para producción.
- Formato específico: `pack-quantized` de compressed-tensors está pensado para vLLM; otros runtimes pueden no cargarlo directamente.
- Sin métricas de throughput ni latencia publicadas; el rendimiento real dependerá del hardware y del kernel Marlin.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Código del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibración: https://huggingface.co/datasets/allenai/c4
