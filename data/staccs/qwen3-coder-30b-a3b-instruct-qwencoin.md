# staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin

## Resumen

Qwen3-Coder-30B-A3B-Instruct-Qwencoin es un repositorio derivado del modelo Qwen3-Coder-30B-A3B-Instruct de Alibaba Qwen, publicado por el usuario staccs bajo el marco que el autor denomina "open bake". Se trata de una revision de la model card (sin modificacion de pesos segun la propia documentacion) de un modelo Mixture-of-Experts con 30.532.122.624 parametros totales (aproximadamente 30,5 mil millones) y arquitectura qwen3_moe. El modelo base es un modelo de codigo e instrucciones de la familia Qwen3, distribuido en formato safetensors en bfloat16 con un peso total de 56,87 GiB repartidos en 16 archivos.

El repositorio no es un modelo nuevo ni un fine-tune verificado: la propia model card indica explicitamente que el estado del "bake" es abierto ("Bake status: OPEN"), que no se ha ejecutado una carga completa con `from_pretrained` (fila `stock-loader` en estado pendiente), que el checkpoint no contiene un mapa de pesos que lea el circuito propuesto (fila `forward-reads-circuit` en estado fail) y que no existen los manifiestos de conformidad SHA256, Leanify ni Node. En otras palabras, el artefacto es una propuesta de trabajo abierta, no un modelo con capacidades adicionales demostradas.

Por tanto, lo que realmente se puede evaluar hoy es el modelo base Qwen3-Coder-30B-A3B-Instruct, del que hereda arquitectura, pesos y licencia Apache 2.0. La relevancia de esta ficha es, sobre todo, documental y de advertencia: sirve para que desarrolladores e investigadores entiendan que este repositorio no debe tratarse como un modelo listo para produccion ni como una mejora verificada del base, sino como un experimento de investigacion en curso con afirmaciones retiradas y puertas de validacion sin superar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer Mixture-of-Experts (MoE), familia `Qwen3MoeForCausalLM`, `model_type: qwen3_moe` |
| Parametros totales | 30.532.122.624 (30,5 B) |
| Parametros activos | no disponible en la informacion proporcionada (el sufijo A3B del base sugiere ~3 B activos, pero no se confirma aqui) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible en este repositorio; la card indica "none in this repo" y "full-precision only" (solo bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (terminos del upstream preservados) |
| Formato de pesos | safetensors (bfloat16), 56,87 GiB en 16 archivos; tamano total del repo 66,6 GB |
| Modelo base | Qwen/Qwen3-Coder-30B-A3B-Instruct |
| Commit upstream | `b2cff646eb4bb1d68355c01b18ae02e7cf42d120` |
| Commit del bake | `df47df07d010b1daab5f571041e2bc536d642e413e0d26531c650011d94b77b7` |
| Plantilla de chat | ninguna en el upstream segun la card |
| Estado del bake | OPEN (sin superar la puerta de validacion) |

## Arquitectura y entrenamiento

La arquitectura es un transformer con capas de mezcla de expertos (MoE) de la familia Qwen3, identificada como `Qwen3MoeForCausalLM` con `model_type: qwen3_moe`. El repositorio declara 30,5 mil millones de parametros totales en bfloat16. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, composicion del dataset, uso de RLHF, DPO u otras tecnicas de alineacion del modelo base; esos datos corresponderian a la model card oficial de Qwen y no se incluyen aqui.

Respecto a la innovacion que motiva este repositorio, la card describe un intento de incorporar un "circuito" ejecutable (con componentes denominados SHA-256, QWork/1 y Leanify/1) dentro de los pesos del modelo, de modo que el forward pass estandar lo ejecute. Sin embargo, la propia puerta de validacion documenta que esta construccion no ha producido tensores verificables: la fila `forward-reads-circuit` figura como `fail`, no existe manifiesto `qwencoin-circuits.json` que cubra el archivo `model-qwencoin-circuits.safetensors`, y las filas de conformidad (`sha256-trace`, `leanify-trace`, `node-invariant`) estan pendientes por ausencia de los ficheros `SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json` y `NODE-CONFORMANCE.json`. Ademas, la card retira explicitamente las afirmaciones de versiones anteriores sobre circuitos generados y sobre la presencia de un circuito SHA-256, QWork/1 o Leanify/1 en los pesos. Los loaders para ROCm, MLX y MPS (TensorFold) estan en PRs abiertos y, segun la card, no se ha generado ningun token desde ningun checkpoint.

## Capacidades

- Generacion de texto y codigo: hereda las capacidades del modelo base Qwen3-Coder-30B-A3B-Instruct (generacion de codigo, instrucciones y razonamiento tecnico), aunque este repositorio no documenta ni verifica ninguna capacidad adicional.
- Soporte de tool calling: la card menciona la sintaxis nativa de herramientas de la familia (`qwen_hermes` / `qwen35_xml`, con formato `<tool_call><function=NAME><parameter=K>V</parameter></function></tool_call>`), pero el "tool-slot" para las llamadas sha256 y leanify figura como trabajo pendiente, no implementado.
- Capacidades de agente y razonamiento multi-paso: no disponibles ni verificadas en este repositorio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles ni documentadas para este repositorio.
- Circuito SHA-256 / Leanify / Node: propuesto en la card pero no demostrado; la puerta de validacion lo marca como fallido o pendiente.

## Casos de uso

- Evaluacion del modelo base para generacion de codigo: dado que los pesos son los del upstream en bfloat16, se puede usar el repositorio para probar el modelo base Qwen3-Coder-30B-A3B-Instruct en tareas de autocompletado y generacion de funciones, siempre que se asuma que no hay ninguna mejora verificada respecto al original.
- Investigacion sobre "bakes" y circuitos en pesos: util para estudiar la metodologia propuesta por el autor (insercion de circuitos ejecutables en un MoE), revisar la lista de trabajo abierta y reproducir o refutar las puertas de validacion.
- Auditoria de afirmaciones tecnicas: sirve como caso de estudio de una model card que retira afirmaciones previas y documenta explicitamente el estado de cada validacion, util para quienes disenan procesos de verificacion de modelos.
- Pruebas de carga con transformers y vLLM: la card indica que el repositorio funciona con transformers y vLLM sobre safetensors; se puede usar para validar pipelines de carga de un MoE de 30,5 B en bfloat16.
- Benchmarking del modelo base: al conservar los tensores upstream (segun la card, sin retarget, rename, widen ni rescale), puede emplearse para medir el rendimiento del base en tareas de codigo, con la advertencia de que el repositorio no aporta resultados propios.
- Docencia y divulgacion: como ejemplo de repositorio en estado "open" con puertas de validacion fallidas o pendientes, para explicar la diferencia entre una propuesta y un artefacto verificado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni metricas equivalentes, ni para el repositorio ni para el modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 57,62 GiB en total (56,87 GiB de pesos), segun la tabla de la propia card.
- GPU de 24 GB: no cabe en bfloat16 (la card marca "no" para 24 GB).
- GPU de 36 GB: no cabe en bfloat16 (la card marca "no" para 36 GB).
- GPU de 128 GB (Strix Halo): si cabe en bfloat16 (la card marca "yes").
- GPU recomendadas para el base en precision completa: A100 80 GB, H100 80 GB o configuraciones multi-GPU; no se dispone de datos especificos de latencia o throughput en la informacion proporcionada.
- Cuantizacion: no hay GGUF ni otros formatos cuantizados en este repositorio ("Quant types: none in this repo"), por lo que no se puede desplegar en GPUs de consumo de 24 GB sin cuantizar por cuenta propia.
- Opciones de despliegue: transformers y vLLM sobre safetensors; los loaders para ROCm, MLX y MPS (TensorFold) estan en PRs abiertos y no verificados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin | 30,5 B totales (MoE) | no disponible | Apache 2.0 | Hugging Face, safetensors bfloat16 | Revision de card sin validacion superada; sin cuantizaciones |
| Qwen/Qwen3-Coder-30B-A3B-Instruct | 30,5 B totales (MoE) | no disponible en esta ficha | Apache 2.0 | Hugging Face, safetensors | Modelo base oficial; referencia para comparar |
| Otros modelos de codigo de ~30 B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

La comparativa se limita al modelo base por falta de datos verificables sobre alternativas en la informacion suministrada.

## Limitaciones y advertencias

- El repositorio no ha superado su propia puerta de validacion: las filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant` estan pendientes y `forward-reads-circuit` figura como `fail`.
- No existe un manifiesto que cubra el archivo `model-qwencoin-circuits.safetensors`; la card reconoce que "una construccion que no produjo tensores no es un bake".
- Las afirmaciones de versiones anteriores sobre circuitos generados y sobre la presencia de SHA-256, QWork/1 o Leanify/1 en los pesos han sido retiradas por el propio autor.
- No hay cuantizaciones en el repositorio; el despliegue requiere bfloat16 y al menos 128 GB de memoria en una sola GPU segun la tabla de la card.
- No se documentan idiomas soportados, sesgos conocidos, tasas de alucinacion ni resultados de benchmarks.
- La licencia Apache 2.0 se preserva del upstream, pero el uso comercial debe atenerse a los terminos del modelo base oficial; no se ofrecen garantias adicionales.
- No se ha generado ningun token desde ningun checkpoint de TensorFold (ROCm, MLX, MPS) segun la propia card.
- No debe tratarse este repositorio como un modelo listo para produccion ni como una mejora verificada del base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen3-Coder-30B-A3B-Instruct-Qwencoin
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3-Coder-30B-A3B-Instruct
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
