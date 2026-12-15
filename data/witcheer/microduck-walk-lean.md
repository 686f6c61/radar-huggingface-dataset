# witcheer/microduck-walk-lean

## Resumen

`microduck-walk-lean` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste Microduck, desarrollado por Pollen Robotics. El modelo resuelve un problema concreto de locomoción: mantener la marcha estable frente a rachas de viento frontal sin disponer de sensor de viento, inclinando el tronco hacia la corriente en lugar de limitarse a reajustar los pasos. La política se publica como un fichero ONNX con normalizador de observaciones integrado, lista para cargarse en el slot `walk` del robot mediante el comando `sudo robotctl policy load walk witcheer/microduck-walk-lean`.

Técnicamente es una política perpetua que consume un vector de observación de 61 dimensiones y emite 14 acciones a 50 Hz, entrenada con el framework `microduck_rl` de Pollen Robotics sobre el entorno `Mjlab-Velocity-Flat-Backlash-Lean3-MicroDuck`. El resultado destacado es una inclinación mediana de +18,5 grados con 10 de 10 ensayos en pie a 4,0 N de viento frontal, frente a los +1,80 grados de la política anterior `walk-gale`. Es relevante porque demuestra que una recompensa de orientación bien formulada (`clamp(atan(F/7.8 N), 0, 15 deg)`) permite aprender comportamiento anticipatorio sin sensores adicionales, aunque todo el trabajo es exclusivamente en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal exportada a ONNX); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política reactiva de 61-D de observación, 50 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`, con normalizador de observaciones integrado) + `manifest.json` (schema 2) |

## Arquitectura y entrenamiento

La política se entrenó con el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `53b8971b6`, exportada desde un checkout con cambios sin confirmar). El entorno de entrenamiento es `Mjlab-Velocity-Flat-Backlash-Lean3-MicroDuck` con semilla 43, 4.096 entornos paralelos y una GPU RTX 5090, con un ritmo de 1,17 s por iteración y una ejecución completa de 3.000 iteraciones en 58 minutos. El modelo publicado (`model_7250`) es un warm-start desde `walk-flat v2 model_7000` con solo +250 iteraciones adicionales, seleccionado mediante un barrido pre-registrado de 12 checkpoints a 3,0 N con 10 ensayos por checkpoint.

La innovación clave está en la formulación de la recompensa. Apilar una recompensa de inclinación sobre la recompensa `upright` gaussiana estándar (peso 2,0, `std^2 0,05`, objetivo 0 grados) creaba un equilibrio estático que no superaba los +250 iteraciones (1,7 grados con peso 0,5; 6,2 grados con peso 1,5). La solución fue desplazar el objetivo de `upright` a `clamp(atan(F_wind / 7.8 N), 0, 15 deg)`, lo que deja la marcha sin viento idéntica a la política base (`max |v3 - stock| = 0.0`) y alinea ambos términos bajo viento. La política no recibe señal de viento: infiere la corriente a partir de su propio estado.

## Capacidades

- Locomoción bípeda/cuadrúpeda perpetua para el robot Microduck en el slot `walk`, con 61-D de observación y 14 acciones a 50 Hz.
- Mantenimiento de la marcha bajo viento frontal sostenido de hasta 4,0 N (aproximadamente el 51% del peso del robot, ~7,8 N).
- Inclinación activa hacia el viento (+14,1 grados a 2,0 N; +17,05 grados a 3,0 N; +18,5 grados a 4,0 N) sin sensor de viento dedicado.
- Inferencia de perturbaciones externas a partir del estado propio del robot.
- Ejecución perpetua: la política corre hasta recibir orden de parada.
- Normalizador de observaciones embebido en `policy.onnx`, de modo que se alimentan observaciones en bruto.
- No dispone de capacidades de generación de texto, visión, audio, tool calling ni razonamiento multi-paso.

## Casos de uso

- Investigación en locomoción robusta: usar la política como línea base reproducible para estudiar transferencia sim-a-real en robots de bajo coste, comparando el comportamiento bajo viento con las políticas `walk-flat v2` y `walk-gale`.
- Validación de recompensas en RL: el código de recompensa público (`witcheer_velocity_lean3_env_cfg.py`) sirve como referencia para diseñar objetivos de orientación que no colapsen en equilibrios estáticos.
- Demostraciones de control sin sensores: mostrar en vídeo o en simulación cómo un robot sin anemómetro mantiene la marcha ante viento frontal variable, útil para divulgación técnica.
- Benchmark de entornos de simulación: emplear el protocolo pre-registrado (rampa de viento de 0 a pico en 12 s, `vx = 0,25 m/s` forzado, 10 ensayos por nivel) para comparar políticas de locomoción en `Mjlab`.
- Base para fine-tuning con hardware real: partir de esta política como inicialización para entrenamientos que incorporen el límite de par real del Dynamixel XL330-M288 (0,60 N m) y datos del robot físico.
- Evaluación de robustez multi-semilla: el modelo viene acompañado de resultados de dos semillas independientes (19 de 20 ensayos en pie a 4,0 N), lo que permite estudiar varianza de entrenamiento en RL.

## Benchmarks y rendimiento

Resultados en simulación de la escalera de viento (seed 2, `model_7250`):

| Política | 2,0 N (~26% peso) | 3,0 N (~38% peso) | 4,0 N (~51% peso) | Tronco mediana / mínimo (4,0 N) |
|---|---|---|---|---|
| **Seed 2 `model_7250` (este repo)** | 10/10 en pie, +14,10 grados, +1,02 m | 10/10 en pie, +17,05 grados, +0,56 m | 10/10 en pie, +18,50 grados, +0,35 m | 117,5 mm / 115,6 mm |
| Seed 2 runner-up `model_9750` | 10/10 en pie, +14,05 grados, +1,17 m | 10/10 en pie, +16,85 grados, +0,78 m | 8/10 en pie, +16,30 grados, +0,51 m | 121,1 mm / 117,3 mm |
| Seed 1 `model_10000` (semilla 42) | 10/10 en pie, +13,90 grados, +0,50 m | 10/10 en pie, +14,80 grados, +0,59 m | 9/10 en pie, +17,00 grados, +0,78 m | por encima del suelo de 107,7 mm |

Comparativa de ejecuciones de entrenamiento (regla pre-registrada: inclinación mediana con signo en los últimos 4 s de un episodio de 14 s, umbral >= 12,60 grados, `P*` = mayor viento con al menos 6/10 ensayos en pie):

| Ejecución | Cambio de recompensa | Presupuesto | Inclinación a 4,0 N | Veredicto |
|---|---|---|---|---|
| Baseline (`walk-flat v2`) | ninguna | 7.000 it | -1,70 grados (a 3,0 N, 0/15) | referencia |
| `walk-gale` publicada | solo DR de viento | +3.000 it | +1,80 grados (a 3,0 N, 11/15) | referencia |
| Run 1 | peso `lean_into_wind` 0,5 | +3.000 it | +2,30 grados (9/10) | sin ganancia |
| Run 2 | peso `lean_into_wind` 1,5 | +6.000 it | +8,80 grados (7/10) | sin ganancia |
| Run 3, semilla 1 | objetivo `upright` desplazado | +3.000 it | +17,00 grados (9/10) | ganancia |
| Run 3, semilla 2 (este repo) | mismo entorno, semilla 43 | +3.000 it | +18,50 grados (10/10) | ganancia |

Comparación en vídeo a 3,0 N: la política base `walk-flat v2` cayó en t = 10,96 s (viento 2,74 N, tronco z = 44,5 mm, inclinación 66,0 grados); `model_7250` permaneció en pie sin resets hasta 12,0 s, con inclinación mediana de +17,8 grados entre 8 y 12 s y +20,8 grados en 11,98 s.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0,0 GB y la política es un ONNX pequeño, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU de entrenamiento empleada: una sola RTX 5090 con 4.096 entornos en paralelo, 1,17 s/iteración, ejecución completa de 3.000 iteraciones en 58 minutos.
- Evaluación: los takes de la escalera de viento se ejecutaron en CPU (10 ensayos por checkpoint).
- GPU recomendadas para entrenamiento: RTX 5090 (documentada); no hay datos de otras GPU.
- Despliegue en robot: `sudo robotctl policy load walk witcheer/microduck-walk-lean` mediante el daemon `robotctl` de Microduck.
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no aplica, es una política ONNX de robótica, no un modelo de lenguaje.
- Latencia y throughput: no disponibles; la política opera a 50 Hz en el bucle de control del robot.

## Comparativa con modelos similares

| Política | Enfoque | Viento sostenido | Licencia | Disponibilidad |
|---|---|---|---|---|
| `witcheer/microduck-walk-lean` (este) | Inclinación activa sin sensor de viento | 4,0 N, 10/10 en pie, +18,5 grados | no disponible | Hugging Face |
| `witcheer/microduck-walk-gale` | Reajuste de pasos bajo viento | 3,0 N, 11/15 en pie, +1,80 grados | no disponible | Hugging Face |
| `walk-flat v2` (base de warm-start) | Marcha plana sin viento | Cae a 3,0 N (0/15 en pie) | no disponible | referenciada en la model card |

No hay otros modelos comparables identificados en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la política no se ha probado en un Microduck físico y el autor advierte explícitamente de que no debe esperarse transferencia directa al hardware.
- Techo de par irreal: todos los ensayos fijan el techo de par del actuador BAM simulado en 0,641 N m, por encima del par de bloqueo real del Dynamixel XL330-M288 (0,60 N m a 6,0 V); los takes alcanzaron ese techo simulado.
- Checkout sucio: el modelo se exportó desde un checkout con cambios sin confirmar (`dirty: true`), incluyendo registros de tareas locales en `tasks/__init__.py` y parches locales de harness y metadatos; la reproducibilidad exacta no está garantizada.
- Licencia no especificada: no se indica licencia, por lo que el uso comercial queda sin marco legal claro.
- Sin sensor de viento: la inferencia de la corriente depende del estado propio del robot y puede degradarse ante perturbaciones no modeladas en el entrenamiento.
- Sin datos de sesgos ni alucinación aplicables (no es un modelo de lenguaje), pero tampoco hay información sobre robustez ante terreno irregular, empujones u otras perturbaciones distintas del viento.
- El modelo está acoplado al contrato de observación de 61 dimensiones y 14 acciones del Microduck; no es reutilizable en otras plataformas sin reentrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/witcheer/microduck-walk-lean
- Política anterior `walk-gale`: https://huggingface.co/witcheer/microduck-walk-gale
- Repositorio del robot Microduck: https://github.com/pollen-robotics/microduck
- Código exacto de recompensa: https://github.com/notwitcheer/microduck-lab/blob/main/training/capsule-queue/witcheer_velocity_lean3_env_cfg.py
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl`, rama `develop`, commit `53b8971b6` (sin URL directa en la información proporcionada)
