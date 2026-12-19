# Xylolabs/openpilot-v0.11.2-DX-M1

## Resumen

Xylolabs/openpilot-v0.11.2-DX-M1 es un paquete de modelos de conduccion autonoma y monitorizacion del conductor derivados de commaai/openpilot, compilados como binarios DXNN v9 en INT8 para las NPU DEEPX DX-M1. Lo desarrolla Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y se distribuye bajo licencia MIT con un tamano de repositorio de 0,5 GB.

El paquete agrupa varias variantes de modelo de conduccion (Springbock, Crumbly Cheddar, Smoked Cheddar, Fairy Tale, Light-speed 2, Flip Flop, MD v3, Mountain Dew y Cinque v3) y de monitorizacion del conductor (Super Leicht, Super Leicht 2 y Le Mans GT3). Cada fichero `.dxnn` se ejecuta como un unico grafo en la NPU sin fallback a CPU, lo que permite inferencia de baja latencia en hardware de borde.

Su relevancia actual reside en que demuestra la portabilidad de los modelos de openpilot a aceleradores NPU dedicados con cuantizacion INT8, alcanzando entre 75 y 103 FPS en modo single y hasta 329 FPS en modo asincrono sobre una tarjeta DX-M1 M.2, con una similitud coseno frente a FP16 ONNX Runtime de hasta 0,997. No obstante, el autor lo marca explicitamente como material de evaluacion offline y advierte de que varios binarios no deben usarse para controlar un vehiculo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de conduccion y monitorizacion del conductor (arquitectura interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelos de percepcion, no de lenguaje) |
| Tipos de cuantizacion | INT8 (calibracion IQR-300, MinMax-300 y EMA-300 segun variante) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | DXNN v9 (`.dxnn`), compilado desde ONNX para NPU DEEPX DX-M1 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de las redes (capas, bloques, cabeceras de prediccion ni diseno del encoder). Los modelos son derivados de commaai/openpilot y se han convertido a formato DXNN v9 mediante un pipeline de compilacion para NPU DEEPX DX-M1 con cuantizacion INT8. El repositorio incluye tres estrategias de calibracion distintas: IQR-300 (usada en los modelos de conduccion), MinMax-300 (variante alternativa para Springbock) y EMA-300 (usada en los modelos de monitorizacion del conductor).

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF o DPO, dado que no se trata de modelos de lenguaje. La innovacion tecnica destacable es la compilacion de cada modelo como un unico grafo NPU sin fallback a CPU, lo que garantiza que toda la inferencia ocurre en el acelerador. Los benchmarks se midieron sobre 30 fotogramas retenidos de una ruta Kia EV6 frente a FP16 ONNX Runtime, con metricas de similitud coseno y errores MAE longitudinal y lateral.

## Capacidades

- Prediccion de trayectoria y control de conduccion autonoma (variantes Springbock, Crumbly Cheddar, Smoked Cheddar, Fairy Tale, Light-speed 2, Flip Flop, MD v3, Mountain Dew y Cinque v3).
- Monitorizacion del conductor: deteccion de estado y atencion del conductor (variantes Super Leicht, Super Leicht 2 y Le Mans GT3).
- Inferencia en NPU DEEPX DX-M1 en INT8 con ejecucion de grafo unico sin fallback a CPU.
- Ejecucion sincrona (single FPS) y asincrona (async FPS) con throughput medido.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Evaluacion offline de modelos de conduccion en NPU: usar los binarios `.dxnn` con los runners de dx-openpilot para medir FPS, latencia y similitud coseno frente a FP16 ONNX Runtime antes de considerar cualquier despliegue.
- Prototipado de sistemas de monitorizacion del conductor en hardware de borde: las variantes Super Leicht y Le Mans GT3 permiten validar deteccion de atencion del conductor a 75-79 FPS single y 124-133 FPS asincrono sobre DX-M1.
- Benchmarking comparativo entre NPU: el repositorio npu-benchmarks de Xylolabs permite contrastar el rendimiento de DX-M1 frente a otros aceleradores en las mismas tareas.
- Investigacion en cuantizacion INT8 para percepcion automotriz: comparar las calibraciones IQR-300, MinMax-300 y EMA-300 y su impacto en la similitud coseno frente a FP16.
- Integracion en pipelines de investigacion sobre openpilot: los binarios son compatibles con el ecosistema dx-openpilot y dx-open-runtime para experimentar con forks de openpilot.
- Validacion de portabilidad de modelos de percepcion a NPU de bajo consumo: el caso de uso principal es demostrar que modelos de conduccion pueden ejecutarse en un acelerador M.2 de PCIe Gen3 x4 sin CPU fallback.
- Reproduccion de metricas de replay: el repositorio incluye BENCHMARKS.md y MANIFEST.json para reproducir las metricas sobre la ruta EV6.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, DX-RT 3.5.0, driver 2.7.0, firmware 2.7.6) sobre 30 fotogramas retenidos de Kia EV6 frente a FP16 ONNX Runtime:

| Modelo | Tarea | DXNN | Single FPS | Async FPS | Coseno EV6 |
|---|---|---|---:|---:|---:|
| Springbock / Crumbly Cheddar | Conduccion | IQR-300 | 77,01 | 240,51 | 0,997109 |
| Springbock | Conduccion | MinMax-300 | 83,46 | 240,55 | 0,997062 |
| Smoked Cheddar | Conduccion | IQR-300 | 83,59 | 240,44 | 0,997175 |
| Fairy Tale | Conduccion | IQR-300 | 83,19 | 240,86 | 0,991358 |
| Light-speed 2 a Cinque v3 (5 modelos) | Conduccion | IQR-300 | 102,55 | 329,00 | 0,807546 |
| Super Leicht 2 | Monitorizacion | EMA-300 | 76,76 | 130,20 | 0,991424 |
| Super Leicht | Monitorizacion | EMA-300 | 75,82 | 133,09 | 0,991083 |
| Le Mans GT3 | Monitorizacion | EMA-300 | 78,57 | 124,62 | 0,988466 |

El grupo Light-speed 2, Flip Flop, MD v3, Mountain Dew y Cinque v3 comparte un mismo binario con baja concordancia FP16 en la ruta EV6: coseno 0,807546 y errores MAE de 9,49 m longitudinal y 0,211 m lateral en el horizonte de 0-3 s.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 en formato M.2, con enlace PCIe Gen3 x4.
- Entorno de ejecucion: DX-RT 3.5.0, driver 2.7.0 y firmware 2.7.6 (versiones usadas en los benchmarks).
- VRAM estimada: no disponible; el modelo se ejecuta en NPU, no en GPU.
- GPU recomendadas: no aplica; no se documenta ejecucion en GPU.
- Compatibilidad con GPU de consumo: no disponible; el formato `.dxnn` es especifico de NPU DEEPX.
- Opciones de despliegue: dx-openpilot y dx-open-runtime (runners de Xylolabs); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 75-103 FPS en modo single y 124-329 FPS en modo asincrono segun variante, sobre DX-M1 M.2.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Hardware | Single FPS | Async FPS | Coseno EV6 | Licencia |
|---|---|---|---|---:|---:|---:|---|
| openpilot-DEEPX (Springbock IQR-300) | Conduccion | DXNN v9 INT8 | DX-M1 M.2 | 77,01 | 240,51 | 0,997109 | MIT |
| openpilot-DEEPX (Smoked Cheddar IQR-300) | Conduccion | DXNN v9 INT8 | DX-M1 M.2 | 83,59 | 240,44 | 0,997175 | MIT |
| openpilot-DEEPX (Super Leicht 2 EMA-300) | Monitorizacion | DXNN v9 INT8 | DX-M1 M.2 | 76,76 | 130,20 | 0,991424 | MIT |
| openpilot original (commaai) | Conduccion y monitorizacion | ONNX / otros | CPU, GPU, otros aceleradores | no disponible | no disponible | referencia FP16 | MIT |

La comparativa con modelos de terceros en la misma categoria (percepcion automotriz en NPU de borde) no esta disponible en la informacion proporcionada. El repositorio npu-benchmarks de Xylolabs se cita como fuente de datos cross-NPU, pero no se incluyen sus cifras.

## Limitaciones y advertencias

- Uso exclusivamente offline: el autor indica explicitamente que estos builds son para evaluacion offline y que no deben usarse para controlar un vehiculo.
- Baja fidelidad del grupo Light-speed 2 a Cinque v3: coseno 0,807546 y MAE de 9,49 m longitudinal y 0,211 m lateral en 0-3 s, lo que lo hace inadecuado para cualquier uso de control.
- Dependencia de hardware especifico: los binarios `.dxnn` solo se ejecutan en NPU DEEPX DX-M1; no hay fallback a CPU ni soporte documentado para GPU.
- Dependencia de version de runtime: los benchmarks se midieron con DX-RT 3.5.0, driver 2.7.0 y firmware 2.7.6; otras versiones pueden alterar el rendimiento o la compatibilidad.
- Evaluacion limitada: las metricas provienen de 30 fotogramas de una unica ruta (Kia EV6), por lo que la generalizacion a otras condiciones, vehiculos o entornos no esta validada.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica (no es un modelo generativo de lenguaje).
- Restricciones de licencia: MIT permite uso comercial, pero el aviso de evaluacion offline y la ausencia de validacion en carretera limitan su uso en produccion automotriz.
- Marcas: proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Sin datos de arquitectura ni de parametros: imposible estimar coste computacional teorico o comparar con otras redes de percepcion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-v0.11.2-DX-M1
- Repositorio openpilot original: https://github.com/commaai/openpilot
- dx-openpilot: https://github.com/XylolabsInc/dx-openpilot
- dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cross-NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y MANIFEST.json: referenciados en la model card dentro del repositorio de Hugging Face
