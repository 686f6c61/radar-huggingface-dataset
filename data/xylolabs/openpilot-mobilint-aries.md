# Xylolabs/openpilot-Mobilint-ARIES

## Resumen

Xylolabs/openpilot-Mobilint-ARIES es un paquete de artefactos compilados (`.mxqpack`) para la NPU Mobilint ARIES (MLA100) que contiene 15 checkpoints de redes neuronales de conduccion autonoma y monitorizacion del conductor extraidos del proyecto commaai/openpilot. Cubre 6 modelos de la tarea de conduccion (driving) y 9 de monitorizacion del conductor (dmonitoring), en versiones que van desde `v0.8.2` hasta los modelos recientes Scarab (`2026-12-14`) y Super Leicht 2 (`2026-11-15`).

No es un modelo de lenguaje ni un transformer generativo: son redes convolucionales densas y capas lineales cuantizadas en formato W8A16O16 (pesos int8, activaciones int16, salida int16) compiladas con aries-open-compiler para ejecutarse en la NPU MLA100 mediante aries-open-runtime. El 88,7 % al 99,8 % de las MACs del modelo se ejecutan como subgrafos GEMM residentes en la NPU; convoluciones depthwise, activaciones, normalizaciones y operaciones espaciales se ejecutan en la CPU host.

Es relevante porque demuestra un flujo completo de despliegue de modelos de conduccion autonoma en hardware de borde con NPU dedicada, con metricas de fidelidad numerica (coseno frente a ONNX Runtime FP32) y de rendimiento (FPS, latencia NPU/host) publicadas para cada checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes convolucionales densas y capas lineales (checkpoints de openpilot: vision, policy y monitorizacion del conductor); no es un transformer |
| Parametros totales | no disponible (no se detalla por checkpoint) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; modelos de vision/percepcion) |
| Tipos de cuantizacion | W8A16O16 (pesos int8, activaciones int16, salida int16) |
| Idiomas soportados | no disponible (no aplica; modelos de vision) |
| Licencia | MIT |
| Formato de pesos | `.mxqpack` (paquete compilado para NPU MLA100); pesos originales en ONNX/checkpoints de openpilot |
| Tamano del repo | 0,5 GB |
| Libreria | mobilint (aries-open-runtime) |
| Hardware objetivo | Mobilint ARIES (MLA100 NPU) |

## Arquitectura y entrenamiento

Los modelos incluidos son los checkpoints oficiales de commaai/openpilot para conduccion y monitorizacion del conductor. La arquitectura de openpilot combina redes de vision (procesamiento de camara) con redes de politica (policy) que producen las salidas de control, y modelos de dmonitoring que estiman el estado del conductor a partir de la camara interior. No son modelos de lenguaje: no hay tokens, contexto ni decodificacion autoregresiva.

El entrenamiento y la composicion del dataset corresponden al proyecto upstream commaai/openpilot y no se detallan en la model card. La innovacion tecnica de este paquete es la compilacion: aries-open-compiler (`5c629f6`) transforma los grafos ONNX en subgrafos GEMM residentes en la NPU MLA100 en precision W8A16O16, dejando en CPU host las operaciones no soportadas (depthwise conv, activaciones, normalizaciones y ops espaciales). Se reporta que entre el 88,7 % y el 99,8 % de las MACs se ejecutan en la NPU, y se valida la fidelidad numerica con la similitud coseno frente a ONNX Runtime FP32.

## Capacidades

- Percepcion visual para conduccion autonoma: los modelos de driving procesan imagenes de camara para estimar la escena y alimentar la politica de control.
- Prediccion de politica de conduccion: el checkpoint `cd210 Policy` genera salidas de control a muy alta frecuencia (355,91 FPS).
- Monitorizacion del conductor (dmonitoring): 9 checkpoints que estiman el estado del conductor a partir de la camara interior.
- Ejecucion en NPU de borde: inferencia int8/int16 de baja potencia (11,9-17,0 W medidos) sobre MLA100.
- Compatibilidad con el runtime aries-open-runtime y el empaquetado `.mxqpack` con `aries-rt pack-onnx`.
- No soporta generacion de texto, tool calling, agentes, razonamiento simbolico ni capacidades multilingues: no es un modelo de lenguaje.

## Casos de uso

- Conduccion asistida en vehiculo de borde: desplegar los checkpoints de driving (Scarab, cd210, Falcon Punch, v0.8.2) sobre una NPU MLA100 para ejecutar percepcion y politica en tiempo real con un consumo medido de 11,9-17,0 W, adecuado para plataformas embebidas de automocion.
- Monitorizacion del conductor en cabina: usar los checkpoints de dmonitoring (Super Leicht 2, v0.8.2) para detectar distraccion o somnolencia a 12-15 FPS sobre hardware de bajo consumo.
- Prototipado de sistemas openpilot en hardware alternativo: sustituir la inferencia en GPU/CPU por ejecucion en NPU MLA100 manteniendo fidelidad numerica (coseno >= 0,987 en los casos reportados) para validar el pipeline de control.
- Validacion de compiladores y cuantizacion: emplear los paquetes `.mxqpack` y las metricas de MACs en NPU como referencia para evaluar aries-open-compiler y aries-open-runtime en modelos convolucionales reales.
- Investigacion en conduccion autonoma de codigo abierto: reproducir los benchmarks de los checkpoints de openpilot en un entorno de laboratorio con NPU dedicada para comparar latencias NPU/host.
- Integracion en pipelines de CI de modelos de borde: automatizar la compilacion y el empaquetado de checkpoints de openpilot con `aries-rt pack-onnx` y verificar la similitud coseno frente a FP32 como test de regresion.

## Benchmarks y rendimiento

Medidos en Mobilint ARIES (MLA100, aries-open-driver 1.15.0, 45-47 C, 11,9-17,0 W) sobre 12 fotogramas reservados frente a ONNX Runtime FP32:

| Modelo | Tarea | Fichero | FPS | Med (ms) | NPU / Host (ms) | NPU MACs | Coseno |
|---|---|---|---:|---:|---:|---:|---:|
| Scarab (2026-12-14) | Driving | W8A16 | 7,97 | 124,71 | 25,73 / 99,74 | 95,5 % | 0,999606 |
| cd210 Vision (v0.9.8) | Driving | W8A16 | 9,15 | 109,20 | 23,29 / 85,98 | 94,7 % | 0,987236 |
| cd210 Policy (v0.9.8) | Driving | W8A16 | 355,91 | 2,80 | 1,48 / 1,32 | 99,8 % | 0,999259 |
| Falcon Punch (v0.8.16) | Driving | W8A16 | 6,72 | 148,41 | 73,66 / 75,19 | 91,7 % | 0,999758 |
| Super Leicht 2 | DM | W8A16 | 12,21 | 81,36 | 40,69 / 41,21 | 97,1 % | 0,996150 |
| v0.8.2 (d70becde) | DM | W8A16 | 15,45 | 64,65 | 44,90 / 19,81 | 88,7 % | 0,999926 |

Segun la model card, los 15 checkpoints completos, las huellas DDR, las puntuaciones PCC y los flags de compilacion estan en `BENCHMARKS.md` del repositorio.

## Requisitos de hardware

- NPU objetivo: Mobilint ARIES (MLA100), dispositivo accesible como `/dev/aries0`.
- Consumo medido en los benchmarks: 11,9-17,0 W, temperatura 45-47 C.
- Tamano del repositorio completo: 0,5 GB; cada paquete `.mxqpack` es un subconjunto descargable individualmente.
- No se especifica VRAM ni memoria host requerida por checkpoint en la informacion disponible.
- Despliegue: mediante `aries-rt` (aries-open-runtime) con el comando `aries-rt pack-onnx <fichero.mxqpack> --device /dev/aries0 --iters 25`; la compilacion se hace con aries-open-compiler.
- No es compatible con vLLM, llama.cpp, Ollama ni TGI (no es un modelo de lenguaje). No se dispone de requisitos para GPU consumer.
- Latencia y throughput: ver tabla de benchmarks (6,72-355,91 FPS segun checkpoint).

## Comparativa con modelos similares

No se dispone de datos publicados de modelos comparables en la informacion proporcionada. Los checkpoints de openpilot ejecutados en GPU/CPU con ONNX Runtime FP32 se usan como referencia de fidelidad (similitud coseno), pero no se incluyen cifras de rendimiento de esos baselines en la model card.

| Alternativa | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| openpilot checkpoints en ONNX Runtime FP32 | no disponible | no aplica | no disponible | MIT | upstream commaai/openpilot |
| Otros despliegues en NPU de borde | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling, agentes ni capacidades multilingues; cualquier uso fuera de vision/percepcion y monitorizacion del conductor no es aplicable.
- Dependencia total de hardware Mobilint ARIES (MLA100) y del runtime aries-open-runtime: los `.mxqpack` no se ejecutan en GPU ni CPU convencionales sin el stack de Mobilint.
- La cuantizacion W8A16O16 introduce desviaciones numericas frente a FP32; el coseno minimo reportado es 0,987236 (cd210 Vision), lo que puede afectar a tareas sensibles a la precision.
- Parte de la carga (hasta el 11,3 % de las MACs en v0.8.2) se ejecuta en CPU host, por lo que el rendimiento depende tambien de la CPU del sistema.
- Los benchmarks se han medido sobre 12 fotogramas reservados; no se reporta evaluacion a gran escala ni en condiciones de conduccion reales.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint, Inc.
- Licencia MIT para los modelos upstream (Copyright 2018, Comma.ai, Inc.) y para el empaquetado (Copyright 2026 Jiyong Youn / Xylolabs Inc.); se debe conservar el aviso de copyright y la licencia en usos comerciales.
- Uso en conduccion real: los modelos de openpilot son de asistencia y no sustituyen la supervision humana; no se ofrecen garantias de seguridad en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/openpilot-Mobilint-ARIES
- Upstream openpilot: https://github.com/commaai/openpilot
- aries-open-compiler: https://github.com/XylolabsInc/aries-open-compiler
- aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- Repositorio de referencia de cuantizacion (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia upstream: LICENSE en el repositorio de Hugging Face
