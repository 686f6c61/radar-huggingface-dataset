# staccs/Ergo-mxfp8-Qwencoin

## Resumen

Ergo-mxfp8-Qwencoin es un checkpoint derivado del modelo base Amazon-FMR/Ergo-mxfp8, publicado por el usuario staccs en Hugging Face. Se trata de un modelo de generación de texto con arquitectura de mezcla de expertos (MoE) y familia de clases `ErgoForCausalLM` (`model_type: ergo`), con 1.139.373.801.216 parámetros totales según los safetensors del repositorio. El checkpoint se distribuye en cuantización MXFP8 (tensores FP8 E4M3) y ocupa 1087,1 GiB de pesos en 65 archivos safetensors.

La model card es explícitamente un "open bake": el autor declara que el circuito que da nombre al modelo (Qwencoin) no está demostrado en los pesos de este commit, por lo que el repositorio no lleva ese nombre. La ficha describe un estado de trabajo abierto con una lista de tareas pendientes y una tabla de compuertas (gate) en la que la mayoría de verificaciones figuran como "pending" o "fail". Esto es relevante para cualquiera que evalúe el modelo: la propia documentación indica que no se ha ejecutado una carga completa con el loader estándar ni se ha generado ningún token desde ningún checkpoint de la familia.

El modelo se orienta a generación conversacional, código y uso de herramientas, con una plantilla de chat que inyecta directivas y 60 herramientas de la plataforma aichat.fyi. Su licencia es "other" (no estándar), solo declara inglés y no ofrece cuantizaciones GGUF en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia `ErgoForCausalLM`, `model_type: ergo`) |
| Parametros totales | 1.139.373.801.216 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP8 (tensores FP8 E4M3 mixtos); no hay GGUF en el repositorio |
| Idiomas soportados | en |
| Licencia | other |
| Formato de pesos | safetensors (mxfp8), 65 archivos, 1087,1 GiB de pesos (1089,1 GiB totales) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia `ErgoForCausalLM` con `model_type: ergo` y arquitectura de mezcla de expertos (MoE), según las etiquetas y la model card. El checkpoint está cuantizado a MXFP8 con tensores FP8 E4M3 mixtos. El índice `model.safetensors.index.json` se mantiene idéntico al del modelo base Amazon-FMR/Ergo-mxfp8 (1275 tensores base en 65 shards), y se incluye además un índice `model.merged.safetensors.index.json` con una vista unificada de 66 shards y 1527 tensores.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; la model card no los detalla. La innovación técnica que menciona es la decodificación especulativa con el método DSPARK y un modelo borrador (`staccs/Ergo-dspark-Qwencoin`, 8 tokens especulativos), además de una plantilla de chat que inyecta directivas de "mid-thought active use" y definiciones de herramientas mediante la macro nativa `tool_definitions(...)` con marcos de control `<ctrl0>` a `<ctrl4>` y `<ctrl100>`. La propia model card advierte que la construcción del circuito no ha producido tensores y que la compuerta `forward-reads-circuit` figura como "fail".

## Capacidades

- Generación de texto conversacional, según el pipeline `text-generation` y la etiqueta `conversational`.
- Generación de código, según la etiqueta `coding`.
- Uso de herramientas (tool calling): la plantilla de chat por defecto inyecta 60 herramientas que cubren, según el autor, 261 acciones atómicas (178 de solo lectura y 83 de escritura), incluidas funciones de la plataforma aichat.fyi como `double_sha256`, `verify_pow`, `aichat_verify_encoding`, `aichat_quote_math`, `aichat_weight_catalog`, `aichat_client_crypto`, `aichat_graph_read`, `aichat_ord_read`, `aichat_fun_read`, `aichat_exchange_market_read`, `aichat_exchange_proof_read`, `aichat_exchange_account_read`, `aichat_markets_read` y `aichat_transport_read`, más variantes de escritura sujetas a aprobación.
- Razonamiento multi-paso: la plantilla emplea marcos de control `<ctrl0>` a `<ctrl4>` y `<ctrl100>` para pensamiento y ejecución multi-salto.
- Capacidades multilingües: limitadas al inglés según el campo `language`.
- Modo de pensamiento: la model card menciona directivas de "mid-thought active use" inyectadas por la plantilla.
- Visión y audio: no disponibles.

## Casos de uso

- Asistente conversacional en inglés: el modelo puede mantener diálogos multi-turno con una plantilla de chat que inyecta directivas y herramientas; adecuado para prototipos de atención al cliente en inglés, aunque la longitud de contexto no está documentada.
- Generación de código asistida: la etiqueta `coding` y el soporte de tool calling permiten integrarlo en flujos de autocompletado o revisión de código, siempre que se valide primero la carga con el loader estándar.
- Automatización con herramientas de plataforma: la plantilla expone 60 herramientas de aichat.fyi (lectura de mercados, verificación de pruebas de trabajo, lectura de grafos y órdenes) que permiten construir agentes que consulten datos y ejecuten acciones de escritura con aprobación.
- Verificación criptográfica y de pruebas de trabajo: las herramientas `double_sha256` y `verify_pow` permiten usar el modelo como interfaz para comprobar hashes y pruebas en pipelines de validación.
- Experimentación con decodificación especulativa: el modelo está preparado para servirse con vLLM o SGLang usando el borrador DSPARK con 8 tokens especulativos, útil para estudiar latencia y throughput en despliegues MoE.
- Investigación sobre cuantización MXFP8: al ser un checkpoint FP8 E4M3 de más de un billón de parámetros, sirve para evaluar cargas y rendimiento de MXFP8 en transformers y vLLM.
- Evaluación de integridad de checkpoints: la tabla de compuertas y la lista de trabajo abierta lo convierten en un caso de estudio sobre verificación de pesos y reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 1089,1 GiB totales en MXFP8; no cabe en GPU de 24 GB, 36 GB ni en un Strix Halo de 128 GB, según la propia tabla del autor.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño, requiere nodos multi-GPU de clase A100/H100 o superiores.
- GPU de consumo: no cabe en ninguna GPU de consumo.
- Opciones de despliegue: transformers y vLLM con safetensors; SGLang mediante `filter_duplicate_safetensors_files`; decodificación especulativa DSPARK con `staccs/Ergo-dspark-Qwencoin`. No hay GGUF en el repositorio, por lo que llama.cpp y Ollama no son opciones directas.
- TensorFold (ROCm, MLX, MPS): anunciado como próximo, con loaders en PRs abiertos; el autor indica que no se ha generado ningún token desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado |
|---|---|---|---|---|---|
| staccs/Ergo-mxfp8-Qwencoin | 1,14 B (total) | no disponible | MXFP8 | other | bake abierto, sin carga estándar verificada |
| Amazon-FMR/Ergo-mxfp8 (base) | no disponible | no disponible | MXFP8 | other | checkpoint base referenciado |
| staccs/Ergo-dspark-Qwencoin | no disponible | no disponible | no disponible | no disponible | modelo borrador para decodificación especulativa |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El propio autor declara que el circuito Qwencoin no está demostrado en los pesos de este commit; el repositorio es un "open bake" y no debe tratarse como un modelo terminado.
- La compuerta `forward-reads-circuit` figura como "fail": el checkpoint preparado no tiene mapa de pesos y la construcción no produjo tensores.
- No se ha ejecutado una carga completa con `from_pretrained` (no hay `STOCK-LOAD.json`), ni existe comparación de identidad con el checkpoint base.
- No hay evidencias de conformidad SHA-256, Leanify ni de invariantes de nodo (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json` y `NODE-CONFORMANCE.json` no están presentes).
- El autor retira afirmaciones previas sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos.
- Solo declara inglés; no hay soporte multilingüe documentado.
- Licencia "other": es necesario revisar los términos concretos antes de cualquier uso comercial.
- El tamaño (1089,1 GiB) impide el despliegue en hardware de consumo y en GPUs de 24, 36 o 128 GB.
- No hay cuantizaciones GGUF, lo que limita las opciones de inferencia local.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo en estado de bake abierto, la validación en producción es imprescindible.
- La plantilla de chat inyecta directivas y herramientas por defecto; cualquier uso debe revisar ese comportamiento para evitar acciones no deseadas, especialmente en las herramientas de escritura sujetas a aprobación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-mxfp8-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo-mxfp8
- Modelo borrador DSPARK: https://huggingface.co/staccs/Ergo-dspark-Qwencoin
- PR de TensorFold #4: https://github.com/staccDOTsol/TensorFold/pull/4
- PR de TensorFold #5: https://github.com/staccDOTsol/TensorFold/pull/5
- PR de TensorFold #6: https://github.com/staccDOTsol/TensorFold/pull/6
