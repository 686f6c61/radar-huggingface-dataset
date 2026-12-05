# youttiao/microduck-expressive-hmph-r2

## Resumen

`youttiao/microduck-expressive-hmph-r2` es una política de control robótico entrenada por refuerzo, publicada por el usuario youttiao, para el robot cuadrúpedo de bajo coste microduck del proyecto de Pollen Robotics. No es un modelo de lenguaje: es una política episódica que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, exportada en formato ONNX y empaquetada bajo la librería `microduck`. Resuelve una tarea concreta de manipulación con desplazamiento, la ranura `ground_pick`, ejecutando un episodio de 3,5 s y devolviendo el robot a una pose de pie.

El modelo se entrenó con el framework `microduck_rl` (rama `develop`, commit `1ee313cbe`) en la tarea `Mjlab-Expressive-Hmph-R2-MicroDuck`, con checkpoint 999 y un periodo de fase de 5,0 s. La arquitectura de red no se detalla en la model card; solo se especifica la interfaz de observación y acción y que el normalizador de observaciones está embebido en el propio `policy.onnx`, de modo que se alimentan observaciones en crudo.

Su relevancia es limitada y muy específica: es un artefacto de investigación con cero descargas y cero likes, sin licencia declarada ni idiomas, y con advertencias explícitas sobre un parámetro de configuración del robot (`ground_pick_period`) que debe fijarse a 5,0 s para que la política funcione. Resulta útil únicamente como ejemplo de política RL episódica para microduck o para reproducir el pipeline de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de control entrenada por RL; red neuronal exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; episodio de 3,5 s a 50 Hz (175 pasos) |
| Tipos de cuantizacion | no disponible (pesos ONNX; sin variantes GGUF/INT8 documentadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

Datos adicionales de interfaz: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz, periodo de fase de entrenamiento de 5,000000 s, `task_id` `Mjlab-Expressive-Hmph-R2-MicroDuck`.

## Arquitectura y entrenamiento

La model card no describe la topología de la red (número de capas, anchura, tipo de capa recurrente o feed-forward). Lo que sí se documenta es el pipeline: entrenamiento por refuerzo con el repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `1ee313cbe`, run `2026-12-05_00-44-01_expressive_hmph_r2`, checkpoint 999. El periodo de fase usado en entrenamiento (`trained_period_s`) es 5,000000 s, leído de `params/env.yaml` del run, y coincide con `command.period_s` (5,000000 s).

La política es episódica: ejecuta una secuencia de 3,5 s y vuelve a una pose de pie. El robot la ejecuta dentro de una fase de 5,0 s, lo que implica que la política ocupa la ranura `ground_pick` y que el parámetro `ground_pick_period` del robot debe coincidir con ese valor. El normalizador de observaciones está integrado en el ONNX, de modo que el consumidor debe pasar observaciones sin normalizar. El export se realizó desde un checkout con cambios sin commitear, un detalle relevante para la reproducibilidad.

## Capacidades

- Control robótico de la ranura `ground_pick` en el robot microduck: secuencia de agarre desde el suelo con retorno a pose de pie.
- Política episódica de 3,5 s con fase de 5,0 s, adecuada para ejecución periódica y repetible.
- Interfaz de observación de 61 dimensiones y 14 acciones a 50 Hz.
- Normalización de observaciones embebida en el ONNX, lo que simplifica la integración en el daemon del robot.
- Compatibilidad con el manifiesto de políticas microduck (esquema 2) y con `robotctl policy load`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües ni modos de pensamiento: no es un modelo de lenguaje ni multimodal.

## Casos de uso

- Demostración de agarre desde el suelo en microduck: cargar la política con `sudo robotctl policy load ground_pick youttiao/microduck-expressive-hmph-r2` tras configurar `ground_pick_period = 5.000000`, para ejecutar un ciclo de recogida y retorno a pose de pie.
- Investigación en RL aplicado a robótica de bajo coste: usar la política como referencia o línea base para comparar con otras políticas entrenadas en `microduck_rl` sobre la misma tarea.
- Reproducción de experimentos: reentrenar con el `task_id` y el commit documentados y contrastar el checkpoint 999 con este artefacto exportado.
- Pruebas de integración del daemon: validar el flujo de manifiestos de esquema 2, la carga de políticas comunitarias (`allow_community = true`) y el manejo del periodo de fase.
- Validación de despliegue ONNX en el robot: comprobar latencia y estabilidad de una política de 61 entradas y 14 salidas a 50 Hz en el hardware del microduck.
- Docencia y talleres de robótica: ilustrar el ciclo completo de entrenamiento por refuerzo, exportación a ONNX y despliegue en un cuadrúpedo de bajo coste con una política corta y acotada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la red es de pequeña escala (61 entradas, 14 salidas), por lo que se espera un consumo mínimo, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. La inferencia a 50 Hz en un robot microduck se ejecuta típicamente en la CPU del propio robot; no se documenta requisito de GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño ínfimo del artefacto, aunque no se confirma en la información disponible.
- Opciones de despliegue: runtime `microduck` con ONNX Runtime en el robot, mediante `robotctl policy load`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; la política está diseñada para ejecutarse a 50 Hz, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / episodio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| youttiao/microduck-expressive-hmph-r2 | Política RL para microduck (ONNX) | no disponible | Episodio 3,5 s, fase 5,0 s, 50 Hz | no disponible | Hugging Face, 0 descargas |
| Otras políticas de la ranura `ground_pick` en microduck | Política RL para microduck | no disponible | No disponible | no disponible | No identificadas en la información disponible |
| Políticas de referencia de `pollen-robotics/microduck_rl` | Política RL para microduck | no disponible | No disponible | no disponible | Repositorio de entrenamiento |

No se dispone de datos de rendimiento ni de especificaciones detalladas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El parámetro `ground_pick_period` debe fijarse exactamente a `5.000000` en la configuración del robot; no se lee del `manifest.json`. Con `0` la fase salta el retorno y el movimiento no se ejecuta; con un valor negativo la política nunca termina y el robot queda bloqueado en la pose de alcance rechazando otros movimientos; con un valor mucho mayor la red recibe muestras de fase fuera de distribución y puede fallar, cojear o caerse.
- El periodo declarado en el manifiesto no lo lee nadie: es documentación, no configuración efectiva.
- Requiere `allow_community = true` en la sección `[policy]` de la configuración del robot.
- El export se hizo desde un checkout con cambios sin commitear, lo que compromete la reproducibilidad exacta del artefacto.
- Sin licencia declarada: no hay autorización explícita para uso comercial ni para redistribución; conviene contactar con el autor antes de cualquier uso en producción.
- Sin idiomas ni sesgos documentados; al no ser un modelo de lenguaje, no aplican riesgos de alucinación textual, pero sí riesgos físicos: una política que falla puede provocar caídas o daños al robot o al entorno.
- Cero descargas y cero likes: sin validación comunitaria ni evidencia de robustez fuera del entorno de entrenamiento.
- Naturaleza episódica y de una sola tarea: no generaliza a otras ranuras ni a variaciones del entorno no vistas en entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-hmph-r2
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
