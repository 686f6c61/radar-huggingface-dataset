# Xylolabs/SmolVLA-base-DEEPX

## Resumen

SmolVLA-base-DEEPX es un paquete de grafos DXNN cuantizados en INT8 para el acelerador NPU DEEPX DX-M1, derivado del modelo vision-language-action SmolVLA-base de LeRobot (lerobot/smolvla_base). Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con DEEPX Co., Ltd. El modelo original resuelve el problema de generar acciones de robot (posiciones articulares y apertura de pinza) a partir de observaciones visuales y del estado del robot, y esta versión lo adapta para ejecutarse en hardware NPU de borde.

La relevancia de esta ficha radica en que el paquete no contiene pesos en safetensors ni GGUF, sino 198 grafos INT8 GPTQ (formato DXNN) que ejecutan las capas lineales en la NPU DX-M1, mientras el host se encarga de la atención, las normalizaciones y el flow matching. El repositorio ocupa 0,7 GB e incluye un plan por defecto de "two-plane" y un plan "fast" con distinto compromiso entre precisión y latencia. La licencia es Apache 2.0, igual que el modelo base.

La información disponible se centra en el despliegue y en la fidelidad numérica frente a PyTorch FP32, no en métricas de éxito de tarea ni en especificaciones detalladas del transformer subyacente, que quedan remitidas a la model card de lerobot/smolvla_base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basado en el modelo SmolVLA de LeRobot; capas lineales ejecutadas como grafos DXNN en NPU DX-M1 y atención, normalizaciones y flow matching en host |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 GPTQ en 198 grafos DXNN; salida FP32 (50x6: grados por articulación y porcentaje de pinza) |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a texto multilingüe) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (dxnn) para dx-open-runtime; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El paquete es una cuantización del checkpoint `lerobot/smolvla_base` (commit `5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6`). El modelo base es un SmolVLA, un modelo vision-language-action que combina un encoder de visión, un modelo de lenguaje y un cabezal de acciones que genera trayectorias mediante flow matching. En esta versión, las 198 matrices lineales se han cuantizado a INT8 con GPTQ y se han compilado a grafos DXNN que se ejecutan en la NPU DEEPX DX-M1 mediante `dx-open-runtime`; la atención, las capas de normalización y el muestreo del flow matching permanecen en el host.

No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se describe ninguna innovación adicional en el entrenamiento del modelo base más allá del pipeline de cuantización GPTQ y compilación DXNN. La salida del modelo son 50 acciones de 6 dimensiones en FP32 (grados por articulación y porcentaje de apertura de pinza), con `n_action_steps` igual a 50 por defecto.

## Capacidades

- Generación de acciones de control robótico a partir de observaciones: 50 acciones x 6 dimensiones (5 articulaciones en grados y apertura de pinza en porcentaje).
- Planificación de trayectorias cortas mediante flow matching condicionado en observaciones visuales y estado del robot.
- Ejecución en NPU de borde DEEPX DX-M1 con cuantización INT8 GPTQ de las capas lineales.
- Dos modos de ejecución intercambiables: "two-plane" (por defecto, mayor fidelidad) y "fast" (menor latencia).
- Compatibilidad con el ecosistema LeRobot y observaciones de robots SO-100, según los ejemplos de evaluación incluidos.
- No se indica soporte de tool calling, agentes, visión general, audio ni capacidades multilingües de lenguaje natural.

## Casos de uso

- Control de robots manipuladores SO-100 en el borde: el paquete ejecuta el modelo en una NPU DX-M1 con 73 MiB de memoria de host en modo two-plane, lo que permite integrarlo en controladores embebidos sin GPU dedicada.
- Manipulación de precisión con seguimiento de trayectoria completa: con `n_action_steps` 50, el modo two-plane alcanza 57 de 64 observaciones dentro del límite de 2° por articulación y 5 puntos en la pinza, adecuado cuando el robot ejecuta todo el bloque sin replanificar.
- Control reactivo con replanificación frecuente: el modo fast reduce el tiempo por bloque de 1,20 s a 1,00 s y la memoria de host de 73 MiB a 59 MiB, apto para bucles en los que se recalculan acciones cada pocos pasos.
- Evaluación comparativa de cuantización en robótica: los `eval/episode0*.obs` incluidos y el comando `--score` permiten medir nRMSE y error máximo frente a FP32 antes de desplegar en un robot real.
- Prototipado de políticas VLA en hardware de bajo consumo: el repositorio de 0,7 GB y la licencia Apache 2.0 facilitan reproducir el pipeline en placas con DX-M1 para pruebas de concepto.
- Integración en suites open source de control robótico: `dx_open_vla` y `dx-open-runtime` v0.6.0 se compilan desde Rust en Linux y se conectan con el driver `dxm1-open`, lo que permite incrustarlo en stacks existentes de LeRobot.

## Benchmarks y rendimiento

Datos publicados por el autor con firmware 2.8.1, runtime v0.4.0, media sobre bloques de 48 chunks y 64 observaciones SO-100. El límite de tolerancia es 2° por articulación y 5 puntos en la pinza. Estas métricas miden acuerdo con PyTorch FP32, no tasa de éxito en tarea.

| Metrica | Two-plane (por defecto) | Fast |
|---|---:|---:|
| Dentro del límite en las 50 acciones (de 64 observaciones) | 57 de 64 | 32 de 64 |
| Dentro del límite en las primeras 15 / 5 acciones | 64 / 64 | 51 / 63 |
| Peor error | 4,4° (shoulder pan) | 21,7° (shoulder lift) |
| nRMSE medio de acción (unidades normalizadas) | 0,023 | 0,069 |
| Tiempo por bloque de 50 acciones | 1,20 s | 1,00 s |
| Memoria de host, pico | 73 MiB | 59 MiB |

No se han publicado resultados de benchmarks de tarea ni métricas de comparación con otros modelos VLA en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 como acelerador principal para las 198 capas lineales INT8 GPTQ; el host ejecuta atención, normalizaciones y flow matching.
- Memoria de host: 73 MiB de pico en modo two-plane y 59 MiB en modo fast, según los benchmarks del autor.
- Sistema operativo: Linux, con compilación desde fuente de `dx-open-runtime` v0.6.0 (Rust, `cargo build --release`) y el driver `dxm1-open`.
- GPU: no se requiere GPU; no se documenta soporte en A100, H100, RTX 4090 ni GPUs de consumo.
- Opciones de despliegue: binario `dx_open_vla` de dx-open-runtime; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,20 s por bloque de 50 acciones en modo two-plane y 1,00 s en modo fast; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/SmolVLA-base-DEEPX | no disponible | no disponible | DXNN INT8 GPTQ | Apache 2.0 | Hugging Face, 110 descargas, 1 like |
| lerobot/smolvla_base (modelo base) | no disponible | no disponible | Pesos PyTorch/safetensors (segun el repo base) | no disponible en la informacion proporcionada | Hugging Face, commit referenciado `5e8d12a6...` |
| Otros modelos VLA de borde | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación documentada es contra la ejecución FP32 del modelo base en PyTorch, expresada en nRMSE (0,023 en two-plane y 0,069 en fast) y error máximo (4,4° y 21,7° respectivamente). No hay cifras de otros VLA en la información disponible.

## Limitaciones y advertencias

- Las métricas publicadas miden acuerdo numérico con PyTorch FP32, no éxito de tarea en robot real; el rendimiento en manipulación efectiva no está cuantificado.
- El modo fast degrada notablemente la fidelidad: 32 de 64 observaciones dentro del límite frente a 57 de 64 en two-plane, con error máximo de 21,7° en shoulder lift.
- La cuantización INT8 GPTQ introduce error acumulado en cadenas largas de acciones; el autor recomienda two-plane cuando el robot ejecuta las 50 acciones completas y fast cuando se replanifica cada pocos pasos.
- El despliegue está atado al hardware DEEPX DX-M1, al driver `dxm1-open` y a `dx-open-runtime` v0.6.0 en Linux; no hay ruta documentada para GPU o CPU genéricas.
- El proyecto es comunitario e independiente: no está afiliado ni respaldado por DEEPX Co., Ltd., y las marcas DEEPX y DX-M1 pertenecen a dicha empresa.
- No se documentan idiomas soportados, sesgos, riesgos de alucinación en texto ni comportamiento fuera del dominio robótico; el modelo no está pensado para tareas de lenguaje general.
- No se detalla el número de parámetros ni la longitud de contexto del modelo base, lo que dificulta estimar costes de memoria o límites de secuencia.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el fichero NOTICE por atribuciones adicionales del modelo base y de las herramientas de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX
- Modelo base: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/smolvla-base-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime (v0.6.0): https://github.com/XylolabsInc/dx-open-runtime
- Sección dx_open_vla del runtime: https://github.com/XylolabsInc/dx-open-runtime/tree/main/runtime#dx_open_vla
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (activos de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
- Fichero BENCHMARKS.md: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/blob/main/NOTICE
