# Xylolabs/SmolVLA-base-DX-M1

## Resumen

SmolVLA-base-DX-M1 es una adaptación cuantizada del modelo SmolVLA-base de LeRobot, publicada por Xylolabs para ejecutarse sobre aceleradores NPU DEEPX DX-M1 mediante el runtime `dx-open-runtime`. Se trata de un modelo visión-lenguaje-acción (VLA) orientado a robótica: recibe observaciones del entorno (imágenes y prompt de tarea) y produce secuencias de acciones para brazos robóticos, en concreto el SO-100. El repositorio empaqueta 198 grafos INT8 GPTQ generados con DXNN que ejecutan las capas lineales en la NPU, mientras que el host se encarga de la atención, las normalizaciones y el flow matching.

La relevancia práctica de esta ficha radica en que permite ejecutar un VLA de robótica en hardware de borde con NPU en lugar de GPU, con un consumo de memoria de host medido de entre 59 y 73 MiB y un tiempo por bloque de 50 acciones de 1,0 a 1,2 segundos sobre DX-M1 M.2 por PCIe Gen3 x4. El tamaño del repositorio es de 0,7 GB y la licencia es Apache 2.0, lo que facilita su integración en proyectos comerciales.

El proyecto es una iniciativa comunitaria independiente no afiliada a DEEPX Co., Ltd., y el modelo base es `lerobot/smolvla_base` en una relación de cuantización, no de reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en SmolVLA de LeRobot; grafos DXNN con capas lineales en NPU y atención, normalizaciones y flow matching en host |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 GPTQ (198 grafos DXNN) |
| Idiomas soportados | no disponible (el prompt de tarea viaja dentro de los ficheros `.obs`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`.dxnn`/pack propietario del runtime `dxrt`) y ficheros de observación `.obs` para evaluación |
| Modelo base | lerobot/smolvla_base |
| Relacion con base | quantized |
| Libreria | dxrt |
| Pipeline | robotics |
| Tamano del repositorio | 0,7 GB |
| Plataforma objetivo | DEEPX DX-M1 (NPU de borde) |

## Arquitectura y entrenamiento

El modelo es una cuantización del checkpoint `lerobot/smolvla_base` (commit `5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6`). La arquitectura de partida es un VLA que combina un codificador de visión y un modelo de lenguaje pequeño con un cabezal de acciones, y que genera acciones mediante flow matching (un procedimiento iterativo de muestreo en lugar de una regresión directa). En esta versión no se ha reentrenado el modelo: el trabajo se ha centrado en la conversión y cuantización a INT8 con GPTQ.

La implementación se reparte entre NPU y host. Los 198 grafos INT8 GPTQ cubren las capas lineales ejecutadas en la DX-M1, mientras que el host ejecuta la atención, las normalizaciones y la parte de flow matching. Se ofrecen dos configuraciones de planes: "two-plane" (por defecto, incluye `pack/twoplane.txt`) y "fast" (usa los grafos y `SHA256SUMS` de `plans/fast/` y elimina `pack/twoplane.txt`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset original ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de acciones robóticas a partir de observaciones (visión y prompt de tarea) para el brazo SO-100: chunks de 50 acciones con 48 pasos de chunk promediados en la evaluación publicada.
- Modelo de tipo visión-lenguaje-acción: integra percepción visual y comprensión de instrucción textual en lenguaje natural (el prompt de tarea está incluido en los ficheros `.obs`).
- Control de 6 grados de libertad más pinza: el benchmark evalúa juntas angulares y 5 puntos de la pinza.
- Despliegue en NPU de borde mediante `dx-open-runtime` (v0.7.4) y los grafos DXNN precompilados.
- Ejecución con dos modos de planificación: chunk completo (two-plane) o replanificación frecuente (fast).
- Evaluación reproducible mediante la herramienta de línea de comandos `dx_open_vla` y los 64 ficheros `.obs` de muestra.

## Casos de uso

- Manipulación robótica de bajo coste en brazos SO-100: el modelo genera chunks de 50 acciones en 1,0–1,2 s sobre DX-M1, lo que permite controlar brazos impresos en 3D con hardware de bajo consumo en lugar de GPU.
- Robots educativos y de laboratorio: la instalación reproducida en Ubuntu 26.04 x86-64 con `dxm1-open` y AVX2/FMA permite montar cátedra o prácticas con un NPU M.2 y el paquete de 0,7 GB.
- Prototipado de políticas VLA en borde: como el host solo consume 59–73 MiB de memoria peak, se puede emparejar con un ordenador de placa reducida y dejar la NPU dedicada a la inferencia de las capas lineales.
- Integración en pipelines de investigación robótica: los 64 ficheros `.obs` y el comando `dx_open_vla --score` permiten medir de forma repetible la concordancia con la referencia FP32 antes de pasar a un robot real.
- Aplicaciones de manipulación con replanificación rápida: el modo fast (32 de 64 acciones dentro del límite de 2° por junta) es adecuado cuando el controlador vuelve a planificar cada pocos pasos en lugar de ejecutar todo el chunk.
- Benchmarking de cuantización para robótica: el proyecto publica comparativas entre two-plane y fast con métricas de nRMSE, error máximo y tiempo por chunk, útil como referencia para evaluar otras cuantizaciones INT8 GPTQ en NPU.
- Demostración de despliegue en NPU DEEPX: el repositorio incluye scripts de instalación con curl y `uv`, lo que simplifica la puesta en marcha en entornos de evaluación de hardware.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a acuerdo con PyTorch FP32 sobre 64 observaciones SO-100, no a tasa de éxito en tarea, con DX-M1 M.2 por PCIe Gen3 x4 en un Ryzen 5 9600X, `dxm1-open` 3.2.2, firmware 2.8.1 y runtime v0.4.0. El límite de tolerancia es de 2° por junta y 5 puntos en la pinza.

| Métrica | Two-plane (por defecto) | Fast |
|---|---:|---:|
| Dentro del límite sobre las 50 acciones | 57 de 64 (89,1 %) | 32 de 64 (50,0 %) |
| Dentro del límite en las primeras 15 / 5 acciones | 64 / 64 | 51 / 63 |
| Peor error | 4,4° (shoulder pan) | 21,7° (shoulder lift) |
| nRMSE medio de acción (unidades normalizadas) | 0,023 | 0,069 |
| Tiempo por chunk de 50 acciones | 1,20 s | 1,00 s |
| Memoria de host (peak) | 73 MiB | 59 MiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, tasas de éxito en tarea) en la información disponible.

## Requisitos de hardware

- Acelerador: NPU DEEPX DX-M1 en formato M.2 (interfaz PCIe Gen3 x4 en el entorno de medida).
- Host mínimo en las pruebas publicadas: CPU con AVX2 y FMA (Ryzen 5 9600X en el benchmark), sistema operativo Ubuntu 26.04 x86-64 con el driver `dxm1-open`.
- Memoria de host para inferencia: 73 MiB peak en modo two-plane y 59 MiB en modo fast.
- No cabe en GPU de consumo, ya que los grafos DXNN son específicos de la NPU DX-M1; no se proporcionan opciones de ejecución sobre CUDA.
- Opciones de despliegue: `dx-open-runtime` v0.7.4 (scripts de instalación con curl y `uv`), más la herramienta `dx_open_vla` para ejecución y puntuación; no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 1,20 s por chunk de 50 acciones en two-plane y 1,00 s en fast, es decir, 41,7 y 50 acciones por segundo respectivamente en el entorno de prueba.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Formato de ejecucion |
|---|---|---|---|---|---|
| Xylolabs/SmolVLA-base-DX-M1 | VLA cuantizado para NPU | no disponible | no disponible | Apache 2.0 | Grafos DXNN (dxrt) |
| lerobot/smolvla_base | VLA original de LeRobot | no disponible | no disponible | no disponible en la información | PyTorch |
| Otros VLA cuantizados | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación directa disponible es con su modelo base `lerobot/smolvla_base`. El checkpoint DX-M1 reproduce el modelo base en precisión INT8; según el proveedor, mantiene el 89 % de las acciones dentro del límite de 2° frente a la referencia FP32 en el modo two-plane, a cambio de un tiempo de 1,2 s por chunk en un NPU de borde. No se dispone de información sobre otros VLA comparables en la documentación analizada.

## Limitaciones y advertencias

- Los benchmarks publicados miden concordancia con FP32, no tasa de éxito en tarea real; no se pueden inferir capacidades de manipulación ni robustez en entornos nuevos.
- El modo fast degrada sustancialmente la precisión (32 de 64 acciones dentro del límite frente a 57 de 64 en two-plane, y un peor error de 21,7° frente a 4,4°), por lo que solo debería usarse si el robot replanifica cada pocos pasos.
- La cuantización INT8 GPTQ puede introducir errores acumulados en secuencias largas de acciones (chunks de 50 acciones según `n_action_steps` 50).
- Dependencia estricta de hardware y software: NPU DEEPX DX-M1, `dxm1-open`, `dx-open-runtime` v0.7.4, Ubuntu 26.04 x86-64 y CPU con AVX2/FMA; no hay alternativas documentadas para GPU u otras plataformas.
- No se dispone de datos sobre sesgos, idiomas ni robustez fuera de las 64 observaciones SO-100 del conjunto de evaluación.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto no está afiliado a DEEPX y las marcas DEEPX y DX-M1 pertenecen a DEEPX Co., Ltd.; hay que respetar el aviso y las condiciones de la LICENSE y NOTICE.
- Las versiones de firmware (2.8.1) y runtime (v0.4.0 en el benchmark frente a v0.7.4 en las instrucciones de instalación) deben verificarse antes de reproducir los resultados.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Xylolabs/SmolVLA-base-DX-M1
- Modelo base: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/smolvla-base-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Script de instalación v0.7.4: https://raw.githubusercontent.com/XylolabsInc/dx-open-runtime/v0.7.4/scripts/install.sh
- Documentación de benchmarks: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/blob/main/BENCHMARKS.md
- Logotipos y activos del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
