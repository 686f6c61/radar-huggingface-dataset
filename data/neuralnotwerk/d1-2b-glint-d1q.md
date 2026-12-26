# NeuralNotwerk/d1-2B-Glint-d1q

## Resumen

`NeuralNotwerk/d1-2B-Glint-d1q` es una conversion cuantizada del modelo `LiquidAI/d1-2B` al formato entero propietario `d1q` que utiliza el Glint Decision Server (`gds`), un servidor ligero orientado a responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado dado. El modelo base, desarrollado por Liquid AI, es un "decision model" de tipo "system-one" con 2.000 millones de parametros, pensado para clasificacion y toma de decisiones rapidas mas que para generacion de texto abierta.

La conversion, realizada por NeuralNotwerk, reencoda las matrices del modelo en codigos enteros con escalas por fila y cuantizacion de activaciones por fila tras una rotacion de Hadamard. Se publican dos variantes: `w8a8` (todas las matrices en 8 bits de pesos por 8 bits de activaciones, 2,0 GB) y `mixB` (32 de las 142 matrices, correspondientes a las capas feed-forward y convolucion de las capas 16 a 23, en 4 bits por 4 bits, y el resto en 8 bits, 1,8 GB). La torre de vision del modelo original no se incluye: estos ficheros son solo de texto.

El interes practico de esta publicacion es que demuestra una cuantizacion entera calibrada con GPTQ sobre trafico real de decision (504 peticiones, 526.951 tokens) con verificacion bit a bit de las sumas enteras en todos los backends (142 de 142 productos de una peticion dorada), y con una deriva media de 0,0049 frente al modelo en float32 para la variante `w8a8`. La licencia es la LFM Open License v1.0, que restringe el uso comercial a organizaciones con ingresos anuales de 10 millones de dolares o mas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decision "system-one" de Liquid AI (derivado de LiquidAI/d1-2B); pesos reencodados en enteros con escalas por fila y activaciones rotadas por Hadamard; embeddings, normas y read-out en float |
| Parametros totales | 2.000 millones (modelo base d1-2B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (se han medido peticiones de hasta 9.288 tokens de entrada) |
| Tipos de cuantizacion | int8 pesos x int8 activaciones (`w8a8`); mezcla int4 x int4 en 32 matrices + int8 en el resto (`mixB`) |
| Idiomas soportados | no disponibles |
| Licencia | LFM Open License v1.0 (`lfm1.0`), con limite de uso comercial para organizaciones con ingresos anuales >= 10 M USD |
| Formato de pesos | `safetensors` con extension `.d1q.safetensors` (solo interpretable por Glint Decision Server) |

## Arquitectura y entrenamiento

El modelo base es `LiquidAI/d1-2B`, un modelo de decision de tipo "system-one" orientado a clasificacion y respuesta a preguntas tipadas sobre un estado. La conversion a `d1q` mantiene la topologia original (142 matrices) pero reemplaza las matrices lineales por codigos enteros con signo, una escala por fila de pesos y sin punto cero. Las activaciones se rotan con una matriz de Hadamard y se cuantizan por fila de token. Embeddings, capas de normalizacion y la cabeza de lectura permanecen en coma flotante.

Todos los codigos enteros se resolvieron con GPTQ contra estadisticas de activacion extraidas de 504 peticiones reales de decision (526.951 tokens); segun el autor, ningun peso de ninguno de los dos ficheros se redondeo. La revision de origen es `LiquidAI/d1-2B@8d1a2371d74692795ed438fef5c425f2978c80f0`. No se incluye la torre de vision del modelo original, por lo que el modelo resultante es exclusivamente de texto. La validacion se hizo con 639 peticiones reales (3.333 respuestas) reservadas fuera de la calibracion.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: tipos `noul`, `choice` y `score`, con el mismo JSON de peticion y respuesta que el servidor del modelo original.
- Clasificacion y puntuacion de opciones, orientadas a decisiones discretas.
- Inferencia de una sola pasada ("system-one"), sin modo de razonamiento extendido ni cadenas de pensamiento explicitas.
- Ejecucion en hardware de matrices enteras de Intel (SYCL), AMD (HIP), NVIDIA (CUDA) y Vulkan, ademas de CPU con kernels AVX2.
- No soporta: eleccion multiple, lecturas tipadas (texto, numero, fecha, caja) ni imagenes.
- No es un modelo de generacion de texto abierta ni de conversacion general.

## Casos de uso

- Enrutado de peticiones en un servidor: el modelo clasifica cada solicitud entrante en una de varias rutas (`choice`) con latencias de 8 a 80 ms para entradas de 109 a 2.346 tokens en una RTX 4090, lo que permite integrarlo como primer salto de un pipeline de decision.
- Clasificacion de intenciones en atencion al cliente: los tipos `choice` y `score` permiten asignar categorias y puntuaciones a mensajes de usuario; la ventana medida de hasta 9.288 tokens admite conversaciones largas, aunque la longitud de contexto oficial no esta publicada.
- Moderacion y filtrado de contenido: el tipo `score` devuelve una puntuacion numerica por estado, util para umbrales de aceptacion o rechazo en pipelines de moderacion.
- Control de calidad en produccion: la variante `w8a8` cambia 1 de 449 decisiones de produccion respecto al modelo en float32, por lo que es apta para sistemas donde la estabilidad de la decision frente al modelo original es un requisito.
- Despliegue en hardware mixto sin GPU dedicada: la variante `w8a8` funciona en CPU con AVX2 y en GPUs Intel Arc, AMD Radeon y NVIDIA mediante un mismo formato, lo que reduce el coste de mantener varios artefactos por plataforma.
- Sistemas embebidos o de borde con presupuesto de memoria ajustado: el fichero `w8a8` ocupa 2,0 GB y `mixB` 1,8 GB, y la inferencia con 109 tokens de entrada se resuelve en 28-32 ms en una Arc Pro B50, lo que permite ejecucion en tarjetas de gama media-baja.
- Automatizacion de decisiones binarias o multinomiales en back-office: el tipo `noul` (si/no) cubre verificaciones de reglas sobre un estado, con 419 ms para entradas de 9.288 tokens en CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor publica unicamente medidas de fidelidad frente al modelo en float32 y latencias por backend.

Fidelidad (639 peticiones reales, 3.333 respuestas reservadas fuera de calibracion):

| Build | Comparado con | Diferencia media | Percentil 99 | Maximo | Decisiones cambiadas |
|---|---|---|---|---|---|
| `w8a8` | modelo float32 | 0,0049 | 0,029 | 0,059 | 1 de 449 decisiones de produccion |
| `w8a8` por backend | su propia simulacion entera | 0,0054 a 0,0056 | ~0,03 | ~0,08 | 11 a 18 de 3.333 |
| `mixB` en HIP, CUDA, SYCL | su propia simulacion entera | 0,0091 a 0,0092 | ~0,047 | ~0,12 | 27 a 33 de 3.333 |

`mixB` no se comparo directamente con float32. El autor indica que dos builds adicionales con mas matrices en 4 bits no superaron esta comprobacion y no se publicaron.

Latencia (build de 8 bits, una peticion a la vez):

| Tokens de entrada | CUDA, RTX 4090 | HIP, Radeon AI PRO R9700 | SYCL, Arc Pro B70 | SYCL, Arc Pro B50 |
|---|---|---|---|---|
| 109 | 8 ms | 10 ms | 18 ms | 28-32 ms |
| 2.346 | 80 ms | 75 ms | 124 ms | 266 ms |
| 9.288 | 419 ms | 330 ms | 1.124 ms | 1,8 s |

Las cifras de AMD y NVIDIA se tomaron con la tarjeta limitada a 210 W y 150 W respectivamente; no se midieron cifras sin limite de potencia. Las de Arc Pro B50 se tomaron con otra carga en la tarjeta. `mixB` es entre un 4 y un 8 % mas rapido sobre un conjunto de 42 peticiones. El backend Vulkan ejecuta la variante de 8 bits en las tres marcas a 1,4-3 veces la latencia del backend nativo y no puede ejecutar `mixB`.

## Requisitos de hardware

- VRAM: 2,0 GB para `w8a8` y 1,8 GB para `mixB`, mas el espacio de activaciones y el runtime; cabe en cualquier GPU con 3-4 GB libres.
- GPU probadas por el autor: NVIDIA RTX 4090 (CUDA), AMD Radeon AI PRO R9700 (HIP), Intel Arc Pro B70 y Arc Pro B50 (SYCL).
- Cabe en GPU de consumo: si, en tarjetas con al menos 4 GB de VRAM; las medidas publicadas son en RTX 4090 y en GPU de profesional/estacion de trabajo, no en GPUs de gama de entrada.
- CPU: kernels AVX2 compilables con `make -C kernels/cpu`; el autor advierte de que no ha ejecutado kernels CPU distintos de AVX2 en ese hardware.
- Backends disponibles: `cpu`, `sycl`, `hip`, `cuda` y `vulkan`. Todas las sumas enteras son bit a bit identicas a la simulacion en los backends probados (142 de 142 productos de una peticion dorada).
- Despliegue: exclusivamente a traves de Glint Decision Server (`gds`), compilado con `cargo build --release`; la API es `POST /v1/systemone`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: de 8 ms (109 tokens, RTX 4090) a 1,8 s (9.288 tokens, Arc Pro B50); no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| `NeuralNotwerk/d1-2B-Glint-d1q` | 2.000 M | no disponible | `d1q.safetensors` int8xint8 / int4xint4 mixto | LFM Open License v1.0 | Solo texto, solo via Glint Decision Server, pregunta tipadas `noul`/`choice`/`score` |
| `LiquidAI/d1-2B` | 2.000 M | no disponible | float (original), incluye torre de vision | LFM Open License v1.0 | Modelo de referencia; servidor propio con eleccion multiple y lecturas tipadas |
| Alternativas de clasificacion de 2B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

El unico comparable directo con informacion disponible es el modelo base, del que esta publicacion es una derivacion cuantizada: misma licencia, mismos tipos de pregunta basicos, pero sin vision, sin eleccion multiple y sin lecturas tipadas, a cambio de un formato entero portable entre backends y de 2,0 GB / 1,8 GB de peso.

## Limitaciones y advertencias

- Licencia: LFM Open License v1.0 limita el uso comercial a organizaciones con ingresos anuales por debajo de 10 millones de USD; hay que leerla antes de usar el modelo en produccion. Los ficheros son obra derivada y conservan la misma licencia.
- Uso restringido al servidor Glint: los pesos no son cargables en vLLM, llama.cpp, Ollama ni Transformers; dependen del cliente `gds` y de los kernels de cada backend.
- Funcionalidad recortada frente al original: no incluye torre de vision, no sirve eleccion multiple ni lecturas tipadas (texto, numero, fecha, caja) y no es un modelo de generacion de texto.
- Backend Vulkan: ejecuta solo la variante `w8a8`, con 1,4-3 veces la latencia del backend nativo, y no soporta `mixB`.
- Reproducibilidad: los vectores dorados, las peticiones de calibracion y las de evaluacion provienen de trafico real y son privados; solo se pueden reconstruir con trafico propio mediante `calib/` del repositorio.
- Cobertura de hardware: los kernels CPU distintos de AVX2 no se han probado en hardware real; las medidas en AMD y NVIDIA se tomaron con limite de potencia (210 W y 150 W), por lo que el rendimiento sin ese limite no esta cuantificado.
- Deriva numerica: `mixB` no se ha comparado directamente con float32 y cambia entre 27 y 33 de 3.333 respuestas respecto a su propia simulacion entera; el autor descarto dos builds con mas matrices en 4 bits por no superar esas comprobaciones.
- Idiomas: no se ha publicado la lista de idiomas soportados, por lo que no hay garantia de comportamiento fuera del idioma de entrenamiento del modelo base.
- Sesgos y alucinacion: no se publican evaluaciones de sesgo ni de tasas de error semantico; al ser un modelo de decision, el modo de fallo principal es clasificar con confianza una peticion fuera de distribucion.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-26; probado con Glint en el commit `4d80843`, sin compromiso de compatibilidad con versiones posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/d1-2B-Glint-d1q
- Modelo base: https://huggingface.co/LiquidAI/d1-2B
- Servidor Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
