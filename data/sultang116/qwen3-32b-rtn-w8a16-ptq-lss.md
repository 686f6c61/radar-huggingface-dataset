# Sultang116/Qwen3-32B-RTN-W8A16-PTQ-LSS

## Resumen

Qwen3-32B-RTN-W8A16-PTQ-LSS es un checkpoint cuantizado del modelo Qwen/Qwen3-32B, publicado por el usuario Sultang116. Se trata de una cuantizacion post-entrenamiento de solo pesos (weight-only) en 8 bits con activaciones en 16 bits, generada mediante el metodo RTN (round-to-nearest, sin calibracion) con la libreria llm-compressor y empaquetada en formato compressed-tensors. El objetivo declarado no es distribuir un modelo de proposito general, sino servir como artefacto de investigacion para medir como la cuantizacion post-entrenamiento afecta al comportamiento de LLMs empleados en simulacion social, en tareas como prediccion de respuestas a encuestas y estimacion de efectos de tratamiento.

El modelo base, Qwen3-32B, es un transformer denso de la familia Qwen3 desarrollado por Alibaba Qwen, con soporte de razonamiento en modo thinking y capacidades multilingues. La cuantizacion reduce el peso del checkpoint a 34,8 GB en el repositorio, manteniendo el `lm_head` en bfloat16 y excluyendolo de la cuantizacion. Segun el autor, la perplejidad de tokens en WikiText-2 apenas varia respecto al modelo base en bfloat16 (+0,03%), lo que sugiere una degradacion minima en esa metrica concreta.

La relevancia de esta ficha es doble: por un lado documenta una receta reproducible de cuantizacion W8A16 con RTN sobre un modelo de 32B; por otro, advierte de que se trata de un checkpoint de investigacion no evaluado para otros usos. Los datos de parametros disponibles en safetensors (9.601.701.760) no coinciden con el tamano nominal del modelo base, por lo que deben interpretarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-32B); cuantizacion weight-only W8A16 con compressed-tensors |
| Parametros totales | 9.601.701.760 (dato real de safetensors); el modelo base Qwen3-32B declara 32B nominales, no disponible la discrepancia |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-32B) |
| Tipos de cuantizacion | W8A16: pesos int8, grupo de 128, simetrico, observer memoryless_minmax; activaciones bfloat16; `lm_head` en bfloat16 |
| Idiomas soportados | No disponible en la informacion proporcionada (heredados del modelo base) |
| Licencia | Apache-2.0 (heredada de Qwen/Qwen3-32B) |
| Formato de pesos | safetensors, empaquetado compressed-tensors `pack-quantized`; compatible con vLLM |

## Arquitectura y entrenamiento

El checkpoint no ha sido entrenado desde cero: es una derivacion cuantizada del modelo Qwen/Qwen3-32B en la revision `9216db5781bf21249d130ec9da846c4624c16137`. La arquitectura subyacente es la de Qwen3-32B, un transformer denso con atencion por cabezas y las innovaciones propias de la familia Qwen3 (modo de razonamiento explicito mediante etiquetas think, soporte multilingue y tool calling). No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

La innovacion tecnica de este checkpoint es la receta de cuantizacion: RTN (round-to-nearest) sin calibracion, con cuantizacion por grupos de tamano 128, simetrica, observer `memoryless_minmax`, aplicada solo a los pesos (int8) y manteniendo activaciones en bfloat16. Se excluye `lm_head`, que permanece en bfloat16. El empaquetado usa compressed-tensors 0.19.0 y la construccion se realizo con llm-compressor 0.14.0.1. El autor verifica la carga y generacion con vLLM 0.25.0 usando el kernel Marlin. Se incluye un fichero `recipe.yaml` con la receta exacta y metadatos de construccion en `agent30_build.json`, ademas de huellas SHA-256 por fichero (`SHA256SUMS`) y una huella global del checkpoint (`ckpt_sha`).

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3-32B, incluyendo modo de razonamiento con etiquetas think.
- Codigo y matematicas: capacidades propias de Qwen3-32B, no reevaluadas en este checkpoint.
- Tool calling / function calling: heredado del modelo base; no verificado de forma especifica en este checkpoint.
- Soporte de agentes y razonamiento multi-paso: heredado del modelo base; no verificado en este checkpoint.
- Capacidades multilingues: heredadas del modelo base; los idiomas concretos no estan disponibles en la informacion proporcionada.
- Capacidad especial: el checkpoint esta pensado para simulacion social (prediccion de respuestas a encuestas y estimacion de efectos de tratamiento), aunque no se ha ajustado ni evaluado para otros usos.
- No se documentan capacidades de vision ni audio en la informacion proporcionada.

## Casos de uso

- Estudio de cuantizacion en simulacion social: usar el checkpoint como variante W8A16 frente al base bfloat16 para medir el impacto de la cuantizacion en prediccion de respuestas a encuestas y estimacion de efectos de tratamiento. Es el uso declarado por el autor.
- Investigacion sobre degradacion por cuantizacion: comparar la perplejidad y el comportamiento generativo de esta variante RTN W8A16 con variantes GPTQ y AWQ a 8 y 4 bits, tal como plantea el estudio original.
- Despliegue de bajo coste en vLLM: servir el modelo con `vllm serve` aprovechando el kernel Marlin para reducir huella de memoria frente al base en bfloat16, en entornos donde el ahorro de VRAM sea critico.
- Generacion de texto a gran escala en investigacion: usar el modelo como generador en pipelines de sintesis de datos o anotacion, aceptando que no ha sido evaluado fuera del contexto de simulacion social.
- Reproducibilidad de recetas de cuantizacion: emplear `recipe.yaml` y `agent30_build.json` como referencia para replicar la receta RTN W8A16 sobre otros modelos de la familia Qwen3.
- Verificacion de integridad de checkpoints: usar `SHA256SUMS` y `ckpt_sha` en pipelines de validacion de artefactos antes de desplegar el modelo en produccion.

## Benchmarks y rendimiento

El unico dato publicado en la informacion proporcionada es la perplejidad de tokens en WikiText-2 raw test (ventanas no solapadas de 2048 tokens, criterio de los papers de GPTQ y AWQ):

| Modelo | Perplejidad de tokens | Incremento de perplejidad |
|---|---|---|
| Qwen3-32B (bf16) | 7,608 | — |
| Este modelo (RTN W8A16) | 7,610 | +0,03% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 34,8 GB, por lo que se necesita al menos esa cantidad de VRAM para cargar los pesos completos en GPU; con overhead de activaciones y cache KV, el requisito real sera superior.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano, se situa en el rango de GPUs de datacenter (A100 80 GB, H100) o configuraciones multi-GPU.
- Cabe en consumer GPU: no disponible de forma confirmada; 34,8 GB supera la VRAM de una RTX 4090 (24 GB), por lo que no cabe en una unica GPU consumer de gama alta sin tecnicas adicionales.
- Opciones de despliegue: vLLM 0.25.0 con kernel Marlin (verificado por el autor). No se documentan otras opciones (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Qwen3-32B RTN W8A16) | 9.601.701.760 (safetensors) | No disponible | W8A16, RTN, grupo 128 | Apache-2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-32B (base bf16) | 32B nominales | No disponible | bf16 | Apache-2.0 | Hugging Face |
| Variantes GPTQ/AWQ de Qwen3-32B | No disponible | No disponible | 8 y 4 bits | Apache-2.0 (heredada) | No disponible en la informacion proporcionada |

No se dispone de datos de rendimiento comparativo (benchmarks) entre estas variantes en la informacion proporcionada; la unica comparacion publicada es la perplejidad en WikiText-2 frente al base bfloat16.

## Limitaciones y advertencias

- Checkpoint de investigacion: el autor indica explicitamente que no esta ajustado ni evaluado para usos distintos de la simulacion social.
- Discrepancia de parametros: el dato real de safetensors (9.601.701.760) no coincide con el tamano nominal del modelo base (32B); conviene verificar la integridad y el mapeo de pesos antes de usarlo en produccion.
- Riesgo de alucinacion: no evaluado en este checkpoint; se hereda el comportamiento del modelo base, no medido aqui.
- Sesgos conocidos: no documentados en la informacion proporcionada; se heredan los del modelo base.
- Limitaciones de contexto e idioma: no disponibles en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser una derivacion de Qwen3-32B conviene revisar las condiciones del modelo base y conservar los avisos de licencia.
- Degradacion por cuantizacion: aunque la perplejidad en WikiText-2 apenas aumenta (+0,03%), no se han publicado evaluaciones en tareas generativas, de razonamiento o de tool calling, donde la cuantizacion puede afectar de forma distinta.
- Sin datos de despliegue fuera de vLLM: no se documenta compatibilidad con otros motores de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sultang116/Qwen3-32B-RTN-W8A16-PTQ-LSS
- Modelo base Qwen/Qwen3-32B: https://huggingface.co/Qwen/Qwen3-32B
- Codigo del estudio (anonimo): https://anonymous.4open.science/r/ptq-lss-6112
