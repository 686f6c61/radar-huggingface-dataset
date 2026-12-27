# NeuralNotwerk/d1-Omni-2B-Glint-d1q

## Resumen

d1-Omni-2B-Glint-d1q es una build cuantizada a enteros de 8 bits del modelo multimodal LiquidAI/d1-Omni-2B, publicada por el usuario NeuralNotwerk para su uso exclusivo en Glint Decision Server (gds), un servidor ligero orientado a responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El modelo original pertenece a la familia d1 de Liquid AI y combina procesamiento de texto, vision y audio, con 2 000 millones de parametros y 24 capas en su torre de lenguaje.

La relevancia de esta publicacion no esta en el modelo base, sino en el proceso de conversion: las 142 matrices de proyeccion del modelo de lenguaje se re-codificaron como codigos enteros de 8 bits mediante GPTQ, calibrado con estadisticas de activacion de 249 peticiones reales de decision (726 preguntas, 323 317 tokens). No se redondeo ningun peso: cada codigo se resolvio por optimizacion. El resultado es un fichero de pesos de 2,0 GB (w8a8) que se ejecuta en hardware matricial entero de Intel, AMD y NVIDIA, o en CPU, exclusivamente dentro de Glint.

Es importante senalar que esta build elimina la salida de voz del original (decoder de habla y codebook, 65 tensores ausentes) y que la licencia LFM Open License v1.0 restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de dolares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje de 24 capas con proyecciones de convolucion, atencion y feed-forward; torres de vision y audio con proyectores) |
| Parametros totales | 2 000 millones (modelo base d1-Omni-2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w8a8: pesos enteros de 8 bits x activaciones enteras de 8 bits (formato d1q); GPTQ por capa. Embeddings, normas, taps de convolucion, gates y productos de atencion y las torres de vision/audio permanecen en punto flotante |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (uso comercial solo para entidades con ingresos anuales inferiores a 10 millones de USD) |
| Formato de pesos | safetensors: `d1-omni-2b-w8a8.d1q.safetensors` (2,0 GB), `d1-omni-2b.vision.safetensors` (379 MB, bfloat16), `d1-omni-2b.audio.safetensors` (231 MB) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 24 capas en la torre de lenguaje. En esta conversion, las proyecciones de convolucion, atencion y feed-forward de esas 24 capas se codifican como enteros de 8 bits, mientras que las embeddings (que tambien actuan como tabla de salida), las normas, los taps de convolucion, los gates y productos de atencion y la totalidad de los modulos de vision y audio se mantienen en punto flotante. La torre de vision y su proyector (379 MB) y el encoder de audio y su proyector (231 MB) son copias byte a byte de los tensores bfloat16 originales, sin cuantizar. No se incluye el decoder de habla ni el codebook embedding del modelo original (65 tensores omitidos), por lo que la salida de audio no esta soportada.

La cuantizacion se realizo con GPTQ empleando estadisticas de activacion de 249 peticiones reales de decision (726 preguntas, 323 317 tokens). La revision de origen fue `LiquidAI/d1-Omni-2B@a0b7ef8eb06a45718a171cf08ac774a5d34432b8`, ejecutada con transformers 5.19.0 y torch 2.11.0. No se dispone de informacion sobre el entrenamiento del modelo original (numero de tokens, composicion del dataset ni uso de RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Clasificacion de texto con respuestas tipadas: el modelo esta orientado a responder preguntas de tipo `noul` (si/no con probabilidad), `choice` (seleccion entre opciones) y `score` (estimacion de nivel o puntuacion).
- Entrada multimodal: procesa texto, imagenes, video (via torre de vision y proyector) y audio (via encoder y proyector).
- Razonamiento sobre estado: disenado para evaluar un estado del mundo y responder preguntas sobre el.
- No soporta generacion de texto libre: el pipeline declarado es `text-classification` y la interfaz es la de Glint Decision Server.
- No incluye sintesis de voz: el decoder de habla del original fue eliminado deliberadamente.
- Capacidades de tool calling, agentes y multi-step reasoning: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Clasificacion binaria de estados en pipelines de negocio: el modelo responde preguntas `noul` con una probabilidad calibrada (las diferencias medias frente al original en float32 se situan entre 0,0037 y 0,0091 segun el tipo de peticion), lo que permite umbralizar decisiones automaticas con una tasa de cambio de decision inferior al 1 % en texto.
- Seleccion entre alternativas en formularios o enrutado: en pruebas con `choice` de entre 11 y 23 opciones sobre 30 peticiones inventadas, no se cambio ninguna decision respecto al modelo original, lo que lo hace adecuado para elegir categoria o nivel en flujos de triaje.
- Evaluacion de imagenes y video: con las 43 peticiones de prueba que incluian imagenes o video, la deriva media fue de 0,0050 y solo cambiaron 2 de 344 decisiones, por lo que sirve para verificacion visual de estados en servidores con GPU Intel Arc, AMD Radeon o NVIDIA RTX.
- Analisis de audio en entornos controlados: el encoder de audio se conserva intacto y en pruebas con sonidos sinteticos (tonos, barridos, ruido) la deriva media fue de 0,0091 con 3 cambios de 165 decisiones; es adecuado para deteccion de eventos sonoros simples, pero no para reconocimiento de habla fiable.
- Despliegue en CPU en entornos con restricciones de hardware: con 16 hilos de un EPYC 7532 el modelo produce 145 tokens por segundo, lo que permite servir decisiones en un servidor sin GPU.
- Evaluacion en produccion con aceleracion entera en tarjetas de consumo y profesionales: en RTX 4090 con CUDA alcanza 24 985 tokens por segundo por peticion, y en Radeon R9700 con HIP llega a 29 316 tokens por segundo, lo que resultaria en latencias muy bajas para preguntas cortas.
- Empaquetado de modelos de decision en un servidor unico: al ejecutarse solo dentro de Glint Decision Server via `gds serve` con los tres ficheros de pesos, simplifica el despliegue a un unico binario Rust mas los kernels de CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de evaluacion son de fidelidad frente al modelo original en float32:

| Conjunto de prueba | Respuestas | Diferencia media | Percentil 99 | Maxima | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint CPU, peticiones retenidas | 262 | 0,0065 | 0,036 | 0,041 | 2 (0,8 %) |
| Arc Pro B70, SYCL | 262 | 0,0059 | 0,033 | 0,045 | 1 (0,4 %) |
| Arc Pro B70, Vulkan | 262 | 0,0060 | 0,042 | 0,045 | 3 (1,1 %) |
| Radeon R9700, HIP | 262 | 0,0056 | 0,028 | 0,035 | 2 (0,8 %) |
| Radeon R9700, Vulkan | 262 | 0,0062 | 0,044 | 0,054 | 6 (2,3 %) |
| RTX 4090, CUDA | 262 | 0,0058 | 0,029 | 0,041 | 1 (0,4 %) |
| RTX 4090, Vulkan | 262 | 0,0057 | 0,032 | 0,034 | 5 (1,9 %) |
| Simulacion entera exacta | 131 | 0,0058 | 0,033 | 0,044 | 3 (2,3 %) |
| CPU, `score`, peticiones inventadas | 120 | 0,0076 | 0,023 | 0,024 | 1 (0,8 %) |
| CPU, `choice` 11-23 opciones | 60 | 0,0074 | 0,029 | 0,029 | 0 (0,0 %) |
| CPU, peticiones con imagen o video | 344 | 0,0050 | 0,027 | 0,044 | 2 (0,6 %) |
| CPU, peticiones con cajas y estimaciones | 171 | 0,0037 | 0,043 | 0,059 | 2 (1,2 %) |
| CPU, peticiones con audio | 165 | 0,0091 | 0,033 | 0,033 | 3 (1,8 %) |
| Tarjetas (seis ejecuciones), imagen o video | 344 | 0,0045-0,0053 | 0,019-0,025 | 0,025-0,036 | 0-3 (hasta 0,9 %) |
| Tarjetas (seis ejecuciones), audio | 144 | 0,0084-0,0095 | 0,032-0,042 | 0,033-0,045 | 2-5 (hasta 3,5 %) |

Ademas, las sumas enteras coinciden bit a bit con la simulacion en Python (142 de 142 productos de una peticion dorada) en todos los backends y tarjetas.

Throughput medido, una peticion a la vez, en tokens por segundo:

| Plataforma | Backend | Tokens/s |
|---|---|---|
| Arc Pro B70 | SYCL | 12 709 |
| Arc Pro B70 | Vulkan | 8 656 |
| Radeon R9700 | HIP | 29 316 |
| Radeon R9700 | Vulkan | 12 709 |
| RTX 4090 | CUDA | 24 985 |
| RTX 4090 | Vulkan | 8 902 |
| CPU EPYC 7532, 16 hilos | nativo | 145 |

## Requisitos de hardware

- VRAM: los pesos cuantizados ocupan 2,0 GB; sumando vision (379 MB) y audio (231 MB) el repositorio ocupa 2,6 GB, por lo que la huella total de pesos ronda los 2,6 GB mas activaciones y overhead del runtime.
- GPU soportadas: Intel Arc Pro B70 (SYCL y Vulkan), AMD Radeon R9700 (HIP y Vulkan) y NVIDIA RTX 4090 (CUDA y Vulkan); el autor indica soporte generico para hardware matricial entero de Intel, AMD y NVIDIA.
- Ejecucion en CPU: soportada, con 145 tokens por segundo en 16 hilos de un EPYC 7532 bajo carga.
- Compatibilidad con GPU de consumo: el tamano de pesos (2,6 GB) permite teoricamente ejecucion en GPU de consumo con 8 GB o mas de VRAM, pero el autor solo documenta pruebas explicitas en RTX 4090; el resto de tarjetas de consumo no esta verificado en la informacion disponible.
- Despliegue: exclusivamente mediante Glint Decision Server (`gds serve`) compilado con Rust y los kernels nativos de CPU. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de la seccion anterior; el mayor rendimiento documentado es de 29 316 tokens por segundo en Radeon R9700 con HIP y el menor de los acelerados es 8 656 tokens por segundo en Arc Pro B70 con Vulkan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato de pesos | Licencia | Notas |
|---|---|---|---|---|---|
| d1-Omni-2B-Glint-d1q (este) | 2 B | no disponible | safetensors d1q int8 + bfloat16 para vision/audio | LFM Open License v1.0, comercial hasta 10 M USD de ingresos | Solo funciona en Glint; sin decoder de voz |
| LiquidAI/d1-Omni-2B | 2 B | no disponible | safetensors bfloat16 | LFM Open License v1.0 | Modelo original completo, incluye decoder de habla; soportado en transformers |
| LiquidAI/d1-2B | no disponible | no disponible | no disponible | no disponible | Recomendado por el autor original para uso sin audio; mas fuerte en texto y cajas, pero no se proporcionan parametros ni benchmarks |

## Limitaciones y advertencias

- La licencia LFM Open License v1.0 solo permite uso comercial a entidades con ingresos anuales inferiores a 10 millones de dolares; el resto debe contactar con el titular de la licencia.
- El modelo solo se ejecuta dentro de Glint Decision Server; no es utilizable en otros runners sin re-convertir los pesos.
- La salida de voz no existe en esta build: faltan el decoder de habla y el codebook embedding (65 tensores) del modelo original.
- La precision en habla real no esta medida: las pruebas de audio usaron silencio, tonos, barridos, ruido y dos grabaciones cortas de habla; la model card del original ya advierte que los pasajes hablados largos pierden mucha precision.
- En audio, entre 2 y 5 de cada 144 o 165 decisiones cambian respecto al original, superando el limite de 1,5 % del autor en la mayoria de ejecuciones; las siete preguntas afectadas eran decisiones al limite (dentro de 0,026 del umbral en el original).
- La calibracion GPTQ solo empleo peticiones de texto, por lo que el comportamiento con imagenes, video y audio es una extrapolacion verificada solo parcialmente por las pruebas de fidelidad.
- Diferencias de ultimo bit en punto flotante cambian los codigos de activacion y dispersan las respuestas hasta una media de 0,0063 respecto al original en ejecuciones teoricamente identicas.
- El modelo base original recuerda en su model card que, sin audio, el modelo d1-2B es mejor en texto y cajas individuales, informa mas a menudo de valores ausentes y esta mejor calibrado; por tanto, este modelo esta indicado solo para peticiones con audio.
- Riesgo de alucinacion: no disponible en la informacion proporcionada.
- Idiomas soportados y contexto: no disponibles, lo que impide evaluar el comportamiento multilingue o con entradas largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/d1-Omni-2B-Glint-d1q
- Modelo base: https://huggingface.co/LiquidAI/d1-Omni-2B
- Repositorio de Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
