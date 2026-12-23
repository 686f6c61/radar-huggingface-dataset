# zeddius1983/Muse-Glimmer-1.5-30B-DFlash-loom

## Resumen

Muse-Glimmer-1.5-30B-DFlash-loom es un paquete de despliegue en formato Loom (programas `.loom` y una tarjeta `model.json`) generado a partir del checkpoint GGUF sin modificar `unsloth/Muse-Glimmer-1.5-30B-GGUF`, concretamente la variante `Muse-Glimmer-1.5-30B-UD-Q4_K_XL.gguf`. Lo publica el usuario zeddius1983 y esta orientado a ejecutar el modelo en hardware AMD, en concreto en un Ryzen AI Max+ 395 "Strix Halo" con grafica Radeon 8060S (gfx1151), mediante el runtime `loom-serve`.

El modelo subyacente es un modelo multimodal de tipo image-text-to-text de aproximadamente 30 000 millones de parametros, con soporte de razonamiento siempre activo, tool calling estilo OpenAI y decodificacion especulativa DFlash con profundidad 3. El paquete anade una capa de optimizacion de inferencia para AMD que, segun las mediciones del autor, alcanza entre un 34 % y un 133 % mas de rendimiento que llama.cpp ROCm en la misma maquina y con el mismo GGUF.

Su relevancia actual radica en que demuestra una via de despliegue de un modelo de 30B cuantizado en Q4_K_XL sobre hardware consumer de AMD con memoria unificada, con cifras concretas de decode (hasta 31,8 tok/s en contexto de 2k) y prefill (hasta 517,1 tok/s con documentos de 2k), lo que lo hace interesante para quien quiera servir modelos grandes en local sin GPU de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal image-text-to-text; arquitectura interna no detallada en la informacion proporcionada) |
| Parametros totales | ~30B (segun el nombre del checkpoint: Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible |
| Longitud de contexto | al menos 32k tokens (se miden decode y prefill a 32k; el limite maximo no se indica) |
| Tipos de cuantizacion | UD-Q4_K_XL (GGUF del modelo principal); Q8_0 (drafter DFlash); proyector multimodal mmproj |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (modelo principal y drafter) empaquetado como paquete Loom (`.loom` + `model.json`) |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Muse-Glimmer-1.5-30B: no se indica si es un transformer denso, un MoE o una arquitectura hibrida, ni el numero de capas, cabezas de atencion o dimension de embedding. Lo que si se detalla es el componente multimodal: el paquete incluye un proyector `mmproj-Muse-Glimmer` que habilita la entrada de imagenes mediante partes `image_url` en el formato de la API de OpenAI, lo que confirma que el modelo combina un codificador visual con el modelo de lenguaje.

Tampoco se especifican los datos de entrenamiento (numero de tokens, composicion del dataset) ni si hubo fases de RLHF, DPO o similar. La innovacion tecnica destacable del paquete es la decodificacion especulativa DFlash con profundidad 3, activada por defecto, que utiliza un drafter separado (`zeddius1983/Muse-Glimmer-1.5-30B-DFlash-Q8_0-GGUF`) y que en las mediciones del autor alcanza una tasa de aceptacion del 69 % de tokens propuestos. El runtime Loom anade optimizaciones especificas para gfx1151, como la espera activa de finalizaciones de GPU (`completion_spin_ns=4294967295`) y un pool de memoria de respaldo fijo (`--pool_backing=fixed`).

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento siempre activo, con niveles de esfuerzo configurables mediante `reasoning_effort`: low, medium, high y xhigh (por defecto xhigh).
- Entrada de imagenes en formato OpenAI `image_url`, con pipeline image-text-to-text.
- Tool calling y function calling en estilo OpenAI (`tools` y `tool_calls`).
- API compatible con OpenAI en el endpoint `/v1/chat/completions`, servida por `loom-serve` en el puerto 8080.
- Decodificacion especulativa DFlash integrada (profundidad 3, activada por defecto) con drafter Q8_0.
- Soporte de peticiones concurrentes: se miden cargas de 4 streams en paralelo con un agregado de 54,2 tok/s.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local con razonamiento en estacion de trabajo AMD: el modelo se sirve con `loom-serve` sobre un Ryzen AI Max+ 395 y ofrece razonamiento configurable (low a xhigh), util para tareas de analisis donde se quiere controlar el coste de tokens de pensamiento.
- Procesamiento de documentos largos: con prefill de 480-517 tok/s hasta 32k tokens, es adecuado para resumir o extraer informacion de documentos extensos en local sin depender de la nube.
- Analisis de imagenes con preguntas en lenguaje natural: el soporte `image_url` y el proyector mmproj permiten describir capturas, diagramas o fotos dentro de un flujo conversacional.
- Agentes con tool calling: la API OpenAI con `tools` y `tool_calls` permite integrar el modelo en frameworks de agentes que ejecutan funciones externas (busqueda, calculo, acceso a bases de datos).
- Servicio multi-usuario en hardware consumer: los 4 streams concurrentes a 54,2 tok/s agregados lo hacen viable para un pequeno equipo interno que comparta una unica maquina Strix Halo.
- Integracion con Lemonade: el comando `lemonade pull zeddius1983/Muse-Glimmer-1.5-30B-DFlash-loom` permite desplegarlo como servidor local gestionado, util para prototipado rapido de aplicaciones de chat.
- Evaluacion comparativa de motores de inferencia: el paquete incluye metodologia y cifras frente a llama.cpp ROCm, por lo que sirve como referencia reproducible para medir rendimiento en gfx1151.

## Benchmarks y rendimiento

Las unicas cifras publicadas son de rendimiento de inferencia del paquete Loom frente a llama.cpp ROCm `llamacpp-rocm/b1413`, medidas en un AMD Ryzen AI Max+ 395 con Radeon 8060S, Ubuntu 24.04, con el mismo GGUF y las mismas prompts.

| Metrica | Loom | Margen vs mejor llama.cpp | % del roofline |
|---|---|---|---|
| Decode tok/s, prompt corto | 28,2 | +133 % | 68 % |
| Decode tok/s, contexto 2k | 31,8 | no medido | 60 % |
| Decode tok/s, contexto 32k | 26,9 | no medido | 63 % |
| Prefill tok/s, documento 1k | 501,1 | +34 % | 58 % |
| Prefill tok/s, documento 2k | 517,1 | +49 % | 60 % |
| Prefill tok/s, documento 8k | 484,8 | +41 % | 58 % |
| Prefill tok/s, documento 16k | 480,8 | +46 % | 59 % |
| Prefill tok/s, documento 32k | 494,7 | +58 % | 62 % |
| 4 streams, decode agregado tok/s | 54,2 | +46 % | 89 % |
| Tokens draftados aceptados (especulativa) | 69 % | n/a | n/a |

Notas de metodologia relevantes: los valores son medianas de una sesion (4 muestras para decode_2k, una muestra para el resto); Loom usa DFlash profundidad 3 y llama.cpp ROCm usa n-gram simple, por lo que el mecanismo de drafting no es identico entre motores; la aceptacion del drafter varia por sesion (57 % en decode corto, 82 % a 2k, 63 % a 32k); el roofline se calcula para 228 GB/s y 44 TFLOP/s sostenidos a 85 W. No se han publicado resultados de benchmarks de calidad del modelo (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el checkpoint es UD-Q4_K_XL de un modelo de ~30B, lo que en la practica ronda los 16-18 GB de pesos, mas el drafter Q8_0 y el proyector mmproj; la informacion proporcionada no da una cifra oficial de memoria total. El hardware de referencia es un Ryzen AI Max+ 395 con memoria unificada, que encaja en el rango de 32-128 GB de RAM compartida.
- GPU recomendadas: el paquete esta orientado y medido en AMD Radeon 8060S (gfx1151, Strix Halo). No se aportan datos para A100, H100 ni RTX 4090.
- GPU consumer: si cabe en hardware consumer de AMD con memoria unificada suficiente; no hay datos de ejecucion en GPUs NVIDIA consumer.
- Opciones de despliegue: `loom-serve` (runtime Loom, `pipx install "hrx-loom[hf]==0.3.0"`), Lemonade (`lemonade pull`) y descarga con `loom-fetch`. El checkpoint base es GGUF, por lo que en principio es compatible con motores GGUF como llama.cpp, aunque las cifras publicadas son solo de Loom.
- Latencia y throughput: decode de 26,9 a 31,8 tok/s segun contexto; prefill de 480,8 a 517,1 tok/s; 54,2 tok/s agregados con 4 streams concurrentes; 69 % de tokens aceptados por el drafter DFlash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash-loom | ~30B | al menos 32k | 28,2-31,8 tok/s decode; 480-517 tok/s prefill en Strix Halo | MIT | Hugging Face, paquete Loom |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | ~30B | no disponible | mismo modelo base; sin las optimizaciones Loom | no disponible en la informacion | Hugging Face |
| Muse-Glimmer-1.5-30B-DFlash-Q8_0-GGUF (drafter) | no disponible | n/a | componente de decodificacion especulativa | no disponible en la informacion | Hugging Face |
| llama.cpp ROCm (motor, no modelo) | n/a | n/a | base de comparacion: margenes de -34 % a -133 % frente a Loom | n/a | open source |

No se dispone de datos de modelos comparables de otros fabricantes (por ejemplo, familias de 30B de Meta, Qwen o Mistral) en la informacion proporcionada, por lo que la comparativa se limita al ecosistema del propio modelo y al motor de referencia.

## Limitaciones y advertencias

- El paquete esta optimizado y medido exclusivamente para AMD Ryzen AI Max+ 395 "Strix Halo" (gfx1151); el rendimiento en otras GPU o en CPU no esta documentado.
- Las cifras de rendimiento provienen de una unica sesion de medicion con muestras limitadas (una muestra en la mayoria de filas) y sin barrido de ajuste en ninguno de los dos motores, por lo que la variabilidad puede ser apreciable.
- La comparacion con llama.cpp no usa el mismo mecanismo de drafting (DFlash frente a n-gram), de modo que parte de la ventaja puede atribuirse a esa diferencia y no solo al runtime.
- El modelo tiene el razonamiento siempre activado, lo que incrementa el consumo de tokens y puede anadir latencia si no se ajusta `reasoning_effort`.
- No hay datos publicados sobre sesgos, tasa de alucinacion, idiomas soportados ni calidad en benchmarks estandar.
- La licencia MIT del paquete no implica necesariamente que el modelo base tenga la misma licencia; no se detalla la licencia de `unsloth/Muse-Glimmer-1.5-30B-GGUF` en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de repo de 0,0 GB, lo que sugiere que los pesos se resuelven por referencia al modelo base y no estan duplicados en el paquete.
- Los comandos de arranque requieren ajustes especificos (`completion_spin_ns=4294967295`, `--pool_backing=fixed`) para reproducir las cifras; con la configuracion por defecto el rendimiento puede ser inferior.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/zeddius1983/Muse-Glimmer-1.5-30B-DFlash-loom
- Modelo base GGUF: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Drafter DFlash Q8_0: https://huggingface.co/zeddius1983/Muse-Glimmer-1.5-30B-DFlash-Q8_0-GGUF
- Repositorio Loom (ROCm): https://github.com/ROCm/hrx-system
- Flujo loom-skills: https://github.com/loom-fun/loom-skills
- Web del ecosistema Loom: https://loom-fun.github.io/loom-dev/
- Lemonade: https://lemonade-server.ai/docs/guide/install/
