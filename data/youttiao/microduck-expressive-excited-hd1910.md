# youttiao/microduck-expressive-excited-hd1910

## Resumen

`microduck-expressive-excited-hd1910` es una política de control robótico entrenada por refuerzo (reinforcement learning) para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es una red neuronal que genera directamente comandos motores (14 acciones) a partir de observaciones del robot (61 dimensiones) a una frecuencia de 50 Hz, empaquetada en formato ONNX para su ejecución en el propio robot.

La política es episódica: ejecuta un movimiento de aproximadamente 3,0 segundos y devuelve el robot a una pose de reposo. Se publica bajo la etiqueta `microduck-slot:ground_pick`, lo que significa que ocupa el hueco oficial de la habilidad de recogida del suelo del firmware microduck. El autor es `youttiao` y el repositorio tiene un tamaño de 0,0 GB (solo contiene el ONNX y el manifiesto).

Su relevancia es acotada pero específica: demuestra el flujo de trabajo de microduck_rl para entrenar políticas expresivas con un periodo de fase fijo (4,285714 s) y una integración estricta con el daemon del robot. La licencia y los idiomas no están disponibles en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para RL (detalles de capas no disponibles) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica de 3,0 s a 50 Hz) |
| Tipos de cuantización | no disponible (pesos en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Observaciones de entrada | 61 dimensiones |
| Acciones de salida | 14 |
| Frecuencia de control | 50 Hz |
| Periodo de fase entrenado | 4,285714 s |
| Slot del firmware | `ground_pick` |
| Tarea (task_id) | `Mjlab-Expressive-Excited-MicroDuck-HD1910` |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, anchura, tipo de activaciones). Se sabe que es una política de reinforcement learning entrenada en el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`), en la ejecución `2026-12-08_22-16-04_expressive_excited_hd1910`, con el checkpoint `999`. El entorno de entrenamiento es Mjlab, un simulador basado en MuJoCo para aprendizaje por refuerzo.

La innovación técnica destacable es el uso de una fase periódica fija: la política fue entrenada con `command.period_s = 4,285714 s`, y el robot debe alimentar la fase a exactamente esa tasa. La normalización de observaciones está integrada dentro de `policy.onnx`, de modo que el consumidor debe pasar observaciones en bruto. El manifiesto sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.

## Capacidades

- Generación de comandos motores para las 14 articulaciones del microduck a 50 Hz.
- Ejecución de un episodio de movimiento expresivo de aproximadamente 3,0 s con retorno automático a una pose de reposo.
- Integración directa con el daemon del robot mediante el slot `ground_pick`.
- Normalización de observaciones incluida en el propio grafo ONNX.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni visión.
- No dispone de modo de pensamiento ni de entradas multimodales.

## Casos de uso

- Demostración de habilidades expresivas en el microduck: la política ocupa el slot `ground_pick` y ejecuta una secuencia de recogida con retorno a reposo, útil para exhibiciones y validación del firmware.
- Prueba de integración del daemon: sirve para verificar que la configuración `ground_pick_period = 4.285714` y `allow_community = true` funcionan correctamente antes de desplegar otras políticas comunitarias.
- Investigación en RL robótico: punto de partida reproducible (commit y checkpoint documentados) para comparar políticas entrenadas en Mjlab sobre la misma tarea.
- Docencia y talleres: ejemplo mínimo de política episódica con fase fija y manifiesto de esquema 2 para explicar el pipeline de entrenamiento a despliegue.
- Validación de seguridad del firmware: al ser una política que se bloquea si el periodo es incorrecto, permite probar los mecanismos de rechazo de movimientos y recuperación del robot.
- Benchmarking interno de políticas: comparar el rendimiento de esta política expresiva frente a la política oficial de `ground_pick` en el mismo hardware y periodo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el modelo se ejecuta en el propio robot microduck, no en GPU de servidor.
- GPU recomendadas: no aplica para inferencia en robot; para reentrenamiento se requiere el stack de Mjlab/MuJoCo, cuyas necesidades no están documentadas en la información proporcionada.
- Cabe en GPU de consumo: no aplica; la inferencia es en CPU del robot vía ONNX Runtime (según el formato del artefacto).
- Opciones de despliegue: `robotctl policy load ground_pick youttiao/microduck-expressive-excited-hd1910` en el daemon del robot; ONNX Runtime para ejecución del grafo.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms por tick); no se proporcionan cifras de latencia adicionales.

## Comparativa con modelos similares

| Modelo | Tipo | Slot | Periodo de fase | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| youttiao/microduck-expressive-excited-hd1910 | Política RL episódica | `ground_pick` | 4,285714 s | no disponible | Hugging Face |
| Política oficial de `ground_pick` de microduck | Política RL | `ground_pick` | no disponible (tasa oficial del robot) | no disponible | Firmware oficial |
| Otras políticas comunitarias de microduck | Política RL | variable | variable | no disponible | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- El periodo `ground_pick_period` debe fijarse exactamente en `4.285714`; con `0` la fase salta el retorno y el movimiento no se ejecuta, con un valor negativo el robot queda bloqueado en la pose de alcance, y con un valor mucho mayor la red recibe muestras de fase fuera de distribución y puede fallar, cojear o caer.
- El periodo no se lee de `manifest.json`; el daemon lo toma de la configuración del propio robot, que por defecto usa la tasa de la política oficial, no la de esta.
- Requiere `allow_community = true` en la configuración del robot.
- Es una política episódica de aproximadamente 3,0 s; no es adecuada para control continuo ni para tareas fuera del slot `ground_pick`.
- Licencia no disponible: no se puede confirmar el uso comercial.
- No hay información sobre sesgos, robustez ante perturbaciones ni comportamiento en hardware distinto del microduck estándar.
- Riesgo de alucinación no aplica (no es un modelo generativo de texto); el riesgo equivalente es la ejecución de movimientos incorrectos por configuración errónea.

## Enlaces

- Hugging Face: https://huggingface.co/youttiao/microduck-expressive-excited-hd1910
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`)
- Documentación del manifiesto: `docs/policy-manifest.md` en el repositorio del daemon
