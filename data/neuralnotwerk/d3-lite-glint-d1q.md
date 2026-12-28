# NeuralNotwerk/d3-lite-Glint-d1q

## Resumen

d3-lite-Glint-d1q es una version cuantizada a enteros de 8 bits del modelo vllm-sr/d3-lite, publicada por NeuralNotwerk y orientada a un unico proposito: responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado dentro del Glint Decision Server (gds), un servidor escrito en Rust que ejecuta el modelo sobre matrices enteras en GPU Intel, AMD y NVIDIA, o en CPU. No es un modelo generativo de proposito general, sino un modelo de clasificacion y decision que devuelve respuestas estructuradas.

La publicacion reencodea 150 matrices del modelo de lenguaje (almacenadas como 156 lineales enteras) como codigos de 8 bits mediante GPTQ, usando estadisticas de activacion de 160 peticiones reales de decision (486 preguntas, 329.989 tokens). El archivo de vision se copia sin cuantizar, por lo que las entradas con imagen o video requieren cargarlo aparte. La relevancia principal es su caracter cerrado: solo funciona dentro de Glint, no en transformers, vLLM ni llama.cpp.

El repositorio ocupa 1,7 GB y el peso cuantizado `d3-lite-w8a8.d1q.safetensors` mide 1,5 GB. La licencia es Apache 2.0 y el modelo base es vllm-sr/d3-lite, con revision concreta `6c01fba14e74f63b70e1ef442b0b6d1b934339d5`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion, gated-delta-net y proyecciones feed-forward; torre de vision y proyector asociados |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Int8 peso x int8 activacion (W8A8) en formato `d1q`; vision sin cuantizar (tensores originales) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `d1q.safetensors` (`d3-lite-w8a8.d1q.safetensors`) y safetensors de vision (`d3-lite.vision.safetensors`) |

## Arquitectura y entrenamiento

El modelo base combina bloques de atencion, capas gated-delta-net y proyecciones feed-forward, con una torre de vision mas proyector para entradas con imagen y video. En esta version se cuantizan a enteros de 8 bits las proyecciones de atencion, gated-delta-net y feed-forward de todas las capas. Permanecen en coma flotante la matriz de embeddings, la matriz de codigos de respuesta, las normas, la convolucion, las puertas de decaimiento y escritura de las gated-delta-net, los productos de atencion y toda la parte de vision. La codificacion se resolvio con GPTQ contra estadisticas de activacion de 160 peticiones reales de decision (486 preguntas, 329.989 tokens); no se aplico redondeo de pesos.

El original se ejecuto bajo transformers 5.17.0. No se detalla el volumen total de tokens de preentrenamiento, la composicion del dataset ni si hubo RLHF o DPO; tampoco se documenta el proceso de calibracion de la version original aparte de las peticiones mencionadas. La verificacion reportada compara sumas enteras bit a bit con la simulacion en Python (156 de 156 productos de una peticion dorada en cada backend y tarjeta).

## Capacidades

- Respuesta a preguntas tipadas de decision: `noul`, `choice` (seleccion entre opciones) y `score` (puntuacion de nivel).
- Entrada de texto y, con el archivo de vision opcional, de imagenes y video.
- Devuelve codigos de respuesta calibrados, no texto libre generado.
- No se documenta soporte de tool calling ni function calling.
- No se documentan capacidades multilingues ni idiomas soportados.
- No se documenta modo de razonamiento, etiquetas think ni capacidades de audio.
- Ejecucion restringida al Glint Decision Server (`gds`), que expone la API `POST /v1/systemone`.

## Casos de uso

- Clasificacion de solicitudes en un pipeline de triaje: el modelo responde preguntas `choice` o `noul` sobre un estado para enrutar peticiones por categoria. Es adecuado porque devuelve codigos calibrados y se ejecuta en CPU o GPU entera con baja deriva frente al original (cambio de decision del 0,6% al 2,2% en peticiones reales retenidas).
- Puntuacion de riesgo o prioridad: preguntas `score` sobre un estado permiten asignar un nivel; la comparativa reportada contra el original muestra diferencias medias de 0,0117 a 0,0161 en peticiones sinteticas.
- Moderacion y verificacion visual: con `--vision` cargado, el modelo puede emitir decisiones sobre estados que incluyen imagen o video; las pruebas reportadas con imagenes dan cambios de 0 a 2 sobre 117 respuestas.
- Sistemas de decision de baja latencia en CPU: con 12 hilos de un EPYC 7532 el rendimiento es de 341 tokens por segundo, suficiente para flujos donde priman portabilidad y determinismo sobre capacidad generativa.
- Despliegue en hardware Intel a traves de SYCL o Vulkan: en Arc Pro B70 se reportan 14.644 tokens por segundo en SYCL y 7.522 en Vulkan, util para entornos sin CUDA.
- Despliegue en GPU AMD con HIP o Vulkan: Radeon R9700 alcanza 15.469 (HIP) y 6.367 (Vulkan) tokens por segundo.
- Despliegue en NVIDIA con CUDA o Vulkan: RTX 4090 reporta 23.619 (CUDA) y 8.416 (Vulkan) tokens por segundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). La unica evaluacion publicada es la deriva frente al original en float32:

| Run | Respuestas | Diferencia media | Percentil 99 | Maximo | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint, CPU, muestra retenida | 131 | 0,0087 | 0,046 | 0,075 | 1 (0,8%) |
| Arc Pro B70, SYCL, todas las retenidas | 180 | 0,0123 | 0,056 | 0,056 | 4 (2,2%) |
| Arc Pro B70, Vulkan, todas las retenidas | 180 | 0,0095 | 0,059 | 0,061 | 2 (1,1%) |
| Radeon R9700, HIP, todas las retenidas | 180 | 0,0099 | 0,065 | 0,078 | 1 (0,6%) |
| Radeon R9700, Vulkan, todas las retenidas | 180 | 0,0103 | 0,055 | 0,069 | 1 (0,6%) |
| RTX 4090, CUDA, todas las retenidas | 180 | 0,0110 | 0,049 | 0,055 | 1 (0,6%) |
| RTX 4090, Vulkan, todas las retenidas | 180 | 0,0114 | 0,103 | 0,108 | 3 (1,7%) |
| Simulacion entera exacta, muestra de CPU | 131 | 0,0089 | 0,047 | 0,056 | 1 (0,8%) |
| Tarjetas (6 runs), `score`, 40 sinteticas | 120 | 0,0135-0,0161 | 0,046-0,072 | 0,050-0,113 | 2-6 |
| Tarjetas (6 runs), `choice` de 11-23 opciones, 30 sinteticas | 60 | 0,0117-0,0129 | 0,060-0,092 | 0,060-0,092 | 0-2 |
| Tarjetas (6 runs), 23 peticiones con imagenes | 117 | 0,0090-0,0106 | 0,042-0,067 | 0,044-0,071 | 0-2 |
| Tarjetas (6 runs), 3 peticiones con video | 9 | 0,0012-0,0031 | 0,005-0,011 | 0,005-0,011 | 0-0 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el peso cuantizado ocupa 1,5 GB y el archivo de vision se suma solo si se usan imagenes o video (tamano de vision no indicado).
- GPU probadas y recomendadas: Intel Arc Pro B70 (SYCL, Vulkan), AMD Radeon R9700 (HIP, Vulkan) y NVIDIA RTX 4090 (CUDA, Vulkan).
- Cabe en GPU de consumo: la RTX 4090 esta soportada y probada; no se indican modelos inferiores.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`), compilado con Rust (`cargo build --release`) y kernels de CPU (`make -C kernels/cpu`); los backends de dispositivo se compilan desde `kernels/<nombre>/` (`sycl`, `hip`, `cuda`, `vulkan`). No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento reportado (una peticion a la vez, tokens por segundo): Arc Pro B70 SYCL 14.644; Arc Pro B70 Vulkan 7.522; Radeon R9700 HIP 15.469; Radeon R9700 Vulkan 6.367; RTX 4090 CUDA 23.619; RTX 4090 Vulkan 8.416; CPU con 12 hilos de un EPYC 7532 en carga 341.
- Latencia: no disponible de forma explicita.

## Comparativa con modelos similares

No disponible. La model card no referencia modelos alternativos comparables; el unico punto de comparacion es el modelo base sin cuantizar vllm-sr/d3-lite en float32, frente al cual se reportan las metricas de deriva anteriores.

## Limitaciones y advertencias

- Solo funciona dentro del Glint Decision Server; no es cargable en transformers, vLLM ni llama.cpp.
- El archivo de vision no esta cuantizado: las entradas con imagen o video requieren el archivo adicional `d3-lite.vision.safetensors` y `--vision` en la configuracion.
- La calibracion se realizo unicamente con peticiones de texto; las filas de imagen son una prueba sobre imagenes sinteticas y una fotografia, no una calibracion.
- Se reportan resultados fuera de los limites internos del autor: en 2 de 7 ejecuciones sobre peticiones reales retenidas (SYCL en Arc B70 con media 0,0123 frente al limite 0,012 y 4 de 180 decisiones cambiadas, 2,2% frente al 2%; Vulkan en RTX 4090 con percentil 99 de 0,103 frente a 0,07).
- En 6 de 6 ejecuciones con 40 peticiones sinteticas `score` se supera el limite: peor media 0,0161, peor percentil 99 0,072 y hasta 6 de 120 decisiones cambiadas (5,0%, Vulkan en RTX 4090).
- En 5 de 6 ejecuciones con 30 peticiones sinteticas `choice` de 11 a 23 opciones se supera el limite: peor media 0,0129, peor percentil 99 0,092 y hasta 2 de 60 decisiones cambiadas (3,3%).
- Diferencias en el ultimo bit de coma flotante alteran los codigos de activacion: dos ejecuciones correctas (backend CPU y simulacion) difieren con media 0,0094 y maximo 0,090 sobre 131 respuestas.
- No se evalua la calidad de las respuestas del modelo original, solo la distancia respecto a el; no hay garantia de acierto en la decision, unicamente de proximidad al modelo base.
- Idiomas soportados no disponibles; el comportamiento multilingue no esta documentado.
- Licencia Apache 2.0, sin restricciones adicionales indicadas, pero la utilidad practica queda ligada a la infraestructura Glint.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/d3-lite-Glint-d1q
- Modelo base: https://huggingface.co/vllm-sr/d3-lite
- Repositorio Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Revision del modelo base citada: `vllm-sr/d3-lite@6c01fba14e74f63b70e1ef442b0b6d1b934339d5`
- Archivos del repositorio: `d3-lite-w8a8.d1q.safetensors`, `d3-lite.vision.safetensors`, `RECIPE.md`, carpeta `release/`
