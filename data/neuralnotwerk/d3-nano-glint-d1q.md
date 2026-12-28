# NeuralNotwerk/d3-nano-Glint-d1q

## Resumen

d3-nano-Glint-d1q es una version cuantizada en formato entero de 8 bits (`d1q`) del modelo vllm-sr/d3-nano, publicada por NeuralNotwerk el 28 de diciembre de 2026. No es un modelo generativo al uso: es un modelo de decision y clasificacion que responde preguntas tipadas (`noul`, `choice` y `score`) sobre un estado dado, y se ejecuta exclusivamente dentro de Glint Decision Server (`gds`), un servidor Rust que usa las matrices enteras de tarjetas Intel, AMD y NVIDIA o la CPU.

La relevancia de esta publicacion esta en la metodologia de cuantizacion: las 150 matrices del modelo original se re-codificaron con GPTQ contra estadisticas de activacion de 160 peticiones reales (486 preguntas, 329.989 tokens), sin redondeo directo de pesos. El autor publica una comparativa detallada frente al original en float32, incluidos los casos en los que su propia build queda fuera de los limites de tolerancia que fija.

El repositorio ocupa 4,1 GB, incluye un safetensors de pesos int8 (3,4 GB), el torre de vision original sin cuantizar y los ficheros auxiliares del servidor. El modelo base no dispone de datos publicos de arquitectura ni de parametros totales en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base usa proyecciones de atencion, gated-delta-net y feed-forward; arquitectura global no detallada) |
| Parametros totales | No disponible (156 lineares cuantizados en 150 matrices; sin cifra publica de parametros) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible (la calibracion uso las peticiones reales tal cual, sin cifra de maximo) |
| Tipos de cuantizacion | W8A8 con GPTQ (8 bits en pesos y 8 bits en activaciones) en atencion, gated-delta-net y feed-forward; embeddings, normas, compuertas, matriz de codigos de respuesta y vision en float |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | d1q safetensors (`d3-nano-w8a8.d1q.safetensors`, 3,4 GB) + `d3-nano.vision.safetensors` sin cuantizar |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-nano combina atencion con gated-delta-net (una variante de redes de estado recurrente) y proyecciones feed-forward. La conversion a `d1q` se aplico a 150 matrices del modelo de lenguaje, almacenadas como 156 lineares enteras; todo lo que rodea a esas lineares (embeddings, matriz de codigos de respuesta, normas, convolucion, compuertas de decaimiento y escritura del gated-delta-net, productos de atencion y la totalidad del modulo de vision) permanece en float. La copia de vision del repositorio son los tensores exactos del original, sin cuantizar.

El proceso de cuantizacion no redondeo pesos: cada codigo se resolvio con GPTQ usando estadisticas de activacion de 160 peticiones reales de decision (486 preguntas, 329.989 tokens). La revision de origen es `vllm-sr/d3-nano@8198c9f763b046605b2f4827b4999971fa2c92c4`, ejecutada bajo transformers 5.17.0. El autor documenta que las sumas enteras coinciden bit a bit con la simulacion en Python (156 de 156 productos de una peticion dorada, en todos los backends y tarjetas): las diferencias respecto al original provienen de los bits bajos flotantes que alteran los codigos de activacion, no de la aritmetica entera.

## Capacidades

- Clasificacion y decision con tres tipos de pregunta: `noul` (umbral binario, 0,5), `choice` (hasta 255 opciones) y `score` (niveles, 2 o mas).
- Respuesta sobre estados que incluyen texto y, si se carga el fichero de vision, imagenes y video.
- No es un modelo de generacion libre: solo responde preguntas tipadas; no produce texto abierto ni codigo.
- Soporte experimental de vision: el modulo no esta cuantizado y se suma con `--vision`; sin el, las peticiones con imagenes se rechazan.
- Sin tool calling, sin modo think y sin soporte de agentes multi-paso en la informacion disponible.
- Multilingue: no disponible.

## Casos de uso

- Enrutado y clasificacion de peticiones en produccion: con `choice` de hasta 255 opciones, el modelo elige la categoria correcta sobre el estado de una transaccion o conversacion, en un servidor minimo que responde por `POST /v1/systemone`.
- Filtros binarios de aprobacion: `noul` con umbral 0,5 permite servir decisiones si/no dentro de un pipeline, siempre que se acepte hasta un 1,7 % de decisiones distintas frente al modelo en float32.
- Puntuacion de candidatos: `score` actua como evaluador ordinal de alternativas, util en ranking de respuestas o de contenidos, con la advertencia de que en las pruebas con peticiones `score` sinteticas el modelo queda fuera de los limites del autor.
- Clasificacion de imagenes en triaje: cargando el fichero de vision, el servidor puede elegir opcion o nivel a partir de imagenes, por ejemplo en moderacion de contenido; el autor advierte de hasta un 4,3 % de decisiones cambiadas en este caso.
- Despliegue en CPU en entornos sin GPU: con el backend CPU y 12 hilos de un EPYC 7532 sostenia 194 tokens/s, suficiente para tareas de decision con baja concurrencia.
- Inferencia en GPU de consumo y profesional: el RTX 4090 alcanza 18.774 tokens/s en CUDA y la Radeon R9700 12.410 tokens/s en HIP, lo que permite servir muchas peticiones de clasificacion por segundo.
- Rutas de retirada degradadas: conbacks Vulkan para tarjetas Intel (Arc Pro B70 a 5.780 tokens/s), lo que permite desplegar sobre hardware sin SYCL o HIP.
- Validacion de cuantizacion en CI: la herramienta de simulacion entera del autor (coincidencia bit a bit con las sumas) sirve para comprobar que una build reproduce una peticion dorada antes de subirla.

## Benchmarks y rendimiento

No hay benchmarks academicos (MMLU, HumanEval, GSM8K ni similares) en la informacion disponible. El autor publica una comparativa de fidelidad frente al original en float32 (diferencia media, percentil 99, maximo y decisiones cambiadas):

| Run | Respuestas | Diferencia media | P99 | Maximo | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint CPU (muestra held-out) | 58 | 0,0076 | 0,061 | 0,061 | 0 (0,0 %) |
| Arc Pro B70, SYCL (todas) | 180 | 0,0083 | 0,056 | 0,080 | 3 (1,7 %) |
| Arc Pro B70, Vulkan (todas) | 180 | 0,0077 | 0,054 | 0,066 | 1 (0,6 %) |
| Radeon R9700, HIP (todas) | 180 | 0,0069 | 0,049 | 0,066 | 2 (1,1 %) |
| Radeon R9700, Vulkan (todas) | 180 | 0,0067 | 0,045 | 0,047 | 1 (0,6 %) |
| RTX 4090, CUDA (todas) | 180 | 0,0080 | 0,062 | 0,083 | 3 (1,7 %) |
| RTX 4090, Vulkan (todas) | 180 | 0,0081 | 0,082 | 0,083 | 2 (1,1 %) |
| Simulacion entera exacta (muestra CPU) | 58 | 0,0056 | 0,042 | 0,042 | 0 (0,0 %) |
| Tarjetas (6 runs), `score`, 40 sinteticas | 120 | 0,0114 a 0,0136 | 0,050 a 0,063 | 0,054 a 0,092 | 1 a 5 |
| Tarjetas (6 runs), `choice` 11-23 opciones, 30 sinteticas | 60 | 0,0087 a 0,0108 | 0,040 a 0,069 | 0,040 a 0,069 | 0 a 0 |
| Tarjetas (6 runs), 23 con imagenes | 117 | 0,0077 a 0,0096 | 0,057 a 0,072 | 0,066 a 0,080 | 3 a 5 |
| Tarjetas (6 runs), 3 con video | 9 | 0,0059 a 0,0103 | 0,022 a 0,051 | 0,022 a 0,051 | 0 a 1 |

Limites declarados por el autor: en tarjeta, media 0,012, P99 0,07, maximo 0,20 y 2 % de decisiones; en CPU, media 0,01, P99 0,06, maximo 0,15 y 1,5 %. Queda fuera de limites en 2 de 7 runs de peticiones reales held-out (Vulkan en RTX 4090, P99 0,082; CPU, P99 0,061), en los 6 de 6 runs de `score` sinteticas (media hasta 0,0136; 5 de 120 decisiones cambiadas, 4,2 %) y en los 6 de 6 con imagenes (P99 hasta 0,072; 5 de 117, 4,3 %).

Throughput declarado (una peticion a la vez, tokens/s): RTX 4090 CUDA 18.774, R9700 HIP 12.410, Arc Pro B70 SYCL 11.561, RTX 4090 Vulkan 6.423, Arc Pro B70 Vulkan 5.780, R9700 Vulkan 5.267, CPU 12 hilos 194.

## Requisitos de hardware

- Peso del fichero principal: 3,4 GB; el repositorio completo ocupa 4,1 GB. La memoria de trabajo debe cubrir ademas las activaciones (no publicadas).
- GPU probadas por el autor: NVIDIA RTX 4090 (CUDA y Vulkan), AMD Radeon R9700 (HIP y Vulkan), Intel Arc Pro B70 (SYCL y Vulkan).
- CPU: el backend CPU funciona en un EPYC 7532 con 12 hilos, a 194 tokens/s; no se documentan requisitos minimos de memoria RAM.
- Backends disponibles: `sycl`, `hip`, `cuda`, `vulkan` y `cpu`, cada uno con su README en `kernels/<nombre>/`.
- Despliegue: exclusivamente con Glint Decision Server (`gds`, Rust). API: `POST /v1/systemone`. No se menciona integracion con vLLM, llama.cpp, Ollama ni TGI.
- Vision: opcional mediante `--vision d3-nano.vision.safetensors`; no se detalla su consumo de memoria.
- Latencia: no se publica latencia por peticion; solo throughput en tokens/s.

## Comparativa con modelos similares

| Modelo | Tipo | Cuantizacion | Hardware | Licencia | Ejecucion |
|---|---|---|---|---|---|
| d3-nano-Glint-d1q | Decision/clasificacion tipada | W8A8 GPTQ (`d1q`) | Intel, AMD, NVIDIA, CPU | Apache 2.0 | Solo Glint Decision Server |
| vllm-sr/d3-nano (original) | Decision/clasificacion tipada | float32 | No detallado | No disponible | transformers 5.17.0 |
| Otros modelos de clasificacion | No disponible | No disponible | No disponible | No disponible | No disponible |

Unico comparable identificado en la informacion disponible es el modelo base vllm-sr/d3-nano, que actua como referencia de fidelidad en todas las tablas del autor. No se dispone de datos de otros modelos de la misma categoria.

## Limitaciones y advertencias

- El modelo solo se ejecuta dentro de Glint Decision Server; los safetensors no se pueden cargar con transformers, vLLM ni llama.cpp.
- No es un modelo generativo: solo responde `noul`, `choice` y `score`; no produce texto abierto ni margen para razonamiento.
- Fidelidad insuficiente en `score` sinteticas y en peticiones con imagenes: el autor reconoce que queda fuera de sus propios limites en el 100 % de los runs de ambos casos, con hasta un 4,3 % de decisiones cambiadas.
- La calibracion GPTQ se hizo solo con peticiones de texto; las peticiones con imagen y video se evaluaron con imagenes sinteticas y una unica fotografia, sin medir la calidad del original.
- El autor no evaluo la calidad de las respuestas del modelo base, solo la distancia respecto a el; un error del original se hereda.
- El fichero de vision debe cargarse aparte: sin `--vision` las peticiones con imagenes se rechazan.
- Licencia Apache 2.0: sin restricciones de uso comercial declaradas, pero el software de inferencia (Glint Decision Server) tiene su propia licencia en el repositorio.
- Sesgos y comportamiento en idiomas distintos del usado en calibracion: no disponibles.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin adopcion publica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/d3-nano-Glint-d1q
- Modelo base: https://huggingface.co/vllm-sr/d3-nano
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Revision de origen: `vllm-sr/d3-nano@8198c9f763b046605b2f4827b4999971fa2c92c4`
- Otros enlaces (papers, blogs, demos): no disponible
