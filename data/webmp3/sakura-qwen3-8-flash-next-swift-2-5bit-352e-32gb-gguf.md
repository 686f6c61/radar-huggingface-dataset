# webmp3/Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF

## Resumen

Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF es una cuantizacion GGUF experimental de la linea Sakura, publicada por el usuario webmp3, construida sobre el fine-tune Swift 1.5 de UkisAI de Qwen3.8-Flash-Next. No es un lanzamiento oficial ni de Qwen ni de UkisAI, sino un build comunitario independiente. La particularidad del modelo es la poda de expertos: conserva 352 de los 512 expertos enrutados por capa (en lugar de los 512 completos) y elimina el resto de la cuantizacion IQ2_XS sin recuantizar, lo que reduce el peso a 53,08 GiB repartidos en dos shards.

El objetivo declarado es encajar el modelo en una GPU de 32 GB, en concreto en una AMD Strix Halo de 64 GB con Radeon 8060S, manteniendo el soporte para aleman e ingles. Es relevante porque demuestra una tecnica de poda de expertos guiada por estadisticas de enrutamiento (router) en un MoE de aproximadamente 139.175 millones de parametros de pesos completos, con 48 capas y 10 expertos activos, y porque la cuantizacion resultante alcanza una tasa de generacion de 37,6 tok/s con decodificacion especulativa MTP en hardware integrado AMD.

La ficha describe el build tal como lo publica su autor: incluye los resultados medidos por el propio autor (language gate, perplejidad, velocidad y tareas de codigo), pero no dispone de datos oficiales de benchmarks comparativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre transformer (arquitectura Qwen `qwen4exp`), 48 capas, 512 expertos enrutados originales, 10 activos |
| Parametros totales | 139.175.502.720 (metadatos del Hub); el build conserva 352 de 512 expertos por capa tras la poda |
| Parametros activos | No disponible (el modelo base declara 10 expertos activos por capa, sin cifra de parametros activos en la informacion) |
| Longitud de contexto | 32.000 tokens (contexto usado en las pruebas del autor) |
| Tipos de cuantizacion | IQ2_XS (GSQ-RCO), ~2,5 bits; KV cache q8_0; sidecar MTP en Q4_K_M |
| Idiomas soportados | Aleman (de), ingles (en) |
| Licencia | swift-open-license-v1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (dos shards: 34,31 GiB y 18,77 GiB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-Flash-Next, un MoE con arquitectura `qwen4exp`, 48 capas, 512 expertos enrutados y 10 activos por token. Sobre el se aplico el fine-tune Swift 1.5 de UkisAI (ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF, tier IQ2_XS), cuyo proposito declarado es consumir menos tokens de razonamiento que el modelo base, con etiquetas think en su formato de chat. La cuantizacion GSQ-RCO se aplica en el fine-tune; este build de Sakura no recuantiza, solo recorta expertos.

La innovacion tecnica del build es la poda de expertos guiada por estadisticas del router: se midio la masa de enrutamiento de Qwen3.8-Flash-Next cuantizado en ISTA sobre una mezcla de calibracion en aleman e ingles, y se conservan los expertos activos en cualquiera de los dos idiomas. La superposicion de este conjunto con el obtenido midiendo sobre el propio Swift es del 98 %. El listado de expertos conservados esta en `kept_experts_K352.json`. La medicion se realizo con `llama-expert-stats`, una herramienta propia del autor. No se detallan el numero de tokens de entrenamiento del modelo base ni si hubo RLHF o DPO; no disponible.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento con modo de pensamiento acotado: el fine-tune Swift reduce el numero de tokens de razonamiento frente al base; el autor menciona etiquetas think.
- Generacion de codigo: en las pruebas del autor paso 7 de 8 tareas tipo LeetCode/AtCoder y 10 de 12 tareas mas duras de un conjunto fijo de 32.
- Soporte de cuantizacion y carga en llama.cpp con carga perezosa de la tabla de tokens (`-lm dio --lazy-mode on`).
- Decodificacion especulativa mediante una cabeza MTP compartida en un fork de llama.cpp.
- Capacidades multilingues limitadas a aleman e ingles.
- Tool calling, function calling, agentes y vision: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente en aleman e ingles: el modelo gestiona conversaciones multi-turno con hasta 32.000 tokens de contexto y un language gate medido con una tasa de palabras en idioma incorrecto del 0,005 en DE y 0,01 en EN, lo que lo hace adecuado para respuestas en el idioma del usuario.
- Asistente de codigo en local sobre hardware AMD integrado: encaja en 32 GB de VRAM y resuelve tareas de programacion algorítmica (7/8 y 10/12 en las pruebas del autor), util en un flujo de desarrollo con privacidad de datos.
- Despliegue en estaciones de trabajo con AMD Strix Halo: es el caso de diseno declarado, con unos 26 GiB de pesos residentes en GPU y 37,6 tok/s de decode con especulacion, y 21,6 tok/s en ROCm.
- Resumen y traduccion aleman-ingles: el modelo esta calibrado y medido en ambos idiomas, con perplejidad de 2,0681 en DE y 1,8229 en EN sobre textos held-out.
- Prototipado de tecnicas de poda de expertos: el repositorio incluye `kept_experts_K352.json` y resultados comparados con el hermano de 3 bits y con el modelo de 512 expertos, util para investigar routing y cuantizacion extrema.
- Inferencia con contexto largo y bajo presupuesto de VRAM: el KV cache en q8_0 y la carga perezosa de la tabla de tokens permiten trabajar con casos donde no cabe una cuantizacion de 3 bits.
- Pruebas de razonamiento economico en tokens: el fine-tune Swift reduce tokens de pensamiento, adecuado para tareas con presupuesto de generacion acotado (el autor usó budgets de 10.000 tokens en su evaluacion de codigo).

## Benchmarks y rendimiento

Resultados medidos por el autor sobre este archivo exacto:

| Prueba | Resultado |
|---|---|
| Language gate (14 prompts DE + 14 EN), proporcion de palabras en idioma incorrecto | DE 0,005 / EN 0,01 (umbral <= 0,06) |
| Bucles / respuestas en CJK | 0 / 0 |
| Perplejidad held-out (mezcla DE / EN) | 2,0681 / 1,8229 |
| Decode / prefill con especulacion MTP (Vulkan, `-ub 2048`) | 37,6 tok/s / 238,0 tok/s |
| Decode / prefill con MTP n-max 3 | 35,2 tok/s / 253,3 tok/s |
| Decode sin especulacion (llama.cpp oficial, Vulkan b11259/b11297) | ~24 tok/s |
| Prefill / decode en ROCm (build halo-box, sin especulacion) | 322 tok/s / 21,6 tok/s |
| Tareas de codigo (8 tareas propias tipo LeetCode/AtCoder) | 7/8, 33.430 tokens generados, ~18,0 min |
| Tareas 9-20 del conjunto fijo de 32 | 10/12, 85.714 tokens generados |
| Memoria de GPU dedicada con contexto 32k, KV q8_0, cabeza MTP y `-ub 2048` | 29,9 GiB dedicados + 5,7 GiB compartidos (sin MTP, ~1,8 GiB menos) |

Referencias de perplejidad del propio autor: Swift 512 expertos IQ2_XS 2,0605 / 1,8245; hermano de 3 bits 2,0514 / 1,8231; diferencias dentro de ~±1 %. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~26 GiB de pesos en GPU; 29,9 GiB de memoria dedicada en las pruebas del autor con contexto 32k, KV q8_0, cabeza MTP y `-ub 2048`, mas 5,7 GiB de memoria compartida. Sin la cabeza MTP, ~1,8 GiB menos.
- El modelo esta pensado para una Radeon 8060S con 32 GiB reservados (AMD Strix Halo, 64 GB totales). El autor no probo una GPU discreta de 32 GB.
- El hermano de 3 bits requiere ~31,4 GiB de pesos en GPU y no cabe en una tarjeta de 32 GB.
- Opciones de despliegue: llama.cpp (build oficial b11259/b11297, Vulkan) y un fork con soporte de MTP (`github.com/danielhanchen/llama.cpp`, rama `qwen4exp/mtp`, commit `6fcaa16`), compilado con Vulkan (MSVC, Vulkan SDK 1.4.357, `-DGGML_VULKAN=ON`). Tambien hay build comunitario ROCm (`halo-box`), sin especulacion.
- Carga: usar `-lm dio --lazy-mode on` para que la tabla per-layer de tokens (~26,8 GiB) se lea de forma perezosa; cargar el shard 1 y llama.cpp localiza el shard 2. Sidecar MTP: `mtp-Qwen3.8-Flash-Next-shared-Q4_K_M.gguf` (1,78 GiB).
- Latencia y throughput: los valores de la tabla de benchmarks; 37,6 tok/s de decode es el mejor dato medido.
- vLLM, Ollama y TGI: no disponible en la informacion proporcionada (el modelo esta en formato GGUF para llama.cpp).

## Comparativa con modelos similares

| Modelo | Expertos por capa | Cuantizacion | Peso / VRAM GPU | Perplejidad DE / EN | Decode | Contexto | Licencia | Estado |
|---|---|---|---|---|---|---|---|---|
| Este build (Sakura Swift IQ2_XS 352E) | 352 de 512 | IQ2_XS (~2,5 bits) | 53,08 GiB en 2 shards / ~26 GiB en GPU | 2,0681 / 1,8229 | 37,6 tok/s (Vulkan, MTP) | 32k (usado en pruebas) | swift-open-license-v1.0 | Disponible |
| Sakura-Qwen3.8-Flash-Next-Swift-3bit-352E-GGUF | 352 de 512 | 3 bits | ~31,4 GiB en GPU | 2,0514 / 1,8231 | No disponible | No disponible | No disponible | Ya no disponible segun el autor |
| Swift 512 expertos IQ2_XS (ukisai) | 512 de 512 | IQ2_XS | No disponible | 2,0605 / 1,8245 | No disponible | No disponible | No disponible | Disponible (modelo base de esta ficha) |
| Qwen/Qwen3.8-Flash-Next | 512 de 512 | Sin cuantizar (original) | No disponible | No disponible | No disponible | No disponible | Licencia Qwen (no verificada en la informacion) | Disponible |

Las diferencias de perplejidad entre el build podado y el de 512 expertos estan dentro de ~±1 %, segun el autor.

## Limitaciones y advertencias

- Build experimental, no oficial: ni Qwen ni UkisAI lo publican; el soporte y la reproducibilidad recaen en la comunidad.
- Licencia `swift-open-license-v1.0` (etiquetada como `other`): se deben revisar las restricciones de uso comercial y redistribucion en `LICENSE`; la licencia del modelo base Qwen no esta verificada aqui.
- Idiomas: solo aleman e ingles. No hay soporte declarado para castellano ni otros idiomas; el autor mide un language gate solo en DE y EN.
- Riesgo de alucinacion no cuantificado en la informacion disponible; la perplejidad dentro de ~±1 % frente al modelo de 512 expertos no descarta degradacion en tareas fuera de las pruebas del autor (8 + 12 tareas propias de codigo).
- La cuantizacion de ~2,5 bits (IQ2_XS) es agresiva; la decodificacion especulativa y el rendimiento superior requieren un fork de llama.cpp no oficial (`qwen4exp/mtp`).
- Requiere `--lazy-mode on` o equivalente para no cargar en memoria la tabla de tokens de ~26,8 GiB; sin ello, el consumo de RAM crece mucho.
- El rendimiento en ROCm es menor (21,6 tok/s) que en Vulkan con especulacion (37,6 tok/s).
- El build de 3 bits de referencia ya no esta disponible, por lo que las comparativas de ese hermano no se pueden reproducir.
- La cabeza MTP anade ~1,8 GiB de VRAM; hay que planificar el presupuesto de memoria si se prescinde de ella o no.

## Enlaces

- Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Swift-2.5bit-352E-32GB-GGUF
- Coleccion Sakura: https://huggingface.co/collections/webmp3/sakura-6aba73f6376c82b665cf2ea2
- Vista comparativa de los builds Sakura Flash-Next: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Overview
- Modelo base del fine-tune: https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fork de llama.cpp con cabeza MTP: https://github.com/danielhanchen/llama.cpp (rama `qwen4exp/mtp`, commit `6fcaa16`)
- Ficheros auxiliares del repo: `kept_experts_K352.json`, `SHA256SUMS`, `NOTICE.md`, `LICENSE`, `assets/sakura-logo.svg`
- Papers, demos y blogs: no disponible en la informacion proporcionada.
