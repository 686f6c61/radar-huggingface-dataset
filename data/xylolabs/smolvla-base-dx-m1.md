# Xylolabs/SmolVLA-base-DX-M1

## Resumen

SmolVLA-base-DX-M1 es una cuantizacion y empaquetado del modelo vision-language-action (VLA) lerobot/smolvla_base optimizado para el acelerador NPU DEEPX DX-M1. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y se distribuye bajo licencia Apache 2.0. El problema que resuelve es ejecutar un modelo de politica robotica VLA en hardware de borde con NPU dedicada: 198 grafos INT8 GPTQ ejecutan las capas lineales en la NPU mientras el host mantiene atencion, normalizaciones y flow matching.

La relevancia actual radica en que permite inferencia robotica de borde sin GPU: el repo ocupa 0.7 GB, el pico de memoria en host es de 73 MiB en el plan por defecto y 59 MiB en el plan rapido, con un coste por chunk de 50 acciones de 1,20 s (dos planos, por defecto) o 1,00 s (rapido). El modelo base es SmolVLA de LeRobot (Hugging Face), que traduce observaciones de camara y estado del robot en trayectorias de accion para brazos como el SO-100. La salida son 50x6 valores FP32 en grados y porcentaje de pinza.

No hay datos disponibles sobre la arquitectura interna exacta, numero de parametros ni longitud de contexto del modelo base en la informacion proporcionada; lo que si esta documentado es el esquema de despliegue mediante 198 grafos INT8 GPTQ para DX-M1 y la libreria dxrt (dx-open-runtime v0.6.0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | vision-language-action (VLA) base SmolVLA; capas lineales ejecutadas como 198 grafos INT8 GPTQ en NPU DX-M1, con atencion, normas y flow matching en host; arquitectura interna detallada no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 GPTQ (198 grafos), con planes de ejecucion "two-plane" (por defecto) y "fast" |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | grafos DXNN (.dxnn) para dx-open-runtime, mas pack de runtime; no se distribuyen pesos safetensors ni GGUF en este repo |

## Arquitectura y entrenamiento

El modelo deriva de lerobot/smolvla_base (revision 5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6) y se redistribuye como grafos DXNN para el runtime dx-open-runtime de Xylolabs. La estrategia de ejecucion divide el computo: las capas lineales se han cuantizado a INT8 con GPTQ y compilado en 198 grafos DXNN que corren en la NPU DEEPX DX-M1; el host ejecuta atencion, normalizaciones y el muestreo por flow matching. El pack de runtime incluye sumas de verificacion SHA256 y dos planes de ejecucion, "two-plane" (por defecto) y "fast", que cambian la asignacion de grafos y el consumo de memoria.

No se dispone de datos sobre el entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) ni de innovaciones de entrenamiento especificas del paquete. Tampoco se documenta en la informacion disponible si el paquete aplica decodificacion especulativa u otras tecnicas de aceleracion; la unica optimizacion documentada es la cuantizacion INT8 GPTQ y la particion NPU/host descrita.

## Capacidades

- Generacion de acciones roboticas: produce 50x6 salidas FP32 en grados por articulacion y porcentaje de pinza a partir de observaciones de camara y estado del brazo.
- Control de manipulacion tipo SO-100: el benchmark se realiza sobre 64 observaciones del brazo SO-100 con 48-chunk mean.
- Vision-lenguaje-accion: procesa observaciones visuales y las traduce en trayectorias; el detalle de las capacidades linguisticas del base no esta disponible.
- Despliegue en NPU de borde: ejecucion sobre DEEPX DX-M1 con driver dxm1-open y runtime dx-open-runtime v0.6.0 en Linux.
- Dos modos de ejecucion seleccionables: two-plane (mas fiel al FP32, pensado para ejecutar el chunk completo con n_action_steps 50) y fast (replanteo cada pocas acciones).
- Verificacion de integridad: el pack incluye SHA256SUMS que el runtime comprueba antes de ejecutar.
- Herramientas de evaluacion y puntuacion incluidas: comandos `dx_open_vla` y `--score` para calificar 64 frames sobre los episodios de ejemplo.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Manipulacion de brazo robotico SO-100 en laboratorio: usar el paquete con el plan two-plane para ejecutar chunks completos de 50 acciones, con un error peor documentado de 4,4 grados (shoulder pan) y cumplimiento del limite de 2 grados por articulacion en 57 de 64 observaciones. Es adecuado cuando la fidelidad al modelo FP32 importa mas que la latencia.
- Replanteo frecuente en control reactivo: elegir el plan fast, que re-planifica cada pocas acciones con 1,00 s por chunk, 59 MiB de pico en host y 51 de 63 aciertos en las primeras 15/5 acciones, para tareas donde la trayectoria cambia rapidamente.
- Despliegue en robot de borde sin GPU: ejecutar el modelo en una placa con DEEPX DX-M1 en Linux usando dxm1-open y dx-open-runtime v0.6.0, con 0,7 GB de repo y pico de 73 MiB de memoria en host, lo que permite integrarlo en equipos embebidos con recursos limitados.
- Pipeline de evaluacion automatizada en CI: usar `dx_open_vla --score` sobre los episodios `eval/episode0[01]_*.obs` para calcular nRMSE y errores maximos tras cambios de runtime o de grafos, con verificacion previa de SHA256SUMS para detectar artefactos corruptos o manipulados.
- Investigacion en cuantizacion GPTQ para VLA: comparar el comportamiento de los planes two-plane y fast frente a PyTorch FP32 (54 de 64 frente a 32 de 64 dentro del limite) para estudiar como la cuantizacion INT8 afecta a tareas de accion continua frente a tareas discretas.
- Prototipado de politicas de manipulacion con LeRobot: reutilizar el modelo base lerobot/smolvla_base para generar nuevos grafos DXNN y validar la integracion con dx-open-runtime antes de integrar el modelo en un robot fisico.
- Formacion y reproduccion de resultados: seguir la guia "Slowstart for humans" de la model card, compilando dx_open_vla con cargo y comparando la salida contra los ficheros de referencia para entender el flujo complejo de pack, grafos y evaluacion.

## Benchmarks y rendimiento

Firmware 2.8.1, runtime v0.4.0, media sobre 48 chunks, 64 observaciones SO-100. Limite: 2 grados por articulacion y 5 puntos en la pinza. Los resultados miden concordancia con PyTorch FP32, no exito de tarea.

| Metrica | Two-plane (por defecto) | Fast |
|---|---:|---:|
| Dentro del limite en las 50 acciones | 57 de 64 | 32 de 64 |
| Dentro del limite en las primeras 15 / 5 acciones | 64 / 64 | 51 / 63 |
| Peor error | 4,4 grados (shoulder pan) | 21,7 grados (shoulder lift) |
| nRMSE medio de accion (unidades normalizadas) | 0,023 | 0,069 |
| Tiempo por chunk de 50 acciones | 1,20 s | 1,00 s |
| Memoria pico en host | 73 MiB | 59 MiB |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni tasas de exito de tarea.

## Requisitos de hardware

- NPU: DEEPX DX-M1 con firma de firmware 2.8.1 (los benchmarks se tomaron con esta version), driver dxm1-open y runtime dx-open-runtime v0.6.0 compilado desde Rust en Linux.
- VRAM: no aplica; el modelo corre en NPU con ejecucion de grafos DXNN y memoria de host, con pico documentado de 73 MiB (two-plane) y 59 MiB (fast).
- GPU: no necesaria para inferencia del paquete; no se documenta uso en A100, H100 ni RTX 4090.
- Latencia y throughput documentados: 1,20 s por chunk de 50 acciones en two-plane y 1,00 s en fast. No se indica el throughput en acciones por segundo fuera del chunk.
- Espacio en disco: repo de 0,7 GB, mas el codigo de dx-open-runtime y el driver.
- Opciones de despliegue: dx-open-runtime (herramienta `dx_open_vla`) sobre Linux; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo VLA de este formato.
- Compilacion del runtime: `cargo build --release --manifest-path runtime/Cargo.toml` con salida en el directorio de build.
- Comprobacion de integridad: el runtime verifica `SHA256SUMS` antes de ejecutar; al cambiar al plan fast hay que copiar tambien el `SHA256SUMS` correspondiente y eliminar `pack/twoplane.txt`.

## Comparativa con modelos similares

| Modelo | Tipo | Params | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|---|
| SmolVLA-base-DX-M1 (Xylolabs) | VLA cuantizado INT8 GPTQ, grafos DXNN para DX-M1 | no disponible | no disponible | 57/64 dentro de limite (two-plane), 1,20 s/chunk; 32/64 (fast), 1,00 s/chunk | Apache 2.0 | HF, dx-open-runtime |
| lerobot/smolvla_base (Hugging Face LeRobot) | VLA base en PyTorch | no disponible en esta ficha | no disponible | referencia FP32 frente a la cual se mide la concordancia | Apache 2.0 (segun repo base; confirmar en su card) | HF |
| Otros paquetes VLA para NPUs de borde | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con modelos como OpenVLA, pi0 o RT-2 no esta respaldada por datos en la informacion proporcionada; no se incluyen cifras para no inventarlas.

## Limitaciones y advertencias

- Los benchmarks publicados miden concordancia con PyTorch FP32, no exito de tarea en el robot. Un modelo con buena concordancia puede fallar en la tarea real por factores de control o de entorno.
- El plan fast degrada notablemente la fidelidad: solo 32 de 64 observaciones dentro del limite de 2 grados y un peor error de 21,7 grados en shoulder lift, frente a 4,4 grados en two-plane. Debe usarse solo si se replanifica cada pocas acciones.
- El modelo esta empaquetado para DEEPX DX-M1 con dx-open-runtime; no es portable directamente a GPU ni a otros NPUs sin re-empaquetar. El firmware y el runtime estan fijados (2.8.1 y v0.6.0) en los benchmarks, y cambios de version pueden alterar los resultados.
- La model card no reporta sesgos, riesgos de alucinacion ni evaluacion de idiomas; el modelo es de accion robotica, no de generacion de texto libre.
- El modelo es un proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX Co., Ltd.
- La licencia es Apache 2.0, pero el uso comercial debe cumplir los terminos de las dependencias del runtime, del driver y del modelo base lerobot/smolvla_base; consultar NOTICE y las licencias de esos repositorios.
- Al cambiar de plan hay que actualizar SHA256SUMS y eliminar pack/twoplane.txt; olvidarlo puede provocar errores de verificacion o de seleccion de plan.
- No hay datos sobre idiomas soportados ni longitud de contexto; no debe asumirse capacidad conversacional ni multilingue.
- No se dispone de informacion de consumo energetico, temperatura de operacion ni vida util del dispositivo DX-M1 en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-DX-M1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Revision del base usada: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/smolvla-base-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime (dashboard `dx_open_vla`): https://github.com/XylolabsInc/dx-open-runtime/tree/main/runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets de la card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Notas de benchmarks: https://huggingface.co/Xylolabs/SmolVLA-base-DX-M1/blob/main/BENCHMARKS.md
- Nota de licencia: https://huggingface.co/Xylolabs/SmolVLA-base-DX-M1/blob/main/NOTICE
- Imagen de resultados: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX/resolve/main/smolvla-dxm1-dark.png
