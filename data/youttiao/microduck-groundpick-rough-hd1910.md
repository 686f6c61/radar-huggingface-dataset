# youttiao/microduck-groundpick-rough-hd1910

## Resumen
`microduck-groundpick-rough-hd1910` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador neuronal episódico exportado a ONNX que ejecuta una maniobra concreta de "recogida del suelo" (ground pick) sobre terreno irregular, partiendo y volviendo a una pose de pie. El autor del repositorio es el usuario de Hugging Face `youttiao`, y el entrenamiento se realizó con el framework de RL `microduck_rl` del propio fabricante.

El modelo consume observaciones de 61 dimensiones y emite 14 acciones a una frecuencia de control de 50 Hz. La maniobra dura 2,8 s dentro de un ciclo de fase de 4,0 s que el daemon del robot impone externamente. Su relevancia es acotada pero concreta: demuestra el flujo de publicación de políticas comunitarias para microduck, con un manifiesto en el esquema 2 y un fichero `policy.onnx` que incluye el normalizador de observaciones embebido.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, un tamaño de 0,0 GB declarado y fue creado el 8 de diciembre de 2026. La información pública disponible es muy limitada: no hay datos de benchmarks, licencia, idiomas ni composición del dataset de entrenamiento más allá de los metadatos del run.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (RL), exportada a ONNX; topología interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantización | no disponible (pesos en ONNX, presumiblemente FP32; no confirmado) |
| Idiomas soportados | no disponible (no aplica; salida de acciones motoras) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento
La política se entrenó con el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`), bajo la tarea `Mjlab-GroundPick-Rough-MicroDuck-HD1910` y el run `2026-12-08_16-57-33_groundpick_rough_hd1910`, con checkpoint `999`. El entorno de entrenamiento es Mjlab (MuJoCo), con una tarea de recogida del suelo sobre terreno irregular ("rough"). No se especifica en la información disponible la arquitectura exacta de la red (número de capas, tamaño de capas ocultas, si es MLP o incluye componentes recurrentes), ni el número total de pasos de entrenamiento, ni si se aplicaron técnicas de regularización o dominio aleatorizado más allá de lo implícito en el nombre "rough".

El dato técnico clave es el periodo de fase: `trained_period_s = 4.000000`, idéntico a `command.period_s` (4,0 s) leído de `params/env.yaml`. La política es episódica: ejecuta 2,8 s de maniobra y vuelve a una pose de pie dentro de ese ciclo de 4,0 s. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el consumidor debe alimentar observaciones crudas (sin normalizar). La frecuencia de control es de 50 Hz.

## Capacidades
- Control motor de una maniobra específica de recogida del suelo (ground pick) en el robot microduck sobre terreno irregular.
- Política episódica autónoma: ejecuta la maniobra y retorna a pose de pie sin intervención externa.
- Consumo de observaciones crudas de 61 dimensiones y emisión de 14 acciones a 50 Hz.
- Integración con el daemon del robot mediante `robotctl policy load` y el mecanismo de slots (`ground_pick`).
- No dispone de tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües: no es un modelo generativo de texto.
- No se documentan capacidades de visión, audio ni modos de razonamiento extendido.

## Casos de uso
- Demostración de recogida de objetos del suelo en robótica de investigación: la política ejecuta una maniobra completa de ground pick sobre terreno irregular, útil como baseline reproducible en experimentos de manipulación con cuadrúpedos.
- Publicación de políticas comunitarias para microduck: sirve como ejemplo de referencia del flujo de manifiesto esquema 2, slot `ground_pick` y configuración de `ground_pick_period`.
- Pruebas de integración del daemon `robotctl`: permite validar la carga de políticas externas con `allow_community = true` y verificar el comportamiento del planificador de fases.
- Evaluación comparativa de controladores RL: al estar entrenada en Mjlab con un run y checkpoint identificables, se puede contrastar con la política oficial de ground pick del fabricante.
- Docencia y formación en RL aplicado a robótica: el modelo ilustra el ciclo completo de entrenamiento en simulación, exportación a ONNX y despliegue en hardware.
- Validación de robustez en terreno irregular: el sufijo "rough" indica entrenamiento sobre terreno no plano, lo que permite estudiar la degradación de la política en condiciones de simulación a realidad.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la política es de dimensiones reducidas (61 observaciones, 14 acciones), por lo que la inferencia cabe holgadamente en cualquier GPU consumer moderna, aunque no se confirma el tamaño exacto de los pesos.
- GPU recomendadas: no disponibles; para una red de este tamaño, una GPU integrada o una RTX de gama baja sería suficiente, pero no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente sí, dado el reducido tamaño del repositorio, aunque el dato no está confirmado.
- Opciones de despliegue: el runtime previsto es el daemon de microduck (`robotctl policy load`), que consume `policy.onnx`; alternativamente, ONNX Runtime en cualquier plataforma compatible.
- Latencia y throughput: no disponibles; la política opera a 50 Hz (periodo de 20 ms por paso de control).

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-groundpick-rough-hd1910 (este) | Política RL episódica, ONNX | 61 / 14 | 50 Hz | no disponible | Hugging Face (0 descargas) |
| Política oficial ground pick de microduck | Política RL, integrada en el daemon | no disponible | no disponible | la del fabricante (no confirmada) | Distribución oficial de Pollen Robotics |
| Otras políticas comunitarias microduck | Políticas RL por slot | variable | variable | variable | Hugging Face (según autor) |

No se dispone de datos de rendimiento ni de parámetros de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- `ground_pick_period` debe configurarse exactamente a `4.0` en la configuración del robot; el valor del manifiesto no lo lee el daemon. Un valor de `0`, negativo o muy superior provoca fallos de maniobra, bloqueo en pose de alcance o caídas.
- La política es episódica y específica para una única tarea (ground pick en terreno irregular); no generaliza a otras maniobras ni a otros robots.
- El entrenamiento se realizó en simulación (Mjlab); no se documenta el gap simulación-realidad ni pruebas en hardware físico.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- No hay información sobre sesgos, alucinación (no aplica a un modelo no generativo) ni limitaciones idiomáticas.
- El repositorio no tiene descargas ni validación comunitaria; se desconoce su robustez fuera del run de entrenamiento declarado.
- Requiere `allow_community = true` en la configuración del robot para cargar políticas externas.

## Enlaces
- Hugging Face: https://huggingface.co/youttiao/microduck-groundpick-rough-hd1910
- Repositorio de entrenamiento: https://github.com/pollen-robotics/microduck_rl
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
