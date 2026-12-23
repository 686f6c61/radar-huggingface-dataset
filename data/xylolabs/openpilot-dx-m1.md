# Xylolabs/openpilot-DX-M1

## Resumen

openpilot-DX-M1 es un paquete de modelos de conduccion autonoma y monitorizacion del conductor (driver monitoring) derivados de los modelos de commaai/openpilot y compilados en formato DXNN v9 con cuantizacion INT8 para las NPU DEEPX DX-M1. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y se distribuye bajo licencia MIT. El repositorio contiene 71 ficheros (65 binarios distintos) organizados en 63 carpetas con nombre en clave, cubriendo versiones de openpilot desde la v0.8.0 hasta Scarab (2026-12-14) y Super Leicht 2 (2026-11-15).

No es un modelo generativo de lenguaje, sino un conjunto de grafos de inferencia especializados: un modelo de conduccion (driving) que predice trayectoria y velocidad, y un modelo de monitorizacion del conductor (dmonitoring) que analiza la atencion del conductor. Su relevancia actual radica en que permite ejecutar openpilot sobre hardware NPU de bajo consumo (DX-M1) con rendimiento medido de 76-102 FPS en un solo chip, con una advertencia critica del autor: varias builds tienen la salida de velocidad no fiable y la v0.11.2 presenta un error de hasta 31 m/s.

El tamano del repositorio es de 2,1 GB y la libreria declarada es `dxrt`. La model card no proporciona datos de arquitectura interna, parametros, contexto ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafos DXNN v9 derivados de modelos openpilot; no se detalla la red) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible (modelos de vision/percepcion, no de texto) |
| Tipos de cuantizacion | INT8 (unica cuantizacion publicada) |
| Idiomas soportados | no disponible (no aplica: modelos de percepcion) |
| Licencia | MIT |
| Formato de pesos | DXNN v9 (binarios `.dxnn` para NPU DEEPX DX-M1) |
| Libreria / runtime | dxrt (DX-RT 3.5.0 o dx-open-runtime sobre dxm1-open 3.0.0) |
| Hardware objetivo | DEEPX DX-M1 NPU (PCIe Gen3 x4, firmware 2.7.6) |
| Tamano del repositorio | 2,1 GB (71 ficheros, 65 binarios distintos, 63 carpetas) |
| Fecha de creacion / actualizacion | 2026-12-13 / 2026-12-22 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna de los modelos. Se trata de conversiones a DXNN v9 con cuantizacion INT8 de los modelos originales de commaai/openpilot (driving y driver monitoring), realizadas con scripts de exportacion de DEEPX DX-M1 empaquetados por Xylolabs. El autor indica que la referencia de fidelidad es el grafo ONNX en FP16, y reporta similitud coseno frente a ese grafo sobre 30 fotogramas reservados de un Kia EV6.

No se publican datos sobre el entrenamiento original (tokens, dataset, RLHF/DPO), ya que el trabajo de Xylolabs es de compilacion y empaquetado, no de entrenamiento. La innovacion tecnica destacable es la propia cuantizacion INT8 a DXNN v9 para NPU, junto con la doble compatibilidad de runtime (DX-RT 3.5.0 y dx-open-runtime sobre dxm1-open 3.0.0) y la organizacion por versiones y nombres en clave del upstream.

## Capacidades

- Modelo de conduccion (driving): inferencia de trayectoria y velocidad a partir de la entrada de camara, en versiones desde v0.8.0 hasta Scarab y Super Leicht 2.
- Monitorizacion del conductor (dmonitoring): analisis del estado de atencion del conductor; la build mas reciente es Super Leicht 2 (EMA-300).
- Ejecucion en NPU de bajo consumo: un unico DX-M1 a 76-102 FPS en flujo unico.
- Compatibilidad con dos runtimes: DX-RT 3.5.0 (driver 2.7.0) y dx-open-runtime sobre dxm1-open 3.0.0.
- Integracion con el proyecto dx-openpilot de Xylolabs.
- No dispone de generacion de texto, tool calling, agentes, capacidades multilingues ni modos de razonamiento: no es un modelo de lenguaje.

## Casos de uso

- Conduccion asistida en vehiculos con hardware DEEPX DX-M1: el modelo de driving procesa fotogramas de camara a 77-102 FPS en un solo chip, suficiente para el bucle de control de openpilot en tiempo real sin GPU dedicada.
- Monitorizacion de fatiga y distraccion del conductor: la build Super Leicht 2 (EMA-300) corre a 76,76 FPS en DX-RT y 98,46 FPS en dx-open-runtime con 1,31 ms de NPU, adecuada para alertas en cabina con latencia baja.
- Prototipado de sistemas ADAS en vehiculos de investigacion: el paquete cubre versiones desde v0.8.0 hasta Scarab, lo que permite reproducir el comportamiento de distintas releases de openpilot sobre el mismo hardware.
- Validacion y regresion de compilaciones: el indice BENCHMARKS.md y las metricas de similitud coseno sobre 30 fotogramas EV6 permiten comparar builds y detectar regresiones de cuantizacion antes de desplegar.
- Despliegue en vehiculos electricos de la plataforma Kia EV6: las metricas de referencia se tomaron sobre esa plataforma, por lo que es el escenario con validacion mas directa.
- Investigacion en cuantizacion INT8 para NPU: el repositorio sirve como caso de estudio de fidelidad FP16-ONNX frente a INT8-DXNN, incluyendo un caso documentado de fallo (v0.11.2, coseno 0,81).
- Integracion en pipelines de simulacion: los binarios DXNN pueden ejecutarse en simulacion de rutas para evaluar la salida de velocidad antes de uso en vehiculo, tal como hizo el autor con dos rutas.

## Benchmarks y rendimiento

Rendimiento en flujo unico sobre una DX-M1 (PCIe Gen3 x4, firmware 2.7.6, host AMD Ryzen 5 9600X). Coseno frente al grafo ONNX FP16 sobre 30 fotogramas reservados de Kia EV6.

| Modelo | Tarea | DXNN | DX-RT FPS | dx-open-runtime FPS | NPU (ms) | Coseno EV6 |
|---|---|---|---:|---:|---:|---:|
| Crumbly Cheddar (= Springbock, Scarab), velocidad no fiable | Driving | IQR-300 | 77,01 | 95,64 | 6,99 | 0,997109 |
| Smoked Cheddar, velocidad no fiable | Driving | IQR-300 | 83,59 | no disponible | 6,99 | 0,997175 |
| Cheddar (= Fairy Tale), velocidad no fiable | Driving | IQR-300 | 83,19 | no disponible | 6,99 | 0,991358 |
| v0.11.2, problema conocido, no usar (= Light-speed 2, Flip Flop, MD v3, Mountain Dew, Cinque v3) | Driving | IQR-300 | 102,55 | no disponible | 5,06 | 0,807546 |
| Scarab, velocidad no fiable | Driving | IQR-300 | no disponible | no disponible | no disponible | 0,997106 |
| Super Leicht 2 (ultima DM) | Driver monitoring | EMA-300 | 76,76 | 98,46 | 1,31 | 0,991424 |

Error de velocidad medido por el autor en simulacion de la model card sobre dos rutas: hasta 31 m/s en v0.11.2, 22 m/s en Cheddar, 16 m/s en Smoked Cheddar y 15 m/s en Springbock.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1, un solo chip, interfaz PCIe Gen3 x4, firmware 2.7.6.
- Host de referencia: AMD Ryzen 5 9600X; no se especifican requisitos minimos de CPU ni RAM.
- VRAM: no disponible (no es un modelo para GPU; se ejecuta en NPU).
- GPU: no aplica; el formato DXNN es especifico de NPU DEEPX. No hay builds GGUF, safetensors ni ONNX publicadas en el repositorio.
- Cabe en hardware de borde: si, por diseno, al ser un acelerador NPU de bajo consumo.
- Despliegue: DX-RT 3.5.0 con driver 2.7.0, o dx-open-runtime sobre dxm1-open 3.0.0; integracion con dx-openpilot.
- Latencia: 6,99 ms de NPU por inferencia en driving (IQR-300) y 1,31 ms en driver monitoring (EMA-300).
- Throughput: 77,01-102,55 FPS en DX-RT y 95,64-98,46 FPS en dx-open-runtime para los modelos medidos.
- Descarga: `hf download Xylolabs/openpilot-DEEPX --include "driving/scarab/*" --local-dir openpilot-deepx`.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de terceros en la informacion disponible. La unica comparacion interna es entre builds del propio paquete (v0.11.2 frente a Cheddar, Smoked Cheddar, Springbock y Scarab) y entre los dos runtimes (DX-RT 3.5.0 y dx-open-runtime).

| Build | Tarea | Coseno EV6 | DX-RT FPS | Estado |
|---|---|---:|---:|---|
| Crumbly Cheddar / Springbock / Scarab | Driving | 0,997106-0,997109 | 77,01 | Velocidad no fiable |
| Smoked Cheddar | Driving | 0,997175 | 83,59 | Velocidad no fiable |
| Cheddar / Fairy Tale | Driving | 0,991358 | 83,19 | Velocidad no fiable |
| v0.11.2 | Driving | 0,807546 | 102,55 | No usar |
| Super Leicht 2 | Driver monitoring | 0,991424 | 76,76 | Ultima DM |

## Limitaciones y advertencias

- Aviso critico del autor (2026-12-23): no usar los ficheros de la v0.11.2. En simulacion de dos rutas, el error de velocidad llega a 31 m/s en v0.11.2, 22 m/s en Cheddar, 16 m/s en Smoked Cheddar y 15 m/s en Springbock.
- La salida de velocidad de las builds de conduccion distintas de la v0.11.2 es no fiable segun el propio autor, pese a tener cosenos altos (0,991-0,997) que ocultan el error.
- La v0.11.2 alcanza un coseno de 0,81 frente al modelo original sobre 30 fotogramas EV6, muy por debajo del resto.
- La validacion se limita a 30 fotogramas de una Kia EV6 y a dos rutas simuladas; no hay evaluacion publicada en otras plataformas ni en conduccion real.
- No hay informacion sobre sesgos, alucinacion (no aplica a un modelo de percepcion) ni cobertura de condiciones de iluminacion, clima o geografia.
- La licencia MIT cubre el empaquetado, pero los modelos upstream son de commaai/openpilot bajo MIT con copyright de Comma.ai, Inc.; conviene revisar las obligaciones de atribucion.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Dependencia de firmware y driver concretos (DX-M1 firmware 2.7.6, driver 2.7.0, DX-RT 3.5.0 o dxm1-open 3.0.0); no se documenta compatibilidad con otras versiones.
- No hay datos de parametros, arquitectura ni entrenamiento, lo que dificulta auditar el modelo mas alla de las metricas de similitud coseno.
- Uso en produccion: los propios avisos de velocidad no fiable desaconsejan el despliegue en vehiculo sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-DX-M1
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/openpilot-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-openpilot: https://github.com/XylolabsInc/dx-openpilot
- Upstream openpilot: https://github.com/commaai/openpilot
- Repositorio tensix-bfp-gptq (assets de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Indice de benchmarks del repositorio: BENCHMARKS.md (incluido en el propio repositorio de Hugging Face)
