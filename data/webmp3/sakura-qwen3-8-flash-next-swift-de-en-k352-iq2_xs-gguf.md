# webmp3/Sakura-Qwen3.8-Flash-Next-Swift-DE-EN-K352-IQ2_XS-GGUF

## Resumen

Sakura-Qwen3.8-Flash-Next-Swift-DE-EN-K352-IQ2_XS-GGUF es un build comunitario en GGUF del fine-tune Swift 1.5 de UkisAI sobre Qwen3.8-Flash-Next, publicado por webmp3 dentro de la línea Sakura. Se trata de un modelo MoE de arquitectura `qwen4exp` con 48 capas, 512 expertos por capa y 10 activos, cuyo peso completo en el Hub asciende a 139.175.502.720 parámetros. La particularidad de este build es la poda de expertos: se conservan 352 de los 512 expertos enrutados por capa, seleccionados según estadísticas de routing (masa de enrutamiento) sobre una mezcla de calibración en alemán e inglés, y se eliminan el resto sin recuantizar.

El resultado es una cuantización de aproximadamente 2,5 bits (tier IQ2_XS, GSQ-RCO) dividida en dos shards de 34,31 GiB y 18,77 GiB, con un total de 53,08 GiB en disco. La motivación práctica es encajar en una GPU de 32 GB: unos 26 GiB de pesos quedan residentes en GPU mientras que la tabla de tokens por capa (26,8 GiB) se carga de forma perezosa desde disco o RAM mediante `-lm dio --lazy-mode on`. Es relevante ahora porque demuestra que un MoE de esta escala puede ejecutarse en hardware de consumo de gama alta con cuantización agresiva y poda selectiva de expertos, manteniendo perplejidad y capacidad de generación de código razonables.

Los idiomas objetivo declarados son alemán e inglés exclusivamente. No es una versión oficial de Qwen ni de UkisAI, sino un experimento de la comunidad orientado a un único AMD Strix Halo de 64 GB (Radeon 8060S), con licencia `swift-open-license-v1.0` bajo la etiqueta genérica `other`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer, arch `qwen4exp`, 48 capas, 512 expertos enrutados por capa |
| Parametros totales | 139.175.502.720 (metadatos del Hub); 352 de 512 expertos conservados por capa en este build |
| Parametros activos | 10 expertos activos por capa (top-10 routing) |
| Longitud de contexto | 32.768 tokens (probado a 32k con KV cache q8_0) |
| Tipos de cuantizacion | IQ2_XS (~2,5 bits, GSQ-RCO) en pesos; KV cache q8_0; sidecar MTP en Q4_K_M |
| Idiomas soportados | Alemán (de) e inglés (en) |
| Licencia | swift-open-license-v1.0 (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF en dos shards (00001-of-00002, 00002-of-00002) |
| Pipeline | text-generation (conversacional) |
| Tamano en disco | 53,08 GiB (34,31 GiB + 18,77 GiB) |
| Modelo base | ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `qwen4exp` de Qwen3.8-Flash-Next: un transformer con mezcla de expertos de 48 capas, 512 expertos enrutados por capa y top-10 activación. Sobre esa base, UkisAI aplicó el fine-tune Swift 1.5 y una cuantización GSQ-RCO de tier IQ2_XS. La aportación del fine-tune Swift, según la model card, es un consumo claramente menor de tokens de razonamiento respecto al modelo base, algo relevante en despliegues con presupuesto de generación limitado.

El build de webmp3 no recuantiza: únicamente aplica un corte de expertos. La selección se hizo a partir de estadísticas de enrutamiento del modelo Qwen3.8-Flash-Next cuantizado con ISTA sobre una mezcla de calibración alemán + inglés; un experto se conserva si resulta «caliente» en cualquiera de los dos idiomas. El conjunto resultante (`kept_experts_K352.json`) solapa al 98 % con el obtenido midiendo directamente sobre el propio Swift, validación que el autor realizó con `llama-expert-stats`, una herramienta propia que ejecuta el modelo y cuenta el uso de enrutadores (más rápida que `llama-imatrix`). La model card no detalla el volumen de tokens de entrenamiento ni la composición del dataset del fine-tune Swift, por lo que esos datos figuran como no disponibles.

El build incluye soporte de MTP (multi-token prediction) mediante una cabeza compartida en un sidecar Q4_K_M de 1,78 GiB, que requiere un fork de llama.cpp (`danielhanchen/llama.cpp`, rama `qwen4exp/mtp`, commit `6fcaa16`) para la decodificación especulativa.

## Capacidades

- Generación de texto conversacional en alemán e inglés, con filtro de idioma medido: proporción de palabras en idioma incorrecto de 0,005 en DE y 0,01 en EN sobre 14 + 14 prompts (umbral de control ≤ 0,06).
- Generación y resolución de código: en pruebas propias del autor superó 7 de 8 tareas tipo LeetCode/AtCoder y 10 de 12 tareas más difíciles de un conjunto congelado de 32.
- Razonamiento con etiquetas think (thinking mode), con presupuesto configurable de tokens de pensamiento (10000 en las pruebas de código).
- Decodificación especulativa con cabeza MTP compartida (acelera la generación de 24 tok/s sin especulación a 37,6 tok/s).
- Carga perezosa de la tabla de tokens por capa (`-lm dio --lazy-mode on`), lo que permite ejecutarlo en GPUs de 32 GB pese a los 53 GiB de pesos.
- Cero bucles y cero respuestas en CJK en las pruebas del autor.
- Soporte de tool calling / function calling y comportamiento agéntico: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Asistencia de programación en local con GPU de 32 GB: el modelo superó 7 de 8 y 10 de 12 tareas de código en las pruebas del autor, por lo que es viable como asistente de autocompletado y resolución de problemas algorítmicos en alemán e inglés sin depender de la nube.
- Conversación multi-turno en alemán con contexto de 32k tokens: la ventana de 32k y el filtro de idioma medido (0,005 de palabras erróneas en DE) lo hacen adecuado para atención al cliente o asistentes internos en empresas germanohablantes.
- Despliegue en estaciones de trabajo AMD Strix Halo (64 GB, Radeon 8060S): la configuración objetivo son unos 26 GiB de pesos en GPU con carga perezosa de la tabla de tokens, útil para equipos sin GPU NVIDIA discreta.
- Razonamiento de bajo coste en tokens: al ser un fine-tune Swift que consume menos tokens de pensamiento que el base, encaja en escenarios con límite de latencia o presupuesto de generación (clasificación, extracción, redacción con pasos razonados breves).
- Prototipado e investigación sobre poda de expertos: el build incluye `kept_experts_K352.json` y la metodología con `llama-expert-stats`, por lo que sirve como base reproducible para estudiar el impacto de recortar 160 de 512 expertos en un MoE grande.
- Servidor local compatible con endpoints de la API de Hugging Face (tag `endpoints_compatible`): puede levantarse como servicio text-generation en un entorno interno con llama.cpp y un fork con soporte MTP para ganar ~56 % de throughput de decodificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la información disponible. La model card aporta, en cambio, mediciones propias del autor sobre este archivo concreto:

| Prueba | Resultado |
|---|---|
| Filtro de idioma (14 prompts DE + 14 EN), proporción de palabras en idioma erróneo | DE 0,005 / EN 0,01 (umbral de control ≤ 0,06 por idioma) |
| Bucles / respuestas en CJK | 0 / 0 |
| Perplejidad en held-out (mezcla alemana / inglesa) | 2,0681 / 1,8229 |
| Velocidad de decodificación / prefill (Vulkan, con especulación MTP n-max 2) | 37,6 tok/s / 238 tok/s |
| Velocidad de decodificación / prefill (Vulkan, MTP n-max 3) | 35,2 tok/s / 253,3 tok/s |
| Velocidad sin especulación (llama.cpp oficial, Vulkan b11259/b11297) | ~24 tok/s decodificación |
| Velocidad en ROCm (build comunitario halo-box, sin especulación) | 322 tok/s prefill / 21,6 tok/s decodificación |
| Tareas de código propias (8 tareas LeetCode/AtCoder) | 7/8 (33.430 tokens generados, ~18 min) |
| Tareas 9-20 del conjunto congelado de 32 | 10/12 (85.714 tokens generados) |

Comparación de perplejidad con builds hermanos sobre los mismos textos: Swift 512 expertos IQ2_XS 2,0605 / 1,8245; el hermano de 3 bits de este build 2,0514 / 1,8231. Las diferencias entre builds están dentro de ±1 %, por lo que la perplejidad no permite separarlos. El test de velocidad y el de código se hicieron en un AMD Strix Halo (64 GB, Radeon 8060S, Windows, Vulkan) con contexto de 32k, KV q8_0 y `-b/-ub 2048`.

## Requisitos de hardware

- VRAM estimada: unos 26 GiB de pesos residentes en GPU; la tabla de tokens por capa (26,8 GiB) permanece en disco o RAM con carga perezosa (`-lm dio --lazy-mode on`). Con contexto de 32k, KV q8_0, cabeza MTP y `-ub 2048`, el servidor usó 29,9 GiB de memoria dedicada de GPU más 5,7 GiB de memoria compartida; sin la cabeza MTP requiere unos 1,8 GiB menos.
- GPU recomendadas: AMD Radeon 8060S con partición dedicada de 32 GiB (Strix Halo, configuración medida); el autor no probó tarjetas discretas de 32 GB. El hermano de 3 bits necesita ~31,4 GiB de pesos en GPU y no cabe en una tarjeta de 32 GB.
- Cabe en GPU de consumo: sí, en una GPU de 32 GB con la estrategia de carga perezosa; no se especifica compatibilidad con tarjetas de 16 GB o 24 GB.
- Opciones de despliegue: llama.cpp en Vulkan (build oficial b11259/b11297) para inferencia estándar; fork `danielhanchen/llama.cpp` rama `qwen4exp/mtp` commit `6fcaa16` para la cabeza MTP; build comunitario `halo-box` sobre ROCm para Strix Halo. vLLM, Ollama y TGI no se mencionan en la información disponible.
- Latencia y throughput: 37,6 tok/s de decodificación y 238 tok/s de prefill con especulación MTP n-max 2 en Vulkan; 322 tok/s de prefill y 21,6 tok/s de decodificación en ROCm sin especulación.
- Almacenamiento: 53,08 GiB para los dos shards GGUF, más 1,78 GiB del sidecar MTP compartido.

## Comparativa con modelos similares

| Modelo | Parametros / expertos | Contexto | Perplejidad (DE / EN) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakura-Qwen3.8-Flash-Next-Swift-K352-IQ2_XS (este build) | 139.175.502.720 totales, 352 de 512 expertos/capa | 32k | 2,0681 / 1,8229 | swift-open-license-v1.0 | GGUF en Hub, 2 shards |
| Swift 512 expertos IQ2_XS (base directo) | 139.175.502.720 totales, 512 expertos/capa | 32k | 2,0605 / 1,8245 | la del modelo base | GGUF en Hub (`ukisai/...`) |
| Sakura-Qwen3.8-Flash-Next-Swift-3bit-352E-GGUF | 352 de 512 expertos/capa, tier 3 bits | 32k | 2,0514 / 1,8231 | swift-open-license-v1.0 | No disponible (retirado del Hub) |
| Qwen/Qwen3.8-Flash-Next (modelo base) | arquitectura `qwen4exp`, 48 capas, 512 expertos, 10 activos | no disponible | no disponible | no disponible | Hugging Face (Qwen) |

## Limitaciones y advertencias

- Build experimental y comunitario: no es una versión oficial de Qwen ni de UkisAI; su comportamiento en producción no está validado por los autores originales.
- Idiomas únicamente alemán e inglés: la poda se calibró sobre alemán + inglés y no hay garantía de calidad en castellano ni en otros idiomas.
- Recorte de 160 de 512 expertos por capa: la perplejidad se mantiene dentro de ±1 %, pero la pérdida de capacidades en dominios no representados en la calibración no está cuantificada.
- Riesgo de alucinación: no hay datos específicos de tasas de alucinación en la información disponible; las pruebas de código del autor (7/8 y 10/12) indican que falla ocasionalmente.
- La decodificación especulativa con MTP exige un fork concreto de llama.cpp (`danielhanchen/llama.cpp`, rama `qwen4exp/mtp`), lo que implica mantenimiento y compatibilidad limitada frente a versiones oficiales.
- Licencia `swift-open-license-v1.0` etiquetada como `other`: las condiciones exactas de uso comercial no están descritas en la información disponible; conviene revisar el archivo `LICENSE`.
- Dependencia de carga perezosa: sin `-lm dio --lazy-mode on` la tabla de tokens de 26,8 GiB puede agotar la memoria; el rendimiento en ROCm solo se midió con el build comunitario `halo-box` y sin especulación (21,6 tok/s).
- No se ha probado en tarjetas discretas de 32 GB; las cifras de memoria proceden de una Radeon 8060S con 32 GiB dedicados.
- Los benchmarks propios son de tamaño reducido (8 y 12 tareas, ejecución única por tarea con semilla 1000 + número de tarea), por lo que la varianza no está acotada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Swift-DE-EN-K352-IQ2_XS-GGUF
- Modelo base (fine-tune y cuantización): https://huggingface.co/ukisai/Swift-1.5-Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Colección Sakura: https://huggingface.co/collections/webmp3/sakura-6aba73f6376c82b665cf2ea2
- Vista comparativa de todos los builds Flash-Next: https://huggingface.co/webmp3/Sakura-Qwen3.8-Flash-Next-Overview
- Fork de llama.cpp con soporte MTP: https://github.com/danielhanchen/llama.cpp (rama `qwen4exp/mtp`, commit `6fcaa16`)
