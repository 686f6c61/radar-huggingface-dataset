# Xylolabs/openpilot-QC

## Resumen

openpilot-QC es una coleccion de binarios de contexto precompilados para el Hexagon HTP v68 de Qualcomm (`QNN`, variantes `W8A16` y `W8A8`, con `soc_model=93` y `vtcm_mb=2`) generados a partir de los checkpoints ONNX de la plataforma de conduccion asistida open source `commaai/openpilot`. El paquete cubre todas las versiones estandar desde `v0.8.0` hasta `Scarab`, `Super Leicht 2` y los 19 modelos de conduccion de Chestnut publicados en Hugging Face: 195 ficheros ONNX (168 de conduccion y 27 de monitorizacion del conductor) y 372 binarios compilados, todos medidos sobre hardware real QCS6490 DragonWing.

Lo desarrolla Xylolabs (con scripts de empaquetado y exportacion QNN de Jiyong Youn) y resuelve un problema muy concreto de despliegue: llevar los modelos de conduccion de openpilot a aceleradores NPU de Qualcomm con cuantizacion calibrada sobre rutas reales de comma 3X y validada contra la referencia FP32 en fotogramas de Kia EV6 no vistos durante la calibracion.

Es relevante porque permite ejecutar el pipeline completo de percepcion y politica a velocidades muy superiores a las de tiempo real en un SoC de gama media (hasta 1326 FPS en la politica CD210/POP en `W8A8` y 247 FPS en el modelo de conduccion Scarab), con ficheros listos para usar mediante `onnxruntime-qnn` y licencia MIT heredada de openpilot. No se dispone de informacion sobre arquitectura interna, numero de parametros ni ventana de contexto, ya que los artefactos publicados son binarios compilados y ONNX, no pesos de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (redes neuronales ONNX de openpilot compiladas a binarios de contexto QNN para Hexagon HTP v68) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A16 y W8A8 (cuantizacion de peso a 8 bits; activaciones de 16 y 8 bits respectivamente) |
| Idiomas soportados | No disponible |
| Licencia | MIT (heredada de commaai/openpilot) |
| Formato de pesos | ONNX y binarios de contexto QNN compilados (372 binarios, 195 ficheros ONNX); tamano total del repositorio 18.4 GB |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de las redes (no se detalla si son convolucionales, transformers o hibridas). Lo que si se especifica es el proceso de despliegue: cada checkpoint ONNX estandar de openpilot (desde `v0.8.0` hasta `Scarab`, `Super Leicht 2` y los 19 modelos de conduccion de Chestnut) se compila a binarios de contexto QNN para el Hexagon Tensor Processor v68, con configuracion `soc_model=93`, `vtcm_mb=2` y modo `burst`, y en dos variantes de cuantizacion: `W8A16` y `W8A8`.

La calibracion se realiza sobre rutas de comma 3X y la fidelidad numerica se evalua contra la ejecucion FP32 de ONNX Runtime sobre fotogramas retenidos de un Kia EV6, midiendo la similitud coseno de las salidas. Los resultados publicados muestran similitudes coseno entre 0.9990 y 0.9998 en la mayoria de los modelos, con excepciones documentadas: Super Leicht 2 baja a 0.9954 en `W8A16` y el build de conduccion `v0.11.2` cae a 0.8208 (`W8A16`) y 0.8784 (`W8A8`), motivo por el que el autor lo marca como no apto para uso.

El paquete incluye 168 modelos ONNX de conduccion y 27 de monitorizacion del conductor, agrupados por pesos duplicados y con puntuaciones de silicio individuales recogidas en `BENCHMARKS.md`.

## Capacidades

- Inferencia de percepcion y politica de conduccion asistida sobre el pipeline de openpilot (modelos de conduccion: Impala, Chestnut, Scarab, Springbock, Crumbly Cheddar, Smoked Cheddar, Rebellious Hope, CD210/POP, entre otros).
- Monitorizacion del conductor (modelos Super Leicht y Super Leicht 2).
- Ejecucion acelerada en NPU Hexagon HTP v68 mediante `onnxruntime-qnn` (QNN 2.53.0, ONNX Runtime 1.32.0).
- Cuantizacion calibrada en dos modos (`W8A16` y `W8A8`) con fidelidad numerica verificada frente a FP32 (coseno 0.9990-0.9998 en los builds validos).
- Ejecucion en tiempo real y por encima de tiempo real en SoC QCS6490 DragonWing (desde 10.2 FPS en Impala Chestnut large hasta 1326 FPS en la politica CD210/POP).
- Script de ejecucion incluido (`run_openpilot_qc.py`) para pruebas de rendimiento con 100 iteraciones por defecto.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues: los artefactos son redes de percepcion/politica de conduccion, no modelos de lenguaje.

## Casos de uso

- Despliegue de openpilot en hardware Qualcomm: compilar y ejecutar el pipeline de conduccion asistida sobre el HTP v68 de un QCS6490 DragonWing usando los binarios precompilados y `onnxruntime-qnn`, evitando el proceso de compilacion QNN en el propio dispositivo.
- Validacion de versiones de openpilot en placa: comparar builds concretos (por ejemplo `Scarab` frente a `Springbock`) midiendo FPS y similitud coseno frente a FP32 sobre fotogramas reales, para decidir que version llevar a produccion.
- Deteccion de builds defectuosos antes de flashear: el repositorio documenta que `v0.11.2` obtiene coseno 0.8208/0.8784, lo que permite descartarlo sistematicamente mediante el script de evaluacion incluido.
- Prototipado de sistemas ADAS en vehiculos de desarrollo: usar el modelo CD210/POP, que ejecuta percepcion a 237-320 FPS y politica a 1133-1326 FPS, para disponer de margen computacional en bancos de pruebas con camaras de alta frecuencia.
- Monitorizacion del conductor en cabina: emplear Super Leicht 2 (6.0 MB, 307 FPS en `W8A16` y 482.6 FPS en `W8A8`) para tareas de atencion al conductor con huella de memoria minima y latencia inferior a 3.3 ms.
- Benchmarking de cuantizacion en NPU: usar las dos variantes (`W8A16` y `W8A8`) de los mismos modelos para cuantificar el compromiso entre velocidad (hasta un 50-60% mas de FPS en `W8A8`) y fidelidad numerica en silicio real.
- Integracion en pipelines de investigacion de conduccion autonoma: cargar los ONNX y binarios QNN en scripts propios para evaluar modelos de conduccion de la comunidad Chestnut sobre conjuntos de datos propios antes de adoptarlos.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos en una placa QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, ONNX Runtime 1.32.0 con `onnxruntime-qnn` 2.9.0 / QNN 2.53.0), como mediana de `sess.run` con E/S en float32, calibrados en rutas de comma 3X y evaluados frente a FP32 de ONNX Runtime en fotogramas retenidos de Kia EV6:

| Modelo | Fecha | Tamano W8A16 | W8A16 QCS6490 DragonWing | Cos W8A16 | W8A8 QCS6490 DragonWing |
|---|---|---:|---:|---:|---:|
| Impala (Chestnut large) | 2026-12-17 | 444.9 MB | 10.2 FPS (98.29 ms) | 0.9995 | no disponible |
| Chestnut big (15 builds) | 2026-12 | 444.7-446.1 MB | 11.9-12.0 FPS (83.1-84.2 ms) | 0.9997-0.9998 | no disponible |
| Chestnut 26ada517 | 2026-12 | 42.7 MB | 154.8 FPS (6.46 ms) | 0.9994 | 237.8 FPS (4.21 ms) |
| Scarab (ultimo modelo de conduccion) | 2026-12-14 | 42.7 MB | 150.9 FPS (6.63 ms) | 0.9998 | 247.1 FPS (4.05 ms) |
| Springbock / Crumbly Cheddar | 2026-11-25 | 42.7 MB | 156.0 FPS (6.41 ms) | 0.9998 | 246.4 FPS (4.06 ms) |
| Smoked Cheddar | 2026-11-24 | 42.7 MB | 160.2 FPS (6.24 ms) | 0.9998 | 203.7 FPS (4.91 ms) |
| Rebellious Hope | 2026-07-27 | 55.4 MB | 115.7 FPS (8.64 ms) | 0.9998 | 168.7 FPS (5.93 ms) |
| CD210 / POP (vision) | 2026-04-12 | 30.7 MB | 237.0 FPS (4.22 ms) | 0.9990 | 319.8 FPS (3.13 ms) |
| CD210 / POP (policy) | 2026-04-12 | 7.2 MB | 1133.0 FPS (0.88 ms) | 0.9997 | 1326.0 FPS (0.75 ms) |
| Super Leicht 2 (ultimo DM) | 2026-11-15 | 6.0 MB | 307.0 FPS (3.26 ms) | 0.9954 | 482.6 FPS (2.07 ms) |
| Super Leicht | 2026-09-18 | 6.0 MB | 288.6 FPS (3.46 ms) | 0.9971 | 488.7 FPS (2.05 ms) |

Problema conocido documentado por el autor: el build de conduccion `v0.11.2` no es suficientemente preciso para su uso, con coseno frente a FP32 de 0.8208 (`W8A16`) y 0.8784 (`W8A8`) sobre fotogramas retenidos de Kia EV6. No se publican comparaciones con otros modelos externos ni metricas tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de redes.

## Requisitos de hardware

- Hardware de ejecucion principal: SoC Qualcomm QCS6490 DragonWing con Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`); los binarios estan compilados especificamente para esa configuracion, por lo que no son portables sin recompilacion a otros HTP o arquitecturas.
- Memoria: los ficheros de modelo individuales van de 6.0 MB (Super Leicht 2) a 444.9 MB (Impala Chestnut large) en `W8A16`; el repositorio completo ocupa 18.4 GB, por lo que conviene descargar solo los subdirectorios necesarios.
- GPU/CPU tradicional: no aplica; la aceleracion objetivo es la NPU Hexagon. Los ONNX pueden ejecutarse en ONNX Runtime sobre CPU/GPU como referencia FP32, pero no se aportan cifras de rendimiento en esos backends.
- Cabe en hardware de gama media-baja de Qualcomm: los modelos de conduccion ligeros (42.7 MB) y los de monitorizacion (6.0 MB) son adecuados para SoCs integrados; Impala y Chestnut big (445 MB) requieren mas memoria y aun asi alcanzan 10-12 FPS.
- Opciones de despliegue: ONNX Runtime 1.32.0 con `onnxruntime-qnn` 2.9.0 / QNN 2.53.0, mas `numpy` y `huggingface-hub` para descarga; se incluye `run_openpilot_qc.py --model-dir openpilot-qc --iters 100`.
- Latencia y throughput medidos en QCS6490 DragonWing: entre 98.29 ms (Impala, 10.2 FPS) y 0.75 ms (politica CD210/POP en `W8A8`, 1326 FPS); los modelos de conduccion ligeros se situan en 4.05-6.63 ms por inferencia.

## Comparativa con modelos similares

| Modelo | Formato y acelerador | Tamano | Rendimiento medido | Licencia |
|---|---|---|---|---|
| openpilot-QC (este) | ONNX + binarios QNN para Hexagon HTP v68 | 6.0-446 MB por modelo | 10.2-1326 FPS en QCS6490 DragonWing (segun modelo y cuantizacion) | MIT |
| Checkpoints ONNX originales de commaai/openpilot | ONNX (sin compilacion QNN) | No disponible en la informacion proporcionada | Referencia FP32 sin datos de FPS en la informacion disponible | MIT |
| Modelos de conduccion de Chestnut en Hugging Face | No disponible | No disponible | No disponible | No disponible |
| Backends alternativos de compilacion QNN para openpilot | No disponible | No disponible | No disponible | No disponible |

La informacion disponible no permite establecer comparativas numericas fiables con otros modelos del mismo ambito: solo se documenta la comparacion interna frente a la ejecucion FP32 de ONNX Runtime sobre fotogramas de Kia EV6 y los resultados de las dos variantes de cuantizacion del propio paquete.

## Limitaciones y advertencias

- El build `v0.11.2` de conduccion esta explicitamente marcado como no apto para uso por su baja fidelidad numerica (coseno 0.8208 en `W8A16` y 0.8784 en `W8A8`).
- Los binarios estan compilados para una configuracion concreta de NPU (`soc_model=93`, `vtcm_mb=2`, HTP v68); no son portables a otras generaciones o configuraciones de Hexagon sin recompilar.
- Se desconocen arquitectura, numero de parametros, datos de entrenamiento, sesgos y cobertura idiomatica: la model card no documenta ninguno de esos extremos y los pesos publicados son ONNX y binarios QNN, no checkpoints de entrenamiento.
- La fidelidad numerica se ha medido sobre fotogramas de un unico vehiculo (Kia EV6); el comportamiento en otras condiciones de iluminacion, camaras o geometrias no esta documentado.
- Aviso legal del autor: proyecto comunitario independiente, sin afiliacion, respaldo ni patrocinio de Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- Licencia MIT heredada de commaai/openpilot; los scripts de empaquetado y exportacion QNN llevan copyright de Jiyong Youn (hletrd) y Xylolabs Inc. segun el fichero NOTICE. La licencia permite uso comercial, pero no se documenta ningun tipo de garantia ni soporte.
- El paquete no es un modelo de lenguaje: no dispone de capacidades de generacion de texto, tool calling ni agentes, pese a la estructura estandar de ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-QC
- Repositorio openpilot de commaai: https://github.com/commaai/openpilot
- Repositorio de scripts de cuantizacion/exportacion Tensix BFP GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero de benchmarks del paquete (BENCHMARKS.md): https://huggingface.co/Xylolabs/openpilot-QC/blob/main/BENCHMARKS.md
- Script de ejecucion (run_openpilot_qc.py): https://huggingface.co/Xylolabs/openpilot-QC/blob/main/run_openpilot_qc.py
