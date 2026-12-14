# Xylolabs/openpilot-QCS6490

## Resumen

openpilot-QCS6490 es un paquete de binarios de contexto QNN precompilados para el Hexagon HTP v68 de Qualcomm, junto con un runner en Python puro, que permite ejecutar los modelos de conduccion (`Springbock`) y de monitorizacion del conductor (`Super Leicht 2`) de [commaai/openpilot](https://github.com/commaai/openpilot) sobre el SoC Qualcomm QCS6490. Lo publica Xylolabs y esta orientado a aceleracion en NPU de borde mediante ONNX Runtime con el execution provider QNN.

El paquete no es un modelo de lenguaje ni un modelo generativo: son redes de vision y politica para conduccion autonoma y deteccion del estado del conductor, cuantizadas a int8 (W8A16 y W8A8) y compiladas para ejecutarse integramente en el Hexagon HTP v68 con `session.disable_cpu_ep_fallback=1`. Su relevancia radica en que demuestra inferencia 100 % en NPU con latencias de 3,5 a 8,8 ms por frame y fidelidad numerica frente a FP32 superior a 0,999 en coseno para las variantes W8A16.

El autor lo etiqueta explicitamente como material de evaluacion offline para benchmarking de hardware de borde y analisis de replay, no para controlar un vehiculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes de vision y politica de openpilot (`Springbock` para conduccion, `Super Leicht 2` para monitorizacion del conductor); topologia interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision/politica, no secuenciales de texto) |
| Tipos de cuantizacion | int8: W8A16 y W8A8 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT (procedente de commaai/openpilot) |
| Formato de pesos | Binarios de contexto QNN para Hexagon HTP v68 (ONNX Runtime QNN); runner en Python |

## Arquitectura y entrenamiento

El paquete contiene grafos ONNX compilados a binarios de contexto QNN para el Hexagon HTP v68 del QCS6490. Se distribuyen dos modelos de openpilot: `Springbock`, que cubre vision de conduccion y politica, y `Super Leicht 2`, dedicado a monitorizacion del conductor. Cada modelo se ofrece en dos precisiones de cuantizacion: W8A16 (pesos int8, activaciones 16 bits) y W8A8 (pesos y activaciones int8). Los binarios ocupan 42,7 MB y 42,5 MB para Springbock, y 6,0 MB y 5,7 MB para Super Leicht 2.

No se detalla en la informacion disponible el proceso de entrenamiento original de los modelos de openpilot (datos, tokens, RLHF/DPO), ya que estos proceden del proyecto commaai/openpilot. Lo que si se documenta es el pipeline de sanitizacion, calibracion, cuantizacion, compilacion y empaquetado realizado por Jiyong Youn (Xylolabs Inc.) para generar los binarios HTP v68. La evaluacion se hizo sobre 30 frames retenidos de rutas publicas de CI de comma.ai con un Kia EV6, midiendo similitud coseno frente a FP32 y latencia en una Radxa Dragon Q6A.

## Capacidades

- Vision de conduccion y generacion de politica de conduccion (`Springbock`), orientada a la pila de openpilot.
- Monitorizacion del conductor (`Super Leicht 2`), para deteccion del estado del conductor.
- Ejecucion 100 % en NPU Hexagon HTP v68 mediante ONNX Runtime QNN, sin fallback a CPU (`session.disable_cpu_ep_fallback=1`).
- Inferencia en tiempo real: hasta 157,50 FPS en Springbock W8A8 y 287,99 FPS en Super Leicht 2 W8A8.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Benchmarking de NPU de borde: medir el rendimiento real del Hexagon HTP v68 en el QCS6490 con cargas de vision representativas, usando los binarios W8A16 y W8A8 y comparando latencias y FPS entre configuraciones.
- Analisis de replay offline: reproducir frames de rutas de CI de comma.ai y comparar las salidas cuantizadas frente a FP32 mediante similitud coseno (0,999612 en Springbock W8A16) para validar la fidelidad de la cuantizacion.
- Evaluacion de cuantizacion W8A16 frente a W8A8: comparar el compromiso entre velocidad (8,753 ms frente a 6,349 ms en Springbock) y fidelidad numerica (0,999612 frente a 0,976225) para elegir la configuracion adecuada en una plataforma de borde.
- Integracion en prototipos de openpilot sobre hardware QCS6490: desplegar el runner Python (`run_openpilot_qcs6490.py`) para ejecutar los grafos en una Radxa Dragon Q6A u otra placa con QCS6490 en entornos de laboratorio.
- Investigacion en conduccion autonoma: estudiar el impacto de la cuantizacion int8 en modelos de vision y politica de conduccion, con datos de error de trayectoria fisica disponibles en el repositorio.
- Comparativas entre NPU: usar los datos cruzados de NPU publicados por Xylolabs para contrastar el rendimiento del QCS6490 frente a otros aceleradores en las mismas cargas de openpilot.
- Validacion de pipelines ONNX Runtime QNN: servir como referencia reproducible de compilacion y ejecucion de binarios de contexto QNN con las versiones `onnxruntime==1.27.0` y `onnxruntime-qnn==2.9.0`.

## Benchmarks y rendimiento

Medido en una Radxa Dragon Q6A (Qualcomm QCS6490, Hexagon HTP v68, 12 GB de RAM, Radxa OS R2, kernel `6.18.2-3-qcom`, modo QNN `burst`, 2026-12-14) y evaluado sobre 30 frames retenidos de un Kia EV6 de rutas publicas de CI de comma.ai.

| Modelo | Tarea | Precision | Binario | FPS (single) | Latencia mediana | Coseno EV6 vs FP32 |
|---|---|---|---:|---:|---:|---:|
| Springbock | Vision + politica de conduccion | W8A16 | 42,7 MB | 114,25 | 8,753 ms | 0,999612 |
| Springbock | Vision + politica de conduccion | W8A8 | 42,5 MB | 157,50 | 6,349 ms | 0,976225 |
| Super Leicht 2 | Monitorizacion del conductor | W8A16 | 6,0 MB | 168,73 | 5,927 ms | 0,999370 |
| Super Leicht 2 | Monitorizacion del conductor | W8A8 | 5,7 MB | 287,99 | 3,472 ms | 0,977452 |

Los detalles completos de calibracion, error de trayectoria fisica y mediciones cruzadas entre NPU estan en el archivo `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- Hardware objetivo: Qualcomm QCS6490 con Hexagon HTP v68 (probado en Radxa Dragon Q6A con 12 GB de RAM).
- Memoria: los binarios ocupan entre 5,7 MB y 42,7 MB, por lo que el peso en memoria es reducido; no se especifica VRAM porque no es un modelo de GPU.
- No esta pensado para GPU de consumo (RTX 4090, etc.) ni para A100/H100: los binarios son especificos de QNN/HTP v68.
- Despliegue: ONNX Runtime QNN con `onnxruntime==1.27.0` y `onnxruntime-qnn==2.9.0`, mas `numpy` y `huggingface-hub`. El runner es `run_openpilot_qcs6490.py`.
- Latencia y throughput medidos: 6,349-8,753 ms (Springbock) y 3,472-5,927 ms (Super Leicht 2), con 114-288 FPS en modo single.
- No se documentan opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI) porque no aplican a este tipo de modelo.

## Comparativa con modelos similares

No se dispone de comparativas con modelos equivalentes en la informacion proporcionada. El paquete es especifico de openpilot sobre QCS6490 y no se han publicado tablas frente a otras implementaciones de openpilot ni frente a otros paquetes QNN en la model card. El autor enlaza a un repositorio de benchmarks cruzados entre NPU (`npu-benchmarks`) que podria contener comparativas, pero sus datos no estan incluidos en la informacion disponible.

## Limitaciones y advertencias

- Uso exclusivamente offline: el autor indica explicitamente que los binarios son para benchmarking de hardware de borde y analisis de replay, y que no deben usarse para controlar un vehiculo.
- Especificidad de hardware: los binarios de contexto QNN estan compilados para Hexagon HTP v68 (QCS6490) y no son portables a otras NPU o GPU sin recompilacion.
- Perdida de fidelidad en W8A8: la similitud coseno frente a FP32 baja a 0,976225 (Springbock) y 0,977452 (Super Leicht 2), frente a mas de 0,999 en W8A16; en tareas de conduccion esta diferencia puede ser relevante.
- Evaluacion limitada: las metricas se obtuvieron sobre 30 frames de un unico vehiculo (Kia EV6) en rutas de CI, por lo que la generalizacion a otras condiciones no esta demostrada en la informacion disponible.
- Sin datos de parametros, arquitectura interna ni composicion del entrenamiento: no se puede auditar el modelo a partir de esta ficha.
- Licencia MIT heredada de commaai/openpilot; se debe revisar el archivo `NOTICE` para atribuciones y avisos adicionales.
- No es un modelo de lenguaje: no debe evaluarse con criterios de LLM (contexto, idiomas, tool calling).
- Riesgo de alucinacion no aplica en el sentido habitual, pero si existe riesgo de error de percepcion o politica derivado de la cuantizacion y del dominio limitado de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-QCS6490
- Repositorio openpilot: https://github.com/commaai/openpilot
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Assets y referencia del proyecto Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos internos del repo: `BENCHMARKS.md`, `MANIFEST`, `LICENSE`, `NOTICE`, `run_openpilot_qcs6490.py`
