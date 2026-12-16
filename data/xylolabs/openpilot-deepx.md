# Xylolabs/openpilot-DEEPX

## Resumen

openpilot-DEEPX es una coleccion de builds cuantizados en INT8 con formato DXNN v9 de los modelos de conduccion autonoma y monitorizacion del conductor del proyecto commaai/openpilot, compilados especificamente para las NPU DEEPX DX-M1. El repositorio lo mantiene Xylolabs y esta pensado para integrarse con sus herramientas dx-openpilot y dx-open-runtime, de modo que cada binario `.dxnn` se ejecuta como un unico grafo en la NPU sin recurso a CPU.

No se trata de un modelo de lenguaje, sino de un paquete de redes neuronales de vision para conduccion (prediccion de trayectoria y control) y driver monitoring (seguimiento de la atencion del conductor). El repositorio ocupa 0,5 GB y agrupa 13 builds correspondientes a distintos codenames de openpilot (Springbock, Smoked Cheddar, Fairy Tale, Light-speed 2, Super Leicht, Le Mans GT3, entre otros).

Su relevancia actual radica en que demuestra la viabilidad de ejecutar la pila de percepcion de openpilot en hardware NPU de bajo consumo (tarjeta M.2 DX-M1) a mas de 100 FPS en inferencia sincrona y hasta 329 FPS en modo asincrono, con cosenos superiores a 0,99 frente a FP16 ONNX Runtime en la mayoria de los modelos. No obstante, el propio autor advierte que los builds son solo para evaluacion offline y que varios de ellos presentan una degradacion severa de precision que los inhabilita para controlar un vehiculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de vision (tipo no especificado en la model card) para conduccion y driver monitoring |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | INT8 (calibracion IQR-300, MinMax-300 y EMA-300 segun modelo) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | DXNN v9 (binarios `.dxnn` para NPU DEEPX DX-M1); origen ONNX FP16 |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de las redes (numero de capas, tipo de backbone, resolucion de entrada). Se trata de modelos derivados de commaai/openpilot, por lo que la arquitectura y el entrenamiento originales corresponden a ese proyecto y no se detallan aqui. Lo que si se especifica es el proceso de despliegue: conversion desde ONNX FP16 a DXNN v9 con cuantizacion INT8 y calibracion mediante tres estrategias distintas (IQR-300, MinMax-300 y EMA-300), cada una aplicada a un subconjunto de modelos.

Cada binario `.dxnn` se ejecuta como un unico grafo en la NPU DX-M1 sin fallback a CPU, lo que implica que todas las operaciones de la red estan soportadas nativamente por el compilador DXNN. Los benchmarks se midieron con DX-RT 3.5.0, driver 2.7.0 y firmware 2.7.6 sobre 30 frames retenidos del recorrido EV6 de Kia, comparando contra ONNX Runtime en FP16. El repositorio incluye enlaces a commits por codename, formas de tensores de entrada, metricas de replay en lazo cerrado y detalles de calibracion en BENCHMARKS.md y MANIFEST.json.

## Capacidades

- Prediccion de trayectoria y control de conduccion (modelos de la familia driving: Springbock, Crumbly Cheddar, Smoked Cheddar, Fairy Tale, Light-speed 2, Flip Flop, MD v3, Mountain Dew, Cinque v3).
- Monitorizacion del conductor (modelos dmonitoring: Super Leicht 2, Super Leicht, Le Mans GT3).
- Inferencia en NPU DEEPX DX-M1 en modo sincrono y asincrono, con throughput medido entre 75 y 102 FPS en modo single y entre 124 y 329 FPS en modo async.
- Ejecucion como grafo unico sin fallback a CPU.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Evaluacion offline de precision de openpilot en hardware DEEPX: comparar las salidas INT8 DXNN frente a FP16 ONNX Runtime sobre recorridos grabados (por ejemplo, los 30 frames retenidos del EV6) para decidir si un build es apto para integrarse en un pipeline de despliegue.
- Prototipado de sistemas ADAS en tarjetas M.2 de bajo consumo: usar los modelos de driving (Springbock, Smoked Cheddar, Fairy Tale) para validar la latencia y el throughput de la NPU DX-M1 en un banco de pruebas antes de comprometer hardware de produccion.
- Driver monitoring en cabina: los modelos Super Leicht, Super Leicht 2 y Le Mans GT3 permiten experimentar con deteccion de atencion del conductor a 75-78 FPS sincronos y 124-133 FPS asincronos, adecuados para prototipos de sistemas de alerta.
- Replay en lazo cerrado: el repositorio incluye metricas de closed-loop replay, utiles para investigar el comportamiento de la politica de conduccion en simulacion antes de cualquier prueba en pista.
- Benchmarking comparativo entre NPUs: el enlace a npu-benchmarks del autor permite contrastar el rendimiento de DX-M1 frente a otras aceleradoras con los mismos modelos y frames de referencia.
- Integracion en dx-openpilot y dx-open-runtime: los runners del proyecto permiten cargar los `.dxnn` y ejecutar la pila completa de openpilot sobre DEEPX para validar la compatibilidad del runtime.
- Estudio de tecnicas de cuantizacion INT8: la comparativa entre calibraciones IQR-300, MinMax-300 y EMA-300 sobre los mismos modelos sirve para analizar el impacto de cada estrategia en la fidelidad numerica.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, DX-RT 3.5.0, driver 2.7.0, firmware 2.7.6) sobre 30 frames retenidos del recorrido EV6 de Kia, frente a FP16 ONNX Runtime.

| Modelo | Tarea | DXNN | Single FPS | Async FPS | Coseno EV6 |
|---|---|---|---:|---:|---:|
| Springbock / Crumbly Cheddar | Driving | IQR-300 | 77,01 | 240,51 | 0,997109 |
| Springbock | Driving | MinMax-300 | 83,46 | 240,55 | 0,997062 |
| Smoked Cheddar | Driving | IQR-300 | 83,59 | 240,44 | 0,997175 |
| Fairy Tale | Driving | IQR-300 | 83,19 | 240,86 | 0,991358 |
| Light-speed 2 a Cinque v3 (5 modelos) | Driving | IQR-300 | 102,55 | 329,00 | 0,807546 |
| Super Leicht 2 | Driver monitoring | EMA-300 | 76,76 | 130,20 | 0,991424 |
| Super Leicht | Driver monitoring | EMA-300 | 75,82 | 133,09 | 0,991083 |
| Le Mans GT3 | Driver monitoring | EMA-300 | 78,57 | 124,62 | 0,988466 |

Para el grupo Light-speed 2 / Flip Flop / MD v3 / Mountain Dew / Cinque v3, que comparte binario, se reportan ademas errores absolutos medios sobre 0-3 s de 9,49 m en longitudinal y 0,211 m en lateral, con un coseno de 0,807546 que el autor califica de baja concordancia con FP16.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato tarjeta M.2 con interfaz PCIe Gen3 x4.
- Runtime: DX-RT 3.5.0, driver 2.7.0 y firmware 2.7.6 (versiones con las que se midieron los benchmarks).
- VRAM: no disponible; la inferencia se ejecuta en la NPU, no en GPU.
- GPU recomendadas: no aplica; los binarios `.dxnn` no se ejecutan en GPU. Para la referencia FP16 se uso ONNX Runtime, pero no se especifica hardware.
- Compatibilidad con GPU de consumo: no aplica.
- Opciones de despliegue: dx-openpilot y dx-open-runtime (runners oficiales del autor); descarga via `huggingface-cli download Xylolabs/openpilot-DEEPX --local-dir openpilot-dxm1`.
- Latencia y throughput: 75-102 FPS en modo single y 124-329 FPS en modo async segun modelo, con los valores detallados en la tabla de benchmarks.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio autor enlaza a npu-benchmarks, donde se recogen datos cruzados entre distintas NPUs para los mismos modelos; no se incluyen cifras en esta ficha.

| Aspecto | openpilot-DEEPX (DX-M1) | openpilot FP16 ONNX (referencia) | Otras NPUs |
|---|---|---|---|
| Formato | DXNN v9 INT8 | ONNX FP16 | no disponible |
| Throughput | 75-102 FPS single / 124-329 FPS async | no disponible | no disponible |
| Concordancia | coseno 0,988-0,997 (excepto grupo Light-speed 2) | linea base | no disponible |
| Licencia | MIT | MIT (commaai/openpilot) | no disponible |

## Limitaciones y advertencias

- El autor indica explicitamente que los builds son solo para evaluacion offline y que no deben usarse para controlar un vehiculo.
- El grupo Light-speed 2, Flip Flop, MD v3, Mountain Dew y Cinque v3 comparte un binario con baja concordancia frente a FP16 (coseno 0,807546; 9,49 m de MAE longitudinal y 0,211 m lateral en 0-3 s), lo que lo hace inadecuado incluso para evaluaciones de control.
- La cuantizacion INT8 introduce desviaciones numericas; los cosenos de 0,988-0,997 en el resto de modelos no garantizan equivalencia funcional en todos los escenarios.
- Los benchmarks se limitan a 30 frames de un unico recorrido (Kia EV6); no hay validacion en otros recorridos, condiciones meteorologicas o dominios.
- El repositorio no documenta la arquitectura interna, el numero de parametros ni el dataset de entrenamiento de las redes.
- Requiere hardware DEEPX DX-M1 y versiones concretas de runtime, driver y firmware; no hay soporte para GPU ni CPU.
- Proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- No se especifican sesgos conocidos ni limitaciones de idioma porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-DEEPX
- commaai/openpilot: https://github.com/commaai/openpilot
- dx-openpilot: https://github.com/XylolabsInc/dx-openpilot
- dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y MANIFEST.json: referenciados en la model card dentro del propio repositorio de Hugging Face (no se proporciona URL directa).
