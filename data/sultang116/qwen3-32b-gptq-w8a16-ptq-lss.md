# Sultang116/Qwen3-32B-GPTQ-W8A16-PTQ-LSS

## Resumen

Qwen3-32B-GPTQ-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen3-32B de Alibaba Qwen, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos en 8 bits (W8A16) mediante GPTQ, empaquetada en formato compressed-tensors y preparada para servirse con vLLM usando el kernel Marlin. No es un modelo nuevo: es un derivado del Qwen3-32B original (licencia Apache-2.0) que conserva la arquitectura y el comportamiento del modelo base, pero reduce el peso de los parametros a int8.

El objetivo declarado por el autor es puramente de investigacion: medir como la cuantizacion post-entrenamiento (RTN, GPTQ y AWQ a 8 y 4 bits) altera el comportamiento de modelos usados en simulacion social (por ejemplo, prediccion de respuestas a encuestas y de efectos de tratamiento), comparado con el modelo base en bfloat16. Por tanto, es un checkpoint de estudio, no un modelo afinado ni evaluado para otros usos.

Es relevante porque demuestra que una cuantizacion W8A16 con GPTQ puede mantener la perplejidad practicamente intacta respecto al bfloat16 (7,606 frente a 7,608 en WikiText-2, una variacion del -0,02%), lo que lo convierte en un sustituto directo del modelo base cuando se busca reducir el uso de memoria de pesos sin sacrificar calidad medible. El repo ocupa 34,8 GB, aunque los safetensors declaran 9.601.701.760 parametros, cifra que no coincide con los 32B nominales del modelo base y que conviene tratar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-32B) |
| Parametros totales | 9.601.701.760 segun safetensors del repo (el modelo base nominal es de 32B; discrepancia no aclarada por el autor) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GPTQ weight-only W8A16: pesos int8, grupo 128, simetrico, activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible (el modelo base Qwen3 es multilingue, pero la model card no lo detalla) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-32B) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; libreria vLLM |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-32B original, un transformer decoder-only denso de la familia Qwen3. No se ha reentrenado: el autor aplica una cuantizacion post-entrenamiento GPTQ de solo pesos. Los pesos se cuantizan a int8 con estrategia de grupo (group size 128), simetria activada y observador `memoryless_minmax`; las activaciones permanecen en bfloat16. La capa `lm_head` queda excluida de la cuantizacion y se conserva en bfloat16. Los ajustes GPTQ usados son `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`.

La calibracion se realizo con el dataset C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico cargando y generando con vLLM 0.25.0 sobre el kernel Marlin. El autor incluye un fichero `recipe.yaml` con la receta exacta y `agent30_build.json` con metadatos de construccion, ademas de un `SHA256SUMS` con hashes por fichero y una huella del checkpoint (`ckpt_sha`).

## Capacidades

- Generacion de texto y razonamiento: conserva las capacidades del Qwen3-32B base, incluyendo el modo de razonamiento con etiquetas think propio de la familia Qwen3.
- Generacion de codigo y matematicas: heredadas del modelo base, aunque no se han publicado evaluaciones especificas para este checkpoint cuantizado.
- Capacidades multilingues: presumiblemente las del Qwen3-32B, si bien la model card no las documenta para este derivado.
- Tool calling / function calling: no documentado en la model card; depende de las capacidades del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado para este checkpoint.
- Capacidades especiales (vision, audio): no disponibles; el modelo base Qwen3-32B es solo texto.
- Servicio en produccion: compatible con vLLM mediante `vllm serve`, con kernel Marlin verificado.

## Casos de uso

- Estudio de cuantizacion en simulacion social: es el caso de uso declarado. Se emplea para comparar respuestas del modelo cuantizado frente al bfloat16 en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento, midiendo el impacto de la cuantizacion en el comportamiento.
- Servicio de inferencia economico en vLLM: al ser W8A16, reduce el peso de los pesos a la mitad respecto a bfloat16, lo que permite desplegarlo en GPUs con menos VRAM manteniendo la calidad medida (perplejidad practicamente identica).
- Generacion de texto a gran escala: adecuado para pipelines de generacion donde el coste de memoria de pesos es el cuello de botella, ya que las activaciones siguen en bfloat16 y no se introduce error adicional por cuantizacion de activaciones.
- Sustituto directo del Qwen3-32B en entornos de investigacion: al mantener la licencia Apache-2.0 y la API de vLLM, puede intercambiarse por el modelo base en experimentos existentes sin reescribir el codigo de servicio.
- Reproducibilidad de experimentos de PTQ: el autor publica `recipe.yaml`, hashes y metadatos de construccion, lo que permite reproducir la cuantizacion y auditar el checkpoint en estudios academicos.
- Evaluacion comparativa de kernels: util para medir el rendimiento del kernel Marlin frente a otras rutas de inferencia en vLLM con pesos int8.

## Benchmarks y rendimiento

El unico dato publicado es la perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, siguiendo el protocolo de los papers de GPTQ y AWQ):

| Modelo | Perplejidad de tokens | Incremento de perplejidad |
|---|---|---|
| Qwen3-32B (bf16) | 7,608 | — |
| Este modelo (W8A16 GPTQ) | 7,606 | -0,02% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos int8 ocupan aproximadamente la mitad que en bfloat16; el repo pesa 34,8 GB, por lo que se necesita al menos ese espacio para pesos, mas overhead de activaciones, cache KV y contexto. Con la discrepancia de parametros declarada, la estimacion exacta no es fiable y debe validarse en el despliegue.
- GPU recomendadas: A100 80 GB o H100 para servicio comodo con contexto largo; A100 40 GB o L40S pueden ser suficientes segun la longitud de contexto y el batch.
- GPU de consumo: probablemente no cabe en RTX 4090 (24 GB) con los pesos completos en int8; requeriria particionado en multiples GPUs o una cuantizacion mas agresiva (4 bits) no incluida en este repo.
- Opciones de despliegue: vLLM (verificado con la version 0.25.0 y kernel Marlin) es la ruta soportada; llama.cpp, Ollama y TGI no estan documentados para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-32B GPTQ W8A16) | 9,6B declarados en safetensors (base 32B) | no disponible | GPTQ W8A16, grupo 128 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-32B (bf16) | 32B | no disponible en esta ficha | ninguna (bf16) | Apache-2.0 | Hugging Face, amplio ecosistema |
| Otras cuantizaciones de Qwen3-32B (AWQ, GPTQ 4 bits) | 32B | no disponible | AWQ / GPTQ 4 bits | Apache-2.0 | Hugging Face (comunidad) |

El modelo base en bf16 ofrece la referencia de calidad sin perdida por cuantizacion, pero requiere el doble de memoria de pesos. Las variantes de 4 bits reducen aun mas el peso, a costa de mayor degradacion potencial, que este estudio precisamente pretende medir. No se dispone de datos comparativos de rendimiento en tareas para estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social; no debe asumirse calidad en produccion sin validacion propia.
- Discrepancia de parametros: los safetensors declaran 9.601.701.760 parametros frente a los 32B nominales del modelo base; el autor no lo aclara, lo que conviene verificar antes de dimensionar el despliegue.
- Calibracion solo en ingles: el dataset de calibracion es C4 en ingles, por lo que el comportamiento en otros idiomas puede diferir del modelo base.
- Riesgo de alucinacion: heredado del modelo base; la cuantizacion no lo corrige y no se ha evaluado su efecto en tareas factuales.
- Sesgos: no documentados para este checkpoint; se asumen los del Qwen3-32B original.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se heredan las condiciones del modelo base; conviene revisar el `LICENSE` incluido.
- Ecosistema limitado: solo verificado con vLLM 0.25.0; otras herramientas de inferencia pueden no soportar el formato compressed-tensors `pack-quantized`.
- Sin datos de contexto ni de benchmarks de tareas: no es posible garantizar el rendimiento en contextos largos o en tareas especificas sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-GPTQ-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
