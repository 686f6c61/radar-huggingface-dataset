# Xylolabs/SmolVLA-base-DX-M1

## Resumen

SmolVLA-base-DX-M1 es una version compilada y cuantizada del modelo vision-language-action (VLA) `lerobot/smolvla_base`, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante grafos DXNN y el runtime `dx-open-runtime`. No es un modelo de lenguaje generativo al uso: recibe observaciones de un robot (imagenes de camara y estado articular) y emite un chunk de 50 acciones de 6 grados de libertad (5 articulaciones mas pinza) en grados y porcentaje de pinza.

La relevancia practica esta en que permite llevar un VLA de robótica a hardware de borde sin GPU: 198 grafos INT8 con cuantizacion GPTQ ejecutan las capas lineales en la NPU, mientras la CPU host se encarga de la atencion, las normalizaciones y el flow matching. El paquete completo ocupa 0,7 GB, con dos planes de ejecucion intercambiables (two-plane por defecto y fast) que equilibran fidelidad frente a latencia: 1,20 s y 1,00 s por chunk de 50 acciones respectivamente.

El checkpoint no se evalua frente a exito de tarea, sino frente a la concordancia con la implementacion PyTorch FP32 del modelo base, lo que conviene tener presente al interpretar las cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basado en SmolVLA, con capas lineales ejecutadas en NPU como grafos DXNN INT8 GPTQ y atencion, normas y flow matching en host |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de accion robotica, no de texto) |
| Tipos de cuantizacion | INT8 GPTQ (198 grafos) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`.dxnn`) y paquete `pack` para `dx-open-runtime`; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una adaptacion cuantizada de `lerobot/smolvla_base` (revision `5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6`). La inferencia se divide en dos dominios: 198 grafos INT8 GPTQ ejecutan las proyecciones lineales sobre la NPU DX-M1, y el host ejecuta la atencion, las normalizaciones y el bloque de flow matching que genera las acciones. La salida es un tensor de 50x6 en FP32 expresado en grados y porcentaje de pinza, correspondiente a 50 pasos de accion.

Existen dos planes de ejecucion: `two-plane` (por defecto, pensado para cuando el robot ejecuta el chunk completo, con `n_action_steps` de 50) y `fast` (para cuando se replanifica cada pocos pasos). No se proporcionan datos sobre el dataset de entrenamiento, numero de tokens, proceso de RLHF/DPO ni innovaciones de entrenamiento del modelo base en la informacion disponible.

## Capacidades

- Generacion de acciones roboticas: produce chunks de 50 acciones de 6 dimensiones (5 articulaciones en grados y pinza en porcentaje).
- Control de brazo robotico tipo SO-100: los benchmarks se realizan sobre 64 observaciones de SO-100.
- Vision-lenguaje-accion: consume observaciones con imagenes y estado del robot (formato de observacion `.obs` del ecosistema LeRobot).
- Ejecucion en NPU de borde: disenado para la NPU DEEPX DX-M1 con el driver `dxm1-open`.
- Dos modos de planificacion: two-plane (mayor fidelidad) y fast (menor latencia).
- Verificacion de integridad: el flujo de uso comprueba `SHA256SUMS` antes de ejecutar.
- No dispone de capacidades de generacion de texto, codigo, matematicas ni tool calling: es un modelo de accion, no un LLM.

## Casos de uso

- Control de brazos roboticos de bajo coste: el modelo emite chunks de 50 acciones en 1,00-1,20 s sobre una NPU DX-M1, lo que permite operar un SO-100 sin GPU dedicada en el puesto de trabajo.
- Robótica de borde en entornos industriales: al ejecutarse sobre una NPU de bajo consumo con 59-73 MiB de memoria host pico, encaja en controladores embebidos donde no cabe una GPU.
- Replanificacion frecuente en tareas dinamicas: el plan `fast` (1,00 s por chunk) esta pensado para escenarios en los que el robot replanifica cada pocos pasos en lugar de ejecutar el chunk completo.
- Ejecucion de trayectorias completas en tareas repetitivas: el plan `two-plane` (57 de 64 chunks dentro del limite de 2 grados por articulacion) es adecuado cuando el robot ejecuta los 50 pasos sin replanificar.
- Integracion en pipelines LeRobot existentes: al derivar de `lerobot/smolvla_base`, las observaciones y el formato de acciones son compatibles con el ecosistema LeRobot, lo que facilita sustituir la inferencia PyTorch por la ruta DXNN.
- Validacion de despliegue en produccion: el paquete incluye episodios de evaluacion (`eval/episode0[01]_*.obs`) y una herramienta `--score` para medir la concordancia con FP32 antes de poner el robot en marcha.
- Prototipado de investigacion en VLA sobre hardware no NVIDIA: permite reproducir el comportamiento de SmolVLA en plataformas DEEPX sin reentrenar.

## Benchmarks y rendimiento

Firmware 2.8.1, runtime `v0.4.0`, media de 48 chunks, 64 observaciones SO-100. Limite: 2 grados por articulacion, 5 puntos en la pinza.

| Metrica | Two-plane (por defecto) | Fast |
|---|---:|---:|
| Dentro del limite en las 50 acciones | 57 de 64 | 32 de 64 |
| En las primeras 15 / 5 acciones | 64 / 64 | 51 / 63 |
| Peor error | 4,4 grados (shoulder pan) | 21,7 grados (shoulder lift) |
| nRMSE medio de accion (unidades normalizadas) | 0,023 | 0,069 |
| Tiempo por chunk de 50 acciones | 1,20 s | 1,00 s |
| Memoria host pico | 73 MiB | 59 MiB |

Estas cifras miden concordancia con PyTorch FP32, no exito de tarea. No se han publicado resultados de benchmarks de exito de tarea en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 obligatoria para los 198 grafos DXNN; no hay ruta de ejecucion alternativa documentada en la model card.
- Memoria host pico: 73 MiB en modo two-plane y 59 MiB en modo fast.
- Tamano del repositorio: 0,7 GB (incluye grafos, pack y episodios de evaluacion).
- GPU: no se requiere ni se documenta soporte para CUDA, ROCm ni Metal.
- Sistema operativo: Linux, con el driver `dxm1-open` y `dx-open-runtime` v0.6.0 (binario `dx_open_vla` compilado con Cargo/Rust).
- Despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; el unico runtime es `dx-open-runtime`.
- Latencia: 1,20 s por chunk de 50 acciones en two-plane y 1,00 s en fast (firmware 2.8.1, runtime v0.4.0). No se proporciona throughput adicional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA-base-DX-M1 (este) | no disponible | no disponible | 57/64 chunks dentro de 2 grados vs FP32 (two-plane); 1,20 s/chunk | Apache 2.0 | Hugging Face, requiere NPU DX-M1 |
| lerobot/smolvla_base | no disponible | no disponible | Referencia FP32 del modelo anterior | no disponible en la informacion | Hugging Face |
| Otros VLA de borde (RT-1, OpenVLA, pi0) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros VLA en la informacion proporcionada; la unica comparacion directa posible es frente al modelo base `lerobot/smolvla_base`, del que este checkpoint es una version cuantizada.

## Limitaciones y advertencias

- Las metricas publicadas miden concordancia con PyTorch FP32, no exito de la tarea robotica; un 57/64 dentro del limite no equivale a una tasa de exito del 89 % en tareas reales.
- El modo `fast` degrada notablemente la fidelidad: solo 32 de 64 chunks dentro del limite y un peor error de 21,7 grados en shoulder lift, frente a 4,4 grados en two-plane. Solo es adecuado si se replanifica cada pocos pasos.
- Dependencia fuerte de hardware: requiere NPU DEEPX DX-M1, driver `dxm1-open` y runtime `dx-open-runtime` v0.6.0 en Linux. No hay ruta documentada para ejecutarlo en GPU o CPU.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- No se documentan sesgos, composicion del dataset de entrenamiento ni cobertura de idiomas del modelo base en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero `NOTICE` incluido en el repositorio.
- El repositorio tiene un uso muy bajo (34 descargas, 1 like) y fue creado en diciembre de 2026; no hay evidencia de validacion externa ni de mantenimiento a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-DX-M1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Revision del modelo base: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/smolvla-base-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Documentacion de `dx_open_vla`: https://github.com/XylolabsInc/dx-open-runtime/tree/main/runtime#dx_open_vla
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: https://huggingface.co/Xylolabs/SmolVLA-base-DX-M1/blob/main/BENCHMARKS.md
