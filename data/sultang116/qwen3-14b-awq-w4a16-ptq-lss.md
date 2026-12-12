# Sultang116/Qwen3-14B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-14B-AWQ-W4A16-PTQ-LSS es una version cuantizada del modelo Qwen/Qwen3-14B (revision `40c069824f4251a91eefaf281ebe4c544efd3e18`), publicada por el usuario Sultang116. Se trata de una cuantizacion de solo pesos en 4 bits (W4A16) mediante el metodo AWQ, generada con llm-compressor 0.14.0.1 y almacenada en el formato `pack-quantized` de compressed-tensors, lista para servirse con vLLM. El checkpoint forma parte de un conjunto controlado de experimentos (coleccion PTQ-LSS) que estudia como la cuantizacion post-entrenamiento afecta al comportamiento de los LLM en tareas de simulacion social.

El modelo hereda la arquitectura y capacidades del Qwen3-14B original: un transformer denso de aproximadamente 14.770 millones de parametros, con licencia Apache-2.0. La unica modificacion respecto al modelo base es la cuantizacion de los pesos lineales a enteros de 4 bits con grupo de tamano 128, manteniendo las activaciones en bfloat16 y la capa `lm_head` en bfloat16.

Su relevancia es fundamentalmente metodologica: no es un modelo afinado ni optimizado para produccion general, sino una celda de un grid experimental disenado para medir el impacto de la cuantizacion (RTN, GPTQ, AWQ a 8 y 4 bits) frente al modelo bfloat16 de referencia. La calidad medida en WikiText-2 muestra un incremento de perplejidad del +5,24 % respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3-14B), cuantizacion weight-only W4A16 |
| Parametros totales | 14.768.307.200 (~14,77 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | AWQ 4 bits, grupo 128, simetrica, observer `memoryless_minmax`; activaciones en bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | No disponibles (calibracion en ingles C4; herencia de Qwen3-14B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors `pack-quantized`; compatible con vLLM (kernel Marlin) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-14B original, un transformer denso de aproximadamente 14,77 mil millones de parametros. Sobre esa base, este checkpoint aplica cuantizacion post-entrenamiento AWQ de solo pesos: los pesos lineales se representan como enteros de 4 bits con estrategia de grupo (tamano 128) y simetria activada, mientras que las activaciones permanecen en bfloat16. Se excluye `lm_head` de la cuantizacion y se mantiene en bfloat16. La configuracion AWQ usa `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up y up_proj hacia down_proj).

El proceso de calibracion empleo C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador de C4 del paper de GPTQ. Las herramientas usadas fueron llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y el checkpoint se verifico cargando y generando con vLLM 0.25.0 usando el kernel Marlin. Durante la calibracion se aplico un cambio solo en memoria (`AWQModifier._run_samples` conserva unicamente `output[0]`, sin alterar los valores de retorno), documentado en `agent30_build.json`. No hay informacion sobre entrenamiento adicional, RLHF o DPO especifico para este checkpoint: es una derivacion cuantizada del base.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-14B original, incluyendo modos de razonamiento (etiquetas think) segun el modelo base.
- Generacion de codigo y matematicas: capacidades propias de la familia Qwen3.
- Soporte multilingue: no documentado en esta ficha; depende de la herencia del modelo base (no disponible en la informacion proporcionada).
- Tool calling / function calling: no documentado especificamente para este checkpoint; se asume herencia del base (no verificado).
- Capacidades de agente y razonamiento multi-paso: no evaluadas para este checkpoint.
- Vision o audio: no disponible (el base Qwen3-14B es solo texto).
- Uso previsto declarado: checkpoint de investigacion para medir el efecto de la cuantizacion en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento).

## Casos de uso

- Estudio de cuantizacion en simulacion social: usar el checkpoint como celda experimental para comparar el comportamiento del modelo frente al bfloat16 en tareas de prediccion de respuestas a encuestas, midiendo la desviacion introducida por AWQ 4 bits.
- Prediccion de efectos de tratamiento: emplear el modelo en experimentos controlados donde la cuantizacion es la variable independiente, replicando el diseno del grid PTQ-LSS.
- Despliegue eficiente con vLLM: servir el modelo con `vllm serve` aprovechando el kernel Marlin para reducir la huella de memoria respecto al bfloat16 en entornos con VRAM limitada.
- Evaluacion comparativa de metodos de cuantizacion: contrastar este checkpoint AWQ con las variantes RTN y GPTQ del mismo grid para caracterizar el compromiso calidad/memoria.
- Investigacion sobre robustez de LLM cuantizados: analizar como el +5,24 % de incremento de perplejidad se traduce en cambios de comportamiento en tareas agente o de razonamiento.
- Prototipado de pipelines de inferencia en vLLM: validar integraciones tecnicas (carga, generacion, batching) con un modelo de 14 B cuantizado antes de migrar a despliegues mayores.

## Benchmarks y rendimiento

Unica metrica publicada en la model card: perplejidad de tokens sobre WikiText-2 raw test (ventanas no solapadas de 2048 tokens).

| Modelo | Token PPL | Incremento de PPL |
|---|---|---|
| Qwen3-14B (bf16) | 8,643 | — |
| Qwen3-14B-AWQ-W4A16-PTQ-LSS | 9,096 | +5,24 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 9,9 GB en disco; con pesos de 4 bits y activaciones en bfloat16, la inferencia en vLLM requiere aproximadamente 10-12 GB de VRAM para el modelo, mas overhead de cache KV segun la longitud de contexto.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) y RTX 3090 (24 GB) para uso en una sola GPU consumer.
- Cabe en GPU consumer: si, en tarjetas con 16-24 GB de VRAM (RTX 4090, RTX 3090, RTX A5000), dependiendo de la longitud de contexto y el tamano de batch.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor); compatible con el ecosistema compressed-tensors. No se documenta soporte en llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-14B-AWQ-W4A16-PTQ-LSS (este) | 14,77 B | No disponible | AWQ W4A16, grupo 128 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-14B (bf16) | 14,77 B | No disponible | Ninguna (bf16) | Apache-2.0 | Hugging Face |
| Otras celdas del grid PTQ-LSS (RTN/GPTQ, 4 y 8 bits) | 14,77 B | No disponible | RTN / GPTQ | Apache-2.0 | Coleccion PTQ-LSS |

No se dispone de datos de rendimiento comparativo frente a otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de investigacion: el autor declara explicitamente que no esta afinado ni evaluado para usos distintos de la simulacion social; no debe asumirse calidad de produccion general.
- Perdida de calidad por cuantizacion: incremento de perplejidad del +5,24 % frente al bfloat16 en WikiText-2; el impacto en tareas especificas (razonamiento, codigo) no esta medido.
- Calibracion solo en ingles (C4): el comportamiento en otros idiomas puede degradarse respecto al base.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion puede amplificarlo en tareas sensibles.
- Sesgos: no documentados para este checkpoint; se heredan los del Qwen3-14B original.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor limita el uso previsto a investigacion; conviene revisar la licencia del base.
- Longitud de contexto: no documentada en esta ficha; verificar en la model card de Qwen3-14B antes de desplegar con contextos largos.
- Compatibilidad: verificado solo con vLLM 0.25.0 y kernel Marlin; otros backends no estan garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Coleccion PTQ-LSS: https://huggingface.co/collections/Sultang116/ptq-lss-quantized-checkpoints-6b0ea34609df1e0aa919a10a
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
- Dataset de calibracion: https://huggingface.co/datasets/allenai/c4
