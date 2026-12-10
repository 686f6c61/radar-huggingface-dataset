# Sultang116/Qwen3-8B-RTN-W8A16-PTQ-LSS

## Resumen

Qwen3-8B-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-8B, desarrollado por el usuario Sultang116 como parte de un conjunto controlado de experimentos sobre cuantizacion post-entrenamiento (PTQ) y su efecto en simulacion social basada en LLM. La cuantizacion aplicada es RTN (round-to-nearest) de solo pesos a 8 bits con activaciones en bfloat16 (W8A16), sin calibracion, usando llm-compressor y el formato compressed-tensors.

El modelo conserva la arquitectura y los 8.190.735.360 parametros del Qwen3-8B original, pero almacena los pesos en enteros de 8 bits con grupo de 128 y simetria, dejando `lm_head` en bfloat16. Su relevancia es metodologica: forma parte de una rejilla experimental disenada para medir como distintas tecnicas de cuantizacion (RTN, GPTQ, AWQ a 8 y 4 bits) alteran el comportamiento del modelo en tareas de simulacion social, con la misma receta, datos de calibracion y versiones de herramientas.

La model card reporta una degradacion minima frente al modelo base en bf16: perplexity de 9,747 frente a 9,722 (+0,26%) en WikiText-2 y precision MMLU 5-shot de 0,7493 frente a 0,7494 (99,99% de recuperacion). El checkpoint esta pensado exclusivamente para investigacion y se distribuye bajo licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3), pesos cuantizados W8A16 |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del Qwen3-8B base) |
| Tipos de cuantizacion | W8A16: pesos int8, grupo de 128, simetrico, observer memoryless_minmax; activaciones bf16; `lm_head` en bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es una cuantizacion de solo pesos del Qwen3-8B original (revision `b968826d9c46dd6066d109eabc6255188de91218`). La arquitectura subyacente es la del transformer Qwen3-8B, que no se modifica: unicamente se transforman los pesos lineales a enteros de 8 bits con cuantizacion por grupos de 128 elementos, simetrica, usando el observer `memoryless_minmax`. No se cuantizan las activaciones (permanecen en bfloat16) ni la capa `lm_head`, que se mantiene en bfloat16 para preservar la calidad de la proyeccion final.

El proceso se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico para cargar y generar con vLLM 0.25.0. Al ser RTN, no se empleo calibracion ni datos de ajuste: los parametros de cuantizacion se derivan directamente de los pesos. No hay informacion sobre el entrenamiento original del Qwen3-8B (tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. La model card incluye un fingerprint de integridad (`ckpt_sha`) y hashes SHA-256 por fichero en `SHA256SUMS`.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-8B base, aunque no se han evaluado de forma independiente en este checkpoint.
- Codigo y matematicas: presumiblemente conservadas por la cuantizacion, pero la model card solo reporta MMLU y perplexity.
- Tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no evaluado en este checkpoint.
- Capacidades multilingues: no disponibles; los idiomas no se declaran en la ficha.
- Modo thinking: no disponible en la informacion proporcionada.
- Vision o audio: no disponible; el modelo es solo de texto.

## Casos de uso

- Estudio de cuantizacion como variable independiente: el checkpoint sirve como una celda de la rejilla experimental PTQ-LSS para comparar RTN W8A16 con GPTQ, AWQ y otras combinaciones de bits sobre las mismas tareas de simulacion social.
- Prediccion de respuestas a encuestas: se puede usar para simular respuestas de encuestados sinteticos y medir si la cuantizacion altera la distribucion de respuestas respecto al modelo en bf16.
- Estimacion de efectos de tratamiento: en experimentos de simulacion social, el modelo permite generar resultados contrafactuales y comparar la fidelidad frente al base en bf16.
- Despliegue con vLLM en entornos de investigacion: al ser compatible con vLLM 0.25.0, se puede servir mediante `vllm serve` para experimentos de inferencia a escala con menor huella de memoria que el modelo en bf16.
- Reproducibilidad de estudios de PTQ: gracias al fingerprint `ckpt_sha` y a los hashes SHA-256, se puede verificar la integridad de los ficheros en replicaciones experimentales.
- Baseline cuantizado en pipelines de evaluacion: util para comprobar la sensibilidad de metricas (perplexity, MMLU) a la cuantizacion W8A16 antes de adoptar tecnicas mas agresivas como 4 bits.
- Comparacion de metodos de cuantizacion en tareas de ciencias sociales computacionales: permite aislar el efecto de RTN frente a GPTQ/AWQ manteniendo constante el resto de la receta.

## Benchmarks y rendimiento

Datos reportados en la model card (perplexity de tokens en WikiText-2 raw test, ventanas no solapadas de 2048 tokens; MMLU 5-shot):

| Modelo | Token PPL | Incremento PPL | MMLU | Recuperacion MMLU |
|---|---|---|---|---|
| Qwen3-8B (bf16) | 9,722 | — | 0,7494 | — |
| Este modelo | 9,747 | +0,26% | 0,7493 | 99,99% |

No se han publicado otros resultados de benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 9,6 GB, por lo que los pesos en W8A16 requieren aproximadamente 9-10 GB de VRAM, mas la memoria para el KV cache y activaciones.
- GPU recomendadas: A100, H100, L40S para despliegues de produccion; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) deberian acomodar el modelo con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas con 16 GB o mas, dependiendo de la longitud de contexto y del tamano del KV cache.
- Opciones de despliegue: vLLM (verificado con 0.25.0); el formato compressed-tensors no es directamente compatible con llama.cpp u Ollama sin conversion previa.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-8B-RTN-W8A16-PTQ-LSS | 8,19 B | no disponible | W8A16 RTN | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-8B (bf16) | 8,19 B | no disponible | ninguna (bf16) | Apache-2.0 | Hugging Face |
| Otros checkpoints de la coleccion PTQ-LSS (GPTQ/AWQ, 8 y 4 bits) | 8,19 B (base Qwen3-8B) | no disponible | GPTQ / AWQ | Apache-2.0 | Hugging Face (coleccion PTQ-LSS) |

La comparativa directa con modelos de otros autores no esta disponible en la informacion proporcionada. Frente al base en bf16, la diferencia medible es de +0,26% en perplexity y 99,99% de recuperacion en MMLU.

## Limitaciones y advertencias

- Checkpoint de investigacion: la model card indica explicitamente que no esta ajustado ni evaluado para otros usos distintos de la simulacion social.
- Sesgos: no se documentan sesgos especificos; al heredar el Qwen3-8B base, arrastra los sesgos del modelo original, no evaluados aqui.
- Riesgo de alucinacion: no evaluado en este checkpoint; la cuantizacion W8A16 no elimina el riesgo del modelo base.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se declaran en la informacion disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor limita el proposito a investigacion; conviene revisar la licencia del Qwen3-8B base.
- Compatibilidad: el formato compressed-tensors esta pensado para vLLM; otros runtimes pueden requerir conversion.
- Integridad: se recomienda verificar `ckpt_sha` y `SHA256SUMS` antes de usar el checkpoint en experimentos.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-8B-RTN-W8A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
