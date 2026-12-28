# NeuralNotwerk/gavel-1-nano-Glint-d1q

## Resumen

`gavel-1-nano-Glint-d1q` es una conversion cuantizada en enteros de 8 bits del modelo de decision `grafanalabs/gavel-1-nano`, publicada por NeuralNotwerk. No es un modelo de proposito general: es una compilacion calibrada para el Glint Decision Server (GDS), un servidor pequeno que responde preguntas tipadas (`noul`, `choice`, `score`) sobre un estado, exclusivamente en formato `d1q` y en hardware entero de Intel, AMD y NVIDIA, ademas de CPU.

El modelo base es un hibrido que combina atencion clasica con gated delta nets (una variante de SSM de estado lineal) y, segun refiere la model card, incluye una torre de vision y un proyector para entradas de imagen y video. Esta build mantiene 150 matrices del language model reencodificadas como codigos enteros de 8 bits (156 linears enteros), con activaciones tambien de 8 bits (`w8a8`), mientras que embeddings, normas, compuertas de las redes delta y toda la parte de vision permanecen en coma flotante.

Su relevancia es acotada pero concreta: documenta una metodologia de cuantizacion GPTQ con estadisticas de activacion de trafico real (160 peticiones, 486 preguntas, 329.989 tokens) y publica una evaluacion exhaustiva de la desviacion respecto al modelo original en multiples backends. No obstante, el propio autor admite que la build se sale de sus limites de tolerancia en varias ejecuciones, lo que la hace util como caso de estudio de cuantizacion de decision models, no como sustituto certificado del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: transformer con atencion y gated delta nets (SSM lineal); modulo de vision y proyector para imagenes y video |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las peticiones evaluadas alcanzan 329.989 tokens agregados en 486 preguntas; la ventana por peticion no se especifica) |
| Tipos de cuantizacion | w8a8 (pesos int8, activaciones int8) para las proyecciones de atencion, gated delta net y feed-forward; resto en coma flotante; vision sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.d1q.safetensors` (pesos `gavel-1-nano-w8a8.d1q.safetensors`, 3.4 GB) y `.safetensors` sin cuantizar para vision (`gavel-1-nano.vision.safetensors`); directorio `release/` y `RECIPE.md` |

## Arquitectura y entrenamiento

El modelo base `grafanalabs/gavel-1-nano` (revision `096f4e67d1152d238ab33dca5fc41c261b129cd4`) combina bloques de atencion con gated delta nets, un tipo de estado lineal recurrente, y una torre de vision con proyector que permite procesar imagenes y video. La model card indica que el modelo original se ejecutaba bajo transformers 5.17.0.

La cuantizacion no usa redondeo directo: cada codigo entero se resolvio mediante GPTQ contra estadisticas de activacion obtenidas de 160 peticiones reales de decision (486 preguntas, 329.989 tokens). Se convirtieron a enteros las proyecciones de atencion, gated delta net y feed-forward de todas las capas; permanecen en flotante el embedding, la matriz de codigos de respuesta, las normas, la convolucion, la decaimiento y las compuertas de escritura de las redes delta, los productos de atencion y toda la parte de vision. La matriz de pesos cuantizada equivalente a 150 matrices se materializa como 156 linears enteros.

La evaluacion comparativa contra el original en float32 uso 60 peticiones reales retenidas (180 respuestas: 145 `noul` y 35 `choice`, 219.654 tokens) mas peticiones sinteticas en escenarios sin trafico real. Las sumas enteras coinciden bit a bit con la simulacion en Python (156 de 156 productos de una peticion dorada, en todos los backends y tarjetas), pero dos ejecuciones correctas (CPU y simulacion) difieren entre si una media de 0,0055 (maximo 0,036 en 58 respuestas) porque las diferencias de ultimo bit en flotante alteran los codigos de activacion.

## Capacidades

- Clasificacion y decision sobre un estado mediante respuestas tipadas: `noul` (binaria con umbral 0.5), `choice` (seleccion entre opciones, evaluado con conjuntos de 11 a 23 opciones) y `score` (puntuacion por niveles).
- Evaluacion de peticiones con imagen: la torre de vision y el proyector se conservan sin cuantizar y se cargan con `--vision`.
- Procesamiento de video: la model card reporta 3 peticiones con video evaluadas con resultados de desviacion bajos.
- Ejecucion en hardware entero de Intel, AMD y NVIDIA mediante backends SYCL, HIP, CUDA y Vulkan, ademas de backend CPU.
- Comparacion determinista frente a simulacion entera: las sumas enteras reproducen bit a bit la simulacion Python.
- No se documentan capacidades de generacion de texto libre, tool calling, agentes, razonamiento multi-paso ni multilingues.

## Casos de uso

- Enrutado de decisiones binarias en produccion: enviar una peticion `noul` al GDS para aceptar o rechazar un estado segun su probabilidad frente al umbral 0.5; el modelo esta calibrado precisamente para preservar esa frontera en el 97-100% de las respuestas reales retenidas.
- Seleccion entre alternativas acotadas: usar `choice` con 11 a 23 opciones para escoger una etiqueta de clasificacion en pipelines de moderacion, triaje de tickets o asignacion de categoria, donde la desviacion de la puntuacion observada se mantiene por debajo del percentil 99 de 0,097 en los peores casos.
- Puntuacion con niveles (`score`): ordenar candidatos o asignar intensidad en un rango fijo cuando se necesita un valor numerico en vez de una etiqueta, con la cautela de que en peticiones sinteticas se han cambiado hasta 6 de 120 decisiones.
- Tensor de inferencia en CPU: el backend CPU a 12 hilos de un EPYC 7532 sostiene 189 tokens/s, lo que permite desplegar el modelo en entornos sin GPU o como camino de respaldo.
- Inferencia de baja latencia en GPU: con un backend CUDA sobre RTX 4090 se miden 18.774 tokens/s y con HIP sobre Radeon R9700 12.480 tokens/s (una peticion a la vez), cifras adecuadas para clasificacion sincrona de alta concurrencia por lotes pequenos.
- Analisis de imagenes y video: cargar `gavel-1-nano.vision.safetensors` para peticiones con fotogramas o imagenes; en 23 peticiones con imagenes la desviacion maxima fue de 0,066 con 0 a 3 decisiones cambiadas sobre 117.
- Evaluacion de motores de cuantizacion: servir como referencia para validar la implementacion de kernels enteros (`kernels/cpu`, `sycl`, `hip`, `cuda`, `vulkan`) comparando sumas enteras bit a bit contra la simulacion Python.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta metricas de fidelidad respecto al modelo original en float32 y medidas de velocidad, que se recogen a continuacion porque son el unico dato cuantitativo disponible.

| Ejecucion | Respuestas | Diferencia media | Percentil 99 | Maximo | Decisiones cambiadas |
|---|---|---|---|---|---|
| Glint, CPU (muestra de peticiones retenidas) | 58 | 0,0074 | 0,069 | 0,069 | 0 (0,0%) |
| Arc Pro B70, SYCL | 180 | 0,0077 | 0,066 | 0,067 | 4 (2,2%) |
| Arc Pro B70, Vulkan | 180 | 0,0088 | 0,061 | 0,072 | 3 (1,7%) |
| Radeon R9700, HIP | 180 | 0,0070 | 0,045 | 0,047 | 1 (0,6%) |
| Radeon R9700, Vulkan | 180 | 0,0082 | 0,052 | 0,062 | 1 (0,6%) |
| RTX 4090, CUDA | 180 | 0,0085 | 0,059 | 0,069 | 3 (1,7%) |
| RTX 4090, Vulkan | 180 | 0,0073 | 0,049 | 0,069 | 3 (1,7%) |
| Simulacion entera exacta (misma muestra que CPU) | 58 | 0,0070 | 0,048 | 0,048 | 0 (0,0%) |

Los limites declarados por el autor son: en tarjetas, media 0,012, percentil 99 de 0,07, maximo 0,20 y 2% de decisiones; en CPU, media 0,01, percentil 99 de 0,06, maximo 0,15 y 1,5% de decisiones. La build incumple estos limites en 2 de 7 ejecuciones sobre peticiones reales retenidas (SYCL en Arc B70 con 2,2% de decisiones cambiadas; CPU con percentil 99 de 0,069), en 4 de 6 ejecuciones sobre 40 peticiones `score` sinteticas (peores cifras: media 0,0122, percentil 99 de 0,078, 6 de 120 decisiones cambiadas, 5,0%), en 4 de 6 ejecuciones sobre 30 peticiones `choice` de 11 a 23 opciones (percentil 99 de 0,097) y en 1 de 6 ejecuciones con imagenes (Vulkan en R9700, 3 de 117 decisiones cambiadas, 2,6%). El peor caso global fue `score` con Vulkan en R9700: 6 de 120 respuestas cambiadas (5,0%).

| Velocidad (una peticion a la vez) | Tokens/s |
|---|---|
| RTX 4090, CUDA | 18.774 |
| Radeon R9700, HIP | 12.480 |
| Arc Pro B70, SYCL | 11.561 |
| RTX 4090, Vulkan | 6.460 |
| Arc Pro B70, Vulkan | 5.765 |
| Radeon R9700, Vulkan | 5.242 |
| CPU, 12 hilos de EPYC 7532 (ocupado) | 189 |

## Requisitos de hardware

- Pesos cuantizados: `gavel-1-nano-w8a8.d1q.safetensors` ocupa 3,4 GB; el repositorio completo suma 4,1 GB. La torre de vision sin cuantizar es un archivo adicional cuyo tamano no se detalla en la model card.
- VRAM estimada para inferencia: no disponible de forma explicita; los 3,4 GB de pesos en int8 indican que el requisito de memoria debe situarse en torno a esa cifra mas el espacio de activaciones, pero el autor no publica un minimo.
- GPU validadas por el autor: Intel Arc Pro B70 (SYCL y Vulkan), AMD Radeon R9700 (HIP y Vulkan) y NVIDIA RTX 4090 (CUDA y Vulkan).
- CPU: backend CPU con 12 hilos del EPYC 7532, con 189 tokens/s.
- Backends de ejecucion: `cpu` dentro de Glint Decision Server; `sycl`, `hip`, `cuda` y `vulkan` se compilan desde `kernels/<nombre>/` en el repositorio del servidor.
- Opciones de despliegue: exclusivamente Glint Decision Server (`gds serve`), con el contrato de API `POST /v1/systemone`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y la model card indica que el modelo "solo funciona en Glint".
- Latencia y throughput: cifras de tokens/s por backend en la tabla de benchmarks; la latencia por peticion no se reporta.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `grafanalabs/gavel-1-nano` | Modelo de decision original, pesos en flotante | no disponible | Referencia float32 del presente modelo | no disponible en la informacion proporcionada | Hugging Face (modelo base) |
| `NeuralNotwerk/gavel-1-nano-Glint-d1q` | Conversion int8 w8a8 para Glint | no disponible | Desviacion media 0,007-0,012 frente al original; 0,6%-5,0% de decisiones cambiadas segun escenario | Apache 2.0 | Hugging Face; solo ejecutable en Glint Decision Server |

No se dispone de informacion sobre otros modelos de decision comparables ni sobre modelos del mismo tamano, por lo que la comparativa queda limitada al modelo base y a esta build. No disponible.

## Limitaciones y advertencias

- Solo funciona en Glint Decision Server: la build esta en formato `d1q` y no puede cargarse con transformers, vLLM, llama.cpp u otras herramientas de inferencia.
- La propia build incumple sus limites de tolerancia en varias ejecuciones: 2,2% de decisiones cambiadas con SYCL en Arc B70 (limite 2%), percentil 99 de 0,069 en CPU (limite 0,06), hasta 5,0% de decisiones cambiadas en `score` sintetico (6 de 120) y percentil 99 de 0,097 en `choice` con 11 a 23 opciones.
- La calibracion se hizo solo con peticiones de texto; las filas de imagen y video son una comprobacion sobre imagenes sinteticas y una fotografia, no una calibracion completa de vision.
- La evaluacion mide la distancia respecto al original en float32, no la calidad de las decisiones del original; no hay benchmarks de acierto sobre tareas reales.
- El rendimiento de Vulkan es entre 2 y 3 veces inferior al de los backends nativos (6.460 frente a 18.774 tokens/s en RTX 4090).
- Los idiomas soportados no estan documentados.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia, por lo que no hay evidencia publica de uso en produccion.
- Riesgo de alucinacion no evaluado: en la mayoria de ejecuciones no hubo cambios de decision, pero un cambio en la frontera 0.5 de `noul` puede invertir una decision; en el peor caso se cambiaron 6 de 120 respuestas.
- Licencia Apache 2.0 en la build; no se detalla la licencia del modelo base en la informacion proporcionada.
- Dependencia de compilacion: los backends de dispositivo requieren compilar `kernels/<nombre>/` y el binario `gds` con Rust (`cargo build --release`) y `make -C kernels/cpu`.
- Los ficheros de negocio del servidor (`release/`) se leen desde el directorio del modelo; saltarse ese parametro en `gds serve` puede impedir el arranque.

## Enlaces

- Hugging Face: https://huggingface.co/NeuralNotwerk/gavel-1-nano-Glint-d1q
- Modelo base: https://huggingface.co/grafanalabs/gavel-1-nano
- Repositorio del servidor: https://github.com/NeuralNotwerk/Glint-Decision-Server
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
