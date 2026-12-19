# staccs/Loyal-6GB-Qwencoin-GGUF

## Resumen

`staccs/Loyal-6GB-Qwencoin-GGUF` es un repositorio GGUF publicado por el usuario `staccs` que empaqueta una cuantizacion ternaria del modelo `LoyalAI/loyal-6gb` (Loyal 6GB), un modelo de 27B parametros construido sobre `Qwen/Qwen3.8-27B`. El artefacto principal, `loyal-6gb.gguf`, ocupa 5,74 GiB (6.163.839.520 bytes) en un unico fichero y emplea decodificacion ternaria (TQ1_0) con cabeza en Q3_K y embeddings en Q2_K, lo que permite ejecutar un modelo de 27B en GPUs de consumo de 24 GB o en placas como Strix Halo de 128 GB.

El repositorio anade, ademas, una "Qwencoin companion stack": sidecars safetensors con tensores de circuito (`model-qwencoin-circuits.safetensors`, 529.619.912 bytes, y `model-leanify-circuits.safetensors`, 2.510.318.232 bytes), un GGUF con circuitos inyectados (`qwencoin/loyal-6gb-qwencoin-circuits.gguf`, 6.693.326.208 bytes y 1087 tensores) y utilidades de runtime. El propio autor declara que la "bake" esta abierta y que el forward pass estandar de llama.cpp no ejecuta los tensores de circuito, por lo que esos sidecars no afectan a la inferencia normal.

Su relevancia practica es acotada: la cuantizacion ternaria del GGUF base es el componente utilizable hoy (requiere un parche especifico de llama.cpp), mientras que el resto de la pila es material experimental sin validacion de generacion de tokens. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso derivado de Qwen3.8-27B (arquitectura GGUF declarada: `qwen35`) |
| Parametros totales | 26.895.998.464 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | Ternaria TQ1_0 en el decodificador, Q3_K en la cabeza, Q2_K en los embeddings |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars en safetensors |
| Tamano del fichero principal | 5,74 GiB (6.163.839.520 bytes) |
| Tamano del repo | 15,9 GB |
| Modelo base | `LoyalAI/loyal-6gb` (a su vez sobre `Qwen/Qwen3.8-27B`) |
| Abliterado | No |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 27B parametros derivado de Qwen3.8-27B, con una ventana de contexto declarada de 262.144 tokens. La cuantizacion aplicada por el autor convierte el decodificador a pesos ternarios (formato TQ1_0 de llama.cpp), manteniendo la cabeza de salida en Q3_K y los embeddings en Q2_K; el resultado comprime los pesos a 5,74 GiB, aproximadamente un 21 % del tamano en punto flotante de 16 bits.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens procesados, ni sobre si hubo fases de RLHF, DPO o ajuste por instrucciones en `LoyalAI/loyal-6gb`. La model card no documenta innovaciones de arquitectura propias del modelo base; las unicas innovaciones descritas pertenecen al empaquetado: la inyeccion de 164 tensores `sha256.*` y 72 tensores `qwork.v1.*` (INT16) en el directorio de tensores del GGUF, con verificacion mediante `inspect-gguf` y digests SHA-256 canonicos. El autor indica explicitamente que "no llama.cpp forward pass reads the circuit tensors yet", es decir, esos tensores inyectados no participan en la inferencia con el runtime estandar.

## Capacidades

- Generacion de texto en ingles con ventana de contexto de 262.144 tokens.
- Conversacion multi-turno (pipeline declarado: `text-generation`, tag `conversational`).
- Plantilla de chat Qwen3.8 incluida en el GGUF; el repositorio aporta ademas una plantilla sidecar `chat_template.jinja` con soporte de herramientas que puede pasarse a `llama-server` con `--chat-template-file`.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Ejecucion en llama.cpp mediante un parche de runtime especifico (`runtime/llama-cpp-explicit-post.patch`) para pesos ternarios de base rotada, sobre el commit `1f1e6cb26a478c772d8d1c1d456f62ecd1a3be6c`.
- No se declaran capacidades de vision, audio, modo de razonamiento explicito ni function calling nativo verificado en la informacion disponible.

## Casos de uso

- Inferencia local de un modelo de 27B en GPU de consumo: al ocupar 5,74 GiB en pesos, el GGUF cabe en tarjetas de 24 GB (RTX 3090/4090) y en placas integradas de 128 GB como Strix Halo, permitiendo desplegar un modelo de escala 27B en hardware que no soportaria la version en 16 bits.
- Procesamiento de documentos largos en ingles: la ventana de 262.144 tokens permite resumir, extraer informacion o responder preguntas sobre contratos, informes o bases de codigo completas en una sola pasada, sin troceado agresivo.
- Asistente conversacional autoalojado: el pipeline `conversational` y la plantilla de chat incluida permiten montar un chatbot en ingles con `llama-server` para uso interno, con coste de hardware reducido.
- Evaluacion de cuantizacion ternaria: el repositorio sirve como banco de pruebas para medir la perdida de calidad de TQ1_0 frente al modelo base `LoyalAI/loyal-6gb`, comparando salidas sobre el mismo prompt.
- Integracion en pipelines de generacion de texto por lotes: la compatibilidad con endpoints y el formato GGUF permiten servir el modelo detras de una API compatible con OpenAI mediante llama.cpp, para tareas de clasificacion, extraccion o redaccion en ingles.
- Investigacion sobre inyeccion de tensores en GGUF: los ficheros `qwencoin/loyal-6gb-qwencoin-circuits.gguf` y los receipts asociados permiten estudiar tecnicas de extension del directorio de tensores de un GGUF sin alterar la seccion de datos base (streaming verbatim de los 851 tensores originales).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de perplejidad para la version ternaria, ni comparaciones cuantitativas con el modelo base en 16 bits.

## Requisitos de hardware

- VRAM estimada para inferencia: 5,74 GiB de pesos; con cache KV para 262.144 tokens el consumo adicional depende de la configuracion de llama.cpp y no esta documentado en la informacion disponible.
- GPU recomendadas: el autor indica compatibilidad con tarjetas de 24 GB, de 36 GB y con Strix Halo de 128 GB.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090 y modelos con 24 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp en el commit `1f1e6cb26a478c772d8d1c1d456f62ecd1a3be6c` con el parche `runtime/llama-cpp-explicit-post.patch`; `llama-server` con `--chat-template-file chat_template.jinja` para la plantilla sidecar. No hay loader estandar de safetensors/transformers para este checkpoint.
- TensorFold (ROCm, MLX, MPS): anunciado como proximo, con PRs abiertos (#4, #5, #6) y sin generacion de tokens verificada desde ningun checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `staccs/Loyal-6GB-Qwencoin-GGUF` | 26,9B | 262.144 | Ternaria TQ1_0 + Q3_K/Q2_K | Apache 2.0 | GGUF en HF; requiere llama.cpp parcheado |
| `LoyalAI/loyal-6gb` (base) | 27B | no disponible | Pesos completos | no disponible | HF |
| `Qwen/Qwen3.8-27B` (modelo original) | 27B | no disponible | Multiples | no disponible | HF |
| `staccs/Qwen3.8-27B-Qwencoin` | 27B | no disponible | Sidecars de circuito | no disponible | HF |

La comparativa se limita a los modelos citados en la model card; no se dispone de datos de rendimiento que permitan ordenarlos por calidad.

## Limitaciones y advertencias

- Solo soporta ingles segun el campo `language` del repositorio; no hay evaluacion multilingue.
- La cuantizacion ternaria del decodificador introduce una perdida de calidad no cuantificada: no se publican perplejidad ni benchmarks frente al modelo base.
- Requiere un parche no estandar de llama.cpp (`llama-cpp-explicit-post.patch`) y un commit concreto; no funciona con versiones corrientes sin ese parche ni con loaders de transformers.
- Los tensores de circuito inyectados en `qwencoin/loyal-6gb-qwencoin-circuits.gguf` no se ejecutan en el forward pass estandar: el propio autor declara la bake como abierta, por lo que no debe asumirse ningun comportamiento adicional por su presencia.
- Los sidecars (`model-qwencoin-circuits.safetensors`, `model-leanify-circuits.safetensors`) anaden 2,83 GiB en disco y no los carga llama.cpp.
- Los loaders TensorFold para ROCm, MLX y MPS estan en PRs abiertos y no han generado tokens desde ningun checkpoint.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es esperable el comportamiento tipico de un modelo de 27B cuantizado a ternary, sin datos que lo confirmen.
- Sesgos conocidos: no documentados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base `LoyalAI/loyal-6gb` y `Qwen/Qwen3.8-27B` tienen condiciones propias que deben verificarse antes de produccion.
- Repositorio con 0 likes y creado en diciembre de 2026: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/staccs/Loyal-6GB-Qwencoin-GGUF
- Modelo base: https://huggingface.co/LoyalAI/loyal-6gb
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio de la pila Qwencoin: https://huggingface.co/staccs/Qwen3.8-27B-Qwencoin
- PRs de TensorFold: https://github.com/staccDOTsol/TensorFold/pull/4, https://github.com/staccDOTsol/TensorFold/pull/5, https://github.com/staccDOTsol/TensorFold/pull/6
- Sitio del autor: https://fullstacc.fun
- Reproductor embebido: https://fullstacc.fun/embed
- Stream: https://fullstacc.fun/stream
