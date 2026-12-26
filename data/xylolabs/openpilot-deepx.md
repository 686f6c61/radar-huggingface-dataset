# Xylolabs/openpilot-DEEPX

## Resumen

openpilot-DEEPX es una colección de builds INT8 en formato DXNN v9 de los modelos de conducción autónoma y monitorización del conductor de [commaai/openpilot](https://github.com/commaai/openpilot), exportados para las NPU DEEPX DX-M1 por Xylolabs Inc. Incluye 71 ficheros repartidos en 63 carpetas por nombre en clave de versión, cubriendo desde `v0.8.0` hasta Scarab y Super Leicht 2, y está pensada para el repositorio [dx-openpilot](https://github.com/XylolabsInc/dx-openpilot).

El paquete resuelve un problema de despliegue concreto: ejecutar los modelos de openpilot sobre hardware NPU de bajo consumo en lugar de GPU, con cuantización INT8 y grafos compilados específicamente para DX-M1. La relevancia actual reside en que la documentación reporta tasas de 98-134 FPS en un único DX-M1 (PCIe Gen3 x4, firmware 2.7.6) para los modelos de conducción y monitorización, con cosenos de 0,991-0,999 frente al grafo FP16 ONNX de referencia en 30 fotogramas de un Kia EV6.

No se dispone de información sobre la arquitectura interna de los modelos subyacentes ni sobre el número de parámetros; el repositorio ocupa 2,6 GB y se distribuye con licencia MIT, pero con una advertencia explícita del autor sobre errores de velocidad de hasta 8,4 m/s (y hasta 15 m/s en los ficheros MinMax-300) en las builds de conducción a fecha de 24 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los modelos se distribuyen como grafos compilados DXNN v9 para NPU DEEPX DX-M1) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (los ficheros indicados como INT8 o INT8x2 y EMA-300; el autor recomienda usar los builds INT8 de dos partes en lugar de los MinMax-300) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | DXNN v9 (`.dxnn`); se menciona el grafo FP16 ONNX como referencia de comparación |

Datos adicionales del repositorio: 71 ficheros en 63 carpetas por nombre en clave, tamaño del repo 2,6 GB, librería declarada `dxrt`, 141 descargas y 0 likes en el momento de la consulta (actualizado el 2026-12-26).

## Arquitectura y entrenamiento

No se proporciona información sobre la arquitectura, el número de parámetros, la composición del dataset ni el proceso de entrenamiento de los modelos originales. Lo que sí documenta el autor es el pipeline de exportación propio (copyright de Jiyong Youn y Xylolabs Inc.): los modelos de commaai/openpilot se convierten a grafos DXNN v9 en INT8, en algunos casos divididos en dos partes ("two-part" / `int8x2`), y se compilan para la NPU DX-M1.

Como referencia de fidelidad numérica, el autor publica valores de similitud coseno frente al grafo FP16 ONNX sobre 30 fotogramas de un Kia EV6: 0,999410 (Crumbly Cheddar / Springbock / Scarab), 0,999417 (Smoked Cheddar), 0,999450 (Cheddar / Fairy Tale), 0,996608 (v0.11.2 y equivalentes) y 0,991424 (Super Leicht 2, monitorización del conductor). No se detalla si hubo cuantización consciente de los datos, calibración de rangos dinámicos ni otra técnica de optimización.

## Capacidades

- Inferencia de los modelos de conducción de openpilot (salida de trayectoria, velocidad y otros) sobre NPU DEEPX DX-M1.
- Inferencia del modelo de monitorización del conductor (DM) en su build más reciente, Super Leicht 2.
- Ejecución en dos runtimes: DEEPX DX-RT 3.5.0 (driver 2.7.0) y `dx-open-runtime` (`dxm1-open` 3.0.0 y 3.2.3, con firmware 2.8.1 en los builds de dos partes).
- Ejecución en un único acelerador DX-M1 con un throughput documentado de 76,76-134,07 FPS en streaming único, con latencia NPU de 1,31-7,693 ms.
- Compatibilidad con múltiples versiones de openpilot: desde `v0.8.0`, v0.11.2 (Light-speed 2, Flip Flop, MD v3, Mountain Dew, Cinque v3), Cheddar, Fairy Tale, Smoked Cheddar, Springbock, Crumbly Cheddar, Scarab y Super Leicht 2.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo: son modelos específicos de tarea, no modelos de propósito general.

## Casos de uso

- Sustitución de GPU en un vehículo o banco de pruebas: desplegar los modelos de conducción de openpilot sobre una NPU DX-M1 en lugar de una GPU de escritorio o embebida, aprovechando el consumo reducido del acelerador y las tasas de 105-134 FPS documentadas.
- Monitorización del conductor en tiempo real: usar `dmonitoring_super-leicht-2_ema300.dxnn`, que reporta 98,46 FPS en `dx-open-runtime` y 76,76 FPS en DX-RT con 1,31 ms de NPU, suficiente para inferencia por fotograma en un flujo de cámara interior.
- Investigación y reproducción de versiones de openpilot: las 63 carpetas por nombre en clave permiten ejecutar la misma versión de openpilot sobre hardware DX-M1 y comparar resultados entre versiones (v0.11.2, Cheddar, Scarab, etc.).
- Integración en el stack dx-openpilot: el paquete está pensado como fuente de pesos para ese repositorio, de modo que cualquier pipeline que consuma DXNN v9 puede cargar los ficheros directamente con la librería `dxrt`.
- Evaluación de cuantización INT8 en hardware NPU: los pares de builds (MinMax-300 frente a INT8 de dos partes) permiten estudiar el impacto de la cuantización sobre las salidas del modelo usando los cosenos publicados y las métricas de simulación del autor.
- Sistemas embebidos de bajo consumo en prototipos de ADAS: el formato DXNN v9 está compilado para DX-M1, lo que simplifica el despliegue en placas con PCIe Gen3 x4 sin necesidad de herramientas de conversión adicionales.
- Validación de seguridad previa a despliegue: antes de usar cualquier build de conducción es imprescindible ejecutar la simulación de tarjeta indicada por el autor, dado el error de velocidad documentado (hasta 8,4 m/s en v0.11.2 y 15 m/s en MinMax-300), lo que convierte el paquete en un caso de uso de verificación más que de producción directa.

## Benchmarks y rendimiento

El autor publica un benchmark de streaming único en un DX-M1 (PCIe Gen3 x4, firmware 2.7.6, host AMD Ryzen 5 9600X) sobre dos runtimes. Los builds de dos partes se evaluaron en `dxm1-open` 3.2.3 con firmware 2.8.1.

| Modelo | Tarea | DXNN | DX-RT FPS | dx-open-runtime FPS | NPU (ms) | Coseno EV6 | Error de velocidad |
|---|---|---|---:|---:|---:|---:|---:|
| Crumbly Cheddar (= Springbock, Scarab) | Conducción | INT8, dos partes | - | 105,54 | 7,662 | 0,999410 | hasta 7,2 m/s |
| Smoked Cheddar | Conducción | INT8, dos partes | - | 105,66 | 7,665 | 0,999417 | hasta 7,2 m/s |
| Cheddar (= Fairy Tale) | Conducción | INT8, dos partes | - | 105,46 | 7,693 | 0,999450 | hasta 4,6 m/s |
| v0.11.2 (= Light-speed 2, Flip Flop, MD v3, Mountain Dew, Cinque v3) | Conducción | INT8, dos partes | - | 134,07 | 5,685 | 0,996608 | hasta 8,4 m/s |
| Super Leicht 2 (último DM) | Monitorización del conductor | EMA-300 | 76,76 | 98,46 | 1,31 | 0,991424 | no aplica |

Notas: los cosenos se calcularon frente al grafo FP16 ONNX sobre 30 fotogramas de un Kia EV6. La columna DX-RT solo tiene dato para Super Leicht 2; el resto aparece con guion. El autor advierte que el coseno del EV6 oculta el error de velocidad publicado en el aviso de problemas conocidos (hasta 15 m/s en los ficheros MinMax-300).

## Requisitos de hardware

- Acelerador destino: NPU DEEPX DX-M1, conectada por PCIe Gen3 x4. Todos los benchmarks publicados se tomaron sobre un único DX-M1.
- Host de referencia: AMD Ryzen 5 9600X con firmware 2.7.6 (y 2.8.1 para builds de dos partes).
- VRAM/DRAM: no disponible. El autor no publica el consumo de memoria del DX-M1 ni del host.
- GPUs: no aplica; el paquete está compilado para NPU DX-M1 y no se documenta ejecución en GPU comercial (RTX 4090, A100, H100, etc.).
- Runtimes de despliegue: DEEPX DX-RT 3.5.0 con driver 2.7.0 y `dx-open-runtime` (`dxm1-open` 3.0.0, 3.2.3). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput y latencia: entre 76,76 y 134,07 FPS en streaming único, con tiempos de NPU de 1,31 ms (Super Leicht 2) a 7,693 ms (Cheddar / Fairy Tale).
- Almacenamiento: repositorio de 2,6 GB; los ficheros concretos se descargan individualmente (por ejemplo, `driving/scarab/driving_scarab_iqr300.dxnn`).

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. Los únicos puntos de comparación que aparecen en la model card son internos: los distintos builds del mismo paquete comparten grafo subyacente (Scarab, Crumbly Cheddar y Springbock comparten un INT8 de dos partes; Cheddar y Fairy Tale comparten otro), y se comparan dos runtimes (DX-RT y dx-open-runtime). Frente a los modelos originales de commaai/openpilot no se ofrecen métricas comparativas de rendimiento ni de precisión más allá del coseno EV6.

## Limitaciones y advertencias

- Problema conocido y grave en las builds de conducción (24-12-2026): no es fiable la salida de velocidad. En la simulación de tarjeta del autor el error llega a 8,4 m/s con v0.11.2, 7,2 m/s con Springbock y Smoked Cheddar, 4,6 m/s con Cheddar y 15 m/s con los ficheros MinMax-300. El autor advierte explícitamente de que el coseno EV6 enmascara este error.
- El paquete recomienda usar los builds INT8 de dos partes (Scarab / Crumbly Cheddar / Springbock / Cheddar / Fairy Tale) y no los MinMax-300.
- Licencia MIT para el modelo y los scripts, pero los modelos originales son de commaai/openpilot (Copyright (c) 2018, Comma.ai, Inc., MIT); es obligatorio respetar ambas atribuciones.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd. DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- No se documentan sesgos, idiomas soportados, ventana de contexto ni riesgo de alucinación: son modelos de regresión perceptual, no generativos, por lo que esos riesgos no aplican en el sentido habitual, pero tampoco hay evaluación de seguridad de conducción publicada.
- Dependencia de versiones concretas de firmware y runtime: los benchmarks de dos partes requieren `dxm1-open` 3.2.3 y firmware 2.8.1; los de DX-RT, driver 2.7.0 y DX-RT 3.5.0. Funcionar en otras combinaciones no está verificado en la información disponible.
- Datos ausentes: pipeline declarado como no disponible, idiomas no disponibles, descargas y likes muy bajos (141 descargas y 0 likes) a fecha de la consulta, lo que implica poca validación externa.
- Changelog mínimo: la única entrada es "Cheddar and Fairy Tale rebuilt" el 2026-12-26, sin detallar qué cambió respecto a las builds anteriores.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-DEEPX
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/openpilot-deepx/
- Repositorio dx-openpilot: https://github.com/XylolabsInc/dx-openpilot
- Repositorio tensix-bfp-gptq (logotipos y scripts): https://github.com/XylolabsInc/tensix-bfp-gptq
- Repositorio commaai/openpilot (upstream): https://github.com/commaai/openpilot
- Índice de benchmarks citado en la model card: BENCHMARKS.md (ruta relativa dentro del repo)
- Licencia MIT de los modelos upstream: LICENSE (ruta relativa dentro del repo)
