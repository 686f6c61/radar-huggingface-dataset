# Sultang116/Qwen3-8B-AWQ-W6A16-PTQ-LSS

## Resumen

Qwen3-8B-AWQ-W6A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-8B de Alibaba Qwen, publicado por el usuario Sultang116 como artefacto de investigacion para un estudio sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulacion social basada en LLM. Se trata de una cuantizacion AWQ weight-only de 6 bits en pesos (W6A16), con activaciones en bfloat16, generada con llm-compressor 0.14.0.1 y almacenada en formato compressed-tensors `pack-quantized`, pensada para ejecutarse con vLLM 0.25.0.

El modelo conserva la arquitectura del Qwen3-8B original (transformer denso de 8.190.735.360 parametros) y hereda su licencia Apache-2.0. Su relevancia es fundamentalmente metodologica: forma parte de una extension de bit-width (W6A16, W3A16, W2A16) de los checkpoints principales W8A16/W4A16, y busca medir como la cuantizacion a distintos anchos afecta a tareas de simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento) frente al modelo base en bfloat16.

No es un modelo afinado ni evaluado para usos generales; la model card lo declara explicitamente como checkpoint de investigacion (paper en revision). Aun asi, al estar construido sobre Qwen3-8B, conserva las capacidades del modelo base, incluido el modo de razonamiento con etiquetas think, soporte multilingue y contexto largo, aunque el autor no las revalida en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-8B), cuantizacion AWQ weight-only |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-8B base) |
| Tipos de cuantizacion | AWQ W6A16: pesos int6, group size 128, simetrico, observer `memoryless_minmax`; activaciones bfloat16; `lm_head` en bfloat16; formato compressed-tensors `pack-quantized` |
| Idiomas soportados | no disponibles en la informacion proporcionada (heredados del Qwen3-8B base) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-8B) |
| Formato de pesos | safetensors (compressed-tensors `pack-quantized`), repo de 7,8 GB |

## Arquitectura y entrenamiento

El checkpoint no entrena el modelo desde cero: parte de la revision `b968826d9c46dd6066d109eabc6255188de91218` de Qwen/Qwen3-8B y aplica cuantizacion AWQ de 6 bits en pesos con activaciones en bfloat16. Los pesos se cuantizan en enteros de 6 bits con estrategia de grupo (group size 128), simetria activada y observer `memoryless_minmax`; la capa `lm_head` se excluye y se mantiene en bfloat16. La receta AWQ usa `duo_scaling: true` y `n_grid: 20`, con los mapeos de smoothing por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), documentados en `recipe.yaml`.

La calibracion se realizo sobre C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. Durante la calibracion se aplico un cambio solo en memoria en `AWQModifier._run_samples` (conservar unicamente `output[0]`, sin alterar valores de retorno), registrado en `agent38_build.json`. El checkpoint incluye huella de integridad `ckpt_sha` y hashes SHA-256 por fichero en `SHA256SUMS`. Con este ancho de bits, vLLM selecciona el kernel `HummingLinearKernel` para compressed-tensors WNA16, ya que el kernel Marlin usado en los checkpoints W8A16/W4A16 solo soporta pesos de 4 y 8 bits.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-8B base, incluido el modo de razonamiento con etiquetas think.
- Generacion de codigo y matematicas: no revalidadas por el autor en esta ficha; disponibles por herencia del modelo base.
- Soporte de tool calling / function calling: no documentado en esta ficha; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado en esta ficha.
- Capacidades multilingues: no documentadas en esta ficha; el modelo base es multilingue.
- Capacidad especial: cuantizacion W6A16 optimizada para inferencia con vLLM 0.25.0 mediante `HummingLinearKernel`.
- Integridad verificable: hashes SHA-256 por fichero y fingerprint del checkpoint.

## Casos de uso

- Investigacion en cuantizacion post-entrenamiento: usar este checkpoint como punto intermedio W6A16 en la curva de degradacion (8, 6, 4, 3 y 2 bits) para medir perplexity y precision en tareas de simulacion social frente al modelo bf16.
- Simulacion social y prediccion de encuestas: replicar los experimentos del paper (prediccion de respuestas a encuestas y de efectos de tratamiento) comparando este checkpoint con el base en bfloat16 y con las variantes W8A16/W4A16.
- Despliegue con vLLM en produccion de bajo coste: servir el modelo con `vllm serve Sultang116/Qwen3-8B-AWQ-W6A16-PTQ-LSS` para obtener un ahorro de memoria frente a bf16 manteniendo una perplexity casi identica (9,749 frente a 9,722 en WikiText-2).
- Evaluacion de kernels de cuantizacion: estudiar el comportamiento de `HummingLinearKernel` en vLLM 0.25.0 con pesos de 6 bits, un ancho que Marlin no soporta, y comparar throughput y latencia con las variantes de 4 y 8 bits.
- Generacion de texto asistida en entornos con VRAM limitada: usar el checkpoint cuantizado para tareas de generacion y razonamiento donde el Qwen3-8B en bf16 no cabe o es demasiado costoso, aceptando la perdida marginal de calidad documentada.
- Reproducibilidad de experimentos: verificar la integridad del checkpoint mediante `SHA256SUMS` y `ckpt_sha` antes de incluirlo en pipelines de evaluacion comparativa de metodos de cuantizacion (RTN, GPTQ, AWQ).

## Benchmarks y rendimiento

Resultados publicados en la model card (perplexity de tokens en WikiText-2 raw test con ventanas no solapadas de 2048 tokens, y MMLU 5-shot):

| Modelo | PPL de tokens | Incremento de PPL | MMLU | Recuperacion de MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (W6A16) | 9,749 | +0,28% | 0,7501 | 100,10% |

No se han publicado en la informacion disponible resultados de HumanEval, GSM8K ni de las tareas de simulacion social objeto del estudio.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 7,8 GB en pesos; con overhead de activaciones, KV cache y runtime de vLLM se recomienda al menos 10-12 GB de VRAM para contexto moderado.
- GPU recomendadas: A100, H100, L40S y GPUs de datacenter con al menos 16 GB; el kernel `HummingLinearKernel` de vLLM 0.25.0 es el soportado para este ancho de 6 bits.
- GPU de consumo: cabe en RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 3090 (24 GB); en GPUs de 8-12 GB puede requerir contexto reducido o offload.
- Opciones de despliegue: vLLM 0.25.0 (recomendado y unico documentado por el autor); llama.cpp, Ollama y TGI no estan documentados para este checkpoint compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-AWQ-W6A16-PTQ-LSS (este) | 8,19 B | no disponible | AWQ W6A16 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-8B (bf16) | 8,19 B | no disponible en esta ficha | bf16 | Apache-2.0 | Hugging Face |
| Variantes W8A16 / W4A16 del mismo estudio | 8,19 B | no disponible | AWQ W8A16 / W4A16 | Apache-2.0 | Hugging Face (referenciadas en la model card) |
| Variantes W3A16 / W2A16 del mismo estudio | 8,19 B | no disponible | AWQ W3A16 / W2A16 | Apache-2.0 | Hugging Face (referenciadas en la model card) |

No se dispone de datos de benchmarks de las variantes W8A16, W4A16, W3A16 y W2A16 en la informacion proporcionada, por lo que la comparacion cuantitativa queda limitada a la tabla de benchmarks frente al modelo base.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor lo declara explicitamente como artefacto para un paper en revision, no afinado ni evaluado para usos generales.
- Calidad marginal: la perplexity aumenta un 0,28% frente al bf16; la recuperacion de MMLU es del 100,10%, pero no se han evaluado otras tareas (codigo, matematicas, agentes).
- Sin datos de sesgos ni de alucinacion: no se han publicado evaluaciones de sesgo, toxicidad o tasas de alucinacion para este checkpoint.
- Idiomas: la calibracion AWQ se hizo solo con C4 en ingles; el comportamiento en otros idiomas no esta validado en esta ficha.
- Contexto: la longitud de contexto no se documenta en la informacion disponible; debe consultarse en la model card del Qwen3-8B base.
- Dependencia de version: requiere vLLM 0.25.0 y compressed-tensors 0.19.0; otros runtimes o versiones pueden no soportar el kernel `HummingLinearKernel` para 6 bits.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion; el uso comercial queda bajo responsabilidad del integrador.
- Reproducibilidad: conviene verificar `SHA256SUMS` y `ckpt_sha` antes de usar el checkpoint en pipelines automatizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-AWQ-W6A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
- llm-compressor: https://github.com/vllm-project/llm-compressor
- compressed-tensors: https://github.com/neuralmagic/compressed-tensors
- vLLM: https://github.com/vllm-project/vllm
