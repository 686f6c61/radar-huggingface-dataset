# strangelab/Depth-Anything-3-Metric-Large-GGUF-Q8

## Resumen

Depth-Anything-3-Metric-Large-GGUF-Q8 es una cuantizacion en formato GGUF (Q8_0) del modelo Depth Anything 3 Metric Large, publicado por el usuario strangelab y orientado a la estimacion de profundidad metrica monoculo en interiores sobre CPU. El modelo original lo desarrolla depth-anything, y esta variante lo adapta para su uso con el runtime depth-anything.cpp, con lo que se puede ejecutar inferencia de profundidad sin GPU.

El problema que resuelve es la estimacion de profundidad en metros a partir de una unica fotografia de interior, con un fichero de 449,6 MB frente a los 1.336,7 MB de la version F32, lo que supone un ahorro de peso del 66,36 %. La cuantizacion Q8_0 mantiene un error absoluto relativo medio del 7,239 % frente al 7,248 % de F32 en un conjunto de 24 habitaciones de NYUv2, con un tiempo mediano de 3,32 s por imagen en cuatro hilos de CPU en Apple M4.

Es relevante porque demuestra que la cuantizacion a 8 bits de un modelo de profundidad metrica no degrada de forma apreciable la precision, y permite desplegar estimacion de profundidad en entornos sin GPU, como robots de bajo coste, dispositivos de borde o aplicaciones de interior en tiempo casi real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base de estimacion de profundidad monoculo, Depth Anything 3) |
| Parametros totales | 334.171.394 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | Q8_0 (GGUF); el modelo base dispone de F32 |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (depth-anything.cpp); el base en safetensors/F32 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Depth Anything 3 Metric Large en la informacion proporcionada. Se trata de un modelo de vision para estimacion de profundidad monoculo con salida en unidades metricas (metros), disenado especificamente para escenas de interior. El modelo base es depth-anything/DA3METRIC-LARGE, y esta ficha corresponde a su cuantizacion Q8_0 realizada por strangelab para el runtime depth-anything.cpp.

La model card indica que la salida del modelo requiere conocer la distancia focal de la camara para convertir la profundidad a metros, lo que implica que el modelo produce una profundidad relativa o normalizada que se escala con la calibracion de la camara. No se han publicado datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO (no aplicables a un modelo de vision). Tampoco se detallan innovaciones tecnicas como atencion lineal o decodificacion especulativa.

## Capacidades

- Estimacion de profundidad metrica monoculo a partir de una unica imagen de interior.
- Salida en formato PFM (float map) con filas almacenadas de abajo arriba.
- Ejecucion en CPU mediante depth-anything.cpp, sin necesidad de GPU.
- Conversion a metros mediante la distancia focal de la camara (correccion de camara).
- Inferencia con numero configurable de hilos (ejemplo con 4 hilos).
- No es un modelo de texto: no soporta generacion de lenguaje, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni capacidades de audio o vision multimodal mas alla de la profundidad.

## Casos de uso

- Robotica de interior de bajo coste: el modelo estima la profundidad de obstaculos y superficies a partir de la camara monocular de un robot, con 449,6 MB de peso y 806 MB de pico de memoria, lo que permite ejecutarlo en una CPU integrada sin GPU dedicada.
- Navegacion asistida para personas con discapacidad visual: se puede integrar en un dispositivo portatil que capture imagenes y calcule distancias a objetos cercanos, usando la comprobacion de profundidad inferior a dos metros (729 aciertos de 759 puntos validos en el conjunto de prueba).
- Realidad aumentada en interiores: la profundidad metrica permite colocar objetos virtuales a distancias fisicas correctas en escenas capturadas con una sola camara, siempre que se conozca la focal.
- Escaneo y modelado 3D de habitaciones: a partir de fotografias individuales se generan mapas de profundidad que alimentan pipelines de reconstruccion de mallas o nubes de puntos para arquitectura e interiorismo.
- Automatizacion de inspeccion de interiores: en procesos de evaluacion de espacios (por ejemplo, deteccion de obstaculos o medicion de distancias en pasillos y salas), el modelo ofrece estimaciones con un error medio del 7,24 % y 3,32 s por imagen en CPU.
- Prototipado en el borde sin GPU: desarrolladores que necesitan validar ideas de profundidad en portatiles o dispositivos ARM pueden usar este GGUF con depth-anything.cpp, con un coste de descarga de 449,6 MB frente a 1.336,7 MB del F32.
- Comparacion de calidades en pipelines de vision: el modelo sirve como referencia cuantizada para evaluar el impacto de la cuantizacion en tareas de profundidad, dado que el error medio apenas cambia (-0,009 puntos porcentuales respecto a F32).

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card, sobre 24 habitaciones de NYUv2 (una imagen por habitacion), cuatro hilos de CPU en Apple M4:

| Modelo | Tamano (MB) | Error absoluto relativo medio | Tiempo mediano (s) | Memoria pico mediana (MB) | Aciertos < 2 m (de 759) |
|---|---:|---:|---:|---:|---:|
| DA3 Metric Large Q8_0 | 449,6 | 7,24 % | 3,320 | 806 | 729 |
| DA3 Metric Large F32 | 1.336,7 | 7,25 % | 6,235 | 1.694 | 727 |
| V2 Hypersim Large Q8_0 | 454,2 | 23,77 % | 5,690 | 957 | 655 |
| V2 Hypersim Small Q8_0 | 36,8 | 23,94 % | 0,695 | 233 | 664 |

Datos adicionales declarados: el ahorro de peso respecto a F32 es del 66,36 %; el mayor incremento de error en una habitacion frente a F32 es de 0,1571 puntos porcentuales; el error absoluto relativo de Q8 sin correccion de camara es del 27,988 %; el fichero Q8_0 ocupa 449.615.904 bytes y el F32 1.336.711.232 bytes. La comparacion con F32 se hizo con 95 % de intervalo emparejado de -0,039 a +0,020 puntos porcentuales y 10.000 remuestreos. Los resultados describen una unica camara de interior.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo esta pensado para CPU. El fichero Q8_0 ocupa 449,6 MB en disco.
- Memoria RAM: pico mediano de proceso de 806,21 MB en Q8_0 (frente a 1.693,74 MB en F32) segun las pruebas del autor.
- GPU recomendadas: no aplica para este runtime (depth-anything.cpp es CPU); no se dispone de datos de rendimiento en GPU.
- Cabe en cualquier CPU moderna: el ejemplo del autor usa cuatro hilos en Apple M4.
- Opciones de despliegue: depth-anything.cpp (da3-cli), con compilacion desde el repositorio localai-org/depth-anything.cpp.
- Latencia y throughput: 3,32 s por imagen en Q8_0 con cuatro hilos en Apple M4 (incluyendo carga); 6,235 s en F32. No se dispone de datos de throughput para otros procesadores.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Error medio | Licencia |
|---|---|---:|---:|---:|---|
| DA3 Metric Large Q8_0 (este) | 334.171.394 | GGUF Q8_0 | 449,6 MB | 7,24 % | Apache 2.0 |
| DA3 Metric Large F32 | 334.171.394 | F32 | 1.336,7 MB | 7,25 % | Apache 2.0 |
| V2 Hypersim Large Q8_0 | no disponible | GGUF Q8_0 | 454,2 MB | 23,77 % | no disponible |
| V2 Hypersim Small Q8_0 | no disponible | GGUF Q8_0 | 36,8 MB | 23,94 % | no disponible |

La comparativa se limita a las alternativas incluidas en la model card. No se dispone de datos de otros modelos de profundidad metrica (como Depth Anything V2 metrico en otros formatos) en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere conocer la distancia focal de la camara para convertir la salida a metros; sin esa correccion el error absoluto relativo sube al 27,988 %.
- Los resultados se han medido con una unica camara de interior y 24 habitaciones de NYUv2; no hay garantia de generalizacion a otras camaras, escenas exteriores u otros dominios.
- El modelo esta orientado a interiores; su comportamiento en escenas exteriores no esta documentado.
- Al ser un modelo de vision, no soporta texto, idiomas, tool calling ni agentes; no es adecuado para tareas linguisticas.
- Riesgo de alucinacion en profundidad: en superficies reflectantes, transparentes o con poca textura la estimacion puede ser incorrecta; no se han publicado analisis especificos de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el runtime depth-anything.cpp deben verificarse por separado (el runtime no tiene licencia indicada en la informacion disponible).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicacion reciente sin validacion comunitaria.
- Los benchmarks declarados por el autor estan marcados como no verificados (verified: false).
- La salida PFM almacena las filas de abajo arriba, lo que exige invertir la imagen al integrarla en pipelines que esperen el orden habitual.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Depth-Anything-3-Metric-Large-GGUF-Q8
- Modelo base: https://huggingface.co/depth-anything/DA3METRIC-LARGE
- Runtime depth-anything.cpp: https://github.com/localai-org/depth-anything.cpp/tree/14f7461d1f704761a038ac9f50dbde8fdb7275e2
- Fichero F32 de referencia: https://huggingface.co/mudler/depth-anything.cpp-gguf/tree/c6777c9f402fc5e2b840c0e5ac42ef1286763547
- Dataset NYUv2 usado: https://huggingface.co/datasets/dronefreak/NYUv2/tree/c459ef3391e7ae3c912b4aee49d6772660e4ddb4
- Protocolo de comparacion: https://huggingface.co/strangelab/Depth-Anything-3-Metric-Large-GGUF-Q8#room-test
