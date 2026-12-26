# NeuralNotwerk/Decider-4B-Glint-d1q

## Resumen

Decider-4B-Glint-d1q es una compilacion cuantizada en enteros de 8 bits de roudone/Decider-4B, un modelo de decision de 4.000 millones de parametros pensado para responder preguntas tipadas sobre un estado (`noul`, `choice`, `score`) en lugar de generar texto libre. La conversion la firma NeuralNotwerk y produce un fichero en el formato propietario `d1q` del Glint Decision Server (`gds`), un servidor pequeno escrito en Rust con kernels de CPU, CUDA, HIP, SYCL y Vulkan.

El artefacto publicado ocupa 4,9 GB y contiene 208 matrices del tronco re-codificadas como codigos enteros de 8 bits, con activaciones tambien de 8 bits (esquema w8a8e) y ecualizacion por canal. Capas como embeddings, normalizaciones, convolucion del gated-delta-net, gates, recurrencia, productos de atencion y la cabeza de punteros permanecen en coma flotante. El modelo solo puede ejecutarse dentro de Glint: no es un checkpoint generico de transformers.

Su relevancia practica es acotada pero concreta: ofrece inferencia determinista en hardware entero de Intel, AMD y NVIDIA con un coste de precision medido y documentado frente al modelo float32 original. El autor es explicito sobre el error introducido (unos 0,013 de diferencia media, con un 2-3 % de decisiones modificadas en umbral 0,5), lo que lo convierte en una referencia transparente para quien necesite evaluar decisiones con umbrales antes de desplegar sistemas de clasificacion binaria o multinivel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con gated-delta-net (SSM lineal) y atencion, tronco de 32 capas; pesos cuantizados en formato `d1q` del Glint Decision Server |
| Parametros totales | 4B (heredados de roudone/Decider-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens de estado como maximo (limite heredado del servidor original) |
| Tipos de cuantizacion | w8a8e: pesos enteros de 8 bits y activaciones enteras de 8 bits con ecualizacion por canal (128 cuantizadores de activacion en 208 matrices); resto de tensores en coma flotante |
| Idiomas soportados | No disponible en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | `decider-4b-w8a8e.d1q.safetensors` (formato `d1q` propietario de Glint); `release/tokenizer/tokenizer.json` del release original |

## Arquitectura y entrenamiento

La arquitectura de base es un transformer hibrido de 32 capas que combina capas de gated-delta-net, un modelo de estado lineal recurrente usado como sustituto o acompanante de la atencion, con capas de atencion convencionales. Sobre esa arquitectura, Decider-4B resulta de una derivacion en dos etapas: Qwen/Qwen3.5-4B sirve como base original, sobre la que se construyo TokenRhythm/NeoHorse-Jev-4B, y de ese modelo deriva roudone/Decider-4B. La revision exacta usada para esta conversion es `roudone/Decider-4B@ee44f38903295ffda61ca20299ee4b9c11142e31`.

El proceso de cuantizacion de NeuralNotwerk va mas alla del redondeo: cada matriz se resolvio con GPTQ empleando estadisticas de activacion reales extraidas de 485 peticiones de decision (326.368 tokens), y ninguna matriz se redondeo. A continuacion se aplico una ecualizacion por canal exacta (un reescalado por canal plegado en tensores ya existentes) y todas las matrices se volvieron a resolver. El modelo float equivalente a esa ecualizacion reproduce las respuestas del original. Ademas, el autor detalla un experimento de simulacion descartado (un peso de normalizacion por cabeza que mejoraba un 4 %) y una variante sin ecualizacion (error de 0,021) que no se publico. No se intento ninguna compilacion de 4 bits. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens vistos ni sobre el uso de RLHF/DPO.

## Capacidades

- Respuesta a preguntas tipadas sobre un estado: `noul` (preguntas binarias), `choice` (seleccion entre opciones) y `score` (valoracion en una escala, servida como nivel mediano).
- Clasificacion y decision sobre contextos largos: estado de hasta 8.192 tokens y entre 1 y 16 preguntas por peticion.
- Razonamiento tipo system one: el endpoint expuesto es `POST /v1/systemone`, orientado a juicios rapido (sin cadena de pensamiento explícita documentada).
- Procesamiento de tokens en bloque y evaluacion determinista: las sumas enteras son identicas bit a bit a la simulacion en los 208 de 208 productos de una peticion dorada.
- Inferencia portable en CPU, CUDA, HIP, SYCL y Vulkan, con kernels propios por backend; cada backend debe reportar feature level 2.
- No se documentan capacidades de generacion libre de texto, codigo, matematicas, tool calling, agentes, vision ni audio.

## Casos de uso

- Enrutado de peticiones en un servicio de decision: dado un estado de conversacion o un registro de sesion (hasta 8.192 tokens), el modelo emite las etiquetas `choice` o `score` que alimentan el siguiente paso de un flujo automatizado sin generar texto libre.
- Moderacion binaria con umbral configurable: las preguntas `noul` responden si/no sobre un contenido; como el error frente al float es de un 0,013 de media, desplazar el umbral fuera de 0,5 reduce el riesgo de cambios de decision a costa de ajustar recall y precision.
- Evaluacion de politicas y baculos en pipelines internos: un lote de 1 a 16 preguntas `choice` por peticion permite aplicar varias reglas de negocio sobre el mismo estado sin reenviar el contexto, con coste de una sola pasada.
- Clasificacion y priorizacion de tickets o incidencias: el modelo devuelve un `score` por caso, lo que permite ordenar y asignar colas por probabilidad o nivel en lugar de por etiquetas fijas.
- Despliegue en hardware heterogeneo o sin GPU: el binario `gds` puede ejecutarse con backend CPU o con backend Vulkan sobre tarjetas de Intel, AMD o NVIDIA, util para entornos donde no hay CUDA disponible o donde la GPU no esta dedicada.
- Inferencia en el borde con presupuesto de memoria fijo: el conjunto de pesos ocupa 4,9 GB y en ejecucion en GPU el consumo medido es de 5,1 a 5,7 GiB, lo que permite colocarlo en tarjetas de 8 GB o en servidores con memoria unificada.
- Reproceso de decisiones offline para auditoria: con el backend CPU y resultados deterministas se pueden recalcular decisiones historicas y comparar contra la salida del modelo float sin variabilidad de backend.

## Benchmarks y rendimiento

El autor no publica benchmarks academicos (MMLU, HumanEval, GSM8K u otros). Publica, en cambio, una evaluacion de fidelidad frente al modelo float32 sobre 204 peticiones reales (853 respuestas) reservadas de la calibracion:

| Ejecucion | Diferencia media | Percentil 99 | Maximo | Decisiones cambiadas |
|---|---|---|---|---|
| Simulacion entera | 0,0131 | 0,056 | 0,087 | 18 (2,1 %) |
| Glint, CPU | 0,0137 | 0,055 | 0,086 | 25 (2,9 %) |
| Glint, CUDA (RTX 4090) | 0,0129 | 0,059 | 0,137 | 16 (1,9 %) |
| Glint, HIP (Radeon AI PRO R9700) | 0,0131 | 0,056 | 0,081 | 16 (1,9 %) |
| Glint, SYCL (Arc Pro B70) | 0,0134 | 0,059 | 0,085 | 26 (3,0 %) |
| Glint, Vulkan (mismas tres tarjetas) | 0,0133 a 0,0141 | aprox. 0,06 | 0,08 a 0,11 | 14 a 23 |

Tiempo de dispositivo para las 204 peticiones (178.326 tokens), una de cada vez, con otro servicio activo en la misma tarjeta y con las tarjetas AMD y NVIDIA limitadas por potencia (210 W y 150 W):

| Metrica | CUDA, RTX 4090 | HIP, R9700 | SYCL, Arc Pro B70 | Vulkan, 4090 / B70 / R9700 |
|---|---|---|---|---|
| 204 peticiones | 20,0 s | 24,5 s | 34,6 s | 55,1 / 60,7 / 63,6 s |
| Memoria de tarjeta | 5,7 GiB | no disponible | 5,7 GiB | 5,1 GiB |

## Requisitos de hardware

- VRAM estimada en ejecucion: 5,1 GiB con backend Vulkan y 5,7 GiB con CUDA o SYCL sobre las tarjetas medidas, segun el autor.
- Tarjetas probadas: NVIDIA RTX 4090 (CUDA y Vulkan), AMD Radeon AI PRO R9700 (HIP y Vulkan) e Intel Arc Pro B70 (SYCL y Vulkan).
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas al acogerse a los 5,7 GiB medidos; el autor no publica pruebas en modelos con menos memoria.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds`), escrito en Rust y compilado con `cargo build --release`; los backends de dispositivo se compilan desde `kernels/<nombre>/` (cpu, cuda, hip, sycl, vulkan). No se puede cargar en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 204 peticiones (178.326 tokens) en 20,0 s en CUDA (unos 8.916 tokens/s), 24,5 s en HIP, 34,6 s en SYCL y entre 55,1 y 63,6 s en Vulkan. Las pruebas se realizaron en serie, con carga competitiva y con power caps.
- Requisito de backend: cada backend debe informar de feature level 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Decider-4B-Glint-d1q (este) | 4B | 8.192 tokens de estado | Diferencia media 0,013 frente al float32; 5,7 GiB en GPU | Apache-2.0 | Hugging Face; requiere Glint `gds` |
| roudone/Decider-4B (float32 de referencia) | 4B | 8.192 tokens de estado | Referencia sin cuantizar; sin error de cuantizacion | Apache-2.0 | Hugging Face; servidor propio del original |
| Compilacion d1 de 2B del mismo autor | 2B | No disponible | Diferencia media 0,005 frente a su float | No disponible en la informacion | Repositorio de NeuralNotwerk |
| TokenRhythm/NeoHorse-Jev-4B | 4B | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Qwen/Qwen3.5-4B (base original) | 4B | No disponible | No disponible | No disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- La fidelidad respecto al modelo float32 es peor que la habitual en una compilacion de 8 bits: 0,013 de diferencia media frente a 0,005 en la compilacion d1 de 2B. El autor atribuye el efecto a los 128 cuantizadores de activacion del tronco de 32 capas, no a los pesos ni a los backends.
- Un 2-3 % de las decisiones cambian con umbral 0,5. De hecho, el propio modelo float ya es indeciso en el 10,6 % de las respuestas si/no (a menos de 0,05 de 0,5). Para decisiones sensibles hay que usar umbrales alejados de 0,5 o el checkpoint float.
- El fichero solo funciona dentro de Glint Decision Server; no es interoperable con runtimes estandar y no existe una version GGUF, AWQ ni GPTQ publicada por el autor.
- El formato de salida difiere del servidor original: un rechazo devuelve HTTP 400, un `score` es el nivel mediano y las respuestas no se redondean.
- No hay build de 4 bits ni evaluacion de precisión o velocidad en cuantizacion inferior.
- Los vectores dorados, las peticiones de calibracion y evaluacion son privados (proceden de trafico real), por lo que la reproducibilidad externa de las cifras de la tabla de fidelidad no es directa.
- El servidor limita cada peticion a un estado de 8.192 tokens y entre 1 y 16 preguntas; no se debe usarlo fuera de esos limites.
- No hay informacion sobre idiomas soportados, sesgos ni tasas de alucinacion para tareas de generacion; el modelo esta disenado para responder preguntas cerradas, no para texto libre.
- La licencia Apache-2.0 es permisiva para uso comercial, pero los creditos de creacion (roudone, TokenRhythm y Qwen) deben mantenerse segun `LICENSE` y `NOTICE.md`.
- El autor probo la compilacion con Glint en el commit `4d80843`, por lo que versiones posteriores o anteriores del servidor pueden no ser compatibles sin cambios en los kernels.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralNotwerk/Decider-4B-Glint-d1q
- Modelo base float32: https://huggingface.co/roudone/Decider-4B
- Modelo original intermedio: https://huggingface.co/TokenRhythm/NeoHorse-Jev-4B
- Modelo base de partida: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Documentacion detallada de la compilacion (`docs/decider4b.md`): https://github.com/NeuralNotwerk/Glint-Decision-Server/blob/main/docs/decider4b.md
