# Sultang116/Llama-3.1-8B-Instruct-RTN-W6A16-PTQ-LSS

## Resumen

Llama-3.1-8B-Instruct-RTN-W6A16-PTQ-LSS es un checkpoint cuantizado del modelo meta-llama/Llama-3.1-8B-Instruct, publicado por el usuario Sultang116 en Hugging Face. Se trata de una cuantizacion post-entrenamiento (PTQ) de solo pesos con metodo RTN (round-to-nearest, sin calibracion) a 6 bits por peso y activaciones en 16 bits (W6A16). Forma parte de un conjunto controlado de checkpoints (coleccion PTQ-LSS) creado para estudiar como la cuantizacion afecta al comportamiento de LLMs empleados en simulacion social.

El modelo conserva la arquitectura original de Llama 3.1 8B Instruct (transformer denso, 8.030.261.248 parametros) y solo modifica el formato de almacenamiento de los pesos, manteniendo `lm_head` en bfloat16. Su relevancia es fundamentalmente metodologica: sirve como celda experimental dentro de una rejilla que compara metodos (RTN, GPTQ, AWQ) y anchos de bit (8, 6, 4, 3 y 2 bits) bajo receta, datos de calibracion y versiones de herramientas identicas.

No es un modelo afinado ni evaluado para uso general; su model card lo declara explicitamente como checkpoint de investigacion asociado a un articulo en revision. La licencia es la Llama 3.1 Community License, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1), cuantizacion weight-only W6A16 |
| Parametros totales | 8.030.261.248 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Llama 3.1: 128.000 tokens, no confirmado en esta ficha) |
| Tipos de cuantizacion | W6A16: pesos int6, grupo de 128, simetrico, observer memoryless_minmax; activaciones bf16; `lm_head` en bf16 |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized` |

## Arquitectura y entrenamiento

El checkpoint parte de la revision `0e9e39f249a16976918f6564b8830bc894c89659` de meta-llama/Llama-3.1-8B-Instruct y aplica cuantizacion RTN de solo pesos: cada peso se redondea al entero de 6 bits mas cercano dentro de grupos simetricos de tamano 128, sin datos de calibracion (observer `memoryless_minmax`). Las activaciones no se cuantizan y permanecen en bfloat16. La capa `lm_head` se excluye de la cuantizacion y se conserva en bfloat16. No hay entrenamiento adicional ni ajuste fino: es una transformacion pura de los pesos del modelo base.

La receta exacta esta documentada en `recipe.yaml` y los metadatos de construccion en `agent38_build.json`. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y la inferencia se valida con vLLM 0.25.0, que para este ancho de bit selecciona `HummingLinearKernel` (el kernel Marlin usado en los checkpoints W8A16/W4A16 solo soporta 4 y 8 bits). El checkpoint incluye huella de integridad `ckpt_sha` y hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.1 8B Instruct.
- Respuesta a instrucciones y conversaciones multi-turno.
- Generacion de codigo y matematicas (capacidades del modelo base, no reevaluadas en este checkpoint).
- Soporte de tool calling y function calling (propio del base Instruct; no verificado especificamente en esta cuantizacion).
- Capacidades multilingues del base (no documentadas para este checkpoint).
- No incluye vision, audio ni modo de razonamiento explicito con etiquetas think.
- Uso previsto limitado a investigacion en simulacion social (prediccion de respuestas a encuestas y efectos de tratamiento).

## Casos de uso

- Estudio de robustez de la cuantizacion: usar este checkpoint como celda W6A16 dentro de la rejilla PTQ-LSS para medir la degradacion frente a bf16, W8A16, W4A16, W3A16 y W2A16 con la misma receta.
- Simulacion social basada en LLM: generar respuestas sinteticas a encuestas y estimar efectos de tratamiento comparando el comportamiento del modelo cuantizado con el base en bfloat16.
- Investigacion sobre sesgo inducido por cuantizacion: analizar si el redondeo RTN a 6 bits altera la distribucion de respuestas en tareas de opinion o actitud.
- Reproducibilidad experimental: verificar la integridad del checkpoint mediante `ckpt_sha` y `SHA256SUMS` antes de incorporarlo a un pipeline de evaluacion.
- Despliegue de bajo coste en vLLM: servir el modelo con `vllm serve` para reducir el espacio de pesos respecto a bf16 (repo de 7,5 GB) manteniendo activaciones en 16 bits.
- Benchmarking de kernels: comparar el rendimiento de `HummingLinearKernel` frente a Marlin en escenarios WNA16 dentro de vLLM 0.25.0.
- Validacion de calidad: reproducir las metricas de perplejidad en WikiText-2 y MMLU 5-shot para confirmar la recuperacion reportada.

## Benchmarks y rendimiento

Datos reportados en la model card (perplejidad de tokens en WikiText-2 raw test, ventanas no solapadas de 2048 tokens; MMLU 5-shot):

| Modelo | Token PPL | Incremento PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Llama-3.1-8B-Instruct (bf16) | 7,216 | — | 0,6827 | — |
| Este modelo (W6A16 RTN) | 7,259 | +0,60 % | 0,6795 | 99,54 % |

No se han publicado en la informacion disponible resultados de otros benchmarks (HumanEval, GSM8K, etc.) para este checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 7,5 GB en safetensors; en vLLM con pesos int6 empaquetados y cache KV en bf16 se requiere aproximadamente 10-14 GB de VRAM para contextos moderados, aunque la cifra exacta no esta documentada.
- GPU recomendadas: A100, H100 o L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) deberian acomodar el modelo con margen.
- Cabe en GPU de consumo: si, en tarjetas con 16 GB o mas (RTX 4080, 4090, 3090, A4000 de 16 GB con contextos cortos).
- Opciones de despliegue: vLLM 0.25.0 (soporte oficial con `HummingLinearKernel`); llama.cpp, Ollama y TGI no estan confirmados para este formato compressed-tensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | MMLU | Licencia |
|---|---|---|---|---|---|
| Este modelo (RTN W6A16) | 8,03 B | int6 grupo 128, weight-only | no disponible | 0,6795 | llama3.1 |
| Llama-3.1-8B-Instruct (bf16) | 8,03 B | ninguna | no disponible | 0,6827 | llama3.1 |
| Otros checkpoints PTQ-LSS (W8A16, W4A16, W3A16, W2A16) | 8,03 B | int8/int4/int3/int2 weight-only | no disponible | no disponible en esta ficha | llama3.1 |

La comparativa directa con modelos de otros autores no esta disponible en la informacion proporcionada; el conjunto PTQ-LSS constituye el marco de comparacion natural al compartir receta y datos.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica que no esta afinado ni evaluado para usos distintos de la simulacion social.
- Perdida de calidad por cuantizacion: incremento de perplejidad del 0,60 % y recuperacion de MMLU del 99,54 %; efectos mayores esperables en tareas sensibles a pesos de baja magnitud.
- Sesgos: no documentados especificamente; hereda los del modelo base Llama 3.1 Instruct y podria amplificarlos o alterarlos por el redondeo RTN.
- Riesgo de alucinacion: propio de los LLM generativos; no cuantificado en esta ficha.
- Idiomas: no documentados para el checkpoint; se asume el soporte multilingue del base, sin verificar.
- Restricciones de licencia: Llama 3.1 Community License, con obligaciones de la Acceptable Use Policy; revisar `LICENSE`, `USE_POLICY.md` y `NOTICE` antes de uso comercial.
- Compatibilidad de despliegue limitada: validado solo con vLLM 0.25.0 y el kernel `HummingLinearKernel`; otros runtimes pueden no soportar el formato `pack-quantized` de 6 bits.
- Fecha de publicacion inusual (diciembre de 2026) y muy pocas descargas (28) y likes (0): tratar con cautela y verificar integridad antes de usar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Llama-3.1-8B-Instruct-RTN-W6A16-PTQ-LSS
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Politica de uso de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
