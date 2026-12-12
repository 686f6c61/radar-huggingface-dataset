# staccs/Qwen4-35B-A3B-Uncensored-Qwencoin

## Resumen

`staccs/Qwen4-35B-A3B-Uncensored-Qwencoin` es un repositorio de Hugging Face derivado de `OpenUncensored/Qwen4-35B-A3B-Uncensored`, un modelo de lenguaje de tipo mixture-of-experts (MoE) con capacidades de vision-lenguaje (pipeline `image-text-to-text`) y familia de arquitectura `Qwen4MoeForConditionalGeneration` (`model_type: qwen4_moe`). El autor, `staccs`, lo publica como "open bake", un estado intermedio de un proceso de modificacion de pesos que pretende incrustar circuitos ejecutables (SHA-256, QWork/1, Leanify/1) en el modelo base.

El modelo base tiene 56.823.261.843 parametros totales segun los safetensors reales del repositorio, con un esquema MoE que en el nombre se declara como 35B-A3B (aproximadamente 35.000 millones de parametros totales y 3.000 millones activos por token, aunque la cifra real del checkpoint difiere). El repositorio ocupa 116,7 GB y solo distribuye pesos en bfloat16 (105,8 GiB en 34 archivos safetensors), sin cuantizaciones GGUF ni otros formatos.

La relevancia de este repositorio es limitada y fundamentalmente experimental: la propia model card declara que el "bake" esta abierto, que ninguna conversion ha pasado la puerta de validacion y que no se ha generado ni un token desde los checkpoints publicados. No es un modelo listo para produccion, sino un artefacto de investigacion sobre modificacion de pesos en modelos MoE con vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capacidades de vision-lenguaje (`Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe`) |
| Parametros totales | 56.823.261.843 (segun safetensors del repo) |
| Parametros activos | no disponible (el nombre indica esquema A3B, sin confirmacion en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bfloat16), 34 archivos, 105,8 GiB |

## Arquitectura y entrenamiento

La arquitectura es un transformer de mezcla de expertos (MoE) con modulo de vision, identificado por la familia `Qwen4MoeForConditionalGeneration` y el `model_type: qwen4_moe`. El modelo deriva de `OpenUncensored/Qwen4-35B-A3B-Uncensored`, que a su vez es una version "abliterated" (modificacion de pesos para eliminar el comportamiento de rechazo) del modelo Qwen4 original. La model card no aporta datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

El repositorio en si no entrena nada: es un "bake" que intenta anadir tensores nuevos (un manifiesto de circuitos `model-qwencoin-circuits.safetensors`) sin modificar los tensores del modelo base. Segun la model card, la construccion no ha superado la puerta de validacion: la fila `forward-reads-circuit` figura como `fail`, y las filas de conformidad SHA-256, Leanify y Node estan `pending` por falta de los ficheros de conformidad correspondientes. La card tambien indica que no existe plantilla de chat upstream ni slot nativo de herramientas.

## Capacidades

- Generacion de texto y razonamiento: capacidades heredadas del modelo base Qwen4, sin datos especificos en la model card.
- Vision-lenguaje: el pipeline declarado es `image-text-to-text`, por lo que el modelo acepta imagenes y texto como entrada.
- Modo "uncensored/abliterated": el modelo base ha sido modificado para reducir los rechazos de contenido.
- Tool calling: no disponible; la model card indica que no se detecta slot nativo de herramientas upstream.
- Agentes y razonamiento multi-paso: no disponible como capacidad verificada.
- Multilingue: solo se declara ingles (`en`).
- Capacidades especiales (circuitos SHA-256, Leanify, Node): declaradas como objetivo del bake, pero no verificadas; la puerta de validacion no ha pasado.

## Casos de uso

- Investigacion sobre modificacion de pesos en MoE: el repositorio sirve como artefacto para estudiar como anadir tensores a un modelo MoE sin alterar los existentes, util para quienes investigan tecnicas de edicion de pesos.
- Estudio de modelos "abliterated": permite analizar el efecto de la eliminacion de rechazos en un modelo con vision, comparando con el base `OpenUncensored/Qwen4-35B-A3B-Uncensored`.
- Experimentacion con vision-lenguaje en ingles: el pipeline `image-text-to-text` permite probar tareas de descripcion de imagenes o VQA en ingles, siempre que se cargue con transformers o vLLM en hardware con al menos 106 GiB de memoria.
- Reproduccion de la puerta de validacion: investigadores pueden intentar completar las filas pendientes (`stock-loader`, `sha256-trace`, etc.) y generar los ficheros de conformidad que faltan.
- Analisis de licencias y trazabilidad: util para estudiar como se documentan los linajes de modelos derivados y las obligaciones de la licencia Apache 2.0.
- No recomendado para produccion: al no haberse generado ningun token desde los checkpoints y fallar la validacion del circuito, no es adecuado para atencion al cliente, generacion de codigo ni pipelines reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 106 GiB (105,8 GiB de pesos mas overhead).
- No cabe en GPU de consumo: la model card indica explicitamente que no entra en 24 GB ni en 36 GB.
- Cabe en sistemas con 128 GB de memoria unificada, como Strix Halo (segun la tabla de la model card).
- GPU recomendadas: no disponible; por tamano, requeriria configuraciones multi-GPU de clase A100/H100 con suficiente memoria agregada.
- Opciones de despliegue: transformers y vLLM con safetensors; no hay GGUF ni cuantizaciones en el repositorio.
- TensorFold (ROCm, MLX, MPS): anunciado como "coming", con PRs abiertos pero sin checkpoint funcional.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| staccs/Qwen4-35B-A3B-Uncensored-Qwencoin | 56,8B (MoE, vision) | no disponible | apache-2.0 | bake abierto, sin validar |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | no disponible | no disponible | no disponible | modelo base, abliterated |
| Qwen4-35B-A3B (original) | ~35B (MoE) | no disponible | no disponible | modelo upstream de referencia |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El bake no ha superado la puerta de validacion: la fila `forward-reads-circuit` falla y varias filas de conformidad estan pendientes.
- No se ha generado ningun token desde los checkpoints publicados; el modelo no esta probado en inferencia real.
- No hay plantilla de chat ni slot nativo de herramientas, lo que limita el uso conversacional y el tool calling.
- Solo soporta ingles, lo que excluye uso multilingue.
- El modelo base es "abliterated", lo que implica riesgos de contenido inapropiado y menor fiabilidad en filtros de seguridad.
- Riesgo de alucinacion: no cuantificado, pero inherente a modelos de lenguaje sin validacion especifica.
- La licencia Apache 2.0 permite uso comercial, pero el estado experimental del repositorio desaconseja cualquier despliegue en produccion.
- La model card retira afirmaciones previas sobre circuitos SHA-256 y Leanify incrustados en los pesos; no deben asumirse como funcionales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-Uncensored-Qwencoin
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/5
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/6
