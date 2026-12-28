# NeuralNotwerk/nemotron-3.5-decision-8b-Glint-d1q

## Resumen

Nemotron-3.5-Decision-8b-Glint-d1q es una conversion cuantizada a 8 bits del modelo NVIDIA-Nemotron-3.5-Decision-8B-BF16, publicada por NeuralNotwerk para su uso dentro del Glint Decision Server (`gds`). No es un modelo generativo de uso general: es un modelo de decision que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado textual, es decir, devuelve valores continuos o selecciona entre opciones predefinidas en lugar de generar texto libre.

El modelo original tiene 34 capas y 8.000 millones de parametros. Esta version reencodifica las 238 matrices de atencion y feed-forward de las 34 capas como codigos enteros de 8 bits (pesos y activaciones W8A8) mediante GPTQ calibrado sobre 157 peticiones reales de decision (458 preguntas, 381.891 tokens), y recorta la cabeza de salida para conservar solo las 256 filas de codigos de opcion. El repositorio ocupa 8,5 GB y el ejecutable solo funciona en Glint.

Su relevancia es practica: permite ejecutar un modelo de 8B en tarjetas Intel Arc, AMD Radeon y NVIDIA RTX 4090 —o en CPU— con baja latencia y sin perdida medible de decisiones en la mayoria de escenarios, aunque con desviaciones por encima de los limites declarados por el autor en varias de las pruebas realizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso de 34 capas (arquitectura del modelo base NVIDIA-Nemotron-3.5-Decision-8B; no se detalla en la informacion disponible) |
| Parametros totales | 8.000 millones (8B) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | 32.768 tokens por defecto en `gds`; el modelo empieza a escalar consultas a partir de 16.384 tokens |
| Tipos de cuantizacion | W8A8: pesos enteros de 8 bits y activaciones enteras de 8 bits en atencion y feed-forward; embedding, normas, rotary embedding, escala de query, productos de atencion y filas de la cabeza de opciones en coma flotante |
| Idiomas soportados | No disponible |
| Licencia | openmdw-1.1 (`license: other`, con fichero LICENSE incluido) |
| Formato de pesos | `d1q` (fichero `nemotron-3.5-decision-8b-w8a8.d1q.safetensors`, 8,5 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base `nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16` (revision `cb83b363e8cbef0b2345a5f656eee0c5fc820146`, ejecutado originalmente bajo transformers 5.23.0): 34 capas con 238 matrices de proyeccion de atencion y feed-forward. Sobre esa base, NeuralNotwerk aplica una cuantizacion W8A8 especifica para el formato `d1q` del Glint Decision Server. Cada codigo entero se resolvio con GPTQ contra estadisticas de activacion de 157 peticiones reales de decision (458 preguntas, 381.891 tokens); segun el autor, ninguna matriz se redondeo directamente. Los elementos sensibles a precision (embedding, normas, rotary embedding, escala de query, productos de atencion) permanecen en coma flotante, y la cabeza de salida se recorta a las 256 filas correspondientes a codigos de opcion.

El modelo no genera texto: sobre un estado textual responde tres tipos de pregunta —`noul` (valor escalar continuo), `choice` (seleccion entre 11 a 23 opciones habituales) y `score` (puntuacion)— a traves de la API `POST /v1/systemone`. Las sumas enteras son bit a bit identicas a la simulacion en Python: 238 de 238 productos de una peticion dorada, en cada backend y tarjeta. El proceso de conversion y los comandos exactos estan documentados en `RECIPE.md` dentro del repositorio.

## Capacidades

- Clasificacion y decision sobre texto: responde preguntas tipadas `noul`, `choice` y `score` sobre un estado.
- Salida continua (`noul`): valores escalares que en el modelo original se interpretan con umbral 0,5 para decisiones binarias.
- Seleccion entre opciones (`choice`): eleccion entre conjuntos de 11 a 23 opciones en las pruebas publicadas.
- Puntuacion (`score`): asignacion de niveles o puntuaciones a un estado.
- Ventana de contexto de hasta 32.768 tokens en `gds` (probado con peticiones unidas de 20.540 a 29.186 tokens).
- Ejecucion en backends enteros: CPU, SYCL (Intel Arc), HIP (AMD Radeon), CUDA (NVIDIA) y Vulkan multiplataforma.
- No soporta generacion de texto libre, tool calling, agentes, vision, audio ni modo de razonamiento; no aplica el concepto de etiquetas think en esta variante.
- Multilingue: no disponible (no se documentan idiomas).

## Casos de uso

- Enrutamiento de peticiones en un servidor de decision: el modelo responde `choice` sobre un estado textual para elegir entre opciones predefinidas (por ejemplo, 11 a 23 candidatos) con contexto de hasta 32.768 tokens. La latencia de 2.000 a 7.600 tokens/s en GPU permite integrarlo en rutas sincronas.
- Clasificacion binaria en produccion: las respuestas `noul` con umbral 0,5 permiten filtrar, moderar o priorizar textos en pipelines de alta concurrencia. La tasa medida de cambio de decision fue 0% en las 172 respuestas retenidas en tarjetas dentro de los limites, y como maximo 2 de 120 (1,7%) en las `score` inventadas.
- Puntuacion de calidad o riesgo: `score` sobre resenas, tickets o alertas para asignar niveles; requiere validar contra el original con trafico propio, pues las `score` inventadas superaron el percentil 99 limite en 1 de 6 ejecuciones.
- Despliegue en hardware sin NVIDIA: el backend SYCL/HIP/Vulkan permite servir el modelo en Intel Arc Pro B70 (3.938 tokens/s con SYCL) o AMD Radeon R9700 (7.649 tokens/s con HIP) sin depender de CUDA.
- Inferencia en CPU para entornos restringidos: 46 tokens/s con 12 hilos de un EPYC 7532 ocupado; suficiente para lotes offline o servicios de bajo volumen.
- Evaluacion de estado en sistemas de control o simulacion: al aceptar estados largos (probado con peticiones combinadas de hasta 29.186 tokens), se puede preguntar por el estado acumulado de una sesion o traza sin trocear la entrada.
- Comparacion de decisiones contra el modelo en coma flotante: el autor publica un metodo de evaluacion reproducible (diferencias medias, percentiles y cambios de decision) que sirve como plantilla para auditar la cuantizacion con trafico propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K). El autor si publica metricas de fidelidad de la cuantizacion frente al modelo original en float32, sobre 172 respuestas de 58 peticiones reales retenidas y 159.866 tokens:

| Ejecucion | Respuestas | Diferencia media | Percentil 99 | Maxima | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint, CPU (muestra de retenidas) | 61 | 0,0068 | 0,084 | 0,084 | 0 (0,0%) |
| Arc Pro B70, SYCL | 172 | 0,0048 | 0,097 | 0,098 | 0 (0,0%) |
| Arc Pro B70, Vulkan | 172 | 0,0058 | 0,076 | 0,123 | 0 (0,0%) |
| Radeon R9700, HIP | 172 | 0,0045 | 0,051 | 0,089 | 0 (0,0%) |
| Radeon R9700, Vulkan | 172 | 0,0044 | 0,071 | 0,079 | 0 (0,0%) |
| RTX 4090, CUDA | 172 | 0,0054 | 0,077 | 0,094 | 0 (0,0%) |
| RTX 4090, Vulkan | 172 | 0,0045 | 0,056 | 0,111 | 0 (0,0%) |
| Simulacion entera exacta (muestra CPU) | 61 | 0,0059 | 0,054 | 0,054 | 0 (0,0%) |

Limites fijados por el autor: media 0,012, percentil 99 0,07, maximo 0,20 y 2% de decisiones en tarjetas; en CPU, media 0,01, percentil 99 0,06, maximo 0,15 y 1,5% de decisiones. Resultado de la auditoria: fuera de limites en peticiones reales retenidas en 5 de 7 ejecuciones (peor percentil 99: 0,097); fuera de limites en las 40 `score` inventadas en 1 de 6 ejecuciones (Vulkan en Arc B70, percentil 99: 0,071); fuera de limites en las 30 `choice` inventadas de 11 a 23 opciones en 5 de 6 ejecuciones (peor percentil 99: 0,105). El peor caso cambio 2 de 120 respuestas (1,7%, `score` en Vulkan sobre RTX 4090).

Rendimiento medido, un peticion a la vez, en tokens por segundo:

| Plataforma | Backend | Tokens/s |
|---|---|---|
| Arc Pro B70 | SYCL | 3.938 |
| Arc Pro B70 | Vulkan | 2.034 |
| Radeon R9700 | HIP | 7.649 |
| Radeon R9700 | Vulkan | 2.386 |
| RTX 4090 | CUDA | 6.056 |
| RTX 4090 | Vulkan | 2.230 |
| EPYC 7532 (12 hilos, ocupado) | CPU | 46 |

## Requisitos de hardware

- VRAM estimada: 8,5 GB de peso en `d1q`; hay que sumar el estado de activaciones por el contexto (probado hasta 32.768 tokens). No se publica la medicion exacta de VRAM en ejecucion.
- GPU validadas por el autor: Intel Arc Pro B70, AMD Radeon R9700 y NVIDIA RTX 4090, en backends nativos (SYCL, HIP, CUDA) y Vulkan.
- Uso en GPU de consumo: cabe en tarjetas de 16 GB o mas como RTX 4090; el resto de tarjetas consumer no se ha probado en la informacion disponible.
- CPU: ejecutable con el backend CPU del repositorio (`make -C kernels/cpu`); 46 tokens/s con 12 hilos de un EPYC 7532 bajo carga.
- Opciones de despliegue: exclusivamente el Glint Decision Server (`gds`, Rust, compilacion con `cargo build --release`). No hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de rendimiento; medido con una peticion a la vez, sin concurrencia.

## Comparativa con modelos similares

No se dispone de terceros comparables publicados en la informacion proporcionada. El unico punto de referencia es el modelo base en coma flotante:

| Modelo | Parametros | Contexto | Formato | Licencia | Funcionamiento |
|---|---|---|---|---|---|
| Nemotron-3.5-Decision-8b-Glint-d1q | 8B (W8A8) | 32.768 tokens en `gds` | `d1q` | openmdw-1.1 | Solo en Glint Decision Server |
| NVIDIA-Nemotron-3.5-Decision-8B-BF16 | 8B (BF16) | No disponible | Safetensors BF16 | No disponible en esta ficha | Servidor propio del original (transformers 5.23.0) |
| Otros modelos de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Alcance restringido: solo responde preguntas `noul`, `choice` y `score` dentro de Glint; no es un LLM de generacion de texto y no sirve para chat, codigo ni agentes.
- Dependencia de software: el fichero `d1q` solo funciona en el Glint Decision Server; no es cargable en stacks habituales (transformers, vLLM, llama.cpp).
- Desviaciones fuera de los limites declarados: en 5 de 7 ejecuciones sobre peticiones reales retenidas el percentil 99 fue 0,097 (limite 0,07); en 5 de 6 ejecuciones con `choice` de 11 a 23 opciones inventadas el peor percentil 99 fue 0,105.
- Cambios de decision: hasta 2 de 120 respuestas (1,7%) en `score` con Vulkan sobre RTX 4090.
- Contexto: `gds` toma 32.768 tokens por defecto; una peticion de prueba de 34.705 tokens fue rechazada. No hay trafico real del autor por encima de 16.384 tokens, donde el modelo empieza a escalar consultas.
- La evaluacion mide solo la distancia al original, no la calidad de las respuestas del original; no hay benchmark de exactitud de la tarea.
- Golden vectors, peticiones de calibracion y evaluacion no se han incluido (son privados segun el autor), lo que impide reproducir la auditoria.
- Idiomas, sesgos y riesgo de alucinacion: no disponible en la documentacion; al ser un modelo de decision, el riesgo se manifiesta como puntuaciones o elecciones erroneas, no como texto inventado.
- Licencia: openmdw-1.1 sobre un modelo derivado de un base model de NVIDIA; revisar las condiciones del original antes de uso comercial.
- Repositorio recien creado (28 de diciembre de 2026), con 0 descargas y 0 likes: sin validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/nemotron-3.5-decision-8b-Glint-d1q
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Decision-8B-BF16
- Servidor Glint Decision Server: https://github.com/NeuralNotwerk/Glint-Decision-Server
- Ficheros citados en el repositorio: `RECIPE.md`, `release/`, `docs/nemotron.md`
