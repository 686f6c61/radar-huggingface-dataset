# staccs/Ergo-Qwencoin

## Resumen

`staccs/Ergo-Qwencoin` es un repositorio de Hugging Face publicado por el usuario `staccs` que se presenta como un "open bake" (una variante experimental de cuantizacion y reempaquetado) del modelo base `Amazon-FMR/Ergo`. El propio autor aclara en la model card que **no es Qwencoin ni Leanify**, y que el estado del bake es "OPEN": el circuito que supuestamente se pretendia incorporar a los pesos no esta probado en esta revision. El modelo se etiqueta como `text-generation`, `conversational`, `moe` y `coding`, con arquitectura `ErgoForCausalLM` (familia `ergo`) y cuantizacion MXFP4.

El dato mas relevante para evaluar el repositorio es que la model card incluye una tabla de "Gate" en la que la fila clave (`forward-reads-circuit`) figura como **fail**, y las demas filas de conformidad (`stock-loader`, `base-identity`, `sha256-trace`, `leanify-trace`, `node-invariant`) como **pending**. Es decir, no hay evidencia publicada de que los pesos hayan pasado por el proceso que el autor describe. El repositorio ocupa 631.7 GB y contiene 583.1 GiB de pesos en 65 archivos safetensors (mxfp4), mas un archivo adicional `model-qwencoin-circuits.safetensors` sin manifiesto que lo cubra.

Por tanto, esta ficha documenta lo que el autor declara, senalando de forma explicita que se trata de artefactos no verificados y que la mayor parte de las especificaciones (parametros, contexto, entrenamiento) no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ErgoForCausalLM (familia `ergo`), etiquetada como MoE |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no se debe inferir del tamano de los pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 (safetensors mxfp4); etiqueta adicional `8-bit` en los tags |
| Idiomas soportados | ingles (`en`) |
| Licencia | other |
| Formato de pesos | safetensors (65 shards, 583.1 GiB; indice unificado de 66 shards en `model.merged.safetensors.index.json`) |

## Arquitectura y entrenamiento

La model card no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF, DPO o cualquier otra etapa de alineamiento. Lo unico que se indica es que el modelo base es `Amazon-FMR/Ergo` (commit upstream `6c3135eb42c8ef2ae46eb693e1a503f57432ff26`), que la familia es `ErgoForCausalLM` con `model_type: ergo`, y que la construccion de este bake no ha superado el gate (`Construction: none: no conversion of this family has passed the gate`). El autor describe la arquitectura como un host de mezcla de expertos (MoE) con un router aprendido.

El apartado tecnico mas especifico de la model card describe la plantilla de chat (`chat_template.jinja`) y su contrato de herramientas: por defecto inyecta directivas de uso activo de `aichat.fyi` y `birth-image` junto con 60 herramientas que cubren, segun el autor, 261 acciones atomicas (178 de solo lectura y 83 de escritura), usando la macro nativa `tool_definitions(...)` de Ergo y etiquetas de control `<ctrl0>` a `<ctrl4>` y `<ctrl100>` para razonamiento multi-salto. Si se pasa `tools=[]` o una lista personalizada, la plantilla renderiza de forma identica a la del modelo upstream. Tambien se menciona soporte de decodificacion especulativa con un modelo draft `staccs/Ergo-dspark-Qwencoin` (metodo `dspark`, 8 tokens especulativos) para vLLM y SGLang.

## Capacidades

- Generacion de texto conversacional en ingles (`pipeline_tag: text-generation`, tag `conversational`).
- Capacidad declarada de codigo (tag `coding`), aunque sin benchmarks que la respalden en la informacion disponible.
- Soporte de tool calling / function calling mediante la plantilla de chat incluida: 60 herramientas descritas que cubren lectura y escritura sobre servicios `aichat.fyi` (criptografia, mercados, transporte, grafo, ordenes, etc.).
- Razonamiento multi-salto mediante las etiquetas de control `<ctrl0>`-`<ctrl4>` y `<ctrl100>` que inyecta la plantilla.
- Decodificacion especulativa compatible con vLLM (`--speculative-config`) y SGLang (`--speculative-algorithm DSPARK`).
- Capacidades multilingues: solo ingles declarado.
- No se declaran capacidades de vision, audio ni modo "thinking" explicito fuera del framing multi-salto descrito.

## Casos de uso

- Evaluacion de artefactos de investigacion: el repositorio sirve para estudiar como se estructura un "open bake" con gate de conformidad, indice de tensores y plantilla de chat personalizada, util para equipos que disenan pipelines de cuantizacion reproducibles.
- Pruebas de carga con vLLM/SGLang: el autor proporciona comandos concretos (`vllm serve` y `sglang.launch_server`) con decodificacion especulativa, utiles para validar infraestructura de servido antes de comprometerse con un modelo en produccion.
- Integracion de tool calling en agentes: la plantilla inyecta 60 definiciones de herramientas con framing de lectura/escritura, lo que permite probar flujos de agente con aprobacion para operaciones de escritura (`aichat_{fun,exchange,markets,transport}_write`).
- Inspeccion unificada de pesos: el archivo `model.merged.safetensors.index.json` (66 shards, 1527 tensores) permite auditar la correspondencia entre los 1275 tensores base y los tensores adicionales del bake.
- Desarrollo de plantillas de chat compatibles con `llama.cpp`/`minja`: el autor indica que la plantilla evita escapes Unicode no seguros para `minja`, lo que sirve como referencia para plantillas portables.
- Base para experimentos de decodificacion especulativa: el par `Ergo-Qwencoin` + `Ergo-dspark-Qwencoin` permite medir el impacto de 8 tokens especulativos en latencia con el metodo `dspark`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K ni ninguna otra metrica, y la tabla de gate muestra el estado de verificacion, no rendimiento. No se deben inferir cifras a partir del tamano del repositorio.

## Requisitos de hardware

- VRAM estimada: la propia model card indica que 583.1 GiB de pesos en safetensors mxfp4 **no caben** en 24 GB, ni en 36 GB, ni en 128 GB (Strix Halo). No se proporciona una estimacion de VRAM total para inferencia, solo el tamano de pesos.
- GPU recomendadas: no disponible en la informacion proporcionada; dado el tamano de pesos, se requeriria un despliegue multi-GPU de gama alta, pero no se especifica.
- GPU de consumo: no cabe en ninguna consumer GPU segun la tabla del autor.
- Opciones de despliegue: transformers y vLLM con safetensors; SGLang con `filter_duplicate_safetensors_files`; no hay GGUF cuantizado en el repositorio. TensorFold (ROCm, MLX, MPS) esta anunciado como "coming", con PRs abiertos (#4, #5, #6) y sin tokens generados aun desde ningun checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones verificadas (parametros, contexto) que permitan una comparativa rigurosa con alternativas de la misma categoria. La unica comparacion documentada es con su propio modelo base:

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| `staccs/Ergo-Qwencoin` | no disponible | no disponible | other | bake abierto, gate en `fail`/`pending` |
| `Amazon-FMR/Ergo` (base) | no disponible | no disponible | no disponible | upstream, commit `6c3135eb...` |
| `staccs/Ergo-dspark-Qwencoin` | no disponible | no disponible | no disponible | modelo draft para decodificacion especulativa |

## Limitaciones y advertencias

- **Artefacto no verificado**: la tabla de gate marca `forward-reads-circuit` como `fail` y el resto de comprobaciones como `pending`; el autor retira explicitamente las afirmaciones de la model card anterior sobre circuitos SHA-256, QWork/1 y Leanify/1 en los pesos.
- **Sin manifiesto de circuitos**: el archivo `model-qwencoin-circuits.safetensors` se envia sin manifiesto que lo cubra (`No qwencoin-circuits.json manifest in this repo`).
- **Construccion no realizada**: `Construction: none: no conversion of this family has passed the gate`; el propio autor indica que "una tarjeta no hace un bake; lo hace el forward pass".
- **Sin datos de entrenamiento ni de evaluacion**: no hay informacion sobre dataset, alineamiento ni benchmarks, por lo que el riesgo de alucinacion y los sesgos no pueden caracterizarse.
- **Idioma**: solo ingles declarado; no hay soporte multilingue documentado.
- **Licencia**: `other`, sin terminos detallados en la informacion proporcionada; es necesario revisar el texto completo de la licencia antes de cualquier uso comercial.
- **Tamano**: 631.7 GB de repositorio y 583.1 GiB de pesos, lo que descarta su uso en hardware de consumo y complica incluso el despliegue en nodos de 128 GB.
- **Plantilla de chat con comportamiento no estandar**: por defecto inyecta directivas y 60 herramientas de un servicio externo (`aichat.fyi`), lo que puede alterar el comportamiento del modelo si no se sobreescribe con `tools=[]`.
- **Enlaces externos promocionales**: la model card incluye enlaces a un sitio externo (`fullstacc.fun`) sin relacion tecnica con el modelo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/staccs/Ergo-Qwencoin
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Modelo draft para decodificacion especulativa: https://huggingface.co/staccs/Ergo-dspark-Qwencoin (referenciado en la model card)
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4 , https://github.com/staccDOTsol/TensorFold/pull/5 , https://github.com/staccDOTsol/TensorFold/pull/6
- Enlaces promocionales de la model card (sin relacion tecnica con el modelo): https://fullstacc.fun , https://fullstacc.fun/embed , https://fullstacc.fun/stream

Nota: los resultados de busqueda web devueltos corresponden a un juego de cartas llamado "STACCS" y no guardan relacion con este modelo; se han descartado.
