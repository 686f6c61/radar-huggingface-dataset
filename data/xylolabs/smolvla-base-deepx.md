# Xylolabs/SmolVLA-base-DEEPX

## Resumen

SmolVLA-base-DEEPX es un checkpoint optimizado para NPU de lerobot/smolvla_base, un modelo vision-language-action (VLA) disenado para control de robots manipuladores. Lo publica Xylolabs como grafos DXNN para el acelerador DEEPX DX-M1, cuantizados a INT8 mediante GPTQ, con el objetivo de ejecutar la inferencia de politica robotica en un NPU de borde en lugar de una GPU de servidor.

El paquete incluye 198 grafos GPTQ que ejecutan las capas lineales en el NPU, mientras que la atencion, las normalizaciones y el flow matching se ejecutan en el host. Sobre 64 observaciones del robot SO-100, la variante por defecto (two-plane) cumple el limite de precision en 57 de 64 episodios con un error maximo de 4,4 grados y un tiempo de 1,20 s por chunk de 50 acciones, con 73 MiB de memoria pico en host.

Su relevancia actual radica en que demuestra un flujo de despliegue reproducible para cuantizacion de modelos VLA en NPUs especializadas, con herramientas de puntuacion incluidas (dx_open_vla) y dos configuraciones de compromiso precision/velocidad. El tamano del repositorio es de 0,7 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) con flow matching; capas lineales en NPU, atencion/norms/flow matching en host |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 GPTQ (198 grafos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (DXRT) para NPU DX-M1, con pack/twoplane.txt y SHA256SUMS |

## Arquitectura y entrenamiento

El modelo base es lerobot/smolvla_base, un VLA que combina percepcion visual, instrucciones en lenguaje natural y prediccion de acciones para brazos roboticos (SO-100 en los experimentos publicados). El checkpoint de Xylolabs no reentrena el modelo: aplica cuantizacion GPTQ a las capas lineales (198 grafos INT8) para ejecutarlas sobre el NPU DX-M1, y mantiene en el host la atencion, las normalizaciones y el bucle de flow matching.

No se proporcionan datos sobre el dataset de entrenamiento del modelo base en esta ficha, ni sobre el proceso de cuantizacion mas alla de la referencia a GPTQ. La innovacion principal del paquete es el pipeline de despliegue: el runtime dx-open-runtime, la herramienta dx_open_vla para inferencia y evaluacion, y las configuraciones two-plane (por defecto, mayor precision) y fast (menor latencia).

## Capacidades

- Generacion de acciones continuas para brazos roboticos (SO-100) a partir de observaciones visuales y prompt de tarea.
- Control multi-paso por chunks de 50 acciones (n_action_steps por defecto 50).
- Modo two-plane (por defecto) orientado a precision cuando el robot ejecuta el chunk completo.
- Variante fast para replanificacion frecuente cada pocos pasos.
- Evaluacion integrada con dx_open_vla --score sobre ficheros .obs con prompt incluido.
- Ejecucion en NPU de borde DX-M1 con host de bajo consumo de memoria (73 MiB two-plane / 59 MiB fast).
- No dispone de capacidades generales de texto, codigo o matematicas: es un modelo especifico de robotica.

## Casos de uso

- Manipulacion robotica de borde: desplegar una politica VLA en un brazo SO-100 con una plataforma DX-M1 sin GPU, usando el runtime dx-open-runtime y los grafos INT8 ya compilados.
- Prototipado rapido de pipelines VLA: validar la precision frente a PyTorch FP32 con los 64 ficheros .obs incluidos y la puntuacion automatica antes de integrar en un robot fisico.
- Robotica educativa e investigacion: reproducir experimentos de SmolVLA en un entorno de bajo coste siguiendo el quickstart reproducible con Ubuntu 26.04 x86-64.
- Evaluacion de cuantizacion GPTQ en politicas VLA: comparar los modos two-plane y fast en terminos de nRMSE (0,023 vs 0,069) y error maximo (4,4 vs 21,7 grados) para ajustar el compromiso precision/latencia.
- Integracion en bucles de control con replanificacion frecuente: usar el modo fast (1,00 s por chunk de 50 acciones) cuando el planificador reevalua cada pocos pasos.
- Benchmarking de NPUs para robotica: medir throughput y memoria del DX-M1 frente a otras opciones de despliegue (GPU, CPU) con el plan reproducible del repositorio.

## Benchmarks y rendimiento

Datos declarados por el autor (firmware 2.8.1, runtime v0.4.0, media sobre 48 chunks, 64 observaciones SO-100; limite de 2 grados por articulacion y 5 puntos en el gripper). Es acuerdo con PyTorch FP32, no tasa de exito de tarea.

| Metrica | Two-plane (por defecto) | Fast |
|---|---:|---:|
| Dentro del limite en las 50 acciones | 57 de 64 | 32 de 64 |
| Dentro del limite en las primeras 15 / 5 acciones | 64 / 64 | 51 / 63 |
| Peor error | 4,4 grados (shoulder pan) | 21,7 grados (shoulder lift) |
| nRMSE medio de accion (unidades normalizadas) | 0,023 | 0,069 |
| Tiempo por chunk de 50 acciones | 1,20 s | 1,00 s |
| Memoria pico en host | 73 MiB | 59 MiB |

## Requisitos de hardware

- Acelerador: NPU DEEPX DX-M1 con el paquete dxm1-open.
- Host: Ubuntu 26.04 x86-64 con soporte AVX2/FMA; memoria pico en host de 73 MiB (two-plane) o 59 MiB (fast).
- GPU no requerida; el diseno esta orientado a ejecucion en NPU de borde.
- Software: dx-open-runtime v0.7.4 (instalacion prebuilt via script), uv 0.14.0, huggingface-hub para la descarga.
- Herramienta de ejecucion/evaluacion: dx_open_vla (--pack, --graphs, --obs, --out, --score).
- Latencia: 1,20 s por chunk de 50 acciones en two-plane y 1,00 s en fast, segun el autor.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Precision | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/SmolVLA-base-DEEPX | VLA sobre NPU DX-M1, INT8 GPTQ | nRMSE 0,023 (two-plane) | repo 0,7 GB | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | VLA base (PyTorch) | FP32 de referencia | no disponible | Apache 2.0 (segun el modelo base) | Hugging Face |
| Politicas VLA generales (p. ej. OpenVLA, RT-2) | VLA en GPU | no disponible | no disponible | no disponible | no disponible |

La comparativa con otras arquitecturas VLA no puede detallarse con datos de la informacion disponible.

## Limitaciones y advertencias

- Los benchmarks miden acuerdo con PyTorch FP32, no exito de tarea en el robot real; no hay datos de tasa de exito.
- La variante fast degrada significativamente la precision: solo 32 de 64 episodios cumplen el limite y el peor error sube a 21,7 grados. No es recomendable si el robot ejecuta el chunk completo.
- El modelo solo soporta la tarea para la que fue entrenado (control del brazo SO-100); no es un modelo de lenguaje general.
- Requiere hardware DEEPX DX-M1 y el runtime dx-open-runtime; no es portable a GPU sin recompilar los grafos.
- Al ser un proyecto de comunidad no vinculado a DEEPX Co., Ltd., no hay soporte oficial del fabricante.
- Idiomas soportados y detalle del dataset de entrenamiento del modelo base no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: uso comercial permitido conforme a los terminos de la licencia; revisar NOTICE.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX
- Modelo base: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/smolvla-base-deepx/
- dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- BENCHMARKS.md: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/blob/main/BENCHMARKS.md
- LICENSE: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/blob/main/NOTICE
