# Xylolabs/openpilot-Mobilint-ARIES

## Resumen

openpilot-Mobilint-ARIES es una coleccion de 43 paquetes de pesos cuantizados en formato `.mxqpack` (W8A16O16) generados a partir de 36 checkpoints del proyecto commaai/openpilot, el sistema de asistencia a la conduccion de codigo abierto. La publica Xylolabs y cubre versiones de openpilot desde la v0.8.2 hasta la version "Scarab" del 14 de diciembre de 2026. Los paquetes se compilan con `aries-open-compiler` para ejecutarse en la NPU Mobilint ARIES MLA100 mediante `aries-open-runtime`.

El repositorio no contiene un LLM generativo, sino redes neuronales de vision y politica pensadas para conduccion autonoma (modelos driving) y monitorizacion del conductor (modelos dmonitoring). La cuantizacion W8A16O16 permite desplegar inferencia INT8 en un acelerador de borde con consumo reducido, delegando en la MLA100 el 88,7-99,8 % de las operaciones MAC (convoluciones densas y capas lineales) y dejando el resto de operaciones en la CPU anfitriona.

Su relevancia actual es practica: demuestra un flujo completo de compilacion ONNX a NPU de borde para openpilot, con benchmarks medidos sobre fotogramas reales de un Kia EV6 y fidelidad numerica frente a ONNX Runtime FP32 (coseno entre 0,9973 y 1,0000). El tamano total del repositorio es de 1,6 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de vision y politica de openpilot (convoluciones densas y capas lineales compiladas para NPU MLA100); tipo de arquitectura base no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelos no generativos de texto; procesan fotogramas) |
| Tipos de cuantizacion | W8A16O16 (pesos INT8, activaciones INT16) empaquetados en `.mxqpack` |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | `.mxqpack` (empaquetado propietario de Mobilint); origen ONNX compilado con aries-open-compiler |
| Numero de checkpoints | 36 checkpoints de openpilot, 43 paquetes |
| Versiones cubiertas | v0.8.2 hasta Scarab (2026-12-14) |
| Acelerador objetivo | Mobilint ARIES MLA100 (`/dev/aries0`) |
| Runtime | aries-open-runtime (`4497e29`), driver aries-open-driver 1.15.0 |

## Arquitectura y entrenamiento

Los paquetes derivan de los modelos oficiales de commaai/openpilot, que combinan redes de vision (backbone convolucional para procesar imagenes de camara) y cabezas de politica para prediccion de trayectoria y deteccion de eventos, junto con modelos de monitorizacion del conductor (`dmonitoring`) que analizan la cabina. El proceso de Xylolabs no reentrena los modelos: toma los checkpoints ONNX de openpilot, los compila con `aries-open-compiler` (commits `15c10f6`/`292988b`/`5c629f6`) y genera paquetes `.mxqpack` cuantizados en W8A16O16 para el runtime `aries-open-runtime` (`4497e29`).

El reparto de computo es mixto: las convoluciones densas y las capas lineales (entre el 88,7 % y el 99,8 % de los MAC) se ejecutan en la NPU MLA100, mientras que el resto de operadores se ejecutan en la CPU anfitriona y, segun la model card, consumen la mayor parte del tiempo por fotograma. En la practica, por ejemplo, el modelo Scarab de conduccion dedica 26,53 ms a la llamada NPU y 101,51 ms a las operaciones de host. No se dispone de informacion sobre datos de entrenamiento, composicion del dataset ni uso de RLHF/DPO, ya que el entrenamiento corresponde a commaai y no se documenta en esta model card.

## Capacidades

- Inferencia de modelos de conduccion autonoma de openpilot: prediccion de trayectoria y percepcion a partir de fotogramas de camara (modelos `driving`).
- Inferencia de modelos de monitorizacion del conductor (`dmonitoring`): analisis de la cabina para deteccion de atencion y estado del conductor.
- Ejecucion acelerada en NPU MLA100 con fidelidad numerica alta frente a FP32 (coseno 0,9973-1,0000 sobre 30 fotogramas reales de Kia EV6).
- Despliegue en hardware de borde con cuantizacion INT8/INT16 reducida en memoria.
- No es un modelo de lenguaje: no tiene generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues.
- Soporte de multiples versiones de openpilot (v0.8.2 a Scarab) con un manifiesto (`MANIFEST`) y notas de temporizacion (`BENCHMARKS.md`).

## Casos de uso

- **Prototipado de ADAS en hardware de borde**: ejecutar los modelos de openpilot sobre la NPU MLA100 con un consumo y latencia adecuados para dispositivos embebidos, siguiendo el flujo de `aries-rt pack-onnx` y ejecucion en `/dev/aries0`.
- **Monitorizacion del conductor en vehiculos**: usar `dmonitoring/super-leicht-2` (12,99 FPS, 76,92 ms por fotograma, coseno 0,9993) para tareas de deteccion de atencion en sistemas de cabina.
- **Validacion de fidelidad numerica de cuantizacion**: comparar el coseno frente a ONNX Runtime FP32 (valores entre 0,9973 y 1,0000) para decidir si un checkpoint concreto es apto para produccion.
- **Integracion en un stack openpilot modificado**: sustituir la ejecucion en GPU/CPU por la ejecucion en MLA100 en ramas de desarrollo o forks comunitarios, con el mismo modelo upstream.
- **Evaluacion de versiones de openpilot**: comparar el rendimiento (FPS y latencia) entre checkpoints historicos (v0.8.2, v0.9.7, v0.9.8, v0.10.0) y recientes (Scarab) para elegir el mas adecuado segun restricciones de latencia.
- **Investigacion en despliegue NPU de redes convolucionales**: analizar el impacto del reparto NPU/host (por ejemplo, 26,53 ms NPU frente a 101,51 ms de operaciones host en Scarab) como cuello de botella de rendimiento.

## Benchmarks y rendimiento

Resultados medidos en MLA100 con `aries-open-driver` 1.15.0 sobre 30 fotogramas reales de Kia EV6; el coseno se calcula frente a ONNX Runtime FP32 y los FPS son 1000 dividido por la media en milisegundos.

| Modelo | Tarea | Fichero | FPS | Med (ms) | NPU / host (ms) | MAC en NPU | Coseno EV6 |
|---|---|---|---:|---:|---:|---:|---:|
| Scarab (2026-12-14) | Driving | W8A16 | 7,81 | 128,39 | 26,53 / 101,51 | 95,5 % | 0,9990 |
| Filet o Fish Vision (v0.9.8) | Driving | W8A16 | 13,82 | 72,27 | 22,39 / 49,96 | 94,6 % | 0,9973 |
| Steam Powered Policy (v0.10.0) | Driving | W8A16 | 410,76 | 2,41 | 1,28 / 1,16 | 99,7 % | 0,9997 |
| North Dakota (v0.9.7) | Driving | W8A16 | 12,71 | 78,54 | 25,03 / 53,66 | 94,9 % | 0,9979 |
| Super Leicht 2 (v1.0) | DM | W8A16 | 12,99 | 76,92 | 40,09 / 36,89 | 97,1 % | 0,9993 |
| v0.8.2 (d70becde) | DM | W8A16 | 14,46 | 69,13 | 46,16 / 23,00 | 88,7 % | 1,0000 |

Nota de la model card: los ficheros de conduccion de Springbock y Scarab son identicos porque comma renombro el modelo. El resto de resultados (43 paquetes) esta en `BENCHMARKS.md`.

## Requisitos de hardware

- **Acelerador obligatorio**: NPU Mobilint ARIES MLA100 accesible como `/dev/aries0`; no se documenta ejecucion en GPU.
- **VRAM estimada**: no disponible; el despliegue es sobre NPU de borde y memoria compartida del sistema.
- **GPU recomendadas**: no aplica; el runtime objetivo es la MLA100. No se indica compatibilidad con A100, H100 ni RTX 4090.
- **CPU anfitriona**: ejecuta el resto de operadores, que consumen la mayor parte del tiempo por fotograma (hasta 101,51 ms en Scarab), por lo que su rendimiento condiciona la latencia final.
- **Despliegue**: `aries-open-compiler` para compilar ONNX a `.mxqpack`, `aries-open-runtime` y driver `aries-open-driver` 1.15.0; la descarga se realiza con `hf download`.
- **Latencia y throughput**: segun los benchmarks anteriores, entre 2,41 ms y 128,39 ms por fotograma (7,81-410,76 FPS) segun el modelo.
- **Tamano del repositorio**: 1,6 GB para los 43 paquetes.

## Comparativa con modelos similares

No disponible. La model card no compara con alternativas fuera de los distintos checkpoints de openpilot, y no se dispone de datos de otros paquetes para NPU de conduccion comparables.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite tareas de generacion de texto, razonamiento ni tool calling.
- El rendimiento esta dominado por las operaciones ejecutadas en la CPU anfitriona, no por la NPU; la latencia real depende del host.
- Solo se ejecuta en hardware Mobilint ARIES MLA100; no hay indicios de portabilidad a GPU u otras NPU.
- La cuantizacion W8A16O16 introduce una pequena desviacion numerica respecto a FP32 (coseno 0,9973 en el peor caso documentado).
- Los benchmarks se han medido sobre 30 fotogramas de un unico vehiculo (Kia EV6); no hay garantia de generalizacion a otras condiciones.
- Los modelos upstream son de commaai/openpilot y el proyecto es comunitario: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.
- Licencia MIT, sin restricciones documentadas de uso comercial, pero se recomienda revisar la licencia y las condiciones de openpilot upstream para uso en vehiculos reales.
- No se proporciona informacion sobre sesgos, idiomas ni datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-Mobilint-ARIES
- Model card y benchmarks: https://huggingface.co/Xylolabs/openpilot-Mobilint-ARIES (ficheros `BENCHMARKS.md` y `MANIFEST`)
- Upstream openpilot: https://github.com/commaai/openpilot
- Compilador: https://github.com/XylolabsInc/aries-open-compiler
- Runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio de la organizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafica de benchmarks: https://huggingface.co/Xylolabs/openpilot-Mobilint-ARIES/resolve/main/openpilot-aries-benchmarks-dark.png
