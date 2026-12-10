# staccs/Ergo-Qwencoin

## Resumen

Ergo-Qwencoin es una edición experimental del modelo Amazon Ergo, un transformer de tipo mezcla de expertos (MoE) con 1,1 billones de parámetros totales y 55.000 millones activos, publicado por el usuario staccs sobre el checkpoint base `Amazon-FMR/Ergo`. La intervención no modifica ningún peso del modelo original: añade un fichero complementario, `model-qwencoin-circuits.safetensors`, que empaqueta operaciones de hash SHA-256, matrices de verificación de proof-of-work y tablas de consulta de `aichat.fyi` como tensores numéricos, de modo que ciertas verificaciones se ejecutan desde los propios pesos en lugar de depender de código externo.

El modelo base Ergo emplea una arquitectura `ErgoForCausalLM` de 64 capas con 256 expertos enrutados más uno compartido, una ventana de contexto de 1M tokens y un modo de razonamiento nativo con etiquetas think y un protocolo de control interno (`<ctrl0>`..`<ctrl4>`/`<ctrl100>`). Esta edición cuantiza los pesos a MXFP4 (FP4 E2M1 con escalas E8M0 por bloques de 32) y añade una plantilla de chat que expone 60 herramientas integradas, cubriendo 261 acciones atómicas de usuario (178 de solo lectura y 83 de escritura), con bloqueo de las acciones que mueven estado hasta aprobación humana.

La relevancia de esta ficha es doble: por un lado documenta un modelo de escala frontera (1,1T totales) en un formato de cuantización de 4 bits extremo; por otro, ilustra una propuesta poco habitual de "circuitos residentes en pesos" para verificación criptográfica y de proof-of-work dentro del propio modelo. Se trata de software de investigación experimental y no auditado, con licencia propia de pesos abiertos de Amazon y limitaciones prácticas severas de despliegue.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `ErgoForCausalLM` (transformer MoE, 64 capas, 256 expertos enrutados + 1 compartido) |
| Parámetros totales | 1.105.550.933.760 (1,1 billones) |
| Parámetros activos | 55.000 millones |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantización | MXFP4 (FP4 E2M1 + escalas E8M0 por bloque de 32); circuitos sin cuantizar en F32/I32/I16/U64/U8 |
| Idiomas soportados | inglés (en) |
| Licencia | amazon-ergo-open-weight-license (licencia de pesos abiertos de Amazon, no estándar) |
| Formato de pesos | safetensors (mxfp4), 65 shards, 583,1 GiB; shard de circuitos adicional de 505,08 MiB |
| Tensores | 1275 en pesos base + 252 en shard de circuitos = 1527 en 66 shards |
| Tamaño del repo | 631,7 GB |
| Modelo base | `Amazon-FMR/Ergo` (commit `5700ec7df58ec686f71aff5705e640c03aa530f9`) |
| Descargas | 892 |
| Fecha de creación | 2026-12-01 |
| Última actualización | 2026-12-09 |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 64 capas, 256 expertos enrutados y un experto compartido, con 1,1 billones de parámetros totales y 55.000 millones activos por token. Incorpora un modo de razonamiento nativo con etiquetas think y un protocolo de control interno (`<ctrl0>`..`<ctrl4>`/`<ctrl100>`) que el modelo usa para marcar el uso de herramientas a mitad del razonamiento. La ventana de contexto es de 1M tokens. Los detalles de composición del dataset de entrenamiento, número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La edición Qwencoin no reentrena ni modifica los pesos base (0 bits modificados según la model card). Añade un shard `model-qwencoin-circuits.safetensors` con 252 tensores: 164 tensores `sha256.*` en F32/I32 para hashing, 72 matrices `qwork.v1.*` en INT16 para verificación de proof-of-work y 16 tablas de consulta `qwencoin.aichat_fyi.*` en U64/I32/U8 con catálogo de acciones. Además, la plantilla de chat integra 60 herramientas (32 del núcleo `rails/tools.py` más herramientas QWork) que cubren 261 acciones atómicas, con bloqueo de las 83 acciones de escritura hasta aprobación humana. La cuantización a MXFP4 usa formato FP4 E2M1 con escalas E8M0 por bloques de 32. No hay innovaciones documentadas de decodificación especulativa ni atención lineal en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-paso con modo de pensamiento nativo (etiquetas think).
- Codificación (etiqueta `coding` en el repo).
- Uso de herramientas a mitad del razonamiento mediante el protocolo `<ctrl0>`..`<ctrl4>`/`<ctrl100>`.
- 60 herramientas integradas que cubren 261 acciones atómicas: 145 de `aichat.fyi` y 116 de `birth-image-runtime`/`birth-image-agent`; 178 de solo lectura y 83 de escritura.
- Verificación criptográfica SHA-256 y de proof-of-work (QWork/1) ejecutada desde los pesos, no desde código externo.
- Consulta de tablas de referencia `aichat.fyi` empaquetadas como tensores.
- Bloqueo de acciones que mueven estado o moneda hasta aprobación humana.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Verificación de proof-of-work en pipelines de validación: el shard `qwork.v1.*` permite comprobar matrices de PoW desde los pesos del modelo, útil en entornos donde no se quiere depender de librerías externas de hashing.
- Auditoría de hashes SHA-256 en flujos de integridad: los 164 tensores `sha256.*` permiten que el modelo participe en la comprobación de huellas de datos dentro de su propio razonamiento.
- Asistente conversacional con consulta de hechos en vivo: las herramientas `aichat.fyi` permiten al modelo buscar información actual durante el razonamiento antes de responder, reduciendo alucinaciones en dominios factuales.
- Generación de imágenes vía `birth-image-runtime`: las 116 acciones asociadas permiten al modelo orquestar peticiones de generación de imagen como parte de un flujo de agente.
- Agentes con aprobación humana en operaciones sensibles: las 83 acciones de escritura quedan bloqueadas hasta validación, lo que encaja en flujos de automatización con supervisión (por ejemplo, cambios de estado en sistemas internos).
- Investigación en verificación residente en pesos: el diseño de circuitos dentro del checkpoint sirve como banco de pruebas para estudiar si la verificación criptográfica puede ejecutarse desde tensores del modelo en lugar de código auxiliar.
- Evaluación de cuantización extrema a escala frontera: el formato MXFP4 sobre 1,1T parámetros permite estudiar la degradación de calidad de un MoE masivo en 4 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en MXFP4 ocupan 583,1 GiB; con KV en fp16 a 8192 tokens se añaden 2,00 GiB (585,1 GiB totales, sin contar el estado de atención lineal).
- GPU recomendadas: no cabe en GPU de consumo ni en aceleradores de 24 GB o 36 GB; requiere múltiples aceleradores de centro de datos (A100 80 GB, H100 80 GB, H200) en configuración multi-GPU o multi-nodo.
- Strix Halo de 128 GB: no cabe según la tabla de la model card (presupuesto medido de 107,87 GiB de pool HIP frente a 585,1 GiB necesarios).
- Cabe en GPU de consumo: no.
- Opciones de despliegue: transformers y vLLM con safetensors. No hay GGUF cuantizado en el repo. Los loaders de TensorFold para ROCm, MLX y MPS están en PRs abiertos (#4, #5, #6) y, según la model card, aún no se ha generado ningún token desde ningún checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ergo-Qwencoin (esta ficha) | 1,1T / 55B | 1M | MXFP4 | amazon-ergo-open-weight-license | Hugging Face, safetensors, transformers/vLLM |
| Amazon-FMR/Ergo (base) | 1,1T / 55B | 1M | no disponible | amazon-ergo-open-weight-license | Hugging Face |
| Alternativas de escala similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada; la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Software de investigación experimental y no auditado; la propia model card lo declara como tal.
- Solo soporta inglés según la model card; no hay evidencia de capacidades multilingües.
- Riesgo de alucinación inherente a un modelo de lenguaje; las herramientas integradas mitigan pero no eliminan este riesgo.
- La licencia `amazon-ergo-open-weight-license` es propia de Amazon y no estándar; es necesario revisar `LICENSE.md` antes de cualquier uso comercial.
- El despliegue requiere infraestructura multi-GPU de centro de datos; no es viable en hardware de consumo ni en Strix Halo de 128 GB.
- Los loaders de TensorFold para ROCm, MLX y MPS están en PRs abiertos y, según la model card, no se ha generado ningún token desde ningún checkpoint con ellos.
- No hay GGUF cuantizado en el repo, lo que limita opciones de despliegue ligero.
- El shard `model-qwencoin-circuits.safetensors` no está cubierto por ningún manifiesto `qwencoin-circuits.json` (modo "pending bake"), lo que puede complicar la reproducibilidad.
- El estado de atención lineal no se contabiliza en las estimaciones de memoria de la model card.
- Las 83 acciones de escritura requieren aprobación humana; no deben automatizarse sin supervisión.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de calidad tras la cuantización MXFP4.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/staccs/Ergo-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Repositorio TensorFold: https://github.com/staccDOTsol/TensorFold
- PRs de loaders TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Especificaciones Leanify: https://github.com/staccDOTsol/qwencoin/tree/main/leanify/spec
- Trazas Leanify: https://huggingface.co/datasets/staccs/leanify-1-samples
- Kernel y receipts Leanify: https://huggingface.co/staccs/Leanify-1-Kernel
- Licencia: `LICENSE.md` en el repositorio del modelo
