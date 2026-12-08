# Sultang116/Qwen3-14B-AWQ-W4A16-PTQ-LSS

## Resumen

Qwen3-14B-AWQ-W4A16-PTQ-LSS es una cuantizacion post-entrenamiento (PTQ) del modelo Qwen3-14B de Alibaba Qwen, publicada por el usuario Sultang116. Se trata de un checkpoint derivado con cuantizacion de solo pesos AWQ a 4 bits (W4A16), generado con llm-compressor y empaquetado en formato compressed-tensors para su uso con vLLM. No es un modelo nuevo: hereda integramente la arquitectura, el entrenamiento y las capacidades del Qwen3-14B original (Apache-2.0) y solo modifica la representacion numerica de los pesos.

El checkpoint se creo como parte de un estudio academico sobre como la cuantizacion PTQ afecta al comportamiento de modelos usados en simulacion social (prediccion de respuestas a encuestas y de efectos de tratamiento), comparando RTN, GPTQ y AWQ a 8 y 4 bits frente al modelo base en bfloat16. Por tanto, su proposito declarado es la investigacion, no el despliegue en produccion generalista, aunque tecnicamente es un checkpoint funcional que puede servirse con vLLM.

Su relevancia practica es doble: por un lado, reduce el peso del modelo de ~29,5 GB en bf16 a 9,9 GB en el repositorio, lo que permite ejecutar un modelo de 14.768 millones de parametros en GPUs de consumo con 12-16 GB de VRAM; por otro, incluye trazabilidad poco habitual (hashes SHA-256 por fichero, fingerprint del checkpoint, recipe.yaml y metadatos de construccion), lo que facilita la reproducibilidad. El coste es un incremento de perplejidad del 5,24 % en WikiText-2 respecto al base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3-14B), pesos cuantizados con AWQ |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-14B) |
| Tipos de cuantizacion | AWQ weight-only W4A16: pesos int4, grupo 128, simetrico, observer memoryless_minmax; activaciones bf16; lm_head en bf16 |
| Idiomas soportados | no disponible en la informacion proporcionada (heredados de Qwen3-14B) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors (pack-quantized), compatible con vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-14B original: un transformer decoder-only denso de 14.768 millones de parametros, con atencion por cabezas y capas feed-forward estandar. Este checkpoint no reentrena ni afina el modelo; aplica exclusivamente cuantizacion de pesos. La receta AWQ usa `duo_scaling: true` y `n_grid: 20`, con los mapeos de suavizado por defecto (input_layernorm hacia q/k/v, v_proj hacia o_proj, post_attention_layernorm hacia gate/up, up_proj hacia down_proj), documentados en `recipe.yaml`. La capa `lm_head` queda excluida de la cuantizacion y se mantiene en bfloat16.

Los datos de calibracion son C4 en ingles (`allenai/c4`, fichero `en/c4-train.00000-of-01024.json.gz`), con 128 secuencias de 2048 tokens extraidas como ventanas aleatorias, siguiendo el cargador C4 del paper de GPTQ. La construccion se realizo con llm-compressor 0.14.0.1 y compressed-tensors 0.19.0, y se verifico la carga y generacion con vLLM 0.25.0 usando el kernel Marlin. La model card registra un cambio en memoria durante la calibracion (`AWQModifier._run_samples` conserva solo `output[0]`, sin alterar valores de retorno), anotado en `agent30_build.json`. No se realizo RLHF, DPO ni ninguna fase de alineamiento adicional sobre este checkpoint.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen3-14B base, incluyendo el modo de razonamiento del modelo original (etiquetas think), aunque este checkpoint no ha sido re-evaluado para ellas.
- Generacion de codigo y matematicas: capacidades propias del modelo base, no verificadas especificamente en la version cuantizada.
- Tool calling y function calling: soportados por el modelo base; no se han validado en este checkpoint.
- Razonamiento multi-paso y uso como agente: teoricamente disponible por herencia del base, sin evaluacion publicada en la version cuantizada.
- Capacidades multilingues: heredadas del Qwen3-14B, sin listado de idiomas en la informacion disponible.
- Capacidad especial: el proposito declarado del checkpoint es servir de material de estudio para simulacion social (encuestas y efectos de tratamiento), no una capacidad nueva del modelo.
- Integracion con vLLM: carga y genera con vLLM 0.25.0 mediante el kernel Marlin, segun verificacion del autor.

## Casos de uso

- Estudio de cuantizacion en simulacion social: el caso de uso declarado por el autor. Permite comparar respuestas del modelo cuantizado a 4 bits frente al bf16 en tareas de prediccion de respuestas a encuestas y estimacion de efectos de tratamiento, aislando el efecto de la cuantizacion sobre el comportamiento.
- Reproduccion de experimentos de PTQ: la presencia de `recipe.yaml`, `agent30_build.json`, `SHA256SUMS` y el fingerprint `ckpt_sha` permite reconstruir y verificar el proceso de cuantizacion, util para trabajos de reproducibilidad en compresion de modelos.
- Despliegue de bajo coste en GPUs de consumo: con un repositorio de 9,9 GB, el modelo cabe en GPUs de 12-16 GB de VRAM, lo que permite experimentar con un modelo de 14B en hardware asequible para prototipos y docencia.
- Servicio de inferencia con vLLM: al estar empaquetado en compressed-tensors, se sirve directamente con `vllm serve` y aprovecha el kernel Marlin para decodificacion por lotes en entornos de investigación.
- Evaluacion comparativa de kernels de cuantizacion: sirve como punto de comparacion frente a variantes GPTQ y RTN del mismo modelo base, midiendo perplejidad y comportamiento cualitativo.
- Base para experimentos de alineamiento o evaluacion posteriores: al ser un derivado Apache-2.0 del Qwen3-14B, puede usarse como punto de partida en estudios que necesiten un modelo de 14B con huella de memoria reducida, siempre que se acepte la perdida de calidad documentada.

## Benchmarks y rendimiento

La unica metrica publicada es la perplejidad de tokens en WikiText-2 raw test, con ventanas no solapadas de 2048 tokens (protocolo de los papers de GPTQ y AWQ):

| Modelo | Perplejidad de tokens | Incremento de PPL |
|---|---|---|
| Qwen3-14B (bf16) | 8,643 | — |
| Este modelo (AWQ W4A16) | 9,096 | +5,24 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10-12 GB para pesos y overhead en vLLM con el checkpoint tal cual (9,9 GB de pesos mas cache KV y buffers). Con contexto largo la cache KV crece de forma adicional.
- GPU recomendadas: NVIDIA A100, H100, L40S para produccion; RTX 4090 (24 GB), RTX 4080 (16 GB) y RTX 4070 Ti Super (16 GB) para uso local.
- Cabe en GPU de consumo: si, en GPUs con 16 GB o mas de VRAM; en 12 GB puede requerir reducir el contexto o el tamano de lote.
- Opciones de despliegue: vLLM (verificado con 0.25.0 y kernel Marlin). No se documenta soporte de llama.cpp, Ollama ni TGI para este checkpoint concreto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | PPL WikiText-2 | Licencia | Formato |
|---|---|---|---|---|---|---|
| Este modelo (Qwen3-14B AWQ W4A16) | 14,77 B | no disponible | AWQ int4, grupo 128 | 9,096 | Apache-2.0 | safetensors / compressed-tensors |
| Qwen/Qwen3-14B (bf16) | 14,77 B | no disponible | ninguna | 8,643 | Apache-2.0 | safetensors |
| Variantes GPTQ/RTN del mismo base (estudio del autor) | 14,77 B | no disponible | GPTQ/RTN a 8 y 4 bits | no disponible | Apache-2.0 | no disponible |

La comparacion con otras familias de modelos de tamano similar (por ejemplo, Llama 3.1 8B o Mistral 12B) no esta disponible en la informacion proporcionada y no se han publicado resultados de tareas que permitan situar este checkpoint frente a ellas.

## Limitaciones y advertencias

- Perdida de calidad medible: incremento de perplejidad del 5,24 % en WikiText-2 frente al bf16, con posible degradacion mayor en tareas sensibles a la precision numerica (matematicas, codigo, razonamiento largo).
- Checkpoint de investigacion: el autor lo declara explicitamente como material para un estudio de simulacion social y advierte que no esta ajustado ni evaluado para otros usos.
- Sin evaluacion de tareas: no hay resultados de MMLU, HumanEval, GSM8K ni de tool calling en la version cuantizada, por lo que su rendimiento real en produccion es incierto.
- Calibracion solo en ingles: los datos de calibracion son C4 en ingles, lo que puede agravar la degradacion en otros idiomas respecto al modelo base.
- Riesgo de alucinacion: heredado del Qwen3-14B base; la cuantizacion puede amplificarlo en contextos largos o tareas de razonamiento.
- Sesgos: no documentados en la informacion disponible; se heredan los del modelo base.
- Licencia: Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para produccion y la responsabilidad de validacion recae en el usuario.
- Formato especifico: el checkpoint esta pensado para vLLM con compressed-tensors; no se documenta compatibilidad con otras herramientas de inferencia.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, sin mantenimiento ni comunidad que lo respalde.

## Enlaces

- Hugging Face: https://huggingface.co/Sultang116/Qwen3-14B-AWQ-W4A16-PTQ-LSS
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Codigo del estudio: https://anonymous.4open.science/r/ptq-lss-6112
