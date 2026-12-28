# NeuralNotwerk/d3-edge-Glint-d1q

## Resumen

d3-edge-Glint-d1q es una conversion cuantizada en enteros de 8 bits del modelo vllm-sr/d3-edge, realizada por NeuralNotwerk para el Glint Decision Server (gds), un servidor especializado en responder preguntas tipadas (`noul`, `choice`, `score`) sobre un estado. El modelo ha sido re-encodado al formato propietario `d1q` y solo se ejecuta dentro de Glint, no en transformers ni en runtimes habituales de inferencia.

El proceso de cuantizacion afecta a 78 matrices del modelo de lenguaje, almacenadas como 84 capas lineales enteras (w8a8: pesos y activaciones de 8 bits), mientras que el tower de vision y su proyector se mantienen en el original sin cuantizar. Segun la model card, todos los codigos se resolvieron con GPTQ sobre estadisticas de activacion de 160 peticiones reales de decision, sin redondeo directo de pesos.

Su relevancia practica radica en el despliegue en hardware de matrices enteras de Intel, AMD y NVIDIA (o CPU), con throughput de decenas de miles de tokens por segundo en GPU y de centenares en CPU. Es un modelo de nicho, orientado a pipelines de decision clasificatoria y no a generacion de texto general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas gated-delta-net y tower de vision con proyector; matriz de codigos de respuesta |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | w8a8 int8 (pesos enteros 8 bits x activaciones enteras 8 bits) en formato d1q; vision sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | d1q safetensors (`d3-edge-w8a8.d1q.safetensors`, 1.3 GB) y safetensors para vision (`d3-edge.vision.safetensors`) |

## Arquitectura y entrenamiento

El modelo base vllm-sr/d3-edge (revision `bee5e872f75b9c5d1405767bf244a6948b95c0af`) combina aten cion con capas gated-delta-net (delta nets con compuertas de decaimiento, escritura y convolucion) y una torre de vision con proyector. En esta build d1q, las proyecciones de atencion, gated-delta-net y feed-forward de todas las capas se almacenan como enteros de 8 bits; permanecen en coma flotante los embeddings, la matriz de codigos de respuesta, las normas, la convolucion, las compuertas de decaimiento y escritura de las gated delta nets, los productos de atencion y todo el bloque de vision.

La cuantizacion se realizo con GPTQ usando estadisticas de activacion extraidas de 160 peticiones reales de decision (486 preguntas, 329.989 tokens). Cada codigo entero se resolvio por optimizacion, no por redondeo. El modelo original se ejecuto bajo transformers 5.17.0, la version que fija el autor. La model card no detalla el numero total de parametros, la composicion del dataset de pretraining, ni si el modelo base uso RLHF o DPO.

## Capacidades

- Respuesta a tres tipos de pregunta: `noul` (verdadero/falso), `choice` (eleccion entre 11 y 23 opciones) y `score` (puntuacion de nivel).
- Clasificacion de texto en un esquema tipado, orientada a sistemas de decision.
- Procesamiento de peticiones con imagen y video mediante la torre de vision (no cuantizada).
- Ejecucion en hardware de matrices enteras: SYCL, HIP, CUDA, Vulkan y CPU.
- API expuesta via `POST /v1/systemone` del Glint Decision Server.
- No se menciona soporte de generacion de texto libre, tool calling ni agentes multi-step.

## Casos de uso

- Enrutamiento de conversaciones en atencion al cliente: el modelo responde preguntas `choice` para clasificar la intencion del usuario entre un conjunto cerrado de opciones (11 a 23 segun los datos de calibracion), integrándose como filtro de decision en el backend de Glint.
- Moderacion de contenido como clasificador booleano: las preguntas `noul` permiten obtener una decision sobre si un texto cumple o no una politica, con la ventaja de ejecutarse en GPU consumer o CPU con baja latencia.
- Puntuacion de calidad o riesgo: las preguntas `score` devuelven un nivel numerico util para ordenar o priorizar elementos en pipelines de revision.
- Analisis de imagenes y video: con la torre de vision sin cuantizar, puede clasificar contenido audiovisual (3 peticiones con video y 23 con imagenes fueron verificadas en calibracion) para tareas de deteccion de incidencias o etiquetado.
- Servicio de decision de baja latencia en produccion: el throughput de 53.574 tokens/s en RTX 4090 CUDA permite atender multiples solicitudes de clasificacion en tiempo real.
- Ejecucion en infraestructura sin GPU dedicada: la tasa de 670 tokens/s en CPU (12 hilos de EPYC 7532) permite desplegar clasificadores decision en entornos edge o servidores sin acelerador.
- Evaluacion de politicas en entornos de investigacion: al tener licencia apache-2.0 y un formato reproducible con receta (`RECIPE.md`), se puede auditar el efecto de la cuantizacion sobre decisiones reales.

## Benchmarks y rendimiento

La model card reporta fidelidad respecto al modelo original en float32 sobre 60 peticiones reales retenidas (180 respuestas: 145 `noul`, 35 `choice`; 219.654 tokens) y sobre peticiones inventadas.

| Run | Respuestas | Diferencia media | Percentil 99 | Mayor | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint CPU (muestra de retenidas) | 131 | 0.0111 | 0.058 | 0.078 | 1 (0.8%) |
| Arc Pro B70, SYCL | 180 | 0.0106 | 0.048 | 0.056 | 2 (1.1%) |
| Arc Pro B70, Vulkan | 180 | 0.0092 | 0.047 | 0.049 | 2 (1.1%) |
| Radeon R9700, HIP | 180 | 0.0103 | 0.053 | 0.054 | 1 (0.6%) |
| Radeon R9700, Vulkan | 180 | 0.0110 | 0.091 | 0.105 | 2 (1.1%) |
| RTX 4090, CUDA | 180 | 0.0096 | 0.049 | 0.050 | 1 (0.6%) |
| RTX 4090, Vulkan | 180 | 0.0110 | 0.058 | 0.062 | 2 (1.1%) |
| Simulacion entera exacta (muestra CPU) | 131 | 0.0104 | 0.058 | 0.064 | 1 (0.8%) |
| `score`, 40 inventadas (6 runs) | 120 | 0.0161 a 0.0187 | 0.050 a 0.069 | 0.057 a 0.088 | 1 a 9 |
| `choice` 11-23 opciones, 30 inventadas (6 runs) | 60 | 0.0138 a 0.0177 | 0.054 a 0.122 | 0.054 a 0.122 | 1 a 2 |
| 23 peticiones con imagenes (6 runs) | 117 | 0.0094 a 0.0120 | 0.047 a 0.058 | 0.056 a 0.076 | 2 a 4 |
| 3 peticiones con video (6 runs) | 9 | 0.0011 a 0.0019 | 0.004 a 0.009 | 0.004 a 0.009 | 0 (0%) |

El autor senala que el modelo se sale de sus propios limites en 2 de 7 runs sobre peticiones reales retenidas (Vulkan en R9700: percentil 99 de 0.091 frente al limite de 0.07; CPU: media de 0.0111 frente al limite de 0.010), en 6 de 6 runs sobre `score` inventado (hasta 9 de 120 decisiones cambiadas, 7.5%), en 6 de 6 runs sobre `choice` inventado (percentil 99 hasta 0.122) y en 3 de 6 runs con imagenes. No se han publicado resultados de benchmarks de tareas estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 1.5 GB. El fichero de pesos `d3-edge-w8a8.d1q.safetensors` ocupa 1.3 GB; el bloque de vision se almacena aparte y es necesario solo con imagenes o video.
- GPU verificadas en la model card: Intel Arc Pro B70 (SYCL, Vulkan), AMD Radeon R9700 (HIP, Vulkan) y NVIDIA RTX 4090 (CUDA, Vulkan).
- Rendimiento medido en GPU (tokens/s, peticion a peticion): RTX 4090 CUDA 53.574; Radeon R9700 HIP 36.609; Arc Pro B70 SYCL 24.138; RTX 4090 Vulkan 19.969; Arc Pro B70 Vulkan 18.304; Radeon R9700 Vulkan 16.271.
- Rendimiento en CPU: 670 tokens/s con 12 hilos de un EPYC 7532 en carga.
- Despliegue: exclusivamente mediante Glint Decision Server (`gds`), compilado en Rust con backends de dispositivo en `kernels/<name>/` (sycl, hip, cuda, vulkan) y backend CPU en `kernels/cpu`. No soporta vLLM, llama.cpp, Ollama ni TGI.
- El modelo cabe en GPUs consumer como la RTX 4090 (referencia confirmada en la model card); no se especifica el minimo de VRAM para tarjetas de menor capacidad.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a ellos.

## Limitaciones y advertencias

- Restriccion de ejecucion: el modelo solo funciona en Glint Decision Server; no cargara en transformers, vLLM ni otros runtimes al emplear el formato propietario `d1q`.
- Desviacion frente al original: en 2 de 7 runs sobre peticiones reales retenidas se superan los limites fijados por el autor, y en los conjuntos inventados de `score` y `choice` se sale de limite en 6 de 6 runs, con hasta un 7.5% de decisiones cambiadas en el peor caso.
- Calibracion solo con texto: la cuantizacion se realizo con peticiones de texto y las pruebas con imagenes o video son un control posterior, no parte de la calibracion; el autor no ha medido la calidad absoluta del original, solo su distancia respecto a este.
- Inestabilidad entre backends: dos ejecuciones correctas (CPU y simulacion) difieren entre si una media de 0.0107, porque diferencias de ultimo bit en coma flotante alteran los codigos de activacion; el comportamiento puede variar por backend y tarjeta.
- Idiomas no especificados; la model card no detalla cobertura linguistica.
- Licencia apache-2.0 permisiva para uso comercial, pero la utilidad del modelo dependera de que el integrador acepte ejecutar Glint como servidor de decision.
- Repositorio sin descargas ni valoraciones en el momento de la consulta, lo que limita evidencia externa de su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/d3-edge-Glint-d1q
- Modelo base: https://huggingface.co/vllm-sr/d3-edge
- Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
