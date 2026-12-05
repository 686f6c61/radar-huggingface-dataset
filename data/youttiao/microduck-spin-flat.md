# youttiao/microduck-spin-flat

## Resumen

Microduck-spin-flat es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste MicroDuck, desarrollado por Pollen Robotics. El modelo, publicado por el usuario youttiao en Hugging Face, resuelve una tarea episódica concreta: ejecutar un giro y volver a una postura erguida en 2,8 segundos, integrándose en la ranura de política `ground_pick` del daemon del robot. Se distribuye como un grafo ONNX autocontenido que incluye el normalizador de observaciones, lo que permite alimentar observaciones en crudo directamente.

La política opera a 50 Hz con una observación de 61 dimensiones y 14 acciones de control, y está diseñada para ser ejecutada dentro de una fase de 4,0 segundos dirigida por el robot. El modelo es relevante para la comunidad de robótica de bajo coste porque demuestra un flujo de extremo a extremo desde el entrenamiento en simulación (con el framework Mjlab y el repositorio `microduck_rl`) hasta el despliegue en hardware real mediante un manifiesto de política versionado.

El checkpoint corresponde al paso 999 de la ejecución `2026-12-05_02-18-20_spin`, exportado desde una copia con cambios sin confirmar. No hay información pública sobre arquitectura de red, número de parámetros ni composición del dataset de entrenamiento más allá de los metadatos del run.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de RL exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica de 2,8 s a 50 Hz) |
| Tipos de cuantizacion | no disponible (pesos en ONNX) |
| Idiomas soportados | no aplica (control robótico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Duracion del episodio | 2,8 s |
| Periodo de fase entrenado | 4,0 s |
| Ranura de politica | `ground_pick` |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la topología de la red neuronal (número de capas, anchura, tipo de capas). El modelo se exporta como un grafo ONNX con el normalizador de observaciones integrado, de modo que la inferencia consume observaciones sin procesar. La política es episódica: ejecuta un movimiento de giro durante 2,8 segundos y devuelve el robot a una postura erguida.

El entrenamiento se realizó con el framework Mjlab bajo la tarea `Mjlab-Spin-Flat-MicroDuck`, en el repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `1ee313cbe`. La ejecución fue `2026-12-05_02-18-20_spin`, con checkpoint 999. El periodo de fase de entrenamiento fue de 4,0 segundos, coincidente con `command.period_s` del entorno, lo que significa que el robot debe dirigir la fase exactamente a esa tasa para que las muestras de fase que recibe la red coincidan con las vistas durante el entrenamiento. El modelo se exportó desde una copia con cambios sin confirmar, lo que introduce un riesgo de reproducibilidad.

## Capacidades

- Control locomotor episódico: ejecuta un giro y retorna a postura erguida en 2,8 s.
- Inferencia a 50 Hz con observación de 61 dimensiones y salida de 14 acciones.
- Normalización de observaciones integrada en el grafo ONNX.
- Integración con el daemon del robot mediante manifiesto de política schema 2.
- No soporta tool calling, agentes, multilingüismo ni modalidades de texto, visión o audio.

## Casos de uso

- Demostración de giro controlado en MicroDuck: cargar la política en la ranura `ground_pick` con `ground_pick_period = 4.0` y ejecutar el episodio de giro para validar el comportamiento en hardware.
- Investigación en RL sim-to-real: usar el modelo como referencia de un pipeline completo Mjlab → ONNX → daemon para estudiar transferencia de políticas episódicas.
- Pruebas de integración del daemon: verificar el manejo de políticas comunitarias con `allow_community = true` y la lectura de manifiestos schema 2.
- Benchmarking de controladores en robótica de bajo coste: comparar la política con el ground pick oficial en términos de estabilidad y tiempo de retorno a postura erguida.
- Docencia y prototipado: ejemplo didáctico de despliegue de políticas de RL en robots cuadrúpedos de bajo coste.
- Validación de parámetros de fase: estudiar el efecto de `ground_pick_period` en el comportamiento (0, negativo, valores grandes) para documentar modos de fallo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible (el tamaño del grafo ONNX no se especifica; el repo ocupa 0,0 GB según Hugging Face).
- GPU recomendadas: no disponibles; al tratarse de una política pequeña de control a 50 Hz, es probable que la CPU del robot sea suficiente, pero no se confirma.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime ONNX dentro del daemon `robotctl` del MicroDuck (carga mediante `sudo robotctl policy load ground_pick youttiao/microduck-spin-flat`).
- Latencia y throughput: no disponibles; el requisito funcional es sostener 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-spin-flat | Política RL episódica (ONNX) | 61 obs / 14 acciones | 50 Hz | no disponible | Hugging Face |
| Ground pick oficial de MicroDuck | Política RL de referencia | no disponible | no disponible | no disponible | Integrada en el daemon |
| Otras políticas comunitarias MicroDuck | Políticas RL | variable | variable | variable | Hugging Face (según ranura) |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- `ground_pick_period` debe fijarse exactamente en `4.0`; valores de 0, negativos o mucho mayores provocan fallos descritos por el autor (movimiento que no se ejecuta, bloqueo en postura de alcance o caída).
- El periodo del manifiesto no es leído por el daemon; la configuración del robot prevalece y en un robot de fábrica apunta al ground pick oficial, no a esta política.
- El modelo se exportó desde una copia con cambios sin confirmar, lo que compromete la reproducibilidad exacta del entrenamiento.
- Licencia no declarada: no hay autorización explícita para uso comercial.
- Sin información sobre sesgos, alucinación (no aplica a control) ni robustez ante condiciones no vistas.
- Política episódica y específica: no generaliza a otras tareas ni a otros robots.
- Riesgo de comportamiento errático si la fase, la frecuencia de control o las observaciones no coinciden con las condiciones de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-spin-flat
- Repositorio MicroDuck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`)
- Documentación del manifiesto de política: `docs/policy-manifest.md` en el repositorio del daemon
