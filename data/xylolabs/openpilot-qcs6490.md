# Xylolabs/openpilot-QCS6490

## Resumen
Xylolabs/openpilot-QCS6490 es un paquete de modelos ONNX compilados para el Hexagon HTP v68 del Qualcomm QCS6490, orientados a la conduccion asistida de openpilot. No es un modelo generativo ni de lenguaje: agrupa los checkpoints de vision, politica, planificacion y monitorizacion del conductor de commaai/openpilot convertidos a binarios QNN con cuantizacion W8A16 y W8A8.

El repositorio cubre los checkpoints estandar de openpilot desde la version v0.8.0 hasta Scarab, Super Leicht 2 y los 19 modelos de conduccion de Chestnut, con un total de 195 archivos ONNX (168 de conduccion y 27 de monitorizacion del conductor) y 372 binarios. El modelo mas pequeno es de 6,0 MB (Super Leicht 2, monitorizacion) y el mayor de 444,9 MB (Impala, Chestnut large).

Su relevancia actual radica en que permite ejecutar la red neuronal de openpilot en hardware embebido con aceleracion Hexagon a tasas de 150-156 FPS en modelos de conduccion de 42,7 MB y de 237 FPS en el modelo de vision CD210/POP, con coseno respecto a FP32 superior a 0,999 en la mayoria de los builds medidos.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales convolucionales y de tipo politica/visibilidad de openpilot, exportadas a formato QNN Hexagon HTP v68 |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (modelos de vision y politica por fotograma) |
| Tipos de cuantizacion | W8A16 y W8A8 (enteros de 8 bits con activaciones de 16 o 8 bits) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX y binarios QNN Hexagon HTP v68 (soC_model=93, vtcm_mb=2) |

## Arquitectura y entrenamiento
El paquete no entrena modelos nuevos: compila y cuantiza los checkpoints entrenados por commaai/openpilot para el acelerador Hexagon HTP v68 del SoC QCS6490, con `soc_model=93` y 2 MB de VTCM configurados. Cada modelo se exporta en dos variantes, W8A16 (pesos de 8 bits, activaciones de 16) y W8A8 (pesos y activaciones de 8 bits), y se ejecuta mediante ONNX Runtime 1.32.0 con `onnxruntime-qnn` 2.9.0 y QNN 2.53.0.

La calibracion de la cuantizacion se realizo sobre rutas de comma 3X y los modelos se evaluaron frente a la referencia FP32 de ONNX Runtime sobre fotogramas sin usar de un Kia EV6. Los scripts de empaquetado y exportacion QNN son de Jiyong Youn (hletrd) y Xylolabs Inc., bajo licencia MIT heredada de commaai/openpilot.

## Capacidades
- Inferencia de vision para conduccion: deteccion de carriles, trayectorias y elementos del entorno a partir de la camara frontal.
- Politica de conduccion: generacion de acciones de control y trayectorias planificadas a partir de la salida de vision.
- Monitorizacion del conductor: modelos ligeros (6,0 MB) para deteccion de distracciones y estado del conductor.
- Exportacion a binarios QNN ejecutables en el Hexagon HTP v68 del QCS6490.
- Dos modos de cuantizacion (W8A16 y W8A8) con fidelidad numerica verificada frente a FP32.
- Ejecucion en Python mediante `run_openpilot_qc.py` con `onnxruntime-qnn`.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso
- Conduccion asistida en hardware embebido: ejecutar la red de openpilot en una placa QCS6490 DragonWing a 150-160 FPS con modelos de 42,7 MB, suficiente para el bucle de control en tiempo real.
- Desarrollo de pipelines de conduccion autonoma: usar los binarios como referencia cuantizada para validar la precision numerica frente a FP32 en rutas reales.
- Monitorizacion del conductor: desplegar Super Leicht 2 (6,0 MB) que alcanza 307 FPS en W8A16 y 482,6 FPS en W8A8 para deteccion de fatiga y distraccion.
- Evaluacion comparativa de versiones de openpilot: comparar builds de Chestnut, Scarab o Impala con metricas de coseno y latencia medidas en el mismo SoC.
- Prototipado de sistemas ADAS de consumo: aprovechar modelos de 7,2 a 42,7 MB con latencias de 0,75-6,63 ms para reducir requisitos de VRAM y potencia.
- Integracion en sistemas de registro o simulacion: procesar fotogramas offline a menor coste computacional usando la variante W8A8.
- Investigacion de cuantizacion en NPUs: disponer de pares W8A16/W8A8 calibrados y puntuados en silicio para estudiar el impacto de la precision en tareas de vision.

## Benchmarks y rendimiento
Resultados medidos en una placa QCS6490 DragonWing (Hexagon HTP v68, modo burst, ONNX Runtime 1.32.0, `onnxruntime-qnn` 2.9.0, QNN 2.53.0), consumo `sess.run` en estado estacionario con I/O float32 y coseno frente a FP32 sobre fotogramas de Kia EV6:

| Modelo | Fecha | Tamano W8A16 | W8A16 QCS6490 | Cos W8A16 | W8A8 QCS6490 |
| --- | --- | ---: | ---: | ---: | ---: |
| Impala (Chestnut large) | 2026-12-17 | 444,9 MB | 10,2 FPS (98,29 ms) | 0,9995 | no disponible |
| Chestnut big (15 builds) | 2026-12 | 444,7-446,1 MB | 11,9-12,0 FPS (83,1-84,2 ms) | 0,9997-0,9998 | no disponible |
| Chestnut 26ada517 | 2026-12 | 42,7 MB | 154,8 FPS (6,46 ms) | 0,9994 | 237,8 FPS (4,21 ms) |
| Scarab (latest driving) | 2026-12-14 | 42,7 MB | 150,9 FPS (6,63 ms) | 0,9998 | 247,1 FPS (4,05 ms) |
| Springbock / Crumbly Cheddar | 2026-11-25 | 42,7 MB | 156,0 FPS (6,41 ms) | 0,9998 | 246,4 FPS (4,06 ms) |
| Smoked Cheddar | 2026-11-24 | 42,7 MB | 160,2 FPS (6,24 ms) | 0,9998 | 203,7 FPS (4,91 ms) |
| Rebellious Hope | 2026-07-27 | 55,4 MB | 115,7 FPS (8,64 ms) | 0,9998 | 168,7 FPS (5,93 ms) |
| CD210 / POP (vision) | 2026-04-12 | 30,7 MB | 237,0 FPS (4,22 ms) | 0,9990 | 319,8 FPS (3,13 ms) |
| CD210 / POP (policy) | 2026-04-12 | 7,2 MB | 1133,0 FPS (0,88 ms) | 0,9997 | 1326,0 FPS (0,75 ms) |
| Super Leicht 2 (latest DM) | 2026-11-15 | 6,0 MB | 307,0 FPS (3,26 ms) | 0,9954 | 482,6 FPS (2,07 ms) |
| Super Leicht | 2026-09-18 | 6,0 MB | 288,6 FPS (3,46 ms) | 0,9971 | 488,7 FPS (2,05 ms) |

Problema conocido: el build de conduccion v0.11.2 no alcanza precision suficiente; su coseno frente a FP32 es de 0,8208 en W8A16 y 0,8784 en W8A8 sobre fotogramas de Kia EV6, por lo que no se recomienda su uso.

## Requisitos de hardware
- Plataforma objetivo: Qualcomm QCS6490 con Hexagon HTP v68 (probado en DragonWing con `soc_model=93` y `vtcm_mb=2`).
- Memoria: no se indica VRAM; el modelo mayor ocupa 444,9 MB en W8A16 y el conjunto de llaves puede cargarse por separado.
- GPU: no aplica; la inferencia se realiza en el NPU Hexagon, no en una GPU.
- Compatibilidad con GPU de consumo: no disponible; el repositorio esta orientado a QNN y no documenta ejecucion en RTX o similares.
- Despliegue: paquetes `onnxruntime`, `onnxruntime-qnn`, `numpy` y `huggingface-hub`; scripts en Python con `run_openpilot_qc.py`.
- Latencia medida: de 0,75 ms (CD210/POP policy W8A8, 1326 FPS) a 98,29 ms (Impala W8A16, 10,2 FPS); marco de 4 a 6 ms para los modelos de conduccion de 42,7 MB.
- Tamaño total del repositorio: 18,4 GB.

## Comparativa con modelos similares
| Modelo | Tamano | Plataforma | Modo de cuantizacion | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Xylolabs/openpilot-QCS6490 | 6,0-444,9 MB | QCS6490 Hexagon HTP v68 | W8A16 y W8A8 | MIT | Hugging Face |
| commaai/openpilot (original) | No disponible | Varias (GPU/CPU) | No disponible | MIT | GitHub |
| Modelos ONNX FP32 de openpilot | No disponible | ONNX Runtime generico | FP32 | MIT | GitHub |

No se han identificado en la informacion proporcionada otros paquetes QNN equiparables para QCS6490; la comparativa con modelos del mismo tipo en otras plataformas no esta disponible.

## Limitaciones y advertencias
- El build v0.11.2 de conduccion tiene una fidelidad insuficiente (coseno 0,8208 en W8A16 y 0,8784 en W8A8) y no debe usarse.
- Los modelos estan atados al SoC QCS6490, `soc_model=93` y `vtcm_mb=2`; otros SoC Qualcomm requieren recompilacion.
- No es un modelo de lenguaje: carece de capacidades de generacion de texto, agentes o tool calling, por lo que no sirve para tareas conversacionales.
- Riesgo de alucinacion no aplicable en el sentido habitual, pero la cuantizacion introduce errores numericos que pueden afectar a la deteccion de riesgos.
- La evaluacion se limita a fotogramas de un Kia EV6 y rutas de comma 3X; el rendimiento puede diferir en otras condiciones de iluminacion, clima o paises.
- No se documenta el comportamiento fuera de las rutas de calibracion ni los idiomas de las senales de trafico.
- Licencia MIT, pero los scripts y el empaquetado estan atribuidos a Jiyong Youn (hletrd) y Xylolabs Inc.
- El proyecto es independiente; no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/openpilot-QCS6490
- Repositorio de scripts de exportacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Openpilot (commaai): https://github.com/commaai/openpilot
- Paquetes de ejecucion: `pip install onnxruntime onnxruntime-qnn numpy huggingface-hub`
- Benchmarks completos: BENCHMARKS.md (en el repositorio de Hugging Face)
- Licencia: LICENSE (MIT) y NOTICE en el repositorio de Hugging Face
