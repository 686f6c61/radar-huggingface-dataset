# Xylolabs/openpilot-DX-M1

## Resumen

Xylolabs/openpilot-DX-M1 es un paquete de 71 archivos de modelos convertidos y cuantizados a INT8 en formato DXNN v9, preparados para ejecutarse en las NPU DEEPX DX-M1. Los modelos proceden del proyecto de conduccion asistida commaai/openpilot y cubren dos tareas: conduccion (prediccion de trayectoria y velocidad) y monitorizacion del conductor (driver monitoring). En concreto, la ficha del autor describe una coleccion de builds que abarcan desde la version v0.8.0 hasta las variantes Scarab y Super Leicht 2, organizadas en 63 carpetas con nombre en clave.

El modelo se distribuye a traves de la libreria dxrt y del repositorio asociado dx-openpilot, y ocupa 1,9 GB. No se trata de un modelo con pesos en safetensors o GGUF ni de una arquitectura de lenguaje: son modelos de vision embebidos en openpilot exportados a DXNN, con cuantizacion de enteros de 8 bits (INT8, algunas variantes en dos partes o con esquema EMA-300), pensados para inferencia en tiempo real sobre un sistema en chip o tarjeta de aceleracion dedicada.

Su relevancia es especifica: permite ejecutar la pila de modelos de openpilot sobre NPUs DEEPX DX-M1 en lugar de GPUs, algo relevante para despliegues embebidos de bajo consumo en automocion. La licencia MIT facilita el uso comercial, aunque el propio autor advierte de un fallo conocido en la salida de velocidad de los builds de conduccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos de vision de openpilot exportados a DXNN v9 (no disponible el detalle interno de la red) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelos perceptivos, no de lenguaje) |
| Tipos de cuantizacion | INT8; variantes en dos partes (two-part) y esquema EMA-300 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | DXNN v9 (dxrt) |

## Arquitectura y entrenamiento

No se han publicado detalles sobre la arquitectura interna de las redes en la informacion proporcionada. Lo que si se indica es el origen y el proceso de adaptacion: los modelos base pertenecen a commaai/openpilot y han sido exportados y empaquetados para la NPU DEEPX DX-M1 en formato DXNN v9 con cuantizacion INT8. Los ficheros se agrupan por build y tarea: conduccion (`driving/...`) y monitorizacion del conductor (`dmonitoring/...`), con 71 archivos repartidos en 63 carpetas de nombre en clave que cubren desde v0.8.0 hasta Scarab y Super Leicht 2.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre procesos de RLHF o DPO, lo cual es coherente con modelos perceptivos mas que generativos. Tampoco se documentan innovaciones tecnicas en la arquitectura; el trabajo de Xylolabs se centra en la exportacion, cuantizacion y empaquetado, atribuido en la model card a Jiyong Youn (hletrd) y Xylolabs Inc.

## Capacidades

- Prediccion de trayectoria y velocidad para conduccion asistida (tarea "driving").
- Monitorizacion del conductor a partir de imagenes de cabina (tarea "dmonitoring"), con la variante Super Leicht 2 como la mas reciente.
- Ejecucion en NPU DEEPX DX-M1 con cuantizacion INT8 para inferencia en tiempo real.
- Integracion con el runtime dx-openpilot mediante la libreria dxrt.
- Soporte de variantes especificas por version de openpilot (de v0.8.0 a Scarab y Super Leicht 2).
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes ni multilingues; no son modelos de lenguaje.

## Casos de uso

- Ejecucion de openpilot sobre hardware con NPU DEEPX DX-M1: sustituir la GPU por la NPU en un kit de conduccion asistida, usando los archivos DXNN de la carpeta `driving/` para la prediccion de trayectoria y los de `dmonitoring/` para la vigilancia del conductor.
- Validacion y simulacion offline: cargar los ficheros DXNN en un entorno de pruebas con dx-openpilot para comparar la salida frente a la version original de openpilot (por ejemplo, mediante la metrica EV6 cosine que reporta el autor).
- Prototipado de sistemas de monitorizacion de conductor en vehiculos de pruebas: la variante Super Leicht 2 con esquema EMA-300 ofrece 98,46 FPS con dx-open-runtime, adecuada para captura de camara en tiempo real.
- Investigacion de cuantizacion INT8 en redes de conduccion: el paquete incluye variantes de cuantizacion (two-part, EMA-300, MinMax-300) que permiten estudiar el impacto de cada esquema en metricas como la metrica coseno EV6 y el error de velocidad.
- Benchmarking de NPUs DEEPX: comparar DX-RT FPS frente a dx-open-runtime FPS y latencia en milisegundos de la NPU, como muestra la tabla de benchmarks del autor (por ejemplo, 105,54 FPS en Crumbly Cheddar frente a 76,76 FPS en Super Leicht 2 con DX-RT).
- Integracion en pipelines de pruebas de registro de conduccion: reproducir "card simulation" sobre datos grabados para detectar regresiones entre builds, tal como el autor documenta en su changelog.

## Benchmarks y rendimiento

Los datos publicados por el autor se refieren a una tarjeta DX-M1 M.2 con CPU AMD Ryzen 5 9600X:

| Modelo | Tarea | DXNN | DX-RT FPS | dx-open-runtime FPS | NPU (ms) | EV6 Cosine |
|---|---|---|---:|---:|---:|---:|
| Crumbly Cheddar (= Springbock, Scarab) | Driving | INT8, two-part | - | 105,54 | 7,662 | 0,999410 |
| Smoked Cheddar | Driving | INT8, two-part | - | 105,66 | 7,665 | 0,999417 |
| Cheddar (= Fairy Tale) | Driving | INT8, two-part | - | 105,46 | 7,693 | 0,999450 |
| v0.11.2 (= Light-speed 2, Flip Flop, MD v3, Mountain Dew, Cinque v3) | Driving | INT8, two-part | - | 134,07 | 5,685 | 0,996608 |
| Super Leicht 2 (ultimo DM) | Driver monitoring | EMA-300 | 76,76 | 98,46 | 1,31 | 0,991424 |

No se han publicado en la informacion disponible datos de benchmarks estandar como MMLU, HumanEval o GSM8K, ya que no son modelos de lenguaje. El autor advierte de que la salida de velocidad de los builds de conduccion presenta errores de hasta 8,4 m/s en v0.11.2, 7,2 m/s en Springbock y Smoked Cheddar, 4,6 m/s en Cheddar y 15 m/s en los archivos MinMax-300, y recomienda no usar estos ultimos.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1, en formato tarjeta M.2 (el benchmark del autor usa una DX-M1 M.2 sobre Ryzen 5 9600X).
- VRAM estimada: no disponible; la inferencia se ejecuta en memoria de la NPU, no en GPU.
- GPU recomendadas: no aplica; el paquete esta pensado para la NPU DX-M1 y no se documenta ejecucion en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible; el destino declarado es la NPU DX-M1.
- Opciones de despliegue: runtime DX-RT y dx-open-runtime mediante la libreria dxrt, junto con el proyecto dx-openpilot.
- Latencia y throughput estimados: segun los benchmarks del autor, 1,31 ms por inferencia en Super Leicht 2 con 76,76 FPS (DX-RT) y 98,46 FPS (dx-open-runtime); en conduccion, 5,685 ms y 134,07 FPS para v0.11.2, y 7,66-7,69 ms y 105,46-105,66 FPS para las variantes Cheddar/Springbock.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/openpilot-DX-M1 (INT8 DXNN v9) | No disponible | No aplica | Hasta 134,07 FPS en DX-M1; EV6 cosine 0,9914-0,99945 | MIT | Hugging Face (dxrt) |
| commaai/openpilot (modelos originales) | No disponible | No aplica | No disponible en este paquete | MIT | Repositorio commaai/openpilot |
| Modelos openpilot para otras plataformas de aceleracion | No disponible | No aplica | No disponible | No disponible | No disponible |

La comparativa se limita a los modelos originales de openpilot frente a sus builds DXNN para DX-M1; no se dispone de datos de rendimiento de modelos equivalentes en otras NPUs o GPUs en la informacion proporcionada.

## Limitaciones y advertencias

- Fallo conocido en la salida de velocidad de los builds de conduccion: errores de hasta 8,4 m/s en v0.11.2, 7,2 m/s en Springbock y Smoked Cheddar, 4,6 m/s en Cheddar y 15 m/s en los archivos MinMax-300; el autor recomienda no confiar en la salida de velocidad y no usar los MinMax-300.
- La metrica coseno EV6 enmascara el error de velocidad, segun el propio autor, por lo que no debe usarse como unica referencia de calidad.
- No disponible informacion sobre sesgos, idiomas ni comportamiento fuera de las condiciones de entrenamiento.
- Requiere hardware especifico (NPU DEEPX DX-M1) y la libreria dxrt; no es un modelo portable a otros runtimes sin reconversion.
- Aunque la licencia es MIT, el proyecto es una iniciativa comunitaria independiente, no afiliada ni patrocinada por DEEPX Co., Ltd.
- Los archivos se actualizan con frecuencia (reemplazos documentados el 2026-12-26 en Cheddar y Fairy Tale), lo que implica riesgo de fijar versiones y validar antes de produccion.
- No es un modelo de lenguaje: no soporta generacion de texto, razonamiento, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-DEEPX
- Guia del modelo en el Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-deepx/
- Repositorio dx-openpilot: https://github.com/XylolabsInc/dx-openpilot
- Repositorio commaai/openpilot: https://github.com/commaai/openpilot
- Repositorio tensix-bfp-gptq (recursos de marca de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Metodologia de benchmarks (referenciada en la model card): BENCHMARKS.md
- Licencia: LICENSE
