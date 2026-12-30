# Xylolabs/openpilot-Mobilint-ARIES

## Resumen

openpilot-Mobilint-ARIES es un paquete de pesos compilados (`.mxqpack`) que empaqueta 36 checkpoints del proyecto openpilot de comma.ai (43 packs en total, desde la version `v0.8.2` hasta el checkpoint Scarab del 14 de diciembre de 2026) para su ejecucion en la NPU ARIES MLA100 de Mobilint. Lo publica la organizacion Xylolabs en Hugging Face (usuario `Xylolabs`, repo de 1,6 GB) y se distribuye dentro de su ecosistema `mblt-open-compiler` / `mblt-open-runtime`, con compilacion previa a la version `v0.1.1`.

No es un modelo de lenguaje: son redes convolucionales y lineales orientadas a conduccion autonoma (`driving`) y monitorizacion del conductor (`dmonitoring`), cuantizadas en W8A16O16 con precision de 8 bits en pesos, 16 bits en activaciones y 16 bits en salida. Su relevancia practica es que ofrece una via de despliegue determinista en hardware automotriz de borde, con medidas publicadas de FPS, latencia y paridad numerica (coseno) frente a ONNX Runtime en FP32 sobre 30 fotogramas reales de un Kia EV6.

El modelo opera en un regimen hibrido: las convoluciones densas y las capas lineales (entre el 88,7 % y el 99,8 % de los MAC) se ejecutan en la MLA100, mientras que el resto de operadores corre en la CPU del host y consume la mayor parte del tiempo por fotograma. Esta particion condiciona directamente el rendimiento real del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de conduccion y monitorizacion (convolucionales densas y lineales) procedentes de commaai/openpilot; ejecucion hibrida NPU + CPU del host |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16O16 (pesos INT8, activaciones y salida 16 bits) en formato `.mxqpack` |
| Idiomas soportados | no disponible (no es un modelo de linguaje natural) |
| Licencia | `xylolabs-proprietary-1.0` para los archivos compilados; modelos originales bajo MIT (commaai/openpilot) |
| Formato de pesos | `.mxqpack` (compilado con `mblt-open-compiler`); los ONNX de origen no se distribuyen en este repo |

## Arquitectura y entrenamiento

El repositorio contiene builds de checkpoints del stack openpilot, no modelos entrenados desde cero por Xylolabs. Las arquitecturas originales corresponden a las redes de percepcion, vision y politica de conduccion de comma.ai, junto con la red de monitorizacion del conductor (`dmonitoring`). El proceso de publicacion consiste en importar cada checkpoint a ONNX y compilarlo con `mblt-open-compiler` (builds de desarrollo anteriores a `v0.1.1`) hacia el formato `.mxqpack` que consume `mblt-open-runtime`.

La cuantizacion es W8A16O16, un esquema mixto que mantiene las activaciones y las salidas en 16 bits para no degradar la precision de la salida de control. La particion de computo delega las capas lineales y convolucionales densas a la NPU MLA100 (88,7-99,8 % de los MAC segun el checkpoint) y el resto de operadores a la CPU. Los datos de entrenamiento, el numero de tokens o episodios y el uso de tecnicas como RLHF o DPO no aplican o no estan documentados en la informacion disponible.

## Capacidades

- Percepcion de conduccion (`driving`): los checkpoints `scarab`, `filet-o-fish`, `north-dakota` y `steam-powered` generan predicciones de conduccion a partir de las camaras del vehiculo.
- Monitorizacion del conductor (`dmonitoring`): los checkpoints `super-leicht-2` y `v0-8-2-d70becde` evaluan el estado del conductor.
- Inferencia en NPU de borde: ejecucion en MLA100 mediante `mblt-open-runtime` y carga directa con `aries-rt pack-onnx --device /dev/aries0`.
- Paridad numerica frente a FP32: coseno medido entre 0,9973 y 1,0000 respecto a ONNX Runtime FP32.
- Cobertura de versiones: 36 checkpoints distintos (43 packs, incluido el renombrado de Springbock a Scarab) desde `v0.8.2` hasta `2026-12-14`.
- Sin capacidades de generacion de texto, tool calling, agentes, vision generica, matematicas ni multilingueismo: no se trata de un LLM ni de un modelo multimodal de proposito general.

## Casos de uso

- Prototipado de conduccion asistida sobre MLA100: cargar el checkpoint de conduccion mas reciente (Scarab) y medir latencia real por fotograma (128,39 ms de mediana, 7,81 FPS) antes de fijar presupuesto de ciclo de control.
- Politica de conduccion de baja latencia: el checkpoint `steam-powered_policy` (v0.10.0) alcanza 410,76 FPS con 2,41 ms de mediana y solo 1,16 ms en el host, lo que permite evaluar bucles de control rapidos con casi todo el computo en la NPU (99,7 % de MAC).
- Monitorizacion del conductor en interior de habitaculo: `dmonitoring_super-leicht-2` ofrece 12,99 FPS (76,92 ms de mediana) con coseno 0,9993, adecuado para deteccion de distraccion o sueno a frecuencia de camara interior.
- Validacion de regresiones por version: comparar el coseno de cada checkpoint frente a ONNX Runtime FP32 (por ejemplo, 1,0000 en `v0.8.2` frente a 0,9973 en `filet-o-fish`) para decidir que version es aceptable tras la compilacion.
- Integracion en pipelines de autonomia con `mblt-open-runtime`: usar los `.mxqpack` como artefactos de despliegue versionados, con el changelog del 28 de diciembre de 2026 como garantia de que una reconstruccion no altera pesos ni resultados.
- Caracterizacion de cuellos de botella hibridos: perfilar la proporcion entre llamada NPU y operadores en host (por ejemplo, 26,53 ms frente a 101,51 ms en Scarab) para justificar el paso de operadores adicionales a la NPU.
- Evaluacion comparativa de checkpoints historicos: los 36 checkpoints permiten reproducir el comportamiento de openpilot desde `v0.8.2` en un banco de pruebas fijo con las mismas metricas de FPS y coseno.

## Benchmarks y rendimiento

Medidas en MLA100 con `aries-open-driver` 1.15.0. El coseno se calcula frente a ONNX Runtime FP32 sobre 30 fotogramas reales de un Kia EV6 ejecutados en la tarjeta. Los FPS se obtienen como 1000 / media.

| Modelo | Tarea | Fichero | FPS | Mediana (ms) | NPU / ops host (ms) | MAC en NPU | Coseno EV6 |
|---|---|---|---:|---:|---:|---:|---:|
| Scarab (`2026-12-14`) | Conduccion | W8A16 | 7,81 | 128,39 | 26,53 / 101,51 | 95,5 % | 0,9990 |
| Filet o Fish Vision (`v0.9.8`) | Conduccion | W8A16 | 13,82 | 72,27 | 22,39 / 49,96 | 94,6 % | 0,9973 |
| Steam Powered Policy (`v0.10.0`) | Conduccion | W8A16 | 410,76 | 2,41 | 1,28 / 1,16 | 99,7 % | 0,9997 |
| North Dakota (`v0.9.7`) | Conduccion | W8A16 | 12,71 | 78,54 | 25,03 / 53,66 | 94,9 % | 0,9979 |
| Super Leicht 2 (`v1.0`) | Monitorizacion del conductor | W8A16 | 12,99 | 76,92 | 40,09 / 36,89 | 97,1 % | 0,9993 |
| v0.8.2 (`d70becde`) | Monitorizacion del conductor | W8A16 | 14,46 | 69,13 | 46,16 / 23,00 | 88,7 % | 1,0000 |

Notas: Springbock y Scarab comparten ficheros de conduccion porque comma renombro el modelo. Los resultados restantes de los 43 packs estan en `BENCHMARKS.md` y `MANIFEST` del repositorio.

## Requisitos de hardware

- NPU obligatoria Mobilint ARIES MLA100; no hay builds para otro acelerador en este repositorio.
- Driver y runtime: `aries-open-driver` 1.15.0 para las medidas publicadas, `mblt-open-runtime` y dispositivos expuestos como `/dev/aries0`.
- Repositorio de 1,6 GB; descarga parcial recomendada con `hf download --include` para traer solo el checkpoint necesario (por ejemplo la carpeta `dmonitoring/super-leicht-2`).
- No es viable en GPU de consumo (RTX 4090 y similares): los ficheros son artefactos `.mxqpack` ligados al compilador de Mobilint y no hay indicacion de conversion a GGUF, safetensors ni ejecucion en vLLM, llama.cpp, Ollama o TGI.
- Latencia medida: entre 2,41 ms (Steam Powered Policy) y 128,39 ms (Scarab) de mediana por fotograma, segun checkpoint.
- Throughput: 7,81-410,76 FPS segun checkpoint. En los checkpoints pesados el host CPU domina el tiempo (hasta 101,51 ms de 128,39 ms en Scarab).
- La carga inicial se realiza con `aries-rt pack-onnx` sobre el `.mxqpack`, con `--iters 25` en el ejemplo de la model card.

## Comparativa con modelos similares

No hay datos de benchmarks de terceros sobre estos checkpoints en la informacion disponible; la comparativa se limita a las variantes internas del propio repositorio.

| Modelo | Tarea | FPS | Mediana (ms) | MAC en NPU | Coseno EV6 | Licencia |
|---|---|---:|---:|---:|---:|---|
| Steam Powered Policy (`v0.10.0`) | Conduccion | 410,76 | 2,41 | 99,7 % | 0,9997 | Xylolabs Proprietary 1.0 (MIT upstream) |
| Filet o Fish Vision (`v0.9.8`) | Conduccion | 13,82 | 72,27 | 94,6 % | 0,9973 | Xylolabs Proprietary 1.0 (MIT upstream) |
| North Dakota (`v0.9.7`) | Conduccion | 12,71 | 78,54 | 94,9 % | 0,9979 | Xylolabs Proprietary 1.0 (MIT upstream) |
| Scarab (`2026-12-14`) | Conduccion | 7,81 | 128,39 | 95,5 % | 0,9990 | Xylolabs Proprietary 1.0 (MIT upstream) |
| Super Leicht 2 (`v1.0`) | Monitorizacion del conductor | 12,99 | 76,92 | 97,1 % | 0,9993 | Xylolabs Proprietary 1.0 (MIT upstream) |

Comparativa con modelos de terceros: no disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene contexto, idiomas, tool calling ni capacidades de generacion; cualquier uso fuera de conduccion y monitorizacion del conductor queda fuera de su proposito.
- Dependencia de hardware y software propietarios: los `.mxqpack` solo se ejecutan con el runtime y el driver de Mobilint; no hay ruta de despliegue alternativa documentada.
- Cuello de botella en CPU: entre el 49 % y el 79 % del tiempo por fotograma en los checkpoints pesados se consume en operadores que no van a la NPU.
- Compilaciones con version de desarrollo: los paquetes se generaron con builds de `mblt-open-compiler` anteriores a `v0.1.1`, no con una version estable.
- Licencia restrictiva: los archivos compilados y los textos se rigen por Xylolabs Proprietary License 1.0; el uso comercial requiere revisar `LICENSE`, y los modelos originales mantienen la licencia MIT de commaai/openpilot.
- Sin datos de sesgo ni de alucinacion: no se ha publicado informacion al respecto; en sistemas de conduccion, el riesgo se traduce en errores de prediccion no cuantificados fuera de las 30 muestras del Kia EV6.
- Evaluacion muy acotada: la paridad numerica se ha medido sobre 30 fotogramas de una unica ruta y vehiculo, no sobre un conjunto exhaustivo.
- El proyecto es una iniciativa comunitaria independiente y no esta afiliado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- El repositorio no registra descargas ni "likes" y no tiene pipeline asociado, por lo que no hay senales externas de validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/openpilot-Mobilint-ARIES
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/openpilot-mobilint-aries/
- Compilador: https://github.com/XylolabsInc/mblt-open-compiler
- Runtime: https://github.com/XylolabsInc/mblt-open-runtime
- Proyecto upstream: https://github.com/commaai/openpilot
- Repositorio relacionado del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion incluida en el repo: `BENCHMARKS.md`, `MANIFEST`, `LICENSE`, `LICENSE-ORIGINAL`
