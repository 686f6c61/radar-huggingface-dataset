# Xylolabs/SmolVLA-base-DEEPX

## Resumen

SmolVLA-base-DEEPX es una compilación de grafos DXNN del modelo vision-language-action (VLA) `lerobot/smolvla_base` de LeRobot, preparada por Xylolabs para ejecutarse sobre la NPU de borde DEEPX DX-M1 mediante el runtime `dx-open-runtime`. No es un modelo entrenado desde cero: es una cuantización y compilación a INT8 (GPTQ) del checkpoint original, orientada a inferencia robótica de bajo consumo en hardware de borde.

El modelo resuelve el problema de ejecutar políticas VLA (observación visual + estado del robot → acciones de articulaciones) fuera de GPUs convencionales. De los grafos, 198 capas lineales en INT8 GPTQ se ejecutan en la NPU DX-M1, mientras que la atención, las normalizaciones y el flow matching permanecen en el host. El paquete incluye dos planes de ejecución ("two-plane" por defecto y "fast") con distinto equilibrio entre fidelidad y latencia.

Es relevante porque demuestra un flujo completo de despliegue de un VLA en NPU de borde con métricas reproducibles de concordancia frente a PyTorch FP32 (64 observaciones SO-100, ventana de 50 acciones), lo que facilita evaluar la viabilidad de robótica embebida con presupuestos de memoria y tiempo muy ajustados (73 MiB de pico en host, 1,00–1,20 s por chunk de 50 acciones).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en `lerobot/smolvla_base`; lineales en INT8 GPTQ sobre NPU DX-M1, atención/normas/flow matching en host |
| Parametros totales | no disponible (repo de 0,7 GB; parámetros del modelo base no detallados en la información) |
| Parametros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | no disponible (política de acciones con chunk de 50 acciones; no es un LM de contexto textual) |
| Tipos de cuantizacion | INT8 GPTQ (198 grafos DXNN) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN (`.dxnn`) + pack de runtime `dx-open-runtime`; no safetensors/GGUF |

## Arquitectura y entrenamiento

Se trata de una política VLA derivada de `lerobot/smolvla_base` (checkpoint `5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6`), recompilada por Xylolabs para la NPU DEEPX DX-M1. La partición de cómputo es explícita: 198 grafos DXNN en INT8 GPTQ cubren las capas lineales en la NPU, y el host ejecuta la atención, las normalizaciones y el módulo de flow matching que genera las acciones. El resultado son 50×6 salidas FP32 (grados por articulación y porcentaje de gripper).

No se proporcionan datos sobre el entrenamiento original (tokens, composición del dataset, RLHF/DPO); esa información pertenece al modelo base `lerobot/smolvla_base` y no está incluida en esta ficha. La innovación técnica destacable es la cuantización GPTQ a INT8 combinada con compilación a grafos DXNN y dos planes de ejecución ("two-plane" y "fast") que ajustan el compromiso entre fidelidad numérica y tiempo por chunk.

## Capacidades

- Generación de acciones robóticas (50×6: 5 articulaciones en grados + gripper en porcentaje) a partir de observaciones visuales y de estado.
- Política vision-language-action para manipulación con robots tipo SO-100.
- Ejecución en NPU de borde DEEPX DX-M1 con runtime `dx-open-runtime` (Rust, Linux, driver `dxm1-open`).
- Dos modos de plan: "two-plane" (por defecto, `n_action_steps` 50) y "fast" (replanificación frecuente).
- Verificación de integridad mediante `SHA256SUMS` en el flujo de evaluación.
- No disponible: tool calling, agentes multi-paso, capacidades multilingües, visión general, audio o modo de razonamiento textual.

## Casos de uso

- Manipulación robótica de borde con SO-100: el modelo genera chunks de 50 acciones a partir de observaciones, adecuado para brazos de bajo coste que requieren control local sin GPU.
- Despliegue en NPU de bajo consumo: al ejecutar las 198 lineales en DX-M1 y mantener 73 MiB de pico en host, encaja en plataformas embebidas con presupuesto de memoria reducido.
- Replanificación frecuente en entornos dinámicos: el plan "fast" (1,00 s por chunk) permite reevaluar cada pocas acciones cuando el entorno cambia.
- Ejecución de chunks completos en tareas cuasi-estáticas: el plan "two-plane" (1,20 s por chunk, 57/64 dentro del límite de 2° en las 50 acciones) es preferible cuando el robot ejecuta el chunk entero.
- Validación de cuantización en pipelines de robótica: los scripts de evaluación con 64 observaciones SO-100 permiten medir concordancia frente a FP32 antes de desplegar.
- Prototipado de políticas VLA en hardware propietario: el paquete y el runtime abierto facilitan reproducir el flujo completo (descarga, compilación, evaluación y scoring).

## Benchmarks y rendimiento

Datos publicados en la model card (firmware 2.8.1, runtime `v0.4.0`, media de 48 chunks, 64 observaciones SO-100; límite de 2° por articulación y 5 puntos en el gripper; medida de concordancia con PyTorch FP32, no de éxito de tarea):

| Metrica | Two-plane (por defecto) | Fast |
|---|---:|---:|
| Dentro del límite en las 50 acciones | 57 de 64 | 32 de 64 |
| Dentro del límite en las primeras 15 / 5 acciones | 64 / 64 | 51 / 63 |
| Peor error | 4,4° (shoulder pan) | 21,7° (shoulder lift) |
| nRMSE medio de acción (unidades normalizadas) | 0,023 | 0,069 |
| Tiempo por chunk de 50 acciones | 1,20 s | 1,00 s |
| Memoria pico en host | 73 MiB | 59 MiB |

## Requisitos de hardware

- NPU DEEPX DX-M1 para los 198 grafos DXNN en INT8 GPTQ; el resto del cómputo (atención, normas, flow matching) se ejecuta en CPU host.
- Memoria pico en host: 73 MiB (two-plane) o 59 MiB (fast).
- No requiere GPU dedicada; el flujo documentado es Linux + driver `dxm1-open` + `dx-open-runtime` v0.6.0 (compilación con Cargo/Rust).
- Despliegue: `dx_open_vla` del repositorio `dx-open-runtime`; no se documentan opciones vLLM, llama.cpp, Ollama ni TGI.
- Latencia: 1,20 s por chunk de 50 acciones (two-plane) y 1,00 s (fast), según la model card.
- No disponible: requisitos de VRAM en GPU convencionales ni throughput en otras plataformas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SmolVLA-base-DEEPX | VLA cuantizado INT8 GPTQ para NPU DX-M1 | no disponible | no disponible (chunk de 50 acciones) | 57/64 dentro de 2° (two-plane); 1,20 s/chunk | Apache 2.0 | Hugging Face + dx-open-runtime |
| lerobot/smolvla_base | VLA base en PyTorch | no disponible | no disponible | Referencia FP32 usada en la evaluación | no disponible en esta ficha | Hugging Face (LeRobot) |
| Otras políticas VLA (p. ej. familias basadas en LLM/VLM) | VLA | no disponible | no disponible | no disponible | variable | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas concretas más allá del modelo base.

## Limitaciones y advertencias

- Las métricas publicadas miden concordancia con PyTorch FP32, no tasa de éxito en tareas reales.
- El modo "fast" degrada notablemente la fidelidad: 32/64 dentro del límite frente a 57/64 en two-plane, con peor error de 21,7° en shoulder lift.
- Dependencia fuerte de hardware y software específicos: NPU DX-M1, firmware 2.8.1, runtime `dx-open-runtime` v0.6.0, driver `dxm1-open` y Linux; no es portable a GPU sin recompilar.
- El modelo es una cuantización de un checkpoint concreto de `lerobot/smolvla_base`; cambios en el base no se reflejan automáticamente.
- No se documentan sesgos, cobertura lingüística ni comportamiento fuera del dominio SO-100.
- Licencia Apache 2.0 permite uso comercial, pero el proyecto es independiente y no está afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- No disponible: información sobre alucinación, robustez ante distribuciones fuera de dominio o requisitos de calibración del dataset GPTQ.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolVLA-base-DEEPX
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/smolvla-base-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Sección `dx_open_vla`: https://github.com/XylolabsInc/dx-open-runtime/tree/main/runtime#dx_open_vla
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Modelo base: https://huggingface.co/lerobot/smolvla_base/tree/5e8d12a6e2975b0e5e5fce7c8caf47c371d257b6
- BENCHMARKS.md (referenciado en la model card): no disponible como URL directa en la información
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
