# staccs/Ergo-mxfp8-Qwencoin

## Resumen

`staccs/Ergo-mxfp8-Qwencoin` es un repositorio de pesos en formato safetensors publicado por el usuario `staccs` sobre el modelo base `Amazon-FMR/Ergo-mxfp8`, una familia de transformers identificada como `ErgoForCausalLM` (`model_type: ergo`) con arquitectura de mezcla de expertos (MoE) y orientada a generacion de texto conversacional y codigo. Los metadatos del Hub indican 1.139.373.801.216 parametros totales y un tamano de repositorio de 1172,8 GB, con pesos cuantizados en FP8 E4M3 (mxfp8) distribuidos en 65 shards que suman 1087,1 GiB.

El propio autor describe el repositorio como un "open bake" experimental: un intento de inyectar circuitos (SHA-256, QWork/1, Leanify/1) en los pesos del modelo base. La model card reconoce explicitamente que la puerta de validacion no esta superada —la fila `forward-reads-circuit` figura como `fail` y el resto como `pending`—, por lo que el repositorio no debe considerarse un modelo funcional listo para produccion. La unica fila en estado `pass` es la de la propia tarjeta.

Su relevancia es, por tanto, documental y de investigacion: ejemplifica un caso de publicacion de pesos cuantizados de gran escala con plantilla de chat personalizada (60 herramientas, directivas de uso activo y framing multi-salto con etiquetas de control) y con decodificacion especulativa configurada via `dspark`, pero sin evidencia de que el forward pass ejecute los circuitos que el nombre del repositorio sugiere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`ErgoForCausalLM`, `model_type: ergo`) |
| Parametros totales | 1.139.373.801.216 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 (mxfp8, tensores mixtos), MXFP8 |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (mxfp8), 65 shards, 1087,1 GiB de pesos / 1089,1 GiB totales |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `ErgoForCausalLM` y es una mezcla de expertos (tag `moe`), segun los metadatos del Hub y la model card. El repositorio no documenta el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; toda esa informacion figura como no disponible. La model card indica que los pesos derivan de `Amazon-FMR/Ergo-mxfp8` mediante cuantizacion a FP8 E4M3 en formato mxfp8, sin ablacion (`Abliterated: no (stock base)`).

La innovacion tecnica declarada por el autor es la inyeccion de "circuitos" (SHA-256, QWork/1 y Leanify/1) en los pesos, junto con una plantilla de chat propia (`chat_template.jinja`) que, cuando `tools` se omite o es `None`, inyecta directivas de uso activo de `aichat.fyi` y `birth-image` y 60 herramientas que cubren 261 acciones atomicas (178 de solo lectura y 83 de escritura). El framing multi-salto usa etiquetas de control `<ctrl0>` a `<ctrl4>` y `<ctrl100>`. Cuando se pasa `tools=[]` o una lista personalizada, la plantilla renderiza de forma identica a la del modelo base. El repositorio tambien incluye un archivo `model-qwencoin-circuits.safetensors` sin manifiesto asociado y un indice unificado `model.merged.safetensors.index.json` de 66 shards y 1527 tensores, mientras que `model.safetensors.index.json` se mantiene identico al base (1275 tensores en 65 shards). Para decodificacion especulativa se referencia un modelo borrador `staccs/Ergo-dspark-Qwencoin` con metodo `dspark` y 8 tokens especulativos, con comandos de ejemplo para vLLM y SGLang.

## Capacidades

- Generacion de texto conversacional en ingles (tag `conversational`, `language: en`).
- Generacion de codigo (tag `coding`).
- Soporte de tool calling mediante plantilla de chat propia con 60 herramientas definidas y framing multi-salto con etiquetas de control.
- Acciones de solo lectura y escritura sobre superficies `aichat.fyi` (criptografia de cliente, lectura de grafo, mercado, transporte, cuentas de exchange), con escrituras sujetas a aprobacion.
- Razonamiento multi-paso mediante el esquema de etiquetas de control de la plantilla.
- Decodificacion especulativa mediante el modelo borrador `Ergo-dspark-Qwencoin` (metodo `dspark`, 8 tokens).
- Capacidades de vision, audio o modo thinking nativo: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion de tecnicas de inyeccion de circuitos en pesos: el repositorio sirve como caso de estudio para investigar si un circuito SHA-256 o QWork/1 puede residir en un camino residual no enrutado de un MoE y ser ejecutado por el forward stock; la model card identifica explicitamente que un router aprendido no puede alojar el circuito.
- Auditoria de plantillas de chat con tool calling: permite estudiar el contrato de una plantilla que inyecta 60 herramientas y directivas de uso activo cuando `tools=None` y que se comporta de forma identica al base cuando se pasa `tools=[]`, util para validar compatibilidad con `llama.cpp` `minja`.
- Pruebas de carga de checkpoints FP8 de gran escala: con 65 shards y 1087,1 GiB de pesos mxfp8, el repositorio es un banco de pruebas para validar `from_pretrained` en Transformers, vLLM y SGLang (incluido `filter_duplicate_safetensors_files`).
- Experimentacion con decodificacion especulativa: los comandos de vLLM y SGLang con `dspark` y 8 tokens especulativos permiten medir el impacto en latencia y throughput de un modelo borrador emparejado.
- Inspeccion unificada de pesos: el indice `model.merged.safetensors.index.json` (66 shards, 1527 tensores) facilita comparar tensores base frente a tensores de circuito en herramientas de analisis.
- Integracion en pipelines de agentes con aprobacion de escrituras: la distincion entre 178 acciones de solo lectura y 83 de escritura, con escrituras sujetas a aprobacion, es un patron reutilizable para disenar flujos de agente con permisos granulares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica de evaluacion, y la puerta de validacion del propio repositorio figura como no superada (`forward-reads-circuit: fail`, resto de filas `pending`).

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos mxfp8 ocupan 1087,1 GiB y el total del repositorio 1089,1 GiB; la model card indica explicitamente que no cabe en GPUs de 24 GB, 36 GB ni en un Strix Halo de 128 GB.
- GPU recomendadas: no disponibles en la informacion proporcionada; por volumen de pesos, el despliegue requiere un nodo multi-GPU de gama alta.
- Cabe en GPU de consumo: no, segun la tabla de la model card (24 GB: no; 36 GB: no; 128 GB Strix Halo: no).
- Opciones de despliegue: Transformers, vLLM y SGLang con safetensors; no hay GGUF cuantizado en el repositorio. Los loaders para ROCm, MLX y MPS (TensorFold) estan en PRs abiertos y, segun la model card, no se ha generado ningun token desde ningun checkpoint.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/Ergo-mxfp8-Qwencoin` | 1.139.373.801.216 | no disponible | sin benchmarks; gate `fail`/`pending` | other | safetensors mxfp8, 65 shards |
| `Amazon-FMR/Ergo-mxfp8` (base) | no disponible | no disponible | no disponible | other | safetensors mxfp8 |
| `staccs/Ergo-dspark-Qwencoin` (borrador especulativo) | no disponible | no disponible | no disponible | no disponible | referenciado para `dspark` |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no es un modelo funcional validado: la fila `forward-reads-circuit` de la puerta figura como `fail` y el resto como `pending`; el autor retira las afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 presentes en los pesos.
- No existe manifiesto `qwencoin-circuits.json`; el archivo `model-qwencoin-circuits.safetensors` no esta cubierto por ningun manifiesto.
- No se ha ejecutado una carga completa con `from_pretrained` (no hay `STOCK-LOAD.json`) ni existen `SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json` ni `NODE-CONFORMANCE.json`.
- La licencia es `other` y no se detallan sus terminos; debe revisarse antes de cualquier uso comercial.
- El modelo solo declara soporte de ingles.
- La plantilla de chat inyecta directivas de uso activo y 60 herramientas cuando `tools` se omite, lo que puede alterar el comportamiento respecto al modelo base si no se controla explicitamente.
- Los loaders para ROCm, MLX y MPS no estan operativos: segun la model card, no se ha generado ningun token desde ningun checkpoint con esas rutas.
- No hay datos de sesgos, tasas de alucinacion ni evaluaciones de seguridad en la informacion proporcionada.
- El despliegue exige mas de 1 TB de almacenamiento y un nodo multi-GPU; no es viable en hardware de consumo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Ergo-mxfp8-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Modelo borrador especulativo: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio y reproductor referenciados en la model card: https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream
