# youttiao/microduck-expressive-cmu05t05dancehighkick

## Resumen

MicroDuck Expressive CMU05T05 Dance High Kick es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No se trata de un modelo de lenguaje, sino de una política episódica que genera acciones motoras a 50 Hz a partir de observaciones de 61 dimensiones y produce 14 salidas de control articular. El modelo ejecuta una coreografía concreta de patada alta inspirada en el dataset CMU (captura de movimiento), con una duración de 20,52 segundos de movimiento activo y un periodo de fase de entrenamiento de 29,314286 segundos.

El artefacto se distribuye en formato ONNX con el normalizador de observaciones embebido en el propio grafo, de modo que el robot debe alimentar observaciones en crudo. Se integra en el daemon del microduck a través de un manifiesto de política (esquema 2) y ocupa el slot `ground_pick`, lo que implica que la configuración del robot debe ajustarse explícitamente para que el periodo de fase coincida con el de entrenamiento.

Es relevante como ejemplo de despliegue de políticas de RL en robótica de bajo coste: el repositorio tiene 0 descargas y 0 likes, no declara licencia y su tamaño es de 0,0 GB, lo que sugiere un artefacto muy ligero orientado a inferencia en el propio robot más que a reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (arquitectura interna no disponible), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica; ventana de fase de 29,314286 s) |
| Tipos de cuantizacion | no disponible (solo se distribuye ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Duracion del episodio | 20,52 s de movimiento; periodo de fase 29,314286 s |
| Slot de política | `ground_pick` |
| Libreria | microduck |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en el entorno `Mjlab-Expressive-Cmu05T05DanceHighKick-MicroDuck`, dentro del repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`). La ejecución de entrenamiento fue `2026-12-05_02-15-50_expressive_cmu05t05dancehighkick` y el checkpoint exportado es el `999`. El periodo de fase de entrenamiento, leído de `params/env.yaml` del run, es de 29,314286 s, idéntico a `command.period_s`, lo que indica que el robot debe reproducir la fase exactamente a esa cadencia.

La arquitectura interna de la red no se detalla en la model card: solo se especifica que la observación tiene 61 dimensiones, la acción 14 dimensiones y que el normalizador de observaciones está embebido en `policy.onnx`, por lo que la entrada debe ser la observación en crudo. El entrenamiento se realizó sobre una referencia de movimiento expresivo derivada del clip CMU05T05 (dance high kick), con un export realizado desde un checkout con cambios sin commitear, lo que constituye un caveat de reproducibilidad. No se documentan número de tokens, composición del dataset, ni uso de RLHF/DPO, al no ser aplicables a este tipo de modelo.

## Capacidades

- Control motor cuadrúpedo a 50 Hz con 14 acciones articulares a partir de 61 observaciones.
- Ejecución de una coreografía episódica de patada alta (dance high kick) de 20,52 s de duración.
- Retorno autónomo a una pose de pie al finalizar el episodio.
- Sincronización con la fase de marcha del robot mediante un periodo de 29,314286 s.
- Integración con el daemon del microduck a través del manifiesto de política y el slot `ground_pick`.
- Inferencia en el propio robot vía ONNX, con normalización de observaciones incluida en el grafo.
- No soporta tool calling, function calling, razonamiento multi-paso, ni capacidades multilingües, de visión o de audio.

## Casos de uso

- Demostración de robótica expresiva: usar la política para exhibir una coreografía de patada alta en el microduck durante presentaciones o vídeos divulgativos, aprovechando que el episodio dura 20,52 s y termina en pose estable.
- Prueba de integración del daemon `robotctl`: validar el flujo `robotctl policy load ground_pick` y la configuración de `allow_community` y `ground_pick_period` en un robot de desarrollo.
- Benchmark de control a 50 Hz: medir latencia de inferencia ONNX y estabilidad del lazo de control en el hardware del microduck con una política episódica conocida.
- Investigación en aprendizaje por refuerzo aplicado a robótica de bajo coste: servir como referencia de política entrenada en Mjlab y exportada a ONNX para comparar pipelines de entrenamiento y despliegue.
- Docencia y talleres: ilustrar el ciclo completo captura de movimiento (CMU) → retargeting → entrenamiento RL → despliegue en robot, con un artefacto ligero y de configuración acotada.
- Pruebas de robustez ante configuración incorrecta: estudiar los modos de fallo documentados (periodo 0, negativo o demasiado grande) para diseñar validaciones en el daemon que rechacen configuraciones inconsistentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política se ejecuta en el propio robot, por lo que la huella es mínima.
- GPU recomendadas: no aplica para despliegue en robot; para evaluación offline en laboratorio sirve cualquier GPU consumer reciente, aunque no se especifica.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del artefacto, aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime a través del daemon del microduck (`robotctl policy load`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política de control.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por tick); latencia real de inferencia no disponible.
- Restricción operativa: `ground_pick_period` debe fijarse en 29,314286 en la configuración del robot; el valor del manifiesto no se lee.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension observacion | Dimension accion | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| youttiao/microduck-expressive-cmu05t05dancehighkick | Política RL episódica (ONNX) | 61 | 14 | 50 Hz | no disponible | Hugging Face, 0 descargas |
| Política oficial ground pick del microduck | Política RL (slot oficial) | no disponible | no disponible | no disponible | no disponible | Distribución oficial del daemon |
| Otras políticas comunitarias microduck | Políticas RL (slots comunitarios) | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- La licencia no está declarada, lo que impide determinar si el uso comercial está permitido; debe contactarse con el autor antes de cualquier despliegue productivo.
- El periodo de fase es crítico: con `ground_pick_period = 0` el movimiento no se ejecuta; con valor negativo el robot queda bloqueado en la pose de alcance; con un valor mucho mayor se producen fallos, cojera o caída.
- El periodo del manifiesto no es leído por el daemon, por lo que una configuración incorrecta del robot no se detecta automáticamente.
- El export se realizó desde un checkout con cambios sin commitear, lo que compromete la reproducibilidad exacta del artefacto.
- No se documentan sesgos, riesgo de alucinación ni limitaciones de idioma por no ser un modelo de lenguaje; el riesgo principal es físico (caídas o movimientos erráticos).
- Política episódica y especializada: no generaliza a otras tareas ni a otros robots distintos del microduck.
- Sin descargas ni validación comunitaria registrada, lo que reduce la evidencia de robustez en hardware real.
- Requiere `allow_community = true` en la configuración del robot para cargar políticas de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu05t05dancehighkick
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`)
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon
