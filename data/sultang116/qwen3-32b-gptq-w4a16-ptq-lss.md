# Sultang116/Qwen3-32B-GPTQ-W4A16-PTQ-LSS

## Resumen

Qwen3-32B-GPTQ-W4A16-PTQ-LSS es una version cuantizada del modelo Qwen3-32B de Alibaba Qwen, publicada por el usuario Sultang116. Se trata de una cuantizacion de solo pesos (weight-only) en 4 bits mediante GPTQ, manteniendo las activaciones en bfloat16 (esquema W4A16). El checkpoint deriva del modelo base Qwen/Qwen3-32B en una revision concreta y conserva la licencia Apache-2.0 original.

El modelo se publica como artefacto de investigacion para un estudio sobre como la cuantizacion post-entrenamiento (PTQ) afecta al comportamiento de modelos de lenguaje usados en simulacion social, por ejemplo en tareas de prediccion de respuestas a encuestas y de efectos de tratamiento. No esta ajustado ni evaluado para otros usos, por lo que debe tratarse como un checkpoint de investigacion y no como un modelo listo para produccion general.

Con 32.762.123.264 parametros totales (un transformer denso de aproximadamente 32B), el checkpoint ocupa 19,2 GB en el repositorio y se distribuye en formato compressed-tensors `pack-quantized` sobre safetensors, pensado para servirse con vLLM. La cuantizacion reduce el peso en memoria frente al modelo en bfloat16 manteniendo un incremento de perplejidad moderado (+3,15% en WikiText-2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-32B); no se detalla en la model card |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-32B; no especificada en la model card) |
| Tipos de cuantizacion | GPTQ weight-only W4A16: pesos int4, grupo de 128, simetrico, observer memoryless_minmax, activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | no disponible (calibracion en ingles C4; capacidades multilingues heredadas del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen3-32B (revision `9216db5781bf21249d130ec9da846c4624c16137`). La arquitectura subyacente es la del modelo base Qwen3-32B, un transformer denso de aproximadamente 32B parametros; la model card no describe con detalle la arquitectura interna (atencion, capas, etc.), por lo que esos datos deben consultarse en la ficha del modelo original.

La cuantizacion se realizo con GPTQ en modo weight-only: pesos en enteros de 4 bits con estrategia de grupo de tamano 128 y simetria, observer `memoryless_minmax`, `actorder: static`, `block_size: 128` y `dampening_frac: 0.01`. Las activaciones no se cuantizan y permanecen en bfloat16. La capa `lm_head` se excluye de la cuantizacion y se mantiene en bfloat16. El conjunto de calibracion fue C4 en ingles (128 secuencias de 2048 tokens, ventanas aleatorias de 2048 tokens segun el loader de C4 del paper de GPTQ). Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico para cargar y generar con vLLM 0.25.0 usando el kernel Marlin. No se realizo un entrenamiento adicional ni ajuste fino: es una transformacion de pesos del modelo base.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen3-32B (no reevaluados en esta version cuantizada).
- Capacidades de codigo y matematicas del modelo base (no verificadas en la model card de esta cuantizacion).
- Soporte de tool calling y function calling heredado del modelo base (no documentado especificamente para esta version).
- Capacidades multilingues heredadas del modelo base (no documentadas ni evaluadas en esta ficha).
- Modo de razonamiento con etiquetas think: no confirmado para esta cuantizacion; debe verificarse contra el modelo base.
- No se documentan capacidades de vision ni audio en la informacion disponible.

## Casos de uso

- Simulacion social e investigacion de comportamiento: el modelo se creo especificamente para medir como la cuantizacion W4A16 altera predicciones de respuestas a encuestas y efectos de tratamiento frente al modelo en bfloat16, por lo que es adecuado como condicion experimental en estudios de simulacion social.
- Estudios de robustez ante cuantizacion: sirve como punto de comparacion frente a variantes RTN, AWQ y GPTQ en 8 y 4 bits para analizar degradacion de comportamiento, usando la perplejidad en WikiText-2 como metrica de control.
- Despliegue de bajo coste en vLLM: al cargarse con `vllm serve` y el kernel Marlin, permite servir un modelo de ~32B con menor huella de memoria que la version bfloat16 en entornos con GPU limitada.
- Generacion de texto a gran escala para anotacion o sintesis de datos: la reduccion de memoria del esquema W4A16 facilita procesar lotes grandes en pipelines de generacion.
- Reproducibilidad de experimentos: el checkpoint incluye huellas SHA-256 por fichero y un `ckpt_sha` global, lo que permite verificar la integridad de los pesos en estudios replicables.
- Base para comparativas de cuantizacion en investigacion academica: util como referencia cuantizada de Qwen3-32B cuando se necesita un checkpoint con receta documentada y calibracion estandar (C4).

## Benchmarks y rendimiento

La unica metrica publicada es la perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens):

| Modelo | Perplejidad de tokens | Incremento de perplejidad |
|---|---|---|
| Qwen3-32B (bf16) | 7,608 | — |
| Este modelo (W4A16 GPTQ) | 7,848 | +3,15% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,2 GB en pesos cuantizados; con overhead de activaciones, KV cache y el `lm_head` en bfloat16, se recomienda al menos 24 GB de VRAM para contextos cortos y mas para contextos largos.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para contextos moderados; el kernel Marlin de vLLM acelera la inferencia en GPUs Ampere y posteriores.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y posiblemente en GPUs de 24 GB similares, con margen limitado para contextos largos.
- Opciones de despliegue: vLLM 0.25.0 (verificado con kernel Marlin); no se documenta soporte para llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-32B W4A16 GPTQ) | 32,76B | GPTQ W4A16, grupo 128 | no disponible | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-32B (bf16) | 32,76B | ninguna (bf16) | no disponible | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de Qwen3-32B (AWQ, RTN, GPTQ 8 bits) | 32,76B | segun variante | no disponible | Apache-2.0 (heredada) | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar mas alla de la perplejidad en WikiText-2.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe asumirse calidad de produccion.
- Degradacion por cuantizacion: el incremento de perplejidad es de +3,15% frente al bfloat16; el impacto en tareas concretas (razonamiento, codigo, matematicas) no se ha medido.
- Calibracion solo en ingles (C4): el comportamiento en otros idiomas puede degradarse de forma no documentada.
- Riesgo de alucinacion: heredado del modelo base; no se ha caracterizado en esta version cuantizada.
- Sesgos: no documentados en la model card; deben asumirse los del modelo base Qwen3-32B.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se hereda del modelo base; conviene revisar los terminos de Qwen/Qwen3-32B.
- Compatibilidad limitada: verificado solo con vLLM 0.25.0 y kernel Marlin; el formato compressed-tensors `pack-quantized` puede no cargar en otros runtimes sin conversion.
- Sin evaluacion de seguridad ni de alineacion especifica para esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-GPTQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
