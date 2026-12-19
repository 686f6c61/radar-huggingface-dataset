# Xylolabs/openpilot-DX-M1

## Resumen

`Xylolabs/openpilot-DX-M1` es un paquete de builds INT8 en formato DXNN v9 de los modelos de conduccion y monitorizacion del conductor de [commaai/openpilot](https://github.com/commaai/openpilot), compilados para las NPU DEEPX DX-M1. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y esta pensado para ejecutarse con los runners de `dx-openpilot` y `dx-open-runtime`. Cada binario `.dxnn` se ejecuta como un unico grafo en la NPU, sin fallback a CPU.

El repositorio no contiene un modelo de lenguaje, sino un conjunto de redes de vision para conduccion autonoma y driver monitoring (deteccion de atencion y estado del conductor), cuantizadas a INT8 y optimizadas para inferencia en el borde. El tamano total del repo es de 0,5 GB. La licencia es MIT y la libreria declarada es `dxrt`.

La relevancia practica es acotada: el propio autor marca estos builds como **solo para evaluacion offline** y advierte explicitamente de que no deben usarse para controlar un vehiculo. Ademas, cinco modelos de conduccion (Light-speed 2, Flip Flop, MD v3, Mountain Dew y Cinque v3) comparten un binario con una concordancia baja frente a FP16 en la ruta EV6 (coseno 0,807546, MAE longitudinal de 9,49 m y lateral de 0,211 m en el horizonte 0-3 s).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de vision de openpilot (conduccion y driver monitoring), compiladas a DXNN v9; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | INT8 (calibracion IQR-300, MinMax-300 y EMA-300 segun el modelo) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.dxnn` (DXNN v9, binario de grafo para NPU DEEPX DX-M1); ONNX solo como referencia FP16 de comparacion |

## Arquitectura y entrenamiento

No hay informacion disponible sobre la arquitectura interna, el numero de parametros ni el proceso de entrenamiento de los modelos originales de openpilot incluidos en este paquete. Lo que si se documenta es el pipeline de despliegue: los modelos originales de commaai/openpilot se convierten a ONNX, se cuantizan a INT8 con esquemas de calibracion concretos (IQR-300, MinMax-300 o EMA-300) y se compilan a grafos DXNN v9 ejecutables en la NPU DEEPX DX-M1.

La innovacion tecnica destacable es la ejecucion completa en NPU sin fallback a CPU: cada `.dxnn` se ejecuta como un unico grafo. El paquete cubre dos tareas: conduccion (modelos Springbock, Crumbly Cheddar, Smoked Cheddar, Fairy Tale, Light-speed 2, Flip Flop, MD v3, Mountain Dew y Cinque v3) y driver monitoring (Super Leicht 2, Super Leicht y Le Mans GT3).

## Capacidades

- Inferencia de vision para conduccion autonoma: prediccion de trayectoria y salidas de control del stack de openpilot (modelos de la familia driving).
- Driver monitoring: estimacion del estado y atencion del conductor (modelos de la familia dmonitoring).
- Ejecucion en NPU DEEPX DX-M1 como grafo unico, sin fallback a CPU.
- Cuantizacion INT8 con tres esquemas de calibracion seleccionables (IQR-300, MinMax-300, EMA-300).
- Inferencia sincrona y asincrona (modo async con throughput muy superior).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Evaluacion offline de precision de cuantizacion: comparar la salida de cada `.dxnn` INT8 frente a la referencia FP16 de ONNX Runtime sobre frames retenidos (por ejemplo, 30 frames de la ruta Kia EV6) para decidir que esquema de calibracion usar.
- Benchmarking de NPU en el borde: medir FPS sincronos y asincronos de los modelos de openpilot en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) para caracterizar el rendimiento real del hardware.
- Investigacion en conduccion autonoma: usar los modelos de conduccion como referencia para estudiar el impacto de la cuantizacion INT8 en metricas de trayectoria (coseno, MAE longitudinal y lateral).
- Prototipado de driver monitoring en dispositivos empotrados: integrar los modelos Super Leicht 2, Super Leicht o Le Mans GT3 en un pipeline de camara interior para experimentar con deteccion de atencion del conductor.
- Desarrollo de runtimes alternativos: servir como artefactos de prueba para validar `dx-openpilot` y `dx-open-runtime` en un entorno controlado.
- Comparacion entre plataformas NPU: los datos cruzados publicados en `npu-benchmarks` permiten contrastar el rendimiento de DX-M1 con otras NPU en las mismas redes.
- Docencia y demos tecnicas: ilustrar el flujo completo ONNX a INT8 a DXNN v9 en un caso real de vision para automocion.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, DX-RT 3.5.0, driver 2.7.0, firmware 2.7.6) sobre 30 frames retenidos de un Kia EV6, comparados contra FP16 ONNX Runtime.

| Modelo | Tarea | DXNN | FPS sincrono | FPS asincrono | Coseno EV6 |
|---|---|---|---:|---:|---:|
| Springbock / Crumbly Cheddar | Conduccion | IQR-300 | 77,01 | 240,51 | 0,997109 |
| Springbock | Conduccion | MinMax-300 | 83,46 | 240,55 | 0,997062 |
| Smoked Cheddar | Conduccion | IQR-300 | 83,59 | 240,44 | 0,997175 |
| Fairy Tale | Conduccion | IQR-300 | 83,19 | 240,86 | 0,991358 |
| Light-speed 2 a Cinque v3 (5 modelos) | Conduccion | IQR-300 | 102,55 | 329,00 | 0,807546 |
| Super Leicht 2 | Driver monitoring | EMA-300 | 76,76 | 130,20 | 0,991424 |
| Super Leicht | Driver monitoring | EMA-300 | 75,82 | 133,09 | 0,991083 |
| Le Mans GT3 | Driver monitoring | EMA-300 | 78,57 | 124,62 | 0,988466 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no se trata de un modelo de lenguaje.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato tarjeta M.2 con enlace PCIe Gen3 x4.
- Software requerido: DX-RT 3.5.0, driver 2.7.0 y firmware 2.7.6 (versiones usadas en los benchmarks).
- VRAM: no disponible; la inferencia se ejecuta en la NPU, no en GPU.
- GPU recomendadas: no aplica; no hay soporte documentado para GPU NVIDIA o AMD.
- No cabe en GPU de consumo porque no esta pensado para GPU: los binarios `.dxnn` son especificos de la NPU DX-M1.
- Opciones de despliegue: runners de `dx-openpilot` sobre `dx-open-runtime`; descarga con `hf download Xylolabs/openpilot-DEEPX --local-dir openpilot-dxm1`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: entre 75,82 y 102,55 FPS en modo sincrono y entre 124,62 y 329,00 FPS en modo asincrono, segun el modelo.
- Latencia: no disponible de forma explicita; puede derivarse del throughput sincrono (aproximadamente 9,8 a 13,2 ms por inferencia).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/openpilot-DX-M1 | Vision INT8 para NPU DX-M1 | no disponible | no aplica | 75,82-102,55 FPS sincrono; coseno 0,807-0,997 | MIT | Hugging Face |
| commaai/openpilot (modelos originales) | Vision para conduccion y driver monitoring | no disponible | no aplica | no disponible en la informacion | MIT (segun el repositorio de origen) | GitHub |
| Builds ONNX FP16 de openpilot | Vision en punto flotante | no disponible | no aplica | referencia de comparacion (no se publican FPS) | MIT | no disponible |

No se dispone de datos de otros paquetes DXNN comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo para evaluacion offline: el autor indica explicitamente que estos builds no deben usarse para controlar un vehiculo.
- Concordancia baja en cinco modelos: Light-speed 2, Flip Flop, MD v3, Mountain Dew y Cinque v3 comparten binario con coseno 0,807546 frente a FP16 en la ruta EV6, con MAE longitudinal de 9,49 m y lateral de 0,211 m en 0-3 s.
- Los benchmarks se basan en solo 30 frames retenidos de una unica ruta (Kia EV6); la generalizacion a otras condiciones, vehiculos o escenarios no esta documentada.
- Dependencia fuerte de hardware y software: los `.dxnn` solo se ejecutan en NPU DEEPX DX-M1 con DX-RT 3.5.0, driver 2.7.0 y firmware 2.7.6.
- Sin informacion sobre sesgos, datos de entrenamiento ni evaluacion de seguridad funcional.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Licencia MIT: permite uso comercial, pero la ausencia de garantias y la advertencia del autor sobre el uso en vehiculos deben respetarse en produccion.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-DX-M1
- Repositorio de origen openpilot: https://github.com/commaai/openpilot
- Runner dx-openpilot: https://github.com/XylolabsInc/dx-openpilot
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de benchmarks del paquete: BENCHMARKS.md (referenciado en la model card)
- Manifiesto del paquete: MANIFEST.json (referenciado en la model card)
- Licencia: LICENSE (referenciado en la model card)
- Aviso legal: NOTICE (referenciado en la model card)
