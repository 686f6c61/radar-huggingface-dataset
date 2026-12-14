# Xylolabs/openpilot-QC

## Resumen

openpilot-QC es un paquete de binarios de contexto QNN precompilados para la NPU Qualcomm Hexagon HTP v68, junto con un runner en Python puro, que permite ejecutar los modelos de conduccion (`Springbock`) y de monitorizacion del conductor (`Super Leicht 2`) del proyecto openpilot de comma.ai sobre hardware Qualcomm. Lo desarrolla Xylolabs y se distribuye bajo licencia MIT.

El problema que resuelve es la ejecucion de estos modelos de vision y politica en la NPU Hexagon de plataformas edge como el QCS6490, sin fallback a CPU (`session.disable_cpu_ep_fallback=1`), mediante ONNX Runtime QNN. El repo ocupa aproximadamente 0,1 GB e incluye variantes cuantizadas en `W8A16` y `W8A8` en formato de binarios de contexto QNN.

Es relevante porque ofrece datos de latencia y rendimiento medidos sobre hardware real (Radxa Dragon Q6A con QCS6490) y una comparacion de fidelidad frente a FP32 en 30 fotogramas de rutas publicas de comma.ai, lo que facilita la evaluacion offline de despliegues en NPU. El autor indica explicitamente que es solo para evaluacion offline y no debe usarse para controlar un vehiculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de vision y politica de openpilot (Springbock) y monitorizacion del conductor (Super Leicht 2); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de vision/politica por fotograma) |
| Tipos de cuantizacion | W8A16 y W8A8 (int8), binarios de contexto QNN |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN para Hexagon HTP v68 (ejecutados con ONNX Runtime QNN) |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de los modelos Springbock y Super Leicht 2 en la documentacion proporcionada. El paquete contiene los grafos ya calibrados, cuantizados y compilados para la NPU Hexagon HTP v68, de modo que cada grafo se ejecuta al 100 % en la NPU sin fallback a CPU. Las variantes disponibles son `W8A16` (pesos int8, activaciones de 16 bits) y `W8A8` (pesos y activaciones int8).

El proceso de sanear, calibrar, cuantizar, compilar y empaquetar los binarios lo realizo Jiyong Youn (Xylolabs Inc.), segun la nota de licencia. No se detallan en la informacion disponible los datos de entrenamiento originales de openpilot, ni si hubo tecnicas de ajuste fino o RLHF. Las mediciones se realizaron con ONNX Runtime 1.27.0 y onnxruntime-qnn 2.9.0 en modo `burst` de QNN.

## Capacidades

- Vision para conduccion: inferencia del modelo Springbock sobre imagenes de camara para percepcion y politica de conduccion.
- Monitorizacion del conductor: inferencia del modelo Super Leicht 2 para seguimiento del estado del conductor.
- Ejecucion integra en NPU: todos los grafos corren en Hexagon HTP v68 con `session.disable_cpu_ep_fallback=1`.
- Cuantizacion int8: variantes W8A16 y W8A8 con fidelidad medida frente a FP32 (coseno de 0,999612 y 0,976225 en Springbock; 0,999370 y 0,977452 en Super Leicht 2).
- Runner en Python puro: script `run_openpilot_qc.py` para ejecucion y benchmarking local.
- No es un modelo de lenguaje: no ofrece generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Evaluacion offline de despliegue en NPU: ejecutar los binarios QNN sobre fotogramas de rutas publicas de comma.ai para medir latencia y fidelidad antes de integrar en un sistema real, usando el runner incluido y los datos de referencia de BENCHMARKS.md.
- Benchmarking de hardware edge: comparar el rendimiento de la NPU Hexagon HTP v68 en distintas placas (por ejemplo QCS6490 DragonWing) con las metricas de FPS y latencia mediana publicadas, y cruzarlas con los datos de npu-benchmarks.
- Analisis de replay de conduccion: reproducir secuencias de video de rutas de prueba para estudiar el comportamiento del modelo Springbock en escenarios concretos sin necesidad de vehiculo.
- Monitorizacion del conductor en prototipos: integrar Super Leicht 2 en prototipos de cabina para evaluar el seguimiento del conductor con latencias de 3,5 a 5,9 ms por fotograma.
- Seleccion de precision para produccion: comparar W8A16 frente a W8A8 en terminos de latencia (por ejemplo 8,753 ms frente a 6,349 ms en Springbock) y fidelidad frente a FP32 para elegir el compromiso adecuado.
- Investigacion en cuantizacion para NPU: usar los binarios y las metricas de coseno como referencia para estudiar el impacto de la cuantizacion int8 en modelos de vision para conduccion.
- Validacion de pipelines ONNX Runtime QNN: servir como caso de prueba reproducible de ejecucion 100 % en NPU con las versiones concretas de onnxruntime y onnxruntime-qnn indicadas.

## Benchmarks y rendimiento

Mediciones sobre QCS6490 DragonWing (Radxa Dragon Q6A, Hexagon HTP v68, 12 GB RAM, Radxa OS R2, kernel 6.18.2-3-qcom, QNN en modo `burst`, 2026-12-14) y evaluacion en 30 fotogramas reservados de Kia EV6 de rutas publicas de comma.ai:

| Modelo | Tarea | Precision | Binario | FPS (single) | Latencia mediana | Coseno EV6 vs FP32 |
|---|---|---|---:|---:|---:|---:|
| Springbock | Vision + politica de conduccion | W8A16 | 42,7 MB | 114,25 | 8,753 ms | 0,999612 |
| Springbock | Vision + politica de conduccion | W8A8 | 42,5 MB | 157,50 | 6,349 ms | 0,976225 |
| Super Leicht 2 | Monitorizacion del conductor | W8A16 | 6,0 MB | 168,73 | 5,927 ms | 0,999370 |
| Super Leicht 2 | Monitorizacion del conductor | W8A8 | 5,7 MB | 287,99 | 3,472 ms | 0,977452 |

El autor remite a BENCHMARKS.md para detalles completos de calibracion, error de trayectoria fisica y mediciones entre distintas NPU.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (por ejemplo QCS6490), con ONNX Runtime QNN 2.9.0 y onnxruntime 1.27.0.
- VRAM/RAM: el paquete completo ocupa aproximadamente 0,1 GB; los binarios individuales van de 5,7 MB a 42,7 MB. Las pruebas se realizaron en una placa con 12 GB de RAM.
- No esta pensado para GPU de consumo (A100, H100, RTX 4090): los binarios son especificos de la NPU Hexagon HTP v68.
- Despliegue: ejecucion mediante ONNX Runtime QNN y el runner `run_openpilot_qc.py` incluido; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: entre 3,472 ms y 8,753 ms de latencia mediana y entre 114,25 y 287,99 FPS segun modelo y precision, en el hardware indicado.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros paquetes de modelos para NPU Hexagon en la informacion proporcionada. El autor enlaza datos entre distintas NPU en el repositorio npu-benchmarks, pero no se incluyen cifras en esta ficha.

## Limitaciones y advertencias

- Uso exclusivamente offline: el autor advierte explicitamente que estos binarios son para evaluacion en hardware edge y analisis de replay, y que no deben usarse para controlar un vehiculo.
- Dependencia de hardware: los binarios estan compilados para Hexagon HTP v68; no son portables a otras NPU o GPU sin recompilacion.
- Dependencia de versiones: requieren onnxruntime 1.27.0 y onnxruntime-qnn 2.9.0; otras versiones pueden no ser compatibles.
- Perdida de fidelidad por cuantizacion: las variantes W8A8 reducen el coseno frente a FP32 hasta 0,976225 en Springbock, lo que puede afectar a la precision de la politica.
- Evaluacion limitada: las metricas se basan en 30 fotogramas de un unico modelo de vehiculo (Kia EV6) en rutas publicas de comma.ai; no se reporta cobertura en otras condiciones.
- Sin informacion sobre sesgos, idiomas ni contexto: al no ser un modelo de lenguaje, no aplican estas dimensiones, pero tampoco se documentan sesgos de vision.
- Licencia MIT: permite uso comercial, pero la responsabilidad de un uso distinto al de evaluacion offline recae en el usuario.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la evidencia de uso en la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-QC
- Repositorio openpilot: https://github.com/commaai/openpilot
- Benchmarks entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Recursos del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y MANIFEST: referenciados en la model card dentro del repositorio de Hugging Face (no se proporcionan URL directas)
