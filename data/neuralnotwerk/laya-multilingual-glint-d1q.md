# NeuralNotwerk/laya-multilingual-Glint-d1q

## Resumen

Laya multilingual Glint d1q es una conversion cuantizada en formato entero de 8 bits (`d1q`) del modelo `convaiinnovations/laya-multilingual`, publicada por NeuralNotwerk para su uso exclusivo dentro de Glint Decision Server (`gds`), un servidor pequeño que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. No es un modelo de generacion de texto general: es un decision model empaquetado en un runtime propietario que ejecuta sobre matrices enteras en hardware de Intel, AMD y NVIDIA, o en CPU.

El artefacto contiene 96 matrices del encoder y su cabeza (almacenadas como 118 linears enteros) re-codificadas como codigos enteros de 8 bits, con pesos y activaciones a 8 bits (w8a8). Cada codigo se obtuvo mediante GPTQ frente a estadisticas de activacion de 237 peticiones reales (794 preguntas, 329.542 tokens), sin redondeo de pesos. El fichero principal `laya-multilingual-w8a8.d1q.safetensors` ocupa 914 MB.

Su relevancia es acotada: no hay descargas ni likes, la model card no reporta calidad absoluta del modelo base, solo la distancia numerica respecto al original en float32, y el propio autor admite que algunosornos de evaluacion quedan fuera de sus limites de tolerancia. Es util como caso de estudio de cuantizacion entera calibrated (GPTQ) con integracion en un servidor de inferencia especializado, no como modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder con cabeza de decision (22 capas de encoder y 2 capas de cabeza, segun la model card); pesos enteros con capas float |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 1024 tokens por pregunta, incluida la pregunta y sus opciones |
| Tipos de cuantizacion | Solo int8 w8a8 (`d1q`, 8 bits pesos x 8 bits activaciones); no se ofrecen otras variantes |
| Idiomas soportados | No disponible (el modelo base es multilingual, pero la card no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors con codificacion entera `d1q` (914 MB) + directorio `release/` con ficheros del original |

## Arquitectura y entrenamiento

La model card describe que las cuatro matrices de cada una de las 22 capas del encoder y las 2 capas de cabeza se almacenan como codigos enteros de 8 bits (118 linears enteros en total). Permanecen en float la embedding, todos los LayerNorm, los sesgos, las activaciones, los productos de atencion, los vectores de tipo y el scorer. Los codigos se resolvieron uno a uno con GPTQ contra estadisticas de activacion de 237 peticiones reales (794 preguntas, 329.542 tokens) y ningun peso se redondeo.

El modelo base `convaiinnovations/laya-multilingual` se ejecutaba con transformers 5.7.0 y torch 2.11.0 en la revision `d271d5625fc09acfb6e28398584275fdbec9134f`. La conversion no entrena: solo re-codifica pesos. No hay informacion en la card sobre datos de entrenamiento del modelo original, composicion del dataset ni uso de RLHF o DPO.

## Capacidades

- Clasificacion y decision sobre un texto de estado: responde preguntas tipadas `noul` (si/no), `choice` (seleccion entre opciones) y `score` (nivel de 2 a 10).
- Inferencia de un solo paso: no genera texto ni mantiene conversaciones.
- No se sirve `act_probability` (la segunda salida del modelo original) ni entradas multimedia.
- No hay soporte documentado de tool calling, agentes, vision, audio ni thinking mode.
- Capacidad multilingue: el modelo base es multilingual, pero la card no detalla pares de idiomas ni evaluaciones por idioma.
- En `score`, `gds` devuelve el nivel mediano; el original devuelve el valor esperado.
- Sin estado entre preguntas: diez preguntas requieren diez lecturas completas; no hay cache de contexto compartido.
- Almacenamiento entero exacto en la simulacion de Python: los 118 productos de una peticion golden coinciden bit a bit.

## Casos de uso

- Clasificacion binaria de estado en backend de decision: preguntas `noul` sobre un texto de estado para decidir si procede una accion en un flujo automatizado. Adecuado porque el formato `d1q` evita aritmetica float en las matrices de encoder y reduce el coste en hardware entero, con una tasa de cambio de decision del 1,3-2,2 % frente al original en la evaluacion.
- Seleccion entre 11 y 23 opciones: despacho de opciones discretas (categorias, destinos, planes) mediante tipo `choice`. Conviene usar la opcion elegida, no la probabilidad, porque la temperatura baja del original amplifica el error; en esta tarea el autor midio desviaciones fuera de sus propios limites en 7 de 7 ejecuciones.
- Puntuacion ordinal de 2 a 10 niveles: priorizacion de tickets, severidad o sentimiento medio con tipo `score`. En las 40 peticiones inventadas evaluadas, la desviacion media queda entre 0,0100 y 0,0115 en GPU y 0,0106 en CPU.
- Despliegue en servidor sin GPU: el servidor corre en CPU (12 hilos de un EPYC 7532 a 933 tokens/s) y permite colocar un clasificador dentro de una maquina sin acelerador dedicado, con un modelo de 0,9 GB.
- Inferencia sobre hardware Intel (Arc Pro B70 via SYCL o Vulkan) y AMD (Radeon R9700 via HIP o Vulkan): throughput de 42.276 a 78.512 tokens/s por peticion en tarjetas, lo que permite usar una sola tarjeta de gama profesional para colas de clasificacion por lotes secuenciales.
- Inferencia de baja latencia en RTX 4090 via CUDA (70.914 tokens/s) en un ensamblaje de un solo nodo: util si ya existe un pipeline CUDA y se quiere resolver clasificacion tipada sin salir del ecosistema de la tarjeta.
- Reproducibilidad de cuantizacion: el repo incluye `RECIPE.md` con los comandos que generaron el fichero y la simulacion entera exacta, lo que sirve como referencia para validar pipelines GPTQ de 8 bits sobre capas seleccionadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. La unica evaluacion publicada mide la fidelidad numerica frente al modelo original en float32 sobre 102 peticiones reales (314 respuestas: 243 `noul`, 71 `choice`; 219.834 tokens) mas peticiones inventadas:

| Ejecucion | Respuestas | Media | P99 | Maximo | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint, CPU, peticiones held-out | 314 | 0,0124 | 0,069 | 0,112 | 4 (1,3 %) |
| Arc Pro B70, SYCL | 314 | 0,0132 | 0,083 | 0,148 | 7 (2,2 %) |
| Arc Pro B70, Vulkan | 314 | 0,0122 | 0,077 | 0,151 | 4 (1,3 %) |
| Radeon R9700, HIP | 314 | 0,0117 | 0,065 | 0,095 | 7 (2,2 %) |
| Radeon R9700, Vulkan | 314 | 0,0124 | 0,064 | 0,100 | 7 (2,2 %) |
| RTX 4090, CUDA | 314 | 0,0136 | 0,068 | 0,089 | 7 (2,2 %) |
| RTX 4090, Vulkan | 314 | 0,0128 | 0,073 | 0,088 | 5 (1,6 %) |
| Simulacion entera exacta (muestra) | 131 | 0,0145 | 0,054 | 0,060 | 5 (3,8 %) |
| CPU, `score`, 40 peticiones inventadas | 120 | 0,0106 | 0,037 | 0,045 | 1 (0,8 %) |
| CPU, `choice` de 11 a 23 opciones, 30 inventadas | 60 | 0,0159 | 0,087 | 0,087 | 0 (0,0 %) |
| Tarjetas (6 ejecuciones), `score` | 120 | 0,0100 a 0,0115 | 0,031 a 0,054 | 0,032 a 0,056 | 1 a 2 |
| Tarjetas (6 ejecuciones), `choice` 11-23 opciones | 60 | 0,0172 a 0,0203 | 0,109 a 0,214 | 0,109 a 0,214 | 1 a 3 |

Limites declarados por el autor: media 0,018; P99 0,08; maximo 0,28; 4 % de decisiones cambiadas. Quedan fuera en 1 de 7 ejecuciones sobre peticiones reales (SYCL en Arc B70, P99 0,083) y en 7 de 7 ejecuciones en `choice` de 11 a 23 opciones (peor caso: media 0,0203, P99 0,214, 5,0 % de decisiones cambiadas con Vulkan en la R9700).

Rendimiento publicado (una peticion a la vez, tokens por segundo): Arc Pro B70 SYCL 47.790; Arc Pro B70 Vulkan 42.276; Radeon R9700 HIP 78.512; Radeon R9700 Vulkan 53.618; RTX 4090 CUDA 70.914; RTX 4090 Vulkan 44.864; CPU, 12 hilos de EPYC 7532 ocupado, 933.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 914 MB; no se publica el pico de memoria en ejecucion, solo el tamano del artefacto.
- GPU recomendadas por el autor: Intel Arc Pro B70 (SYCL, Vulkan), AMD Radeon R9700 (HIP, Vulkan), NVIDIA RTX 4090 (CUDA, Vulkan).
- CPU: funcional, con backend CPU compilado con `make -C kernels/cpu`; 933 tokens/s con 12 hilos en EPYC 7532 bajo carga.
- Cabe en GPU consumer: si, por tamano de pesos (0,9 GB), pero solo se ha verificado en RTX 4090 y tarjetas profesionales/estacion de trabajo; no hay resultados publicados para gamas inferiores.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds serve`), compilado en Rust con backends `cpu`, `sycl`, `hip`, `cuda` y `vulkan`. No es compatible con vLLM, llama.cpp, Ollama ni TGI: el formato `d1q` solo se ejecuta en Glint.
- API: `POST /v1/systemone`.
- Latencia y throughput: publicados en tokens/s para una peticion concurrente; no se reportan latencias en milisegundos ni throughput con batching o concurrencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de la misma categoria; la unica referencia es el modelo base en float32 `convaiinnovations/laya-multilingual`, frente al cual se miden las desviaciones numericas de la tabla anterior.

## Limitaciones y advertencias

- Lectura truncada silenciosa: el modelo solo lee 1.024 tokens por pregunta (incluidas opciones) y corta un estado mas largo sin avisar al cliente, igual que el original.
- `choice` con 11 o mas opciones: el original aplica temperatura baja y el modelo se vuelve sensible al ruido; la card recomienda usar la opcion elegida y no la probabilidad. Las desviaciones en esta tarea excedieron los limites del autor en las 7 ejecuciones evaluadas.
- Sin estado compartido: cada pregunta se procesa por separado; no hay reutilizacion de prefijo ni cache de contexto.
- Calidad absoluta no medida: el autor declara explicitamente que no ha medido la bondad de las respuestas del original, solo la distancia respecto a el.
- Diferencias funcionales respecto al original: no se sirve `act_probability` ni entradas multimedia; en `score`, `gds` devuelve la mediana y el original el valor esperado.
- Dependencia de runtime propietario: el artefacto solo funciona dentro de Glint Decision Server; no es cargable en transformers, vLLM o llama.cpp.
- Datos de evaluacion privados: ni los vectores golden ni las peticiones de calibracion y evaluacion estan incluidos, por lo que la evaluacion no es reproducible por terceros.
- No probado fuera del trafico del autor: la card afirma que no se han probado peticiones ajenas a su distribucion; la seccion de idiomas aparece cortada en la informacion disponible.
- Sin senales de adopcion: 0 descargas y 0 likes en el momento de la consulta; modelo publicado el mismo dia de la ficha.
- Licencia Apache 2.0: permitiria uso comercial del artefacto, pero el uso practico queda limitado por la dependencia del servidor Glint; conviene revisar la licencia del modelo base y del repositorio Glint por separado.
- No se documentan sesgos del modelo base ni tasas de alucinacion; al ser un decision model, el riesgo principal es el cambio de decision (hasta 5,0 % medido en el peor caso) y no la generacion de texto inventado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/laya-multilingual-Glint-d1q
- Modelo base: https://huggingface.co/convaiinnovations/laya-multilingual
- Repositorio Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
