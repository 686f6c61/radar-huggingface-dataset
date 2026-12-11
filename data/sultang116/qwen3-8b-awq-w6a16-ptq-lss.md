# Sultang116/Qwen3-8B-AWQ-W6A16-PTQ-LSS

## Resumen

Qwen3-8B-AWQ-W6A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-8B, desarrollado por el usuario Sultang116 como parte de un estudio sobre el impacto de la cuantizacion post-entrenamiento (PTQ) en simulacion social basada en LLM (paper en revision). Aplica cuantizacion AWQ de solo pesos a 6 bits (W6A16), manteniendo las activaciones en bfloat16, sobre el modelo base de 8.190.735.360 parametros.

El checkpoint forma parte de una coleccion controlada (PTQ-LSS) donde todos los modelos se generan desde el bfloat16 original con la misma receta, datos de calibracion y versiones de herramientas; solo varian el metodo (RTN, GPTQ, AWQ), el ancho de bits y el modelo base. Esto lo convierte en una pieza de un experimento reproducible mas que en un modelo de proposito general.

Es relevante por su caracter metodologico: demuestra que la cuantizacion AWQ a 6 bits preserva practicamente intacta la calidad del modelo base, con un incremento de perplejidad de solo +0,28% en WikiText-2 y una recuperacion de MMLU del 100,10% respecto al bf16. Esta pensado para ejecutarse con vLLM 0.25.0 y el formato compressed-tensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-8B) |
| Tipos de cuantizacion | AWQ weight-only, pesos int6, grupo 128, simetrico; activaciones bf16 (W6A16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors `pack-quantized`) |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del transformer decoder-only de Qwen3-8B y no introduce cambios estructurales. La unica transformacion es la cuantizacion AWQ de solo pesos: los pesos se almacenan como enteros de 6 bits con estrategia de grupo de tamano 128 y esquema simetrico, usando el observador `memoryless_minmax`. Las activaciones permanecen en bfloat16 y la capa `lm_head` se excluye de la cuantizacion, manteniendose en bfloat16. Los ajustes de AWQ incluyen `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj).

La calibracion se realizo sobre C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Las herramientas empleadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0. El modelo base corresponde a la revision `b968826d9c46dd6066d109eabc6255188de91218` de Qwen/Qwen3-8B. No se realizo entrenamiento adicional ni ajuste fino: es un derivado cuantizado puro.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-8B original, incluido el modo de razonamiento con etiquetas think.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no reevaluadas en este checkpoint.
- Soporte multilingue: no documentado en esta ficha; depende del modelo base.
- Tool calling y function calling: no documentado en esta ficha; depende del modelo base.
- Razonamiento multi-paso y uso como agente: no documentado en esta ficha.
- Capacidades especiales (vision, audio): no disponibles; el modelo base es solo texto.
- Inferencia optimizada en vLLM con kernel `HummingLinearKernel` para WNA16 de compressed-tensors.

## Casos de uso

- Investigacion sobre cuantizacion: usar este checkpoint como celda del grid PTQ-LSS para medir el efecto del ancho de bits (6 bits) frente a 8, 4, 3 y 2 bits en tareas de simulacion social, manteniendo constantes receta y calibracion.
- Simulacion social y prediccion de respuestas de encuestas: el checkpoint fue construido especificamente para medir como la PTQ altera tareas de respuesta a encuestas y prediccion de efectos de tratamiento; es adecuado porque su calidad relativa al bf16 esta documentada (PPL +0,28%, MMLU 100,10%).
- Despliegue con vLLM en produccion ligera: al ser un modelo de 8B en 6 bits, reduce el peso en memoria frente al bf16 y se sirve directamente con `vllm serve`, adecuado para entornos donde el ancho de banda de memoria es limitado.
- Reproducibilidad de experimentos: su fingerprint `ckpt_sha` y los hashes por fichero en `SHA256SUMS` permiten verificar la integridad de los pesos en estudios replicables.
- Evaluacion comparativa de kernels: util para comparar el rendimiento de `HummingLinearKernel` (W6A16) frente al kernel Marlin (W8A16/W4A16) en vLLM 0.25.0.
- Baseline cuantizado para tareas de generacion de texto en ingles: la calibracion se hizo sobre C4 en ingles, por lo que es mas adecuado para cargas en ese idioma.

## Benchmarks y rendimiento

| Modelo | Token PPL (WikiText-2) | Incremento PPL | MMLU 5-shot | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo (W6A16) | 9,749 | +0,28% | 0,7501 | 100,10% |

Perplejidad medida sobre WikiText-2 raw test con ventanas no solapadas de 2048 tokens (protocolo de los papers de GPTQ/AWQ). No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 7,8 GB en safetensors; en GPU se requiere espacio adicional para el cache KV y overhead del runtime de vLLM, por lo que conviene prever al menos 10-12 GB para contextos moderados.
- GPU recomendadas: A100, H100 o L40S para despliegue con vLLM a mayor throughput; RTX 4090 (24 GB) es suficiente para este checkpoint.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090), siempre que el contexto no sea muy largo.
- Opciones de despliegue: vLLM 0.25.0 es la via documentada (`vllm serve`); el formato compressed-tensors `pack-quantized` no es compatible con llama.cpp/Ollama de forma nativa.
- Latencia y throughput: no disponibles en la informacion proporcionada. El kernel `HummingLinearKernel` se selecciona automaticamente en vLLM para este ancho de bits.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Contexto | PPL WikiText-2 | MMLU | Licencia |
|---|---|---|---|---|---|---|
| Este modelo (W6A16) | 8,19B | AWQ int6, grupo 128 | no disponible | 9,749 | 0,7501 | Apache-2.0 |
| Qwen3-8B (bf16) | 8,19B | ninguna | no disponible | 9,722 | 0,7494 | Apache-2.0 |
| Checkpoints W8A16 / W4A16 del mismo grid | 8,19B | AWQ int8 / int4 | no disponible | no disponible | no disponible | Apache-2.0 |

La comparativa con alternativas externas (por ejemplo, otros modelos de 7-9B cuantizados) no esta disponible en la informacion proporcionada. Dentro del propio grid PTQ-LSS, este checkpoint ocupa la posicion intermedia de 6 bits entre los de 8 y 4 bits, con calidad practicamente identica al bf16.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social; no debe tratarse como modelo de proposito general validado.
- Calibracion solo en ingles (C4 en): el comportamiento en otros idiomas puede degradarse respecto al bf16 y no esta medido.
- Riesgo de alucinacion: inherente al modelo base Qwen3-8B; la cuantizacion no lo corrige y puede amplificarlo en tareas fuera de distribucion.
- Sesgos: no documentados en esta ficha; hereda los del modelo base.
- Compatibilidad limitada: requiere vLLM 0.25.0 con compressed-tensors 0.19.0; el kernel Marlin no soporta 6 bits, por lo que se usa `HummingLinearKernel`. No es directamente usable en llama.cpp u Ollama.
- Licencia Apache-2.0 heredada de Qwen3-8B: permite uso comercial, pero el autor no garantiza idoneidad para produccion.
- Sin evaluacion de seguridad, sesgos ni robustez adversarial en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-AWQ-W6A16-PTQ-LSS
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
