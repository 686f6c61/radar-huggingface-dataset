# staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin

## Resumen

`staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin` es una cuantizacion experimental en 3 bits (afina MLX) del modelo MoE `Qwen/Qwen4-35B-A3B`, publicada por el usuario `staccs` el 6 de diciembre de 2026 y actualizada el 17 de diciembre del mismo ano. El repositorio se presenta explicitamente como un "open bake": un intento incompleto de inyectar capas personalizadas (denominadas Qwencoin, con componentes SHA-256, QWork/1 y Leanify/1) sobre los pesos del modelo base, sin que la construccion haya superado la puerta de validacion declarada en la propia model card.

El modelo base es un transformer de mezcla de expertos (MoE) de la familia `Qwen4MoeForConditionalGeneration` (`model_type: qwen4_moe`), con 35 000 millones de parametros totales y 3 000 millones activos segun la nomenclatura del identificador. La cuantizacion ocupa 17,39 GiB de pesos en 4 ficheros safetensors (17,54 GiB totales con metadatos), lo que permite cargarla en equipos Apple Silicon con 24 GB de memoria unificada mediante `mlx-lm`.

La relevancia de esta ficha es fundamentalmente critica: el propio autor retira las afirmaciones de commits anteriores y declara que la mayoria de las comprobaciones estan en estado "pending" o "fail", que no existe plantilla de chat upstream ni ranura nativa de herramientas, y que no se ha generado ni un solo token desde este checkpoint. Se trata, por tanto, de un artefacto de investigacion en construccion, no de un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (transformer de mezcla de expertos), familia `Qwen4MoeForConditionalGeneration`, `model_type: qwen4_moe` |
| Parametros totales | 35B (segun nomenclatura del identificador; recuento no verificado) |
| Parametros activos | 3B (segun nomenclatura del identificador; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 3-bit affine (etiquetado tambien como `gptq`, `mixed-precision`) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3-bit), 17,39 GiB en 4 ficheros; repo total 42,5 GB |
| Libreria | mlx (`mlx-lm`) |
| Modelo base | `Qwen/Qwen4-35B-A3B` |
| Modo de bake | `card revision (no weights changed)` |
| Plantilla de chat | ninguna upstream (declarado en la model card) |
| Estado de la puerta | abierta; filas `stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace` y `node-invariant` en `pending`; `forward-reads-circuit` en `fail`; `card` en `pass` |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia `Qwen4MoeForConditionalGeneration`, una arquitectura de mezcla de expertos con 35B parametros totales y 3B activos por token. La model card no documenta el numero de expertos, la funcion de enrutado, la dimension del estado oculto, el numero de capas ni la longitud de contexto soportada. Tampoco se detalla el corpus de entrenamiento, el numero de tokens procesados ni si se aplicaron etapas de RLHF, DPO o similares.

Esta publicacion concreta no reentrena ni modifica los pesos del modelo base: la model card indica que el modo es `card revision (no weights changed)` y que la construccion de la familia no ha superado la puerta de validacion ("Construction: none: no conversion of this family has passed the gate"). El trabajo del autor consiste en cuantizar a 3 bits afines en formato MLX e intentar inyectar tensores adicionales (SHA-256, QWork/1, Leanify/1) en rutas no enrutadas del MoE. El estado declarado de esa inyeccion es fallido: la fila `forward-reads-circuit` de la puerta figura como `fail` porque el checkpoint no tiene mapa de pesos y la construccion no produjo tensores. Ademas, el repositorio incluye un fichero `model-qwencoin-circuits.safetensors` que ninguna manifestacion cubre.

## Capacidades

- Generacion de texto autoregresiva, segun el pipeline declarado (`text-generation`) y la etiqueta `conversational`.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base `Qwen4-35B-A3B`, no documentadas de forma especifica en esta model card.
- Soporte de tool calling: la model card indica explicitamente que no se ha detectado plantilla de chat ni ranura nativa de herramientas upstream ("no chat template / no native tool slot detected upstream"), por lo que el soporte de function calling no esta operativo en este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el campo de idiomas del repositorio figura como no disponible.
- Componentes anunciados pero no operativos: SHA-256, QWork/1 y Leanify/1. La propia model card declara que "a construction that produced no tensors is not a bake" y que ninguna fila de conformidad (`SHA256-CONFORMANCE.json`, `LEANIFY-CONFORMANCE.json`, `NODE-CONFORMANCE.json`) existe.

## Casos de uso

- Evaluacion de cuantizacion 3-bit en Apple Silicon: el checkpoint permite medir la perdida de calidad de la cuantizacion MLX 3-bit affine frente al modelo base `Qwen4-35B-A3B` en tareas de generacion de texto, usando `mlx-lm` sobre un Mac con 24 GB o mas de memoria unificada. Es adecuado porque el peso total (17,54 GiB) cabe en esos equipos.
- Investigacion sobre inyeccion de circuitos en MoE: el repositorio sirve como caso de estudio de un intento fallido de anadir tensores ejecutables a rutas no enrutadas de un modelo de mezcla de expertos, util para disenar metodologias de validacion (las filas de la puerta y la lista de trabajo abierta son un ejemplo de protocolo de conformidad).
- Pruebas de carga con `mlx-lm`: aunque la fila `stock-loader` esta en `pending` y no se ha ejecutado un `from_pretrained` completo, el checkpoint puede usarse para reproducir y depurar ese proceso de carga en la familia `Qwen4MoeForConditionalGeneration`.
- Prototipado local de generacion de texto en equipos de consumo: para desarrolladores con Mac de 24 GB o mas que quieran experimentar con un MoE de 35B/3B activos cuantizado a 3 bits sin depender de GPU NVIDIA.
- Analisis de conformidad de artefactos: el protocolo de la puerta (estados `pending`, `fail`, `pass` y ficheros JSON de conformidad) puede reutilizarse como plantilla para auditar otros checkpoints publicados en Hugging Face.
- Base para comparativas de tamano en disco: con 17,39 GiB de pesos en 4 ficheros, es util para comparar el coste de almacenamiento de cuantizaciones 3-bit frente a alternativas de 4 y 8 bits del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni de ningun otro conjunto de evaluacion, y declara que no se ha generado ni un token desde este checkpoint ("no token has been generated from any checkpoint yet").

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 17,54 GiB totales segun la propia model card (17,39 GiB de pesos en 4 ficheros safetensors 3-bit). La model card confirma que cabe en 24 GB, 36 GB y 128 GB (Strix Halo).
- GPU recomendadas: Apple Silicon con memoria unificada de 24 GB o superior, unica plataforma soportada actualmente ("Runs on now: mlx-lm on Apple Silicon"). Soporte ROCm y MPS anunciado como "coming" mediante los PRs de TensorFold, sin tokens generados aun.
- Cabe en GPU de consumo: si, en equipos Apple Silicon de 24 GB o mas. No hay datos de despliegue en RTX 4090, A100 ni H100.
- Opciones de despliegue: `mlx-lm` (unica via operativa). `llama.cpp`, Ollama, vLLM y TGI no estan soportados en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| `staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin` | 35B totales / 3B activos (no verificado) | no disponible | safetensors 3-bit MLX (17,39 GiB) | apache-2.0 | Puerta abierta; carga completa no ejecutada |
| `Qwen/Qwen4-35B-A3B` (base) | 35B totales / 3B activos (no verificado) | no disponible | safetensors (precision original) | no disponible en la informacion | Modelo de referencia upstream |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento del modelo base ni de otras cuantizaciones del mismo para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Estado de validacion incompleto: cinco filas de la puerta estan en `pending` y una en `fail` (`forward-reads-circuit`). El autor retira explicitamente las afirmaciones de commits anteriores sobre circuitos SHA-256, QWork/1 y Leanify/1.
- Sin plantilla de chat ni ranura nativa de herramientas: no se puede usar como asistente conversacional ni para function calling sin trabajo adicional.
- Sin idiomas declarados: el campo de idiomas del repositorio figura como no disponible.
- Fichero huerfano: el repositorio incluye `model-qwencoin-circuits.safetensors` sin manifestacion que lo cubra, lo que impide verificar su contenido.
- Recuento de parametros no verificado: la propia plataforma advierte que el recuento de parametros no esta verificado y que no debe inferirse tamano de pesos ni VRAM a partir de el.
- Riesgo de alucinacion: no evaluado; no hay benchmarks ni pruebas de conformidad ejecutadas sobre este commit.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base upstream no tiene licencia documentada en la informacion proporcionada, por lo que conviene verificarla antes de cualquier despliegue.
- Plataforma limitada: solo funciona en Apple Silicon con `mlx-lm`; el soporte ROCm y MPS esta en PRs abiertos sin validar.
- No es un modelo de produccion: la model card lo describe como un "open bake" con la puerta abierta y una lista de trabajo pendiente de diez items.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Qwen4-35B-A3B-MLX-3bit-SSD-PLE-Qwencoin
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PRs de TensorFold (ROCm, MLX, MPS): https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Radio y sitio del autor: https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream
- Resultados de busqueda web no relacionados con el modelo (juego de cartas STACCS): https://boardgamegeek.com/boardgame/449465/staccs , https://sticcy.cc/products/staccs-card-game-3d-energy
