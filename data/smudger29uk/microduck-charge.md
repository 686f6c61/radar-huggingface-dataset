# smudger29uk/microduck-charge

## Resumen

Microduck-charge es una política de control robótico episódica entrenada para el robot cuadrúpedo microduck de Pollen Robotics. Implementa una habilidad concreta —una carga agresiva hacia delante con la cabeza mantenida estable— que parte de la pose de pie generada por la política de marcha de Pollen, ejecuta un avance de 3,0 s a velocidad comandada y devuelve el control a la marcha original en 1,5 s. La política se distribuye como un único `policy.onnx` que incluye el normalizador de observaciones integrado.

El modelo está entrenado exclusivamente en simulación (mjlab / MuJoCo Warp con PPO, entrenamiento por refuerzo), no ha sido probado en un robot físico y el autor advierte explícitamente de esta limitación: el robot real llegará en marzo de 2027. Es relevante ahora como ejemplo de habilidad robótica distribuida mediante un contrato de observación/acción bien definido (61-D observaciones, 14 acciones, 50 Hz) y un formato de manifiesto estandarizado dentro del ecosistema `robotd` de Pollen Robotics.

La licencia Apache-2.0 facilita su reutilización e integración en pipelines propios, aunque el despliegue en `robotd` requiere habilitar explícitamente políticas de la comunidad (`allow_community = true`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica (entrenada con PPO/RSL-RL; arquitectura concreta no disponible) |
| Parametros totales | no disponible |
| Longitud de contexto | no aplica (politica de control continua; ventana de observacion 61-D) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX en precision de inferencia sin especificar) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador integrado |
| Frecuencia de control | 50 Hz |
| Dimensionalidad observacion / accion | 61-D observaciones / 14 acciones |
| Tipo de habilidad | Episodica (duracion 3,0 s, unwind 1,5 s) |
| Escala de accion | `action_scale` 0.9 |
| Comando de entrenamiento | Twist `[0.45, 0, 0]` m/s (rango entrenado 0.40–0.45 m/s) |
| Hardware de entrenamiento | RTX 3070 (local) |

## Arquitectura y entrenamiento

La política es una skill episódica generada por aprendizaje por refuerzo en simulación. La tarea de entrenamiento se llama `Mjlab-ChargeHeadstill-Flat-MicroDuck` y se ejecuta en mjlab (basado en MuJoCo Warp) con PPO mediante la librería `rsl_rl`, partiendo de un ajuste fino (fine-tuning) del checkpoint `charge_headback_wide` `model_17500` al que se añade una recompensa `head_still` para mantener quieta la cabeza durante la carga. El checkpoint final es `charge_headstill` `model_20000`, congelado el 17 de diciembre de 2026. El código proviene de la rama `production-motors` @ `7d2967d`, basada en `pollen-robotics/microduck_rl`.

La simulación usa el modelo de servos BAM XL330 (servos metálicos XL330-M288 en rodillas, pitch de cadera y pitch de cuello), con escala de acción en tiempo de ejecución de 0.9 y filtros paso bajo en el bucle (0.5 para cabeza, 0.7 para patas). La política no usa reloj ni entrada de fase: la temporización de la habilidad la gestiona el sistema episódico (`robotd`) a partir de `duration_s` 3.0 y `unwind_s` 1.5 definidos en `manifest.json` (esquema 2 del manifiesto de políticas de microduck). La exportación a ONNX coincide con PyTorch con una diferencia máxima absoluta de 1.43e-06.

## Capacidades

- Ejecución de una habilidad motora episódica concreta: transición desde la pose de marcha estable a una carga hacia delante con el cuello y la cabeza bajados, inclinación leve del cuerpo hacia delante y avance recto durante 3,0 s.
- Mantenimiento de la pose de cabeza aprendida durante el avance (sin oscilación: swing yaw pico a pico de 0.074 rad en simulación).
- Retorno automático al control de marcha de Pollen tras la habilidad (unwind de 1,5 s).
- Respuesta a un comando de twist externo: velocidad de avance vx (entrenado para 0.40–0.45 m/s), con vy y wz a cero.
- Observación de 61 dimensiones sin dependencia de reloj ni fase, lo que permite encadenarla con otras skills del sistema.
- No es un modelo de lenguaje: no tiene capacidades generativas, de razonamiento, tool calling ni multilingües.

## Casos de uso

- Simulación de comportamientos interactivos en muñecos robóticos: integrar la política en entornos mjlab o MuJoCo Warp para prototipar animaciones de carga sin hardware real.
- Demostraciones en robots microduck con `robotd`: desplegar la skill mediante `robotctl policy add charge smudger29uk/microduck-charge --command 0.45,0,0` para añadir una acción expresiva de "embestida" a la marcha base.
- Investigación en transferencia sim-a-real: usarla como caso de estudio de una política entrenada bajo retardos de comando motor de 15–30 ms, midiendo la latencia real cuando llegue el robot.
- Composición de skills episódicas: servir como plantilla para construir otras habilidades que parten y terminan en la pose de marcha de Pollen y que respetan el mismo contrato de observación/acción.
- Evaluación comparativa de políticas de RL en cuadrúpedos pequeños: referencia reproducible con métricas publicadas (tasa de caídas 0%, distancia media 982 mm) para comparar variantes de entrenamiento.
- Educación y divulgación en robótica: ejemplo mínimo de pipeline RL → exportación ONNX → manifiesto → ejecución, con código y checkpoints documentados.

## Benchmarks y rendimiento

Resultados de simulación declarados por el autor (256 entornos, inicio desde marcha estable, comando 0.45 m/s):

| Metrica | Valor |
|---|---|
| Caidas | 0.0% (256/256 supervivientes) |
| Distancia hacia delante, media (p10) | 982 mm (878 mm) |
| Velocidad alcanzada | 0.327 m/s |
| Deriva tras la parada | 78 mm |
| Inclinacion hacia delante | 6.6° |
| Pitch de cuello / cabeza (absoluto) | −1.194 / −1.416 rad (objetivo −1.4 / −1.4) |
| Error medio de pose de cabeza | 0.124 rad |
| Oscilacion yaw de cabeza (pico a pico) | 0.074 rad |
| Oscilacion roll de cuerpo (pico a pico) | 0.036 rad |
| Movimiento de cabeza al devolver el control, maximo | 0.30 rad |
| Inclinacion maxima p90 | 11.6° |
| Diferencia maxima abs ONNX vs PyTorch | 1.43e-06 |

No se han publicado resultados de benchmarks comparativos frente a otras políticas de microduck en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del repositorio (0.0 GB) y el contrato de observación/acción (61 → 14), la política debería ejecutarse en CPU incluso en sistemas embebidos, aunque no se confirma en la información.
- GPU recomendadas para entrenamiento: el autor usó una RTX 3070 en local; para inferencia no se requiere GPU.
- Compatibilidad con GPU de consumo: sí en entrenamiento (RTX 3070); en inferencia es esperable que funcione en CPU, sin dato confirmado.
- Opciones de despliegue: `robotd` / `robotctl` con el runtime `microduck` (requiere `allow_community = true`); ejecución directa de `policy.onnx` con cualquier runtime ONNX.
- Latencia y throughput estimados: frecuencia de control de 50 Hz; el entrenamiento contempla retardos de comando motor de 15–30 ms, pero la latencia real no se ha medido.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / contrato | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-charge | Política RL episódica (robótica) | no disponible | 61-D obs / 14 acciones, 50 Hz | 0% caídas en sim, 982 mm | Apache-2.0 | Hugging Face (comunidad) |
| Política de marcha de Pollen Robotics | Política de locomoción base | no disponible | no disponible | no disponible | no disponible | Integrada en microduck |
| `charge_headback_wide` (checkpoint base) | Política RL previa | no disponible | 61-D obs / 14 acciones | no disponible | no disponible | No publicada |

No hay datos públicos suficientes para una comparativa numérica con alternativas de la misma categoría.

## Limitaciones y advertencias

- Simulación únicamente: no se ha ejecutado en un robot físico ni se ha confirmado como skill en duck-sim.
- Velocidad comandada de 0.45 m/s frente a 0.327 m/s alcanzados en simulación, con deriva de aproximadamente 78 mm tras la parada.
- Entrenada con retardos de comando motor de 15–30 ms; la latencia real comando-motor no está medida y el autor señala que una versión anterior (Stomp-s3 charge) caía en el 23% de las pruebas a 40 ms.
- Diseñada para servos XL330 metálicos (XL330-M288 en rodillas, pitch de cadera y pitch de cuello); otros servos podrían degradar el rendimiento.
- Requiere configurar el comando de twist explícitamente (`--command 0.45,0,0`), ya que `robotctl` almacena twist cero por defecto.
- Al ser una política fuera de `pollen-robotics/*`, `robotd` exige `allow_community = true` en `/etc/robot/robotd.toml`.
- La licencia Apache-2.0 permite uso comercial, pero la ausencia de validación en hardware real hace desaconsejable su uso en producción sin pruebas previas.
- No aplican sesgos lingüísticos ni riesgo de alucinación textual, al no ser un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smudger29uk/microduck-charge
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de políticas: https://github.com/pollen-robotics/microduck/blob/main/docs/policy-manifest.md
- Código base de RL: https://github.com/pollen-robotics/microduck_rl
- Vídeo de demostración en simulación: https://huggingface.co/smudger29uk/microduck-charge/resolve/main/media/preview.mp4
