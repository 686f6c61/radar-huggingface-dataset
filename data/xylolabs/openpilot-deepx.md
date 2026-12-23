# Xylolabs/openpilot-DEEPX

## Resumen

openpilot-DEEPX es una coleccion de builds INT8 en formato DXNN v9 de los modelos de conduccion y monitorizacion del conductor de commaai/openpilot, exportados para las NPU DEEPX DX-M1. El repositorio lo mantiene Xylolabs y cubre las versiones de openpilot desde la v0.8.0 hasta Scarab (14-12-2026) y Super Leicht 2 (15-11-2026), con 71 archivos (65 binarios distintos) repartidos en 63 carpetas identificadas por nombre en clave. El objetivo es ejecutar la pila de percepcion de openpilot sobre aceleradores de borde en lugar de GPU, con cuantizacion INT8 y un runtime especifico (dxrt).

El repositorio incluye dos familias de modelos: modelos de conduccion (driving), que estiman trayectoria y velocidad a partir de las camaras, y modelos de monitorizacion del conductor (dmonitoring), que analizan la atencion del conductor. La exportacion se realiza con scripts propios de Xylolabs y el empaquetado se distribuye bajo licencia MIT, heredando la licencia MIT de los modelos originales de comma.ai.

La relevancia practica del repositorio es acotada pero concreta: permite desplegar openpilot en hardware con NPU DEEPX DX-M1 con un rendimiento medido de entre 76 y 102 FPS en un solo flujo, aunque el propio autor advierte de un problema conocido grave en la salida de velocidad de la mayoria de builds, lo que limita su uso en produccion hasta que se corrija.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (redes de percepcion de openpilot exportadas a DXNN v9) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelos de vision, no de lenguaje) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible (no aplica: modelos de vision) |
| Licencia | MIT |
| Formato de pesos | DXNN v9 (.dxnn), binarios para NPU DEEPX DX-M1 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna de los modelos originales de openpilot en la documentacion proporcionada. Lo que si se detalla es el proceso de exportacion: los modelos se convierten a grafos DXNN v9 cuantizados a INT8 para ejecutarse en la NPU DEEPX DX-M1, con variantes de compilacion identificadas por sufijos como IQR-300 (modelos de conduccion) y EMA-300 (modelos de monitorizacion del conductor). El repositorio incluye 65 binarios distintos en 63 carpetas, lo que refleja la evolucion de openpilot a lo largo de varias versiones.

La validacion se realiza comparando la salida del grafo INT8 DXNN contra el grafo ONNX original en FP16 sobre 30 fotogramas reservados de un Kia EV6, midiendo similitud coseno. Los resultados muestran cosenos de 0,991 a 0,997 para la mayoria de builds, pero de 0,808 para la build v0.11.2, lo que el autor senala como un problema conocido. Ademas, el autor advierte de que la salida de velocidad de las builds de conduccion (salvo la v0.11.2, que directamente no debe usarse) presenta errores de hasta 31 m/s en simulacion sobre dos rutas, lo que invalida su uso para control de velocidad.

## Capacidades

- Percepcion de conduccion: estimacion de trayectoria y velocidad a partir de camaras para el sistema openpilot.
- Monitorizacion del conductor: deteccion de atencion y estado del conductor (modelo Super Leicht 2, el mas reciente de la familia DM).
- Inferencia en NPU de borde: ejecucion en DEEPX DX-M1 con cuantizacion INT8.
- Compatibilidad con dos runtimes: DX-RT 3.5.0 (runtime oficial de DEEPX) y dx-open-runtime sobre dxm1-open 3.0.0.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al tratarse de modelos de vision para conduccion.

## Casos de uso

- Prototipado de openpilot en hardware de borde: permite ejecutar los modelos de conduccion y monitorizacion sobre una NPU DX-M1 en lugar de una GPU, con 76-102 FPS en un solo flujo, adecuado para bancos de pruebas y vehiculos de desarrollo.
- Investigacion en cuantizacion INT8 para vision en automocion: el repositorio ofrece comparativas de fidelidad (coseno frente a FP16) y de rendimiento entre runtimes, util para estudiar el impacto de la cuantizacion en modelos de conduccion.
- Evaluacion de runtimes alternativos: la comparativa entre DX-RT y dx-open-runtime (77,01 frente a 95,64 FPS en el mismo archivo) sirve para decidir que runtime desplegar en una plataforma DX-M1.
- Integracion en pipelines de monitorizacion del conductor: el modelo Super Leicht 2 (EMA-300) con 1,31 ms de latencia en NPU y 76,76 FPS en DX-RT es adecuado para sistemas de deteccion de distraccion en tiempo real.
- Banco de pruebas de regresion de openpilot: los 65 binarios de distintas versiones permiten comparar el comportamiento de versiones historicas de openpilot sobre el mismo hardware.
- Educacion y divulgacion tecnica: el repositorio documenta el flujo de exportacion a DXNN y las metricas de validacion, util como referencia para otros proyectos de despliegue en NPU.

## Benchmarks y rendimiento

Rendimiento de un solo flujo en una DX-M1 (PCIe Gen3 x4, firmware 2.7.6, host AMD Ryzen 5 9600X). Coseno medido contra el grafo ONNX en FP16 sobre 30 fotogramas reservados de un Kia EV6.

| Modelo | Tarea | DXNN | DX-RT FPS | dx-open-runtime FPS | NPU (ms) | Coseno EV6 |
|---|---|---|---:|---:|---:|---:|
| Crumbly Cheddar (= Springbock, Scarab), velocidad no fiable | Conduccion | IQR-300 | 77,01 | 95,64 | 6,99 | 0,997109 |
| Smoked Cheddar, velocidad no fiable | Conduccion | IQR-300 | 83,59 | - | 6,99 | 0,997175 |
| Cheddar (= Fairy Tale), velocidad no fiable | Conduccion | IQR-300 | 83,19 | - | 6,99 | 0,991358 |
| v0.11.2, problema conocido, no usar | Conduccion | IQR-300 | 102,55 | - | 5,06 | 0,807546 |
| Scarab, velocidad no fiable | Conduccion | IQR-300 | - | - | - | 0,997106 |
| Super Leicht 2 (ultimo DM) | Monitorizacion del conductor | EMA-300 | 76,76 | 98,46 | 1,31 | 0,991424 |

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1, con interfaz PCIe Gen3 x4 y firmware 2.7.6 (version empleada en las pruebas).
- Host de pruebas: AMD Ryzen 5 9600X.
- VRAM: no aplica; la inferencia se ejecuta en la NPU DX-M1, no en GPU.
- GPU recomendadas: no disponible; el repositorio esta orientado exclusivamente a NPU DEEPX DX-M1.
- Opciones de despliegue: DX-RT 3.5.0 sobre driver 2.7.0, o dx-open-runtime sobre dxm1-open 3.0.0; descarga mediante `hf download` con filtros por carpeta.
- Latencia y throughput: 76-102 FPS en un solo flujo segun modelo y runtime; latencia de NPU de 1,31 ms para el modelo de monitorizacion y de 5,06-6,99 ms para los de conduccion.

## Comparativa con modelos similares

| Modelo | Tarea | Formato | Hardware | Rendimiento | Licencia |
|---|---|---|---|---|---|
| openpilot-DEEPX (este repo) | Conduccion y monitorizacion | DXNN v9 INT8 | NPU DEEPX DX-M1 | 76-102 FPS (1 flujo) | MIT |
| openpilot upstream (commaai) | Conduccion y monitorizacion | ONNX / modelos originales | GPU / CPU | no disponible en esta ficha | MIT |
| Alternativas de monitorizacion del conductor en NPU | Monitorizacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos de conduccion o monitorizacion del conductor en la informacion proporcionada.

## Limitaciones y advertencias

- Problema conocido grave en la salida de velocidad: el autor advierte de errores de hasta 31 m/s en v0.11.2, 22 m/s en Cheddar, 16 m/s en Smoked Cheddar y 15 m/s en Springbock en simulacion sobre dos rutas. No deben usarse en produccion para control de velocidad.
- La build v0.11.2 no debe usarse: su coseno frente al modelo original es de 0,808, muy inferior al resto.
- La similitud coseno alta (0,991-0,997) en el resto de builds no garantiza la fiabilidad de la salida de velocidad, segun el propio autor.
- La validacion se limita a 30 fotogramas de un unico vehiculo (Kia EV6); no hay evidencia de generalizacion a otras condiciones o vehiculos.
- Dependencia de hardware especifico: los binarios DXNN solo se ejecutan en NPU DEEPX DX-M1 con los runtimes y drivers indicados.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Licencia MIT para el empaquetado y los modelos upstream; el uso comercial esta permitido por la licencia, pero las advertencias tecnicas desaconsejan el despliegue en produccion.
- No hay informacion sobre sesgos, alucinacion ni cobertura multilingue porque no son modelos de lenguaje.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/openpilot-DEEPX
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-deepx/
- Suite dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Proyecto dx-openpilot: https://github.com/XylolabsInc/dx-openpilot
- Repositorio upstream openpilot: https://github.com/commaai/openpilot
- Repositorio tensix-bfp-gptq (assets de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- Indice de benchmarks: BENCHMARKS.md (dentro del repositorio de Hugging Face)
