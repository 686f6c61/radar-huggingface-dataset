# youttiao/microduck-groundpick-flat

## Resumen

Microduck-groundpick-flat es una política de control robótico basada en aprendizaje por refuerzo, publicada por el usuario youttiao en Hugging Face bajo el identificador `youttiao/microduck-groundpick-flat`. Está diseñada específicamente para el robot cuadrúpedo de código abierto microduck de Pollen Robotics, y resuelve una tarea concreta de manipulación: la secuencia de agacharse y recoger un objeto del suelo (ground pick) partiendo de una postura plana.

El modelo no es un modelo de lenguaje ni un transformer generativo, sino una política episódica que mapea una observación de 61 dimensiones a 14 acciones de control a una frecuencia de 50 Hz. La política se ejecuta durante 2,8 segundos y devuelve el robot a una postura de pie; el robot la gobierna mediante una fase de 4,0 segundos que debe coincidir exactamente con el periodo de entrenamiento. Se distribuye en formato ONNX con el normalizador de observaciones integrado en el propio grafo.

Su relevancia es acotada pero práctica: demuestra el ecosistema de políticas comunitarias para microduck, un robot de bajo coste orientado a educación e investigación. La información publicada es mínima (sin licencia declarada, sin idiomas, sin benchmarks), por lo que esta ficha se limita a lo que la model card y los metadatos permiten afirmar.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal; topología no especificada) exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por tick |
| Tipos de cuantizacion | no disponible (exportación ONNX estándar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La política se entrenó en el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`), con `task_id` `Mjlab-GroundPick-Flat-MicroDuck` y un run identificado como `2026-12-05_04-03-05_ground_pick`, tomando el checkpoint 999. El entrenamiento se realizó con un periodo de fase de 4,0 segundos, coincidente con `command.period_s` del fichero `params/env.yaml` del run. La exportación se hizo desde un checkout con cambios sin commitear, un detalle relevante para la reproducibilidad.

La interfaz es episódica: el robot alimenta la política con observaciones, la política emite 14 acciones a 50 Hz durante 2,8 segundos y finaliza devolviendo el robot a una postura de pie. El normalizador de observaciones está embebido en `policy.onnx`, de modo que la política consume observaciones en crudo sin preprocesado externo. No se detalla en la información disponible la arquitectura interna de la red (número de capas, anchura, función de activación) ni el volumen o composición de los datos de entrenamiento, el algoritmo de RL empleado o si hubo fases de ajuste adicionales.

## Capacidades

- Control locomotor y de manipulación del cuadrúpedo microduck para la tarea específica de agacharse y recoger un objeto del suelo en terreno plano.
- Política episódica con retorno autónomo a postura de pie al final del episodio (2,8 s de ejecución).
- Consumo de observaciones de 61 dimensiones y emisión de 14 acciones de control a 50 Hz.
- Normalización de observaciones integrada en el grafo ONNX, lo que simplifica la integración en el daemon del robot.
- Sincronización con la fase de marcha del robot mediante `ground_pick_period` fijado a 4,0 s.
- No soporta tool calling, razonamiento multi-paso, generación de texto, visión, audio ni capacidades multilingües: es una política de control, no un modelo generativo.

## Casos de uso

- Demostración educativa de aprendizaje por refuerzo en robótica: permite a estudiantes cargar una política comunitaria en un microduck real y observar el ciclo completo observación-acción a 50 Hz sin entrenar desde cero.
- Investigación en políticas episódicas: sirve como referencia para estudiar cómo una política entrenada con una fase de 4,0 s se sincroniza con el reloj del robot y qué ocurre al desajustar el periodo.
- Pruebas de integración del daemon microduck: útil para validar el flujo `robotctl policy load` y el esquema 2 de manifiestos de políticas en un robot de stock.
- Reproducción de experimentos: el run, commit y checkpoint documentados permiten intentar reproducir el entrenamiento en `pollen-robotics/microduck_rl` y comparar con esta exportación.
- Benchmark de robustez ante errores de configuración: la model card documenta explícitamente los fallos con periodo 0, negativo o demasiado grande, lo que lo convierte en un caso de prueba para validadores de configuración.
- Base para ajuste fino: al ser una política de una tarea concreta, puede servir de punto de partida para variantes de recogida en otras alturas o terrenos, siempre que se disponga de acceso al pipeline de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, tasa de éxito, robustez ante perturbaciones ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la política se ejecuta en el propio robot, por lo que la inferencia es en CPU.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizó en el pipeline `microduck_rl` (mjlab), pero no se especifica el hardware empleado.
- Cabe en cualquier hardware capaz de ejecutar ONNX Runtime, incluido el cómputo del propio robot microduck.
- Opciones de despliegue: ONNX Runtime a través del daemon de microduck (`sudo robotctl policy load ground_pick youttiao/microduck-groundpick-flat`).
- Latencia y throughput: no disponibles; la política está diseñada para operar a 50 Hz (20 ms por tick), pero no se publican mediciones reales.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas comparables para microduck ni datos que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Requiere fijar `ground_pick_period = 4.000000` en la configuración del robot; un valor de 0 hace que la fase salte el retorno y el movimiento nunca se ejecute, un valor negativo impide que el ground pick termine y bloquea el robot en la postura de alcance, y un valor mucho mayor alimenta a la red con fases no vistas durante el entrenamiento, con riesgo de fallo, cojera o caída.
- El periodo del `manifest.json` no lo lee nadie: el daemon toma el valor de la configuración del robot, y en un robot de stock ese valor corresponde a la política oficial de ground pick, no a esta.
- Política específica de una tarea y un entorno (terreno plano); no se documenta su comportamiento en otras alturas, objetos o superficies.
- Exportada desde un checkout con cambios sin commitear, lo que compromete la reproducibilidad exacta del artefacto.
- Licencia no declarada: no puede asumirse permiso para uso comercial ni redistribución.
- Sin métricas de rendimiento publicadas: no hay evidencia cuantitativa de tasa de éxito ni de robustez.
- Riesgo de sobreajuste a la fase de entrenamiento y sensibilidad al reloj del robot; cualquier variación en la frecuencia de control puede degradar el comportamiento.
- No es un modelo de lenguaje: no aplican sesgos lingüísticos ni alucinación textual, pero sí riesgos físicos derivados de una política mal configurada en un robot real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-groundpick-flat
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
