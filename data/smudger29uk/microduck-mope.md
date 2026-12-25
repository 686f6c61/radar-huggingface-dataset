# smudger29uk/microduck-mope

## Resumen

Microduck-mope es una política de control robótico episódica publicada por el usuario smudger29uk para el robot bípedo (o cuadrúpedo, según la descripción) Microduck de Pollen Robotics. No es un modelo de lenguaje, sino una red neuronal de política entrenada mediante aprendizaje por refuerzo (PPO en el entorno mjlab/MuJoCo Warp) que implementa una habilidad concreta: desde una postura de pie estable, el robot baja la cabeza y avanza lentamente durante 3,0 s a una velocidad comandada de 0,12 m/s, moviendo la cabeza de lado a lado sincronizada con la zancada, para después detenerse y devolver el control a la política de marcha original de Pollen en 1,5 s.

El modelo recibe observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, sin entradas de fase ni reloj, y se distribuye en formato ONNX con el normalizador de observaciones integrado en el propio archivo. La arquitectura interna de la red (número de parámetros, capas, etc.) no se detalla en la información disponible.

Su relevancia radica en que ejemplifica el flujo de trabajo de políticas robóticas modulares para el ecosistema Microduck: un skill episódico que convive con la marcha base en el daemon `robotd`, con un manifiesto estandarizado (esquema 2) y un contrato claro de observación/acción. Es importante señalar que todo se ha evaluado exclusivamente en simulación, sin pruebas en un robot físico, y que el propio autor indica que el hardware real llegará en marzo de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (RL, entrenada con PPO); estructura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de control robótico, no de lenguaje) |
| Tipos de cuantizacion | no disponible (distribución en ONNX, precisión float32 según contrato `obs[1,61] f32 → actions[1,14] f32`) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador integrado; `manifest.json` como metadatos del skill |

## Arquitectura y entrenamiento

La política es una red entrenada con PPO en el entorno `Mjlab-MopeGaitshake-Flat-MicroDuck` (mjlab / MuJoCo Warp) y partida en warm-start desde el checkpoint `mope_centershake` `model_13494`. La tarea incorpora una recompensa de head-yaw que rastrea el balanceo del hip-pitch (ganancia 0,5) y mantiene la recompensa de head-roll-quieto (peso 1,0). El entrenamiento se realizó en una RTX 3070 con la rama `production-motors` @ `b3abde7`, derivada de `pollen-robotics/microduck_rl`, y el checkpoint final `mope_gaitshake` `model_14500` se congeló el 21 de diciembre de 2026.

Durante el entrenamiento se simuló un retraso de comando de actuador de 3 a 6 pasos de física y se aplicó un escalado de acción en tiempo de ejecución de 0,9 con filtros paso-bajo en bucle (cabeza 0,5, patas 0,7), usando el modelo de servo BAM XL330 con servos XL330-M288 de engranajes metálicos en rodillas, hip pitch y neck pitch. El contrato de inferencia es `obs[1,61] f32 → actions[1,14] f32` a 50 Hz, con normalizador embebido y sin entrada de fase o reloj. La diferencia máxima absoluta entre la salida ONNX y PyTorch es de 2,26e-06.

## Capacidades

- Ejecución de una habilidad episódica concreta: transición desde postura de pie sostenida a marcha lenta con cabeza baja durante 3,0 s, parada y devolución de control en 1,5 s.
- Seguimiento de comandos twist en el rango entrenado de 0,08–0,16 m/s en el eje x (comando nominal 0,12 m/s); los ejes vy y wz se mantienen en cero.
- Sincronización de cabeceo (head yaw) con la zancada: oscilación lado a lado de 0,426 rad pico a pico (24,4°) a ~2,34 Hz.
- Estabilización postural: 0 % de caídas en 256 entornos, inclinación media de 0,7° y p90 de 6,8°.
- Control de pose de cuello y pitch de cabeza con errores de 0,07 y 0,02 rad respectivamente.
- Compatibilidad con el daemon `robotd` de Microduck mediante manifiesto de política (esquema 2) y carga con `robotctl policy add`.
- Inferencia mediante ONNX con normalizador integrado: se alimentan observaciones en bruto.
- No incluye capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- Demostración robótica en eventos y ferias: la política puede cargarse como skill episódico en `robotd` para que el Microduck ejecute una secuencia llamativa y reproducible (avance con balanceo de cabeza) entre periodos de marcha normal, gracias a la transición limpia hacia la política de Pollen.
- Investigación en aprendizaje por refuerzo para robótica: sirve como referencia reproducible de entrenamiento PPO en mjlab con recompensas de sincronización de gait y cabeza, e incluye el código fuente (rama `production-motors`) y los hiperparámetros del run.
- Validación de pipelines de simulación a hardware (sim-to-real): útil como banco de pruebas para medir la brecha entre simulación y robot real en retardos de comando de actuador (3–6 pasos simulados) y desplazamientos residuales (28 mm tras la parada).
- Desarrollo de habilidades compuestas para Microduck: sirve como plantilla para crear skills episódicos adicionales con manifiesto esquema 2, contrato de observación 61-D y 14 acciones a 50 Hz, integrándolos con `robotctl policy add`.
- Pruebas de compatibilidad de ecosistema: permite validar la integración de políticas de la comunidad (fuera de `pollen-robotics/*`) con `allow_community = true` en `robotd.toml`, un caso de uso habitual en entornos de desarrollo y CI de proyectos robóticos.
- Generación de contenido audiovisual y material educativo: el rollout simulado (`media/preview.mp4`, 9 s) y la política ONNX permiten renderizar la secuencia en simulador para documentación, tutoriales o vídeos de producto sin necesidad de hardware físico.

## Benchmarks y rendimiento

Resultados de simulación publicados (256 entornos, inicio con marcha sostenida, comando de 0,12 m/s):

| Metrica | Valor |
|---|---|
| Caidas | 0,0 % (256/256 supervivientes) |
| Distancia avance durante el mope, media (p10) | 346 mm (305 mm) |
| Velocidad alcanzada | 0,115 m/s |
| Deriva tras la parada | 28 mm |
| Inclinacion | 0,7° |
| Error de pose cuello / pitch de cabeza | 0,07 / 0,02 rad |
| Oscilacion head yaw pico a pico | 0,426 rad (24,4°) |
| Frecuencia de balanceo de cabeza | 2,34 Hz (cruces por cero; dominante 2,38 Hz) |
| Entornos que alcanzan ambos lados mas alla de ±0,15 rad | 98,4 % |
| Head yaw medio | −0,001 rad |
| Oscilacion head roll pico a pico | 0,024 rad (1,4°) |
| Movimiento de cabeza al devolver el control, maximo | 0,14 rad |
| Inclinacion maxima, p90 | 6,8° |
| Diferencia maxima absoluta ONNX vs PyTorch | 2,26e-06 |

No se han publicado resultados de benchmarks estandar (tipo MMLU, HumanEval o GSM8K) porque el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible explícitamente; por el tamaño del repositorio (0,0 GB) y el contrato de entrada/salida (61 floats a 14 floats), la política es muy pequeña y cabe con holgura en cualquier GPU consumer. No se indica el número de parámetros.
- GPU para entrenamiento: RTX 3070 (run registrado en `logs/rsl_rl/microduck_charge/2026-12-21_00-07-07_mope_gaitshake`).
- GPU para inferencia: no se especifica; el despliegue previsto es en el robot vía `robotd`, no en GPU de servidor.
- Opciones de despliegue: ONNX Runtime en el robot a través de `robotd`/`robotctl` (`robotctl policy add mope smudger29uk/microduck-mope --command 0.12,0,0 ...`); requiere `allow_community = true` en `/etc/robot/robotd.toml` por estar fuera de `pollen-robotics/*`.
- Latencia y throughput: 50 Hz de frecuencia de control (periodo de 20 ms); no se han publicado mediciones de latencia real, solo el retraso simulado de 3–6 pasos de física.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / contrato | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| microduck-mope (este) | Política episódica de RL (PPO, ONNX) | obs 61-D, 14 acciones, 50 Hz | Apache-2.0 | Solo simulación | Skill de avance con balanceo de cabeza |
| Marcha base de Pollen Robotics (microduck) | Política de marcha incluida en el robot | No detallado en la información disponible | No disponible en la información | Base del robot | Permanece en el slot de walk; mope devuelve el control |
| Otras políticas de la comunidad Microduck | Políticas RL comunitarias | No disponible | No disponible | No disponible | Requieren `allow_community = true` |

No se dispone de datos de modelos comparables con suficiente detalle en la información proporcionada; la comparación cuantitativa de rendimiento entre alternativas queda como no disponible.

## Limitaciones y advertencias

- Solo simulación: no se ha probado en un robot real; el hardware físico está previsto para marzo de 2027.
- No confirmada como skill en duck-sim.
- El balanceo de cabeza está acoplado a la zancada y corre a ~2,3 Hz, por lo que no puede ejecutarse como un movimiento lento independiente.
- Deriva de ~28 mm tras la parada; la deriva lateral no se midió en la evaluación de 256 entornos.
- Retardo de comando de actuador de 3–6 pasos de física usado en entrenamiento; la latencia real comando-motor no se ha medido.
- Diseñada para los servos XL330 de serie (XL330-M288 metal-gear en rodillas, hip pitch y neck pitch); otros actuadores pueden invalidar los resultados.
- Depende de la opción `allow_community = true` en la configuración de `robotd`, un ajuste de seguridad que debe activarse explícitamente.
- Entrenada para un comando forward fijo nominal de 0,12 m/s en un rango de 0,08–0,16 m/s con vy y wz a cero; fuera de ese rango el comportamiento no está caracterizado.
- Licencia Apache-2.0: permisiva para uso comercial, pero el autor no ofrece garantías y el uso en producción física conlleva riesgo no evaluado.
- Sesgos conocidos y riesgo de alucinación: no aplica en el sentido habitual por no ser un modelo generativo, pero sí existe riesgo de comportamientos fuera de distribución del entrenamiento en el mundo real.

## Enlaces

- Hugging Face: https://huggingface.co/smudger29uk/microduck-mope
- Vídeo de preview (sim rollout): https://huggingface.co/smudger29uk/microduck-mope/resolve/main/media/preview.mp4
- Repositorio Microduck de Pollen Robotics: https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de política Microduck: https://github.com/pollen-robotics/microduck/blob/main/docs/policy-manifest.md
- Repositorio base de RL de Microduck: https://github.com/pollen-robotics/microduck_rl
