# sakumayi/microduck-dash2

## Resumen

microduck-dash2 es una política de control entrenada mediante aprendizaje por refuerzo para el robot bípedo microduck de Pollen Robotics. El modelo resuelve una tarea concreta: generar una marcha perpetua a 0,75 m/s con cinco arranques de sprint seleccionados según la pose articular inicial. Se distribuye como un fichero ONNX con el normalizador de observaciones integrado, de modo que el robot puede cargarlo directamente en una ranura de política mediante el daemon robotctl.

El interés de esta ficha es limitado para desarrolladores de IA generativa: no es un modelo de lenguaje ni un modelo multimodal, sino un controlador de robótica con observaciones de 61 dimensiones y 14 acciones a 50 Hz. La información pública disponible es muy escasa: el repositorio en Hugging Face tiene un tamaño de 0,0 GB, cero descargas y cero likes, y no consta licencia, idiomas ni datos de entrenamiento detallados. La model card indica explícitamente que el modelo es solo para simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (PPO) con secuencias de acción optimizadas localmente; arquitectura de red no detallada |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; observación de 61 dimensiones y 14 acciones a 50 Hz |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 |

## Arquitectura y entrenamiento

El modelo es una política de control entrenada con PPO (Proximal Policy Optimization) para el robot microduck. La model card describe el entrenamiento como "PPO feedback with locally optimized action sequences for the five sprint starts, selected by initial joint pose at 0.75 m/s": es decir, combina retroalimentación de PPO con secuencias de acción optimizadas localmente para cinco arranques de sprint, elegidas en función de la pose articular inicial, y opera a una velocidad objetivo de 0,75 m/s.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `local/sprint45`, commit `e7e03718a`. No se dispone de información sobre el número de pasos de entrenamiento, la composición de los datos, el tamaño de la red ni hiperparámetros. El normalizador de observaciones está integrado en `policy.onnx`, por lo que la entrada debe ser la observación en bruto. El manifiesto sigue el esquema 2 del manifiesto de políticas de microduck, documentado en `docs/policy-manifest.md` del repositorio del daemon.

## Capacidades

- Control locomotor bípedo perpetuo: la política se ejecuta de forma continua hasta que se le indique lo contrario, actuando como una marcha cargada en una ranura de política.
- Generación de cinco arranques de sprint seleccionados según la pose articular inicial.
- Operación a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Integración con el daemon robotctl mediante el comando `sudo robotctl policy load <slot> sakumayi/microduck-dash2`.
- Entrada de observaciones en bruto gracias al normalizador embebido en el fichero ONNX.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Marcha continua en simulación: cargar la política en una ranura del daemon y ejecutarla indefinidamente para validar la estabilidad de la marcha a 0,75 m/s antes de transferirla a hardware.
- Arranque de sprint desde poses articulares específicas: usar la selección por pose inicial para elegir uno de los cinco arranques optimizados y reducir el tiempo de transición a velocidad de crucero.
- Evaluación de políticas en el pipeline de microduck_rl: comparar esta política con otras de la misma rama (`local/sprint45`) bajo las mismas condiciones de observación y frecuencia de control.
- Integración en el daemon robotctl: desplegar la política mediante el comando de carga en una ranura, aprovechando el manifiesto con esquema 2 para que el daemon interprete correctamente las entradas y salidas.
- Pruebas de robustez en simulación: alimentar observaciones en bruto con perturbaciones para medir la tolerancia de la marcha antes de exponerla a un robot físico.
- Referencia para entrenamiento de nuevas políticas: utilizar el commit `e7e03718a` y la configuración de PPO como punto de partida para reproducir o modificar la marcha en el repositorio microduck_rl.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el modelo se ejecuta como política ONNX de robótica, no como modelo generativo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el daemon robotctl del proyecto microduck, cargando la política en una ranura mediante `sudo robotctl policy load <slot> sakumayi/microduck-dash2`; el fichero `policy.onnx` puede ejecutarse con cualquier runtime compatible con ONNX.
- Latencia y throughput estimados: no disponible; la política opera a 50 Hz según la model card.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de microduck ni modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La model card indica explícitamente "Simulation only": el modelo está destinado a simulación y no se declara validado para un robot físico.
- No consta licencia, por lo que no se puede determinar si el uso comercial está permitido.
- No hay información sobre sesgos, riesgo de alucinación ni limitaciones de idioma; no aplican en el sentido habitual porque no es un modelo de lenguaje.
- La política está especializada en una velocidad objetivo de 0,75 m/s y en cinco arranques de sprint; no se documenta su comportamiento fuera de ese régimen.
- El repositorio tiene cero descargas y cero likes, y un tamaño de 0,0 GB, lo que sugiere que los artefactos pueden no estar publicados o que el contenido es mínimo; conviene verificar los ficheros antes de integrarlo.
- La arquitectura de la red, el número de parámetros y los detalles de entrenamiento no están documentados, lo que dificulta evaluar su reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sakumayi/microduck-dash2
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `local/sprint45`, commit `e7e03718a`)
