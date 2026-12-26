# sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE

## Resumen

Muse-Glimmer-1.5-30B es un modelo multimodal image-text-to-text de 30.000 millones de parametros desarrollado por meta-models. Sobre ese checkpoint base, el usuario sparkarena ha publicado una exportacion especifica de despliegue orientada a hardware NVIDIA GB10 (DGX Spark), cuantizada en NVFP4 e integrada con el motor de inferencia Flare 0.7.8 de NVIDIA (repositorio hyperflare-inference). La ficha describe, por tanto, un nucleo de servicio ("core") que acepta texto e imagenes y genera texto, con decodificacion especulativa DFlash2 y una ventana de contexto configurada de 1.048.576 tokens por peticion, incluyendo tokens de texto, visuales y de salida.

El principal valor de esta exportacion es operativo: permite servir el modelo en una sola DGX Spark (TP1, hasta 4 peticiones activas) o en dos DGX Spark conectadas por RoCE (TP2, hasta 64 peticiones activas compartiendo cache KV), con un limite de cache KV compartida de 4.194.304 tokens por despliegue en las mediciones publicadas. La cuantizacion NVFP4 y el uso de DFlash2 con 15 tokens de borrador reducen la huella de memoria y aceleran la generacion, lo que hace viable un modelo de 30B con vision y contexto de 1M en GPUs de escritorio de gama GB10 en lugar de en clusters tradicionales.

Es relevante ahora porque combina tres tendencias: cuantizacion de muy baja precision (NVFP4) con calidad preservada, decodificacion especulativa para latencia, y hardware compacto tipo GB10 con interconexion RoCE para escalar de uno a dos nodos. La licencia Apache 2.0 y el formato safetensors lo hacen directo de integrar en pipelines propios mediante una API compatible con OpenAI en el puerto 8000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo de tipo transformer multimodal para image-text-to-text; familia Muse-Glimmer 1.5) |
| Parametros totales | 30B (por el nombre del checkpoint base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens por peticion (limite configurado de tokens de texto, visuales y salida) |
| Tipos de cuantizacion | NVFP4 (cuantizacion de 4 bits con formato numerico FP4 usada en el checkpoint); no se listan otras variantes |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (archivo model.safetensors, revision gb10); repo de 45,2 GB |

Datos adicionales del despliegue: decodificacion especulativa DFlash2 con 15 tokens de borrador; prefill chunk de 8.192 tokens; 4 slots de imagen; motor Flare 0.7.8 para Linux ARM64; API local en 127.0.0.1:8000.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (no se indica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, dimensiones de atencion o cabezas). Lo que si se explicita es el pipeline multimodal image-text-to-text: el modelo recibe texto e imagenes y emite texto, y el servidor reserva slots de imagen (4 por despliegue) y cuenta los tokens visuales dentro del limite total de 1.048.576 tokens por peticion.

En el plano del despliegue, la exportacion integra dos innovaciones tecnicas: por un lado, pesos en NVFP4 (formato de 4 bits pensado para kernels tensor de NVIDIA, con escalas que preservan precision), lo que reduce el espacio necesario frente a FP16/BF16; por otro lado, decodificacion especulativa DFlash2 con 15 tokens de borrador, que acelera la generacion al validar en paralelo propuestas de un modelo asistente. El checkpoint asistente referenciado es Muse-Glimmer-1.5-30B-NVFP4-assistant. No se informa de datos de entrenamiento, numero de tokens, composicion del corpus ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en formato chat, servido mediante una API compatible con `/v1/chat/completions` en el puerto 8000.
- Comprension de imagenes (image-text-to-text): acepta entradas visuales junto a texto y produce respuestas de texto; el despliegue reserva 4 slots de imagen.
- Contexto muy largo: hasta 1.048.576 tokens por peticion, incluyendo texto, tokens visuales y salida, lo que habilita documentos extensos, repositorios o colecciones de imagenes grandes en una sola conversacion.
- Decodificacion especulativa integrada (DFlash2, 15 tokens de borrador) para reducir latencia en generacion autoregresiva.
- Cache de prefijos en disco (limite de 4 GiB) y cache KV compartida entre peticiones activas, lo que mejora el rendimiento en cargas con prefijos repetidos.
- Escalado de tensor parallel: TP1 en un Spark y TP2 en dos Sparks conectadas por RoCE (puerto TCP 29800).
- Soporte multi-peticion concurrente: 4 peticiones activas en TP1 y 64 en TP2.
- Soporte de tool calling, function calling, comportamiento de agente y modo de razonamiento extendido (etiquetas think): no se documenta en la informacion proporcionada.
- Cobertura multilingue: no se documenta.

## Casos de uso

- Atencion al cliente con imagenes: el modelo puede gestionar conversaciones multi-turno donde el usuario adjunta capturas o fotos de producto y pregunta por incidencias. Los 1.048.576 tokens de contexto permiten mantener el historial completo de la sesion sin truncar, y los 4 slots de imagen del despliegue acotan la concurrencia visual.
- Analisis de documentos largos con figuras: con la ventana de 1M tokens, un equipo puede cargar un informe extenso o una memoria tecnica con graficos y pedir resumenes, extraccion de datos o preguntas cruzadas sobre texto e imagenes en una sola peticion, sin trocear en chunks.
- Asistente de codigo sobre repositorios completos: el contexto de 1M tokens permite inyectar archivos de un repositorio mediano junto con la pregunta. En las mediciones de Speed-Bench Coding el despliegue alcanza 56,83 tok/s (TP1) y 100,80 tok/s (TP2) con parada natural, y 76,50 frente a 147,15 tok/s con 8.192 tokens fijos.
- Despliegue en estaciones de trabajo con DGX Spark: para equipos que ya disponen de una o dos GB10, esta exportacion ofrece un servidor listo de una orden (`flare run`) sin necesidad de montar un cluster de GPU de centro de datos, con 4 o 64 peticiones activas segun el numero de nodos.
- Automatizacion de flujos de trabajo de agentes (replay AA AgentPerf): las mediciones de AA AgentPerf replay muestran 679,93 s de tiempo de inferencia en TP1 y 414,37 s en TP2, un dato util para dimensionar tareas de agente largas y decidir si se necesita un segundo Spark.
- Procesamiento por lotes con prefijo comun: la cache de prefijos en disco (4 GiB) y la cache KV compartida de 4.194.304 tokens permiten servir lotes de peticiones que comparten instrucciones de sistema o documentacion de referencia, reduciendo el coste de prefill repetido (1.516,26 tok/s en TP1 y 2.027,62 tok/s en TP2).
- Evaluacion de modelos cuantizados en NVFP4 frente a FP16/BF16: investigadores pueden usar esta exportacion como referencia reproducible de calidad y rendimiento de la cuantizacion NVFP4 con decodificacion especulativa DFlash2 sobre un modelo de 30B multimodal.

## Benchmarks y rendimiento

Mediciones locales sobre NVIDIA GB10 con Flare 0.7.8 y DFlash2, con limites de memoria de 96 GiB en TP1 y 64 GiB por Spark en TP2, y cache KV compartida de 4.194.304 tokens por despliegue. C=1 indica una peticion a la vez. Menos tiempo y mas tokens por segundo son mejores.

| Benchmark | Metrica | TP1 (un Spark) | TP2 (dos Sparks) |
|---|---|---:|---:|
| AA AgentPerf replay | Tiempo de inferencia (s) | 679,93 | 414,37 |
| Speed-Bench Coding, C=1 | Parada natural (tok/s) | 56,83 | 100,80 |
| Speed-Bench Coding, C=1 | 8.192 tokens de salida fijos (tok/s) | 76,50 | 147,15 |
| Spark Arena, C=1 | Procesamiento de prompt (tok/s) | 1.516,26 | 2.027,62 |
| Spark Arena, C=1 | Tiempo hasta el primer token (ms) | 1.645,54 | 1.165,89 |
| Spark Arena, C=1 | TG128 a profundidades de 4K a 100K (tok/s) | 39,16 | 71,88 |

Bajo carga en TP2: 64 peticiones simultaneas de texto completaron 256 tokens de salida cada una; los 64 slots estuvieron activos a la vez durante 41,95 s; el rendimiento agregado fue de 285,78 tok/s en toda la ejecucion.

Comparado con el nucleo TP2 anterior de cuatro peticiones, la generacion fija en coding subio de 144,09 a 147,15 tok/s y la media de TG128 en profundidades no nulas paso de 63,24 a 71,88 tok/s; el rendimiento medio de prompt bajo un 5,5 % y el tiempo hasta el primer token aumento un 2,2 %. Los resultados varian entre ejecuciones.

Spark Arena v2 por profundidad de contexto (ejecuciones locales no clasificadas con SparkRun 0.4.4 y llama-benchy 0.4.0, cache de prefijos, 2.048 tokens de prompt y hasta 128 tokens generados; media de tres ejecuciones C=1):

| Profundidad (tokens) | Prompt TP1 (tok/s) | Prompt TP2 (tok/s) | TG128 TP1 (tok/s) | TG128 TP2 (tok/s) | Primer token TP1 (ms) | Primer token TP2 (ms) |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 2.190,50 | 2.645,24 | 183,14 | 238,26 | 1.040,89 | 833,64 |
| 4.096 | 772,75 | 982,31 | 37,41 | 80,30 | 2.742,15 | 2.145,99 |
| 8.192 | 1.475,57 | 2.271,90 | 38,25 | 71,67 | 1.890,06 | 958,53 |
| 16.384 | 1.910,66 | 2.180,83 | 48,62 | 79,05 | 1.165,16 | 997,21 |
| 32.768 | 1.652,11 | 2.344,58 | 36,77 | 72,25 | 1.337,48 | 930,36 |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las mediciones anteriores son de rendimiento de inferencia, no de calidad.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 45,2 GB en NVFP4; las mediciones utilizan un limite de memoria de 96 GiB en TP1 y de 64 GiB por Spark en TP2, con cache KV compartida de 4.194.304 tokens. El tamano exacto de la cache KV por token no se indica.
- GPU objetivo: NVIDIA GB10 (DGX Spark). No se documentan pruebas en otras GPUs.
- Configuracion de uno o dos nodos: 1 Spark (TP1, 4 peticiones activas) o 2 Sparks conectadas por RoCE con el puerto TCP 29800 abierto (TP2, 64 peticiones activas).
- Opciones de despliegue: motor Flare 0.7.8 para Linux ARM64 (`flare run`), con API local en 127.0.0.1:8000. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token de 1.165,89 ms (TP2) frente a 1.645,54 ms (TP1) en C=1; entre 37,41 y 48,62 tok/s en TG128 para TP1 y entre 71,67 y 80,30 tok/s para TP2 en profundidades entre 4K y 32K; pico de 183,14 tok/s (TP1) y 238,26 tok/s (TP2) a profundidad 0.
- Concurrencia: 64 peticiones simultaneas en TP2 con 285,78 tok/s agregados;
  los 64 slots coincidieron activos durante 41,95 s.
- Cache de prefijos en disco: limite configurable a 4 GiB; SparkRun es opcional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue objetivo | Rendimiento publicado |
|---|---:|---:|---|---|---|
| Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE (este) | 30B | 1.048.576 | Apache 2.0 | GB10, Flare 0.7.8, 1-2 Sparks | 56,83-147,15 tok/s en coding; 71,88 tok/s TG128 en TP2 |
| Muse-Glimmer-1.5-30B-NVFP4 (checkpoint base) | 30B | no disponible | Apache 2.0 | no disponible | no disponible |
| Muse-Glimmer-1.5-30B-NVFP4-assistant | no disponible | no disponible | no disponible | asistente para decodificacion especulativa DFlash2 | no disponible |
| Nucleo TP2 anterior de cuatro peticiones | no disponible | no disponible | no disponible | GB10, Flare | 144,09 tok/s en coding fijo; TG128 medio de 63,24 tok/s |

La informacion disponible no incluye comparaciones frente a modelos de terceros de la misma categoria y tamano; no se dispone de datos para una comparativa externa.

## Limitaciones y advertencias

- La cuantizacion NVFP4 de 4 bits puede introducir degradacion frente a FP16/BF16; no se publican evaluaciones de calidad que permitan cuantificar la diferencia.
- La ventana de contexto de 1.048.576 tokens es un limite configurado del servidor; el rendimiento cae con la profundidad: TG128 pasa de 183,14 tok/s a profundidad 0 a 37,41 tok/s a 4.096 tokens en TP1.
- El limite de 1.048.576 tokens incluye texto, tokens visuales y salida, por lo que las imagenes consumen parte del presupuesto de contexto.
- Solo se documentan 4 slots de imagen por despliegue, tanto en TP1 como en TP2.
- No se informa de idiomas soportados ni de comportamientos de sesgo; la ficha no puede garantizar cobertura multilingue.
- Riesgo de alucinacion inherente a modelos generativos: no hay datos especificos de este checkpoint.
- El despliegue esta vinculado al motor Flare 0.7.8 (Linux ARM64) y a hardware GB10; no hay instrucciones para otros entornos como vLLM o llama.cpp, y el uso de TP2 exige conexion RoCE por el puerto 29800.
- La primera ejecucion exige verificar el publicador (publisher.json) y aceptar la licencia; SparkRun es opcional pero las mediciones se hicieron con el.
- El resultado de los comandos de lanzamiento con dimensionado automatico puede diferir de los benchmarks, que usaron limites de memoria explicitos.
- El repositorio no tiene descargas registradas (0 descargas y 3 likes en el momento de la consulta), por lo que el soporte de la comunidad es incipiente.
- No se detalla soporte de tool calling o agentes; conviene validarlo antes de usarlo en produccion para ese fin.

## Enlaces

- Hugging Face: https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE
- Checkpoint base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4/tree/10be8b0abc62ea899ac715f7d9ad29517b203604
- Modelo asistente DFlash2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant/tree/29586efd3008f8df8f0c6fd573ec283e3cd85e43
- Motor Flare 0.7.8 (Linux ARM64): https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.8
- Guia rapida (envio de imagen): https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/blob/main/QUICKSTART.md#send-an-image
- Publicador (publisher.json): https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/resolve/main/publisher.json
- Despliegue TP1: https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/tree/gb10/deployments/gb10-tp1
- Despliegue TP2: https://huggingface.co/sparkarena/Muse-Glimmer-1.5-30B-NVFP4-DFlash2-Vision-1M-FLARE/tree/gb10/deployments/gb10-tp2-cluster
