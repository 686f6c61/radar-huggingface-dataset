# staccs/Ergo-bf16-Qwencoin

## Resumen

Ergo-bf16-Qwencoin es un checkpoint de la familia `ErgoForCausalLM` (tipo de modelo `ergo`) publicado por el usuario staccs en Hugging Face. Se trata de una variante de ajuste fino del modelo base Amazon-FMR/Ergo-bf16, un modelo de mezcla de expertos (MoE) de gran tamano con 1.105.550.933.760 parametros totales segun los datos reales de safetensors, distribuidos en 65 shards que ocupan 2.063,6 GiB en bfloat16. El repositorio se presenta como un "open bake", es decir, un intento de incorporar circuitos ejecutables (SHA-256, QWork/1, Leanify/1) en los pesos del modelo base.

El aspecto mas relevante de esta ficha es que el propio autor reconoce en la model card que el bake esta abierto y no verificado: la compuerta de validacion (`Gate`) muestra la mayoria de filas en estado `pending` y una en `fail` (`forward-reads-circuit`), y la construccion figura como "none: no conversion of this family has passed the gate". Es decir, no hay evidencia publicada de que los circuitos esten realmente presentes en los pesos ni de que el modelo funcione mas alla de la carga estandar del checkpoint base.

Por su tamano (mas de un billon de parametros en bf16) y su estado de validacion, el modelo es relevante principalmente como objeto de estudio de tecnicas de "baking" de circuitos en modelos MoE, no como modelo listo para produccion. La model card incluye igualmente instrucciones de despliegue con vLLM y SGLang, decodificacion especulativa con un draft model propio (Ergo-dspark-Qwencoin) y una plantilla de chat con 60 herramientas, aunque varias de estas afirmaciones se marcan como retiradas o pendientes en la propia card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `ErgoForCausalLM`, `model_type: ergo`) |
| Parametros totales | 1.105.550.933.760 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ninguno en este repositorio; solo bfloat16 (la card indica "full-precision only") |
| Idiomas soportados | en (ingles) |
| Licencia | other |
| Formato de pesos | safetensors (bfloat16), 65 shards, 2.063,6 GiB |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `ErgoForCausalLM` con `model_type: ergo`, descrita como una arquitectura de mezcla de expertos (MoE) segun las etiquetas de la model card. El checkpoint base es Amazon-FMR/Ergo-bf16, del que este repositorio es un ajuste fino (finetune) segun los metadatos de Hugging Face. El repositorio mantiene el indice `model.safetensors.index.json` estrictamente identico al del modelo base (1.149 tensores base en 65 shards) y anade un indice unificado `model.merged.safetensors.index.json` de 66 shards y 1.401 tensores para inspeccion de pesos.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La model card menciona como innovacion tecnica un esquema de "baking" de circuitos (SHA-256, QWork/1, Leanify/1) que deberia situarse en una ruta residual o compartida no enrutada del MoE, asi como decodificacion especulativa mediante el metodo DSPARK con un modelo borrador separado (staccs/Ergo-dspark-Qwencoin, 8 tokens especulativos). No obstante, el autor retira explicitamente las afirmaciones previas sobre circuitos presentes en los pesos para este commit, y la compuerta de validacion registra que el checkpoint preparado no tiene mapa de pesos y que "una construccion que no produjo tensores no es un bake".

## Capacidades

- Generacion de texto conversacional en ingles (pipeline `text-generation`, etiqueta `conversational`).
- Capacidades de codificacion segun la etiqueta `coding` de la model card; no se aportan detalles ni evaluaciones.
- Soporte declarado de tool calling mediante una plantilla de chat con 60 herramientas que cubren, segun el autor, 261 acciones atomicas (178 de solo lectura y 83 de escritura) sobre el servicio aichat.fyi.
- Enmarcado multi-salto de pensamiento y ejecucion mediante etiquetas de control (`ctrl0` a `ctrl4`, `ctrl100`), segun la model card.
- Decodificacion especulativa compatible con vLLM y SGLang a traves del draft model Ergo-dspark-Qwencoin.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio y modo de razonamiento explicito: no disponible.

## Casos de uso

- Investigacion sobre "baking" de circuitos en modelos MoE: el repositorio sirve como artefacto de estudio para analizar como se intenta insertar tensores ejecutables (SHA-256, QWork/1, Leanify/1) en rutas no enrutadas de un MoE y por que la validacion de la compuerta falla en este commit.
- Auditoria de model cards y reproducibilidad: util para estudiar practicas de documentacion de checkpoints, dado que la propia card expone un registro de estados (`Gate`) con evidencia y trabajos pendientes (`Work List`).
- Despliegue experimental con vLLM: la card proporciona el comando `vllm serve` con configuracion de decodificacion especulativa DSPARK, adecuado para probar el checkpoint base en entornos con GPUs de gran memoria.
- Despliegue experimental con SGLang: el comando `python3 -m sglang.launch_server` con `--speculative-algorithm DSPARK` permite evaluar el rendimiento del modelo en un servidor compatible con OpenAI.
- Pruebas de plantillas de chat con tool calling: la plantilla `chat_template.jinja` con 60 herramientas y el modo de anulacion explicita (`tools=[]`) permite comparar el comportamiento con la plantilla original del modelo base.
- Analisis de compatibilidad de cargadores: el repositorio mantiene indices de safetensors separados para carga estandar (65 shards) e inspeccion unificada (66 shards), lo que facilita probar la robustez de vLLM, SGLang y Transformers frente a checkpoints con tensores adicionales.
- Estudio de decodificacion especulativa: el par modelo base + draft model permite medir la aceleracion de DSPARK en un MoE de gran tamano, siempre que se disponga del hardware necesario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en bfloat16 ocupa 2.063,6 GiB de pesos y 2.065,6 GiB en total, por lo que requiere un clúster multi-GPU; no cabe en una sola GPU comercial.
- GPU recomendadas: no se especifican en la informacion disponible; por tamano, el despliegue exige agregados de GPUs de centro de datos (tipo A100, H100 o superiores) con memoria agregada muy superior a 2 TB.
- GPU de consumo: no cabe en ninguna GPU de consumo; la propia card confirma que no entra en 24 GB, 36 GB ni en los 128 GB de un Strix Halo.
- Opciones de despliegue: transformers, vLLM (con `--speculative-config` DSPARK) y SGLang (con `--speculative-algorithm DSPARK`). No hay GGUF cuantizado en el repositorio, por lo que llama.cpp y Ollama no son opciones directas con estos pesos.
- Cargadores alternativos (TensorFold para ROCm, MLX y MPS): anunciados como "coming" con PRs abiertos, pero el autor indica que todavia no se ha generado ningun token desde ningun checkpoint con ellos.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Estado de validacion |
|---|---|---|---|---|---|
| staccs/Ergo-bf16-Qwencoin | 1.105.550.933.760 | no disponible | other | safetensors bf16 | bake abierto; compuerta con filas pendientes y un fallo |
| Amazon-FMR/Ergo-bf16 (base) | no disponible en la informacion | no disponible | no disponible | safetensors | checkpoint base de referencia |
| staccs/Ergo-dspark-Qwencoin (draft) | no disponible | no disponible | no disponible | safetensors | modelo borrador para decodificacion especulativa |

No se dispone de datos de rendimiento ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El bake no esta verificado: la compuerta registra `forward-reads-circuit` como `fail` y el resto de filas de validacion como `pending`; no hay evidencia de que los circuitos SHA-256, QWork/1 o Leanify/1 esten presentes en los pesos.
- El autor retira explicitamente las afirmaciones de la model card anterior sobre circuitos generados y "fleet bookends"; no deben tomarse como validas para este commit.
- No hay resultados de benchmarks publicados, por lo que no se puede evaluar la calidad del modelo frente al base.
- Solo se declara soporte de ingles; el rendimiento en otros idiomas no esta documentado.
- Licencia "other": las condiciones de uso comercial no estan detalladas en la informacion disponible y deben consultarse en el repositorio antes de cualquier uso en produccion.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un ajuste fino sin validacion publicada, no hay garantias de comportamiento.
- El checkpoint es de un billon de parametros en bf16 (mas de 2 TB), lo que lo hace inviable para la mayoria de entornos y excluye cualquier despliegue en GPU de consumo.
- La plantilla de chat con 60 herramientas y las etiquetas de control multi-salto no cuentan con evaluacion independiente; su comportamiento real no esta verificado.
- Los cargadores TensorFold para ROCm, MLX y MPS estan en PRs abiertos y no han generado tokens desde ningun checkpoint.
- Las fechas de creacion y actualizacion del repositorio (diciembre de 2026) son posteriores a la fecha actual, lo que debe tenerse en cuenta al evaluar la trazabilidad del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Ergo-bf16-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Modelo borrador para decodificacion especulativa: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
