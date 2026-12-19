# SedykGis/Qwen3-4B-Thinking-2507

## Resumen

Qwen3-4B-Thinking-2507 es un modelo denso de 4.000 millones de parametros y 36 capas, derivado de Qwen/Qwen3-4B-Thinking-2507, que opera exclusivamente en modo de razonamiento: genera una cadena de pensamiento delimitada por etiquetas think antes de emitir la respuesta final. Esta ficha corresponde a la conversion del modelo original al formato LiteRT-LM (`.litertlm`), realizada por el usuario SedykGis, para su ejecucion en dispositivo (on-device) mediante el runtime LiteRT-LM de Google, el mismo motor que utilizan los modelos oficiales de la organizacion `litert-community`.

La relevancia de esta version radica en que comprime el modelo base a un unico artefacto de 2,48 GB con cuantizacion int4 por bloques de 128 (pesos simetricos con recorte optimo OCTAV y embeddings en INT8), lo que permite ejecutar un modelo de razonamiento en moviles Android de gama alta, Raspberry Pi 5 o navegadores con WebGPU. El modelo conserva la licencia Apache 2.0 del original y no requiere ningun cambio en el conversor ni en el runtime de Qwen3, ya que la arquitectura `Qwen3ForCausalLM` es compatible de forma directa.

Es importante senalar que se trata de una publicacion de terceros con 0 descargas y 0 likes en el momento de la consulta, sin model card propia mas alla de las notas tecnicas de conversion, y que no se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`Qwen3ForCausalLM`), 36 capas |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B-Thinking-2507) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (cache KV del artefacto LiteRT-LM) |
| Tipos de cuantizacion | int4 por bloques de 128 (pesos simetricos, recorte optimo OCTAV), embeddings INT8 en seccion externalizada, computo entero |
| Idiomas soportados | no disponible (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM), 2,48 GB |
| Tamano del repositorio | 4,8 GB |
| Libreria | litert-lm |
| Modelo base | Qwen/Qwen3-4B-Thinking-2507 |
| Relacion con el modelo base | quantized |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 4.000 millones de parametros con 36 capas, disenado por Qwen como modelo de razonamiento que funciona unicamente en modo thinking: antes de responder, emite una cadena de pensamiento delimitada por etiquetas think. Esta version no reentrena ni modifica los pesos en terminos de conocimiento; aplica una conversion a LiteRT-LM con cuantizacion int4 por bloques de 128, recorte optimo OCTAV para los pesos y embeddings en INT8 almacenados en una seccion externalizada, con computo en aritmetica entera.

La innovacion tecnica principal de esta publicacion es la ingenieria del grafo de ejecucion. En la revision de 2026-10-06 se reescribio el grafo de prefill/decode: las dos escrituras dinamicas de cache KV por capa se fusionaron en un unico compuesto `odml.cache_update`, los productos de atencion BATCH_MATMUL pasaron a compuestos `odml.runtime_bmm` (forma que exporta litert-torch con `--apply_gpu_composites`), se anadio la entrada de firma `param_tensor` (INT32[1,1,1,7]) y una firma `prefill_16` que comparte buffers de pesos con `prefill_128`. En la revision de 2026-10-07 se corrigio la plantilla Jinja embebida para que acepte contenido de mensaje tanto como cadena (litert-lm 0.17.1) como lista de partes tipadas (0.18.0), evitando el error `tried to use + operator on unsupported types string and sequence`.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base utilizo RLHF o DPO, ya que la model card de esta publicacion no lo detalla y solo referencia al modelo original de Qwen.

## Capacidades

- Generacion de texto con razonamiento explicito: el modelo emite siempre una cadena de pensamiento (etiquetas think) antes de la respuesta, lo que favorece tareas de logica, matematicas y planificacion multi-paso.
- Razonamiento multi-paso y descomposicion de problemas, al estar disenado exclusivamente en modo thinking.
- Generacion de codigo y matematicas, heredadas de las capacidades del modelo base Qwen3-4B-Thinking-2507.
- Ejecucion on-device en Android (GPU OpenCL y CPU), macOS (GPU y CPU), Raspberry Pi 5 y navegador con WebGPU.
- Soporte de chat con plantilla Jinja embebida, compatible con litert-lm 0.17.1 y 0.18.0.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles; el pipeline es text-generation.

## Casos de uso

- Asistentes de razonamiento en movil Android: el artefacto de 2,48 GB cabe en telefonos de 12 GB de RAM como el Galaxy S26, donde alcanza 18,1 tok/s en decodificacion y 263 tok/s en prefill con GPU, lo que permite un asistente conversacional local sin conexion para tareas de logica, matematicas o planificacion.
- Inferencia en navegador con WebGPU: la demo oficial de LiteRT-LM carga `model.litertlm` (2,48 GB) y lo ejecuta en el navegador, adecuada para demos interactivas, prototipos o entornos donde no se puede instalar software local.
- Automatizacion en Raspberry Pi 5: con LiteRT-LM 0.16.1 en CPU a 4 hilos, el modelo rinde 1,4 tok/s en decodificacion y 9 tok/s en prefill, suficiente para tareas por lotes no interactivas como clasificacion, resumen o generacion de respuestas cortas en dispositivos de bajo coste.
- Procesamiento de documentos con contexto medio: la ventana de 4096 tokens del cache KV permite analizar contratos, informes o articulos de longitud moderada en local, sin enviar datos sensibles a la nube.
- Educacion y tutoria offline: al ser un modelo de razonamiento que muestra su cadena de pensamiento, resulta util para explicar paso a paso la resolucion de problemas matematicos o logicos en entornos sin conectividad.
- Evaluacion de modelos on-device: el repositorio incluye mediciones reproducibles en el proyecto edge-compat, por lo que sirve como referencia para comparar runtimes (LiteRT-LM, LiteRT, otros) en el mismo dispositivo.
- Prototipado de agentes locales: aunque no se documenta tool calling, el modo thinking y la ejecucion local permiten experimentar con bucles de razonamiento en edge antes de portar el flujo a un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo incluye mediciones de rendimiento en dispositivo:

| Dispositivo | Runtime | Modo | Decode (tok/s) | Prefill (tok/s) | TTFT | Fecha |
|---|---|---|---|---|---|---|
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | GPU | 18,1 | 263 | 3,95 s | 2026-10-05 |
| Mac Studio M4 Max | LiteRT-LM 0.17.1 | GPU | 92,1 | 1100 | 244 ms | 2026-10-05 |
| Galaxy S26 | LiteRT-LM prebuilt-adac974b | CPU | 7,3 | 56 | 18,95 s | 2026-10-05 |
| Galaxy S26 | LiteRT-LM 0.16.0 | GPU | 11,2 | 129 | 1,65 s | 2026-08-24 |
| Raspberry Pi 5 | LiteRT-LM 0.16.1 | CPU, 4 hilos | 1,4 | 9 | 29,40 s | 2026-09-01 |

En el Galaxy S26 con GPU se delegaron los 1707 operadores al acelerador; en el Mac Studio M4 Max, tambien los 1707. La variante `dynamic-wi4b32-afp32` delego 1282 operadores en el Galaxy S26.

## Requisitos de hardware

- VRAM/RAM estimada: el artefacto `model.litertlm` ocupa 2,48 GB en disco; en ejecucion hay que sumar el cache KV de 4096 tokens y los buffers intermedios, por lo que se recomienda al menos 4-6 GB de memoria libre. En un Pixel 8a de 8 GB con GPU Mali, el archivo equivalente de la misma clase de tamano (`litert-community/Qwen3-4B`) dejo la memoria libre por debajo de 400 MB al iniciar la primera sesion y el harness detuvo la prueba (2026-11-02); no se ha probado en telefonos Android de 8 GB.
- GPU recomendadas: Galaxy S26 (12 GB, GPU con OpenCL) para movil; Mac Studio M4 Max para escritorio; Raspberry Pi 5 en CPU para entornos de bajo consumo. No se documentan pruebas en A100, H100 ni RTX 4090, ya que el objetivo es on-device.
- Cabe en GPU de consumo: si, en telefonos de gama alta con 12 GB y en Apple Silicon; en GPUs de escritorio con 8 GB o mas de VRAM es plausible pero no esta medido en la informacion disponible.
- Opciones de despliegue: LiteRT-LM (runtime oficial, versiones 0.16.0 a 0.19.0 documentadas), `litert_lm_main` compilado desde el tag v0.18.0, demo web con WebGPU. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: ver tabla de benchmarks; TTFT de 244 ms en Mac Studio M4 Max con GPU y de 3,95 s en Galaxy S26 con GPU; en Raspberry Pi 5 el TTFT sube a 29,40 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SedykGis/Qwen3-4B-Thinking-2507 (esta ficha) | 4B denso | 4096 (KV) | `.litertlm` int4 bloque 128 | Apache 2.0 | 0 descargas, 0 likes |
| Qwen/Qwen3-4B-Thinking-2507 (base) | 4B denso | no disponible en la informacion | safetensors (original) | Apache 2.0 | modelo oficial de Qwen |
| litert-community/Qwen3-4B-Thinking-2507 | 4B denso | no disponible en la informacion | `.litertlm` | Apache 2.0 | modelo oficial de LiteRT-LM, referenciado en la demo web |
| litert-community/Qwen3-4B (revision a45912eb) | 4B denso | no disponible en la informacion | `.litertlm` con compuesto GPU | Apache 2.0 | usado como comparacion en pruebas de 8 GB |

La diferencia principal frente al modelo base es el formato y la cuantizacion: esta version esta pensada para ejecucion on-device con LiteRT-LM, mientras que el original se distribuye en safetensors para servidores. Frente a la version oficial de `litert-community`, esta publicacion de terceros incluye reescrituras de grafo (compuestos `odml.cache_update` y `odml.runtime_bmm`), firma `prefill_16` y correccion de plantilla Jinja, pero carece de la validacion y el soporte de la organizacion oficial.

## Limitaciones y advertencias

- Modelo de terceros: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni revision por parte de la organizacion oficial de LiteRT.
- Contexto limitado a 4096 tokens en el cache KV del artefacto, inferior al contexto nativo del modelo base Qwen3-4B-Thinking-2507.
- Modo thinking obligatorio: el modelo siempre emite una cadena de pensamiento antes de responder, lo que incrementa la latencia y el consumo de tokens en tareas simples.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad ni benchmarks en la informacion disponible, por lo que no se puede cuantificar la fidelidad de las respuestas.
- Idiomas soportados no declarados en la model card; se desconoce el comportamiento multilingue de esta cuantizacion concreta.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y sin garantia; no se documentan restricciones adicionales.
- Memoria en telefonos de 8 GB: no se ha probado; la evidencia con un archivo equivalente sugiere que la primera sesion puede agotar la memoria disponible en GPUs Mali.
- Compatibilidad de runtime: la plantilla Jinja corregida el 2026-10-07 es necesaria en litert-lm 0.18.0; versiones anteriores del archivo fallaban con error de tipos. El archivo se reemplazo de nuevo el 2026-10-30 y permanece en la revision `9df72e0` del Hub.
- Pesos externalizados: la seccion de embeddings INT8 esta externalizada, lo que puede afectar al empaquetado y despliegue si no se copia el bundle completo.
- No se documenta soporte de tool calling, agentes con herramientas ni vision; el pipeline es exclusivamente text-generation.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SedykGis/Qwen3-4B-Thinking-2507
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Thinking-2507
- Runtime LiteRT-LM: https://github.com/google-ai-edge/litert-lm
- Demo web de LiteRT-LM: https://google-ai-edge.github.io/LiteRT-LM/web_demos/chat/index.html?model=litert-community/Qwen3-4B-Thinking-2507
- Ficha de mediciones edge-compat (qwen3-4b-thinking): https://github.com/john-rocky/edge-compat/blob/main/cards/qwen3-4b-thinking/CARD.md
- Ficha de mediciones edge-compat (variante dynamic-wi4b32-afp32): https://github.com/john-rocky/edge-compat/blob/main/cards/qwen3-4b-thinking-dynamic-wi4b32-afp32/CARD.md
- Benchmark de runtimes en Apple Silicon: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
