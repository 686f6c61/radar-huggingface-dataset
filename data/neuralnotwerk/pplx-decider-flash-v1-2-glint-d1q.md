# NeuralNotwerk/pplx-decider-flash-v1.2-Glint-d1q

## Resumen

`pplx-decider-flash-v1.2-Glint-d1q` es una version cuantizada a 8 bits del modelo de decision `perplexity-ai/pplx-decider-flash-v1.2` de Perplexity AI, publicada por el usuario NeuralNotwerk. No es un modelo de proposito general: es un modelo de clasificacion y decision disenado para responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado, y esta empaquetado en el formato propietario `d1q` del Glint Decision Server (`gds`), un servidor escrito en Rust que ejecuta el modelo sobre matrices enteras en GPUs Intel, AMD, NVIDIA o en CPU.

La relevancia practica de esta ficha radica en que documenta un caso de cuantizacion post-entrenamiento agresiva (W8A8) con GPTQ sobre un modelo de decision, con una evaluacion de deriva numerica frente al original en float32 medida en varias tarjetas y backends. El repo ocupa 6,8 GB e incluye el fichero de pesos cuantizado (6,1 GB), el tower de vision sin cuantizar y los ficheros de release del modelo original.

Conviene subrayar que el modelo solo funciona dentro de Glint: no es un checkpoint de `transformers` ni se carga con vLLM, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; la model card menciona proyecciones de atencion, gated-delta-net y feed-forward, lo que apunta a una arquitectura hibrida con capas de atencion y capas de estado (gated delta net) |
| Parametros totales | No disponible (el repo pesa 6,8 GB; el fichero cuantizado 6,1 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A8 (pesos de 8 bits y activaciones de 8 bits) en formato `d1q`; GPTQ por codigo de peso; el tower de vision no se cuantiza |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `d1q.safetensors` (formato propietario de Glint Decision Server) y `vision.safetensors` en precision original |

## Arquitectura y entrenamiento

La model card describe que se cuantizan a enteros las proyecciones de atencion, gated-delta-net y feed-forward de todas las capas, mientras que permanecen en coma flotante el embedding, la matriz de codigos de respuesta, las normalizaciones, la convolucion, las puertas de decaimiento y escritura del gated delta net, los productos de atencion y toda la parte de vision. En total, 200 matrices del modelo de lenguaje, almacenadas como 208 lineales enteras, se recodifican a codigos enteros de 8 bits.

Cada codigo se resolvio con GPTQ usando estadisticas de activacion de 245 peticiones de decision reales (705 preguntas, 321.170 tokens). La card afirma explicitamente que ningun peso se redondeo. El modelo base se tomo de la revision `perplexity-ai/pplx-decider-flash-v1.2@281b36bf3a1107754a1c9ad5ae30851ac83579c3`, ejecutada bajo `transformers` 5.17.0 y `torch` 2.11.0 (no la 2.14.0 que fija el original). No se indica en la informacion disponible el numero de tokens de preentrenamiento del modelo base, su composicion de dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificacion y decision tipada mediante tres tipos de pregunta: `noul` (respuesta si/no con probabilidad), `choice` (seleccion entre opciones) y `score` (puntuacion de niveles).
- Respuesta sobre un estado o contexto aportado en la peticion, no generacion libre de texto.
- Soporte de imagenes: el tower de vision y su proyector se incluyen sin cuantizar; requiere arrancar `gds` con `--vision`, y sin esa bandera las peticiones con imagenes se rechazan.
- Inferencia sobre matrices enteras en GPU Intel (SYCL), AMD (HIP), NVIDIA (CUDA) y Vulkan, ademas de backend CPU.
- API HTTP: `POST /v1/systemone`.
- No se documenta soporte de tool calling, agentes, razonamiento multi-paso, modo thinking ni audio.

## Casos de uso

- Enrutado y moderacion con umbral calibrado: el tipo `noul` devuelve una probabilidad que permite aplicar un umbral 0,5; la evaluacion del autor mide precisamente cuantas decisiones cruzan ese umbral respecto al modelo en float32 (entre 0 y 2 de 236 respuestas en las tarjetas), lo que lo hace apto para gates de decision con control de deriva.
- Seleccion entre opciones en pipelines de clasificacion: el tipo `choice` sirve para escoger entre 11 y 23 opciones; la card advierte de que en ese rango se observo la mayor deriva (hasta 0,177 en el peor caso), por lo que conviene usarlo con opciones menos numerosas o validando el margen.
- Puntuacion de estados con imagenes: con `--vision` activo se pueden enviar peticiones con fotografias; en las 23 peticiones con imagenes evaluadas (117 respuestas) no se cambio ninguna decision en 6 ejecuciones, con diferencia media de 0,0046 a 0,0055.
- Despliegue en hardware heterogeneo sin GPU NVIDIA: los backends SYCL, HIP y Vulkan permiten ejecutar el mismo fichero en Arc Pro B70 y Radeon R9700 con 2.516 a 6.602 tokens por segundo, util en entornos donde CUDA no esta disponible.
- Servicio de baja latencia en CPU: con 12 hilos de un EPYC 7532 se midieron 59 tokens por segundo, suficiente para decisiones por lotes o entornos de desarrollo sin acelerador.
- Auditoria de cuantizacion en produccion: el propio `RECIPE.md` y las tablas de deriva permiten reproducir la conversion GPTQ y comparar el comportamiento del build entero frente al original en float32 antes de sustituirlo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). La model card solo publica medidas de deriva frente al modelo original en float32 y de velocidad.

Deriva frente al original (236 respuestas reales retenidas, 79 peticiones, 219.863 tokens):

| Ejecucion | Respuestas | Diferencia media | Percentil 99 | Maxima | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint, CPU (muestra) | 60 | 0,0073 | 0,054 | 0,054 | 0 (0,0 %) |
| Arc Pro B70, SYCL | 236 | 0,0085 | 0,067 | 0,074 | 2 (0,8 %) |
| Arc Pro B70, Vulkan | 236 | 0,0079 | 0,044 | 0,061 | 2 (0,8 %) |
| Radeon R9700, HIP | 236 | 0,0070 | 0,037 | 0,051 | 0 (0,0 %) |
| Radeon R9700, Vulkan | 236 | 0,0077 | 0,046 | 0,059 | 1 (0,4 %) |
| RTX 4090, CUDA | 236 | 0,0080 | 0,051 | 0,074 | 1 (0,4 %) |
| RTX 4090, Vulkan | 236 | 0,0079 | 0,045 | 0,072 | 0 (0,0 %) |
| Simulacion entera exacta (muestra) | 60 | 0,0090 | 0,062 | 0,062 | 3 (5,0 %) |

Velocidad en tarjetas, una peticion a la vez (tokens por segundo):

| Plataforma | Backend | Tokens/s |
|---|---|---|
| RTX 4090 | CUDA | 8.266 |
| Radeon R9700 | HIP | 6.602 |
| Arc Pro B70 | SYCL | 3.804 |
| RTX 4090 | Vulkan | 2.790 |
| Radeon R9700 | Vulkan | 2.636 |
| Arc Pro B70 | Vulkan | 2.516 |
| CPU, 12 hilos EPYC 7532 | CPU | 59 |

## Requisitos de hardware

- VRAM estimada: el fichero de pesos W8A8 ocupa 6,1 GB y el de vision se suma aparte; el repo completo son 6,8 GB. No se publica el pico de memoria durante la inferencia.
- GPU probadas por el autor: RTX 4090 (CUDA y Vulkan), Radeon R9700 (HIP y Vulkan) y Arc Pro B70 (SYCL y Vulkan). No hay datos para A100 ni H100.
- Cabe en GPU de consumo: si, la RTX 4090 es una de las tarjetas validadas y la mas rapida del conjunto con 8.266 tokens/s.
- Despliegue: exclusivamente mediante Glint Decision Server (`gds`), compilado con `cargo build --release` y `make -C kernels/cpu`; los backends de dispositivo se construyen desde `kernels/<nombre>/`. No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 59 tokens/s en CPU de 12 hilos y entre 2.516 y 8.266 tokens/s en GPU, siempre con una peticion a la vez.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la unica alternativa documentada es el modelo sin cuantizar `perplexity-ai/pplx-decider-flash-v1.2` en float32, frente al cual este build presenta una diferencia media de 0,0070 a 0,0085 y entre 0 y 2 decisiones cambiadas de 236 en las tarjetas.

## Limitaciones y advertencias

- Solo se ejecuta en Glint Decision Server; no es un checkpoint portable a otros runtimes.
- La calibracion GPTQ se hizo solo con peticiones de texto; las filas de imagen son una comprobacion posterior con imagenes sinteticas y una fotografia real, no parte del conjunto de calibracion.
- El autor declara que no midio la calidad de las respuestas del modelo original, solo la distancia de este fichero respecto a el.
- Se incumplen los limites propios del autor en 2 de 6 ejecuciones con 40 peticiones `score` inventadas: 3 de 120 decisiones cambiadas (2,5 % frente al limite del 2 %) en Vulkan sobre Arc B70 y en HIP sobre R9700.
- La mayor deriva aparece en `choice` con 11 a 23 opciones: hasta 0,177 de diferencia maxima y 2 de 60 respuestas cambiadas (3,3 %) en el peor caso, con HIP sobre R9700.
- Diferencias de ultimo bit en coma flotante alteran los codigos de activacion: dos ejecuciones correctas del mismo fichero (CPU y simulacion) difieren en media 0,0079 y hasta 0,058 en 60 respuestas.
- Muestras insuficientes para juzgar contra los limites: la muestra de CPU de las peticiones retenidas (60 respuestas) y las 30 peticiones `choice` inventadas (60 respuestas).
- Sin `--vision` en el arranque, cualquier peticion con imagenes se rechaza.
- No hay informacion sobre sesgos, idiomas soportados, riesgo de alucinacion ni contexto maximo; al tratarse de un modelo de decision tipada, el riesgo de generacion libre es bajo, pero la deriva de umbrales debe validarse en el dominio propio.
- Licencia Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/pplx-decider-flash-v1.2-Glint-d1q
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.2
- Repositorio del servidor: https://github.com/NeuralNotwerk/Glint-Decision-Server
