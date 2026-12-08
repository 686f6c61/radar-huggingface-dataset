# youttiao/microduck-spin-flat-hd1910

## Resumen

Microduck-spin-flat-hd1910 es una política de control robótico episódica entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por el ecosistema de Pollen Robotics. El modelo no es un modelo de lenguaje: es una política neuronal exportada a ONNX que recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, con el objetivo de ejecutar un movimiento de giro y retorno a la postura de pie durante aproximadamente 2,8 segundos dentro de una fase de 4,0 segundos.

El autor del repositorio es el usuario youttiao, que publica el artefacto bajo el identificador `youttiao/microduck-spin-flat-hd1910`. Se encuadra en la categoría de políticas de refuerzo para locomoción y manipulación simple, concretamente en el slot `ground_pick` del sistema de políticas del demonio microduck. Su relevancia es acotada: se trata de un checkpoint experimental de un entorno de investigación, no de un modelo de propósito general.

La ficha se basa exclusivamente en la model card y los metadatos de Hugging Face. No hay información publicada sobre arquitectura interna de la red, dataset de entrenamiento, benchmarks ni licencia, por lo que muchos campos se marcan como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para RL, exportada a ONNX (topología interna no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica con fase de 4,0 s, no modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`; el normalizador de observaciones está embebido) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de la red (número de capas, tipo de capas, dimensión oculta). Lo que sí se especifica es la interfaz: observación de 61 dimensiones, 14 acciones, frecuencia de control de 50 Hz, y un normalizador de observaciones embebido en el fichero `policy.onnx`, de modo que se alimenta con observaciones en crudo. La política es episódica: ejecuta un movimiento de giro y vuelve a una postura de pie en unos 2,8 s, dentro de una fase de 4,0 s.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`), bajo la tarea `Mjlab-Spin-Flat-MicroDuck-HD1910`, en la ejecución `2026-12-08_10-29-15_spin_flat_hd1910`, con checkpoint `999`. El periodo de fase de entrenamiento fue de 4,0 s, coincidente con `command.period_s`. No se detalla el número de pasos de entrenamiento, la composición del dataset (generado por simulación, presumiblemente), ni si hubo fases de RLHF/DPO (no aplicables en este dominio). La innovación destacable es la integración del normalizador en el ONNX y el contrato estricto de periodo de fase con el demonio del robot.

## Capacidades

- Control de locomoción episódica: ejecuta un giro y retorno a postura de pie en aproximadamente 2,8 s.
- Interfaz de observación de 61 dimensiones y 14 acciones a 50 Hz.
- Normalización de observaciones integrada en el artefacto ONNX (entrada en crudo).
- Integración con el demonio `robotctl` del microduck mediante el slot `ground_pick`.
- Compatibilidad declarada con el esquema 2 del manifiesto de políticas microduck.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Demostración de giro en el robot microduck: cargar la política en el slot `ground_pick` con `ground_pick_period = 4.0` para que el robot ejecute el giro y vuelva a la postura de pie.
- Investigación en aprendizaje por refuerzo para robótica de bajo coste: usar el checkpoint como referencia reproducible de un entrenamiento concreto (commit y run identificados) para comparar curvas o políticas.
- Pruebas de integración del pipeline `microduck_rl` + `robotctl`: validar el flujo de carga de políticas comunitarias con `allow_community = true`.
- Benchmarking interno de políticas episódicas: comparar el comportamiento de esta política frente a la política oficial de ground pick en el mismo slot.
- Docencia y divulgación: ejemplo didáctico de cómo una política RL se empaqueta en ONNX con normalizador embebido y manifiesto de esquema 2.
- Validación de robustez del demonio ante periodos de fase incorrectos: el modelo documenta explícitamente los fallos con periodo 0, negativo o demasiado grande, útil para pruebas de tolerancia a errores de configuración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,0 GB) y la naturaleza de la política, es presumible que quepa en CPU y en cualquier GPU consumer, pero no hay cifras publicadas.
- GPU recomendadas: no disponible; el despliegue documentado es en el propio robot microduck, no en servidores GPU.
- Compatibilidad con GPU consumer: no confirmada explícitamente; el artefacto ONNX sugiere inferencia ligera en CPU.
- Opciones de despliegue: demonio `robotctl` del microduck (`sudo robotctl policy load ground_pick youttiao/microduck-spin-flat-hd1910`); inferencia ONNX Runtime presumible, aunque no se detalla en la model card.
- Latencia y throughput: frecuencia de control de 50 Hz (20 ms por tick); latencia real no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Observación / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| youttiao/microduck-spin-flat-hd1910 | Política RL episódica (ONNX) | 61-D / 14 acciones | 50 Hz | no disponible | Hugging Face |
| Política oficial ground pick de microduck | Política RL (referencia del ecosistema) | no disponible | no disponible | no disponible | Ecosistema Pollen Robotics |
| Otras políticas comunitarias microduck | Políticas RL | variable | variable | variable | Hugging Face (comunidad) |

No se dispone de datos de rendimiento comparado entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- El periodo de fase `ground_pick_period` debe fijarse exactamente en 4.0; con 0 el movimiento no se ejecuta, con valor negativo el robot queda bloqueado en la postura de alcance y con valores mucho mayores la política recibe fases no vistas y puede fallar, cojear o caer.
- El periodo del manifiesto no lo lee nadie: el demonio toma el valor de la configuración del robot, no del `manifest.json`.
- Política episódica de un único movimiento; no es un modelo de propósito general ni un modelo de lenguaje.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas (no aplicables en el sentido habitual), pero sí existe riesgo de comportamiento inseguro si se ejecuta con configuración incorrecta.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Sin benchmarks ni métricas de éxito publicadas; el autor no reporta tasas de éxito del movimiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: artefacto experimental sin validación comunitaria.
- Requiere `allow_community = true` en la configuración del robot para cargar políticas de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/youttiao/microduck-spin-flat-hd1910
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio microduck
