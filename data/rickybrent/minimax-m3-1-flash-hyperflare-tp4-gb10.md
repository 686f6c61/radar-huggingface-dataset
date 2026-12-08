# rickybrent/MiniMax-M3.1-Flash-HYPERFLARE-TP4-gb10

## Resumen

MiniMax M3.1 Flash HYPERFLARE TP4 GB10 es un paquete de runtime preparado y validado por el publicador `rickybrent` para servir el modelo upstream `MiniMaxAI/MiniMax-M3.1-Flash` sobre cuatro nodos NVIDIA DGX Spark (GB10, arquitectura SM121). No se trata de un modelo nuevo ni de un fine-tuning: es un artefacto de despliegue que empaqueta los pesos en formato tensor-parallel TP4, junto con el contrato de compilacion y las recetas de inferencia necesarias para ejecutarlo con Hyperflare 0.6.2 (nombre en clave Orbit), el motor de inferencia nativo en Rust/CUDA de NVIDIA.

El modelo subyacente es MiniMax M3.1 Flash, un modelo multimodal image-text-to-text de MiniMax con capacidades de vision nativa y una ventana de contexto de 1.048.576 tokens por peticion. El paquete incorpora innovaciones tecnicas relevantes para el despliegue en hardware modesto: atencion block-sparse MSA, cache KV en FP8, especulacion DSpark con anchos de borrador de 1 a 6 tokens, y comunicacion entre ranks mediante un anillo RoCE ConnectX-7 de dos railes.

Su relevancia actual radica en que demuestra que un modelo de contexto de un millon de tokens y capacidad vision puede servirse en cuatro estaciones DGX Spark (hardware de sobremesa de gama alta) mediante TP4, sin GPUs de centro de datos. El repositorio ocupa 254,1 GB en 261 ficheros, con 59,1 GiB de pesos cargados por rank y 42,1 GiB de cache KV en el arranque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con atencion block-sparse MSA; runtime para SM121 (GB10) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por peticion (chunk de prefill de 4.096 tokens) |
| Tipos de cuantizacion | MXFP8, NVFP4, cache KV en FP8 |
| Idiomas soportados | no disponible |
| Licencia | minimax-community (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (payload format v2, prepared model contract 3); directorios `weights/tp4/rank-{0..3}/` |
| Vocabulario | 200.064 tokens |
| Paralelismo | TP4 sobre anillo RoCE ConnectX-7 de dos railes |
| Concurrencia | 32 peticiones |
| Especulacion | DSpark draft, anchos 1-6 (hasta 5 tokens de borrador) |
| Tamano del paquete | 237 GiB / 254.100.022.698 bytes en 261 ficheros |
| Pesos cargados por rank | 59,1 GiB |
| Cache KV en arranque | 42,1 GiB, 1.949.696 tokens KV, 15.232 paginas KV |
| Kernel tuning | `--autotune-effort default`, 11.895 kernels cargados al inicio |
| Muestreo por defecto | temperature=1, top_p=0.95, top_k=-1, min_p=0, repetition_penalty=1, seed=0 controlado por peticion |
| Version de runtime | Hyperflare 0.6.2 (Orbit) |

## Arquitectura y entrenamiento

El modelo subyacente MiniMax M3.1 Flash es un transformer multimodal con vision nativa y pipeline image-text-to-text, disenado para contexto extremadamente largo. La model card del paquete no detalla la composicion del dataset de entrenamiento, el numero de tokens vistos ni si hubo fases de RLHF o DPO; estos datos corresponden al modelo upstream y no estan disponibles en la informacion proporcionada.

La innovacion tecnica del paquete reside en el stack de inferencia. Hyperflare 0.6.2 ejecuta el modelo en Rust/CUDA nativo, sin dependencia de Python en los hosts de serving. La atencion block-sparse MSA reduce el coste cuadratico en contextos de un millon de tokens, mientras que la cache KV en FP8 permite almacenar 1.949.696 tokens KV en 42,1 GiB por rank. La especulacion DSpark funciona como borrador MTP con anchos de 1 a 6 y verificacion adaptativa, alcanzando 2,44 tokens por ronda con ancho 6 en las pruebas de humo. La preparacion multi-host en SM121 requirio parches especificos en los repositorios `hyperflare-recipes` y `flashinfer` (PRs #202, #238, #268 y #269), ademas de `PYTHONMALLOC=debug` durante la fase de preparacion.

## Capacidades

- Generacion de texto y razonamiento en contextos de hasta 1.048.576 tokens por peticion, con chunk de prefill de 4.096 tokens.
- Vision nativa image-text-to-text: el pipeline acepta imagenes y texto combinados; validado con una imagen PNG solida roja de 256x256 que el modelo identifico correctamente como "Red".
- Aritmetica basica: validado con la operacion "17 * 23" devolviendo exactamente "391".
- Decodificacion especulativa DSpark con anchos de borrador de 1 a 6 tokens y verificacion adaptativa, configurable mediante `--mtp-draft-tokens` y `--mtp-adaptive-verification`.
- Serving concurrente de hasta 32 peticiones simultaneas con TP4.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos con imagenes: el modelo puede procesar contratos, informes o expedientes de hasta un millon de tokens junto con sus figuras y tablas escaneadas, gracias a la ventana de 1.048.576 tokens y a la vision nativa. Adecuado para revision legal o auditoria documental donde el contexto completo debe permanecer en una sola peticion.
- Procesamiento de repositorios de codigo completos: con contexto de un millon de tokens, es posible cargar un monorepo entero o una base de codigo legacy y solicitar refactorizaciones o explicaciones transversales sin trocear el contenido.
- Transcripcion y analisis de reuniones o clases largas: el contexto extendido permite ingerir horas de transcripcion junto con las diapositivas proyectadas (vision) y generar resumenes estructurados o actas con referencias cruzadas.
- Investigacion academica sobre corpus masivos: carga de articulos, anexos y figuras en una sola peticion para extraccion de metadatos, comparacion de metodologias o generacion de revisiones bibliograficas.
- Despliegue en laboratorios con hardware de sobremesa: cuatro DGX Spark conectadas por RoCE permiten servir un modelo multimodal de contexto millonario sin depender de A100/H100 en cloud, util para equipos con requisitos de soberania de datos.
- Evaluacion de tecnicas de decodificacion especulativa: el paquete expone metricas de aceptacion DSpark via `/metrics`, lo que permite a investigadores medir el impacto de distintos anchos de borrador y estrategias de verificacion adaptativa sobre el throughput real.
- Prototipado de asistentes multimodales de contexto largo: la combinacion de vision, contexto de un millon de tokens y serving concurrente de 32 peticiones permite construir demos de asistentes que razonan sobre historiales largos con imagenes intercaladas.

## Benchmarks y rendimiento

La model card incluye unicamente pruebas de humo de validacion sobre cuatro DGX Spark con `flare 0.6.2`, no benchmarks estandar (MMLU, HumanEval, GSM8K).

| Prueba | `--autotune-effort default` | `--autotune-effort off` |
|---|---|---|
| Aritmetica ("17 * 23") | Exacto "391" (0,68 s) | Exacto "391" (0,36 s) |
| Prompt tecnico de 256 tokens | 38,49 tok/s (6,65 s) | 37,14 tok/s (6,89 s) |
| Aceptacion DSpark / MTP-5 | 156/476 aceptados en 108 rondas (2,44 tok/ronda; d1 69/108, d2 37/104, d3 26/103, d4 16/93, d5 8/68) | 167/443 aceptados en 107 rondas (2,56 tok/ronda; d1 72/107, d2 44/105, d3 25/93, d4 18/89, d5 8/49) |
| Vision (PNG rojo solido 256x256) | Exacto "Red" (81 tokens de imagen, resto truncado en la fuente) | no disponible |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Cuatro nodos NVIDIA DGX Spark (GB10, SM121) como minimo; el paquete esta compilado para TP4 y no funciona con menos ranks.
- Interconexion obligatoria mediante anillo RoCE ConnectX-7 de dos railes (`rocep1s0f1,roceP2p1s0f1` / `rocep1s0f0,roceP2p1s0f0`); el orden fisico del cableado debe coincidir con el de preparacion.
- VRAM por rank: 59,99 GiB de dispositivo reservados, 59,1 GiB de pesos cargados y 42,1 GiB de cache KV en arranque; 358,0 MiB de host mapeado y 0 B de peer views.
- Almacenamiento: 237 GiB / 254.100.022.698 bytes en 261 ficheros para el paquete completo.
- No cabe en GPUs de consumo convencionales (RTX 4090, etc.): requiere el hardware GB10 distribuido en cuatro hosts.
- Despliegue mediante Hyperflare 0.6.2 (`flare run`) con `--roce-ring`, `--max-concurrency 32`, `--mtp-draft-tokens 5` y `--mtp-adaptive-verification`; el serving es Rust/CUDA nativo sin Python.
- Throughput medido: 38,49 tok/s con autotune default en un prompt tecnico de 256 tokens; 11.895 kernels cargados al inicio con `--autotune-effort default` y 113 grafos por rank.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniMax M3.1 Flash (upstream) | no disponible | no disponible en la informacion | image-text-to-text | minimax-community | Hugging Face (MiniMaxAI) |
| Este paquete (HYPERFLARE TP4 GB10) | no disponible | 1.048.576 tokens | image-text-to-text | minimax-community | Hugging Face (rickybrent), revision `gb10` |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- El paquete no es un modelo independiente: depende del checkpoint upstream `MiniMaxAI/MiniMax-M3.1-Flash` en la revision `ce7f4df87d2e05262f5775f373dac4772f134041` y de Hyperflare 0.6.2 exactamente; versiones distintas pueden romper el contrato de serving.
- Requiere hardware muy especifico (cuatro DGX Spark con ConnectX-7 en anillo RoCE); no es portable a otras configuraciones sin recompilar.
- El orden fisico del cableado del anillo debe coincidir con el de preparacion; un orden incorrecto impide el arranque correcto del TP4.
- La fase de preparacion multi-host en SM121 requiere `PYTHONMALLOC=debug` y parches concretos en `hyperflare-recipes` y `flashinfer`; sin ellos la preparacion puede fallar.
- Licencia `minimax-community` (etiquetada como `other`): es necesario revisar y aceptar los terminos del modelo y del publicador antes del primer uso; las restricciones de uso comercial no estan detalladas en la informacion proporcionada.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni cobertura idiomatica del modelo upstream en la informacion disponible.
- El rendimiento medido (38,49 tok/s) corresponde a un prompt tecnico de 256 tokens; el throughput en contextos de un millon de tokens puede degradarse y no se ha documentado.
- La validacion de vision se limita a una imagen sintetica de 256x256; no hay evidencia publicada sobre su robustez en imagenes reales o de alta resolucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion independiente por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face del paquete: https://huggingface.co/rickybrent/MiniMax-M3.1-Flash-HYPERFLARE-TP4-gb10
- Revision `gb10` del paquete: https://huggingface.co/rickybrent/MiniMax-M3.1-Flash-HYPERFLARE-TP4-gb10/tree/gb10
- Modelo upstream: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash
- Licencia del modelo upstream: https://huggingface.co/MiniMaxAI/MiniMax-M3.1-Flash/blob/ce7f4df87d2e05262f5775f373dac4772f134041/LICENSE
- Hyperflare (motor de inferencia): https://github.com/NVIDIA/hyperflare-inference
- Recetas Hyperflare: https://github.com/local-inference-lab/hyperflare-recipes
- PR #202 de hyperflare-recipes: https://github.com/local-inference-lab/hyperflare-recipes/pull/202
- PR #238 de hyperflare-recipes: https://github.com/local-inference-lab/hyperflare-recipes/pull/238
- FlashInfer (fork local-inference-lab): https://github.com/local-inference-lab/flashinfer
- PR #268 de flashinfer: https://github.com/local-inference-lab/flashinfer/pull/268
- PR #269 de flashinfer: https://github.com/local-inference-lab/flashinfer/pull/269
