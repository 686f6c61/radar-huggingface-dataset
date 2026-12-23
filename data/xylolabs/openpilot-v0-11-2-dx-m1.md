# Xylolabs/openpilot-v0.11.2-DX-M1

## Resumen

Xylolabs/openpilot-v0.11.2-DX-M1 es un paquete de modelos de conduccion autonoma y monitorizacion del conductor derivados de commaai/openpilot, compilados en formato DXNN v9 con cuantizacion INT8 para las NPU DEEPX DX-M1. El repositorio agrupa 71 ficheros (65 binarios distintos) en 63 carpetas de nombre en clave, cubriendo versiones desde v0.8.0 hasta Scarab (2026-12-14) y Super Leicht 2 (2026-11-15), y esta pensado para el proyecto dx-openpilot.

El modelo etiquetado como v0.11.2 corresponde a la tarea de conduccion (driving) y presenta un problema conocido documentado por el propio autor: en simulacion sobre dos rutas la salida de velocidad se desvia hasta 31 m/s, y la similitud coseno frente al modelo original en 30 fotogramas de un Kia EV6 cae a 0,8075, muy por debajo de los 0,991-0,997 que alcanzan las otras variantes. El autor recomienda explicitamente no usar los ficheros v0.11.2.

Es relevante ahora porque ilustra el estado de la exportacion de redes de percepcion para NPU de borde en automocion y, al mismo tiempo, sirve como caso practico de validacion insuficiente: una metrica agregada alta en otras variantes (coseno 0,997) puede ocultar errores graves en una salida concreta (velocidad), lo que subraya la necesidad de validar por magnitud fisica y no solo por similitud de representacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (red neuronal de percepcion exportada a DXNN v9, cuantizada en INT8; arquitectura interna no documentada) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision/percepcion, no de lenguaje) |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponible (no aplica: tareas de conduccion y monitorizacion del conductor) |
| Licencia | MIT |
| Formato de pesos | DXNN v9 (.dxnn), binarios compilados para NPU DEEPX DX-M1 |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna (tipo de backbone, capas, operadores) ni sobre el entrenamiento. Lo que si se documenta es el proceso de compilacion: los modelos originales de commaai/openpilot se exportan a grafos ONNX en FP16 y se compilan a DXNN v9 con cuantizacion INT8 para ejecutarse en NPU DEEPX DX-M1. La evaluacion de fidelidad se hace comparando la salida del binario DXNN contra el grafo ONNX FP16 de referencia sobre 30 fotogramas reservados de un Kia EV6, mediante similitud coseno.

Se distinguen dos familias de tareas: driving (conduccion, con variantes de grafo IQR-300) y dmonitoring (monitorizacion del conductor, con variante EMA-300). Varias versiones comparten un mismo grafo de conduccion (Scarab, Crumbly Cheddar y Springbock son el mismo fichero), lo que explica que sus metricas coincidan.

## Capacidades

- Percepcion para conduccion autonoma: inferencia de salidas de control/estado del vehiculo a partir de imagenes de camara, en la linea de los modelos driving de openpilot.
- Monitorizacion del conductor: deteccion de estado del conductor (tarea dmonitoring), con la variante Super Leicht 2 como la mas reciente.
- Ejecucion en NPU de borde: los binarios DXNN estan compilados para DEEPX DX-M1 y se ejecutan con DX-RT 3.5.0 o con dx-open-runtime sobre dxm1-open 3.0.0.
- Inferencia de baja latencia: tiempos de NPU de 1,31 ms (dmonitoring) a 5,06-6,99 ms (driving) por inferencia.
- No es un modelo de lenguaje: no hay generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prototipado de conduccion asistida en hardware de borde: usar los binarios DXNN de la familia driving para ejecutar percepcion sobre una DX-M1 en un banco de pruebas, con 77-102 FPS en un solo flujo segun variante y runtime, lo que permite cerrar el lazo de control a alta frecuencia.
- Monitorizacion del conductor en cabina: desplegar Super Leicht 2 (EMA-300) a 76,76 FPS con DX-RT o 98,46 FPS con dx-open-runtime, con 1,31 ms de NPU por inferencia, adecuado para deteccion de distraccion o somnolencia en tiempo real.
- Evaluacion comparativa de runtimes: el repositorio incluye resultados del mismo fichero .dxnn en DX-RT 3.5.0 y en dx-open-runtime, lo que permite medir la ganancia de rendimiento al migrar de runtime (por ejemplo, 77,01 a 95,64 FPS en el grafo de conduccion compartido).
- Integracion en dx-openpilot: los binarios estan empaquetados para el proyecto dx-openpilot, de modo que se pueden sustituir directamente los modelos de referencia por versiones aceleradas en NPU sin cambiar la logica de la aplicacion.
- Banco de validacion de cuantizacion: el caso v0.11.2 sirve como ejemplo de prueba de regresion; comparar coseno y error de velocidad frente al ONNX FP16 permite detectar exportaciones defectuosas antes de desplegar.
- Investigacion sobre fidelidad de cuantizacion INT8 en percepcion: los datos de coseno (0,8075 frente a 0,991-0,997) y los errores de velocidad (hasta 31 m/s) permiten estudiar que magnitudes fisicas son mas sensibles a la cuantizacion y disenar metricas de validacion mas robustas que la similitud coseno.

## Benchmarks y rendimiento

Datos publicados por el autor: FPS en un solo flujo sobre una DX-M1 (PCIe Gen3 x4, firmware 2.7.6, host AMD Ryzen 5 9600X), comparando DX-RT 3.5.0 (driver 2.7.0) y dx-open-runtime sobre dxm1-open 3.0.0. Coseno frente al grafo ONNX FP16 en 30 fotogramas reservados de Kia EV6.

| Modelo | Tarea | DXNN | DX-RT FPS | dx-open-runtime FPS | NPU (ms) | Coseno EV6 |
|---|---|---|---:|---:|---:|---:|
| Crumbly Cheddar (= Springbock, Scarab), velocidad no fiable | Driving | IQR-300 | 77,01 | 95,64 | 6,99 | 0,997109 |
| Smoked Cheddar, velocidad no fiable | Driving | IQR-300 | 83,59 | no disponible | 6,99 | 0,997175 |
| Cheddar (= Fairy Tale), velocidad no fiable | Driving | IQR-300 | 83,19 | no disponible | 6,99 | 0,991358 |
| v0.11.2 (= Light-speed 2, Flip Flop, MD v3, Mountain Dew, Cinque v3), no usar | Driving | IQR-300 | 102,55 | no disponible | 5,06 | 0,807546 |
| Scarab, velocidad no fiable | Driving | IQR-300 | no disponible | no disponible | no disponible | 0,997106 |
| Super Leicht 2 (ultima DM) | Driver monitoring | EMA-300 | 76,76 | 98,46 | 1,31 | 0,991424 |

Error de velocidad en simulacion sobre dos rutas, segun el aviso del autor: hasta 31 m/s para v0.11.2, 22 m/s para Cheddar, 16 m/s para Smoked Cheddar y 15 m/s para Springbock.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1, con firmware 2.7.6 y driver 2.7.0 para DX-RT 3.5.0, o dxm1-open 3.0.0 para dx-open-runtime.
- Interfaz: PCIe Gen3 x4.
- Host de referencia en los benchmarks: AMD Ryzen 5 9600X.
- VRAM: no disponible; la inferencia se ejecuta en la NPU, no en GPU.
- GPU recomendadas: no aplica; no hay soporte documentado para GPU consumer (RTX 4090, etc.) ni para A100/H100.
- Despliegue: DX-RT 3.5.0 o dx-open-runtime (dxm1-open 3.0.0); descarga con `hf download Xylolabs/openpilot-DEEPX --include "driving/scarab/*" --local-dir openpilot-deepx`.
- Latencia y throughput: 5,06-6,99 ms de NPU y 77-102 FPS en driving; 1,31 ms de NPU y 76,76-98,46 FPS en driver monitoring, en un solo flujo.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | NPU (ms) | Coseno EV6 | FPS (DX-RT / dx-open-runtime) | Licencia |
|---|---|---|---:|---:|---|---|
| v0.11.2 (este fichero) | Driving | DXNN v9 INT8 | 5,06 | 0,807546 | 102,55 / no disponible | MIT |
| Crumbly Cheddar / Springbock / Scarab | Driving | DXNN v9 INT8 | 6,99 | 0,997109 | 77,01 / 95,64 | MIT |
| Smoked Cheddar | Driving | DXNN v9 INT8 | 6,99 | 0,997175 | 83,59 / no disponible | MIT |
| Cheddar / Fairy Tale | Driving | DXNN v9 INT8 | 6,99 | 0,991358 | 83,19 / no disponible | MIT |
| Super Leicht 2 | Driver monitoring | DXNN v9 INT8 | 1,31 | 0,991424 | 76,76 / 98,46 | MIT |

La comparativa relevante es interna al propio repositorio: v0.11.2 es la variante mas rapida (5,06 ms, 102,55 FPS) pero la menos fiable (coseno 0,807546 y error de velocidad de hasta 31 m/s), mientras que las variantes Cheddar, Smoked Cheddar, Springbock, Scarab y Crumbly Cheddar mantienen coseno por encima de 0,991 a costa de 6,99 ms por inferencia. No se dispone de comparativa con modelos de otros fabricantes para NPU DX-M1.

## Limitaciones y advertencias

- Problema conocido y bloqueante: el autor indica explicitamente que no se usen los ficheros v0.11.2 y que no se confie en la salida de velocidad de las demas builds de conduccion.
- Error de velocidad de hasta 31 m/s en v0.11.2, 22 m/s en Cheddar, 16 m/s en Smoked Cheddar y 15 m/s en Springbock, medido en simulacion sobre dos rutas.
- La similitud coseno no es una metrica suficiente: las variantes con coseno 0,991-0,997 siguen mostrando errores de velocidad de 15-22 m/s, de modo que un coseno alto oculta fallos en magnitudes fisicas criticas.
- Validacion limitada: las metricas se calculan sobre 30 fotogramas de un unico vehiculo (Kia EV6) y dos rutas simuladas; no hay datos de validacion en carretera ni con otros vehiculos, condiciones meteorologicas o iluminacion.
- No hay informacion sobre sesgos, dominios de entrenamiento ni cobertura de escenarios adversos.
- Uso en produccion: los modelos de conduccion de openpilot son de asistencia, no de conduccion autonoma plena; cualquier despliegue requiere validacion propia y supervision humana.
- Dependencia de hardware especifico: los binarios DXNN solo se ejecutan en NPU DEEPX DX-M1; no hay versiones para GPU ni CPU documentadas.
- Licencia MIT heredada de commaai/openpilot (Copyright (c) 2018, Comma.ai, Inc.); los scripts de exportacion y empaquetado son Copyright (c) 2026 Jiyong Youn (hletrd) y Xylolabs Inc. La licencia MIT permite uso comercial, pero el proyecto es comunitario e independiente, sin afiliacion con DEEPX Co., Ltd.
- El repositorio tiene un tamano de 2,1 GB y agrupa 71 ficheros en 63 carpetas; conviene descargar solo la variante necesaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/openpilot-v0.11.2-DX-M1
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/openpilot-deepx/
- XylolabsInc/dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- dx-openpilot: https://github.com/XylolabsInc/dx-openpilot
- commaai/openpilot (modelos upstream): https://github.com/commaai/openpilot
- Assets de marca de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
