# smudger29uk/microduck-charge

## Resumen

`microduck-charge` es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO) para el robot bípedo de bajo coste Microduck de Pollen Robotics. No es un modelo de lenguaje: es una política episódica que implementa una habilidad concreta —una carga agresiva hacia delante de 3,0 s con la cabeza estabilizada— y que se integra en el stack de control `robotd` del proyecto Microduck.

El modelo recibe una observación de 61 dimensiones a 50 Hz y emite 14 acciones articulares, con el normalizador de observaciones embebido en el fichero ONNX. Se entrenó en simulación con mjlab / MuJoCo Warp usando el modelo de servo BAM XL330, y se exporta a ONNX para su despliegue en el robot. La relevancia actual es acotada: es un artefacto de investigación de nicho, con cero descargas y cero likes en Hugging Face, y el propio autor advierte de que no se ha probado todavía en hardware real.

El caso de uso principal es servir de ejemplo reproducible de cómo encapsular una habilidad episódica (entrada, duración, pose de entrada, retorno a la marcha de Pollen) en el formato de manifiesto de políticas de Microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control robótico entrenada con PPO (mjlab); arquitectura interna de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política episódica sin memoria de contexto; ventana de observación de 61 dimensiones a 50 Hz) |
| Tipos de cuantizacion | no disponible (exportación a ONNX en precisión nativa) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas de Microduck) |

Especificaciones adicionales del contrato de la política:

| Parametro | Valor |
|---|---|
| Entrada | `obs[1,61] f32`, normalizador embebido (alimentar observaciones en bruto) |
| Salida | `actions[1,14] f32` |
| Frecuencia de control | 50 Hz |
| Tipo de habilidad | Episódica (`duration_s` 3,0; `unwind_s` 1,5) |
| Escala de acción | 0,9 |
| Pose de entrada | De pie (`standing`) |
| Comando | Twist constante: vx = 0,45 m/s (rango entrenado 0,40–0,45 m/s), vy = 0, wz = 0 |
| Entrada de fase o reloj | Ninguna |

## Arquitectura y entrenamiento

La política se entrenó con PPO en el entorno `Mjlab-ChargeHeadstill-Flat-MicroDuck` de mjlab, sobre el simulador MuJoCo Warp con el modelo de servo BAM XL330 (servos metal-gear XL330-M288 en rodillas, pitch de cadera y pitch de cuello). El entrenamiento parte de un fine-tuning del checkpoint `charge_headback_wide` `model_17500`, al que se añadió una única recompensa `head_still` para mantener la cabeza quieta durante la carga. El checkpoint final es `charge_headstill` `model_20000`, congelado el 17 de diciembre de 2026, entrenado en una RTX 3070 local. El código corresponde a la rama `production-motors` en el commit `7d2967d`, basada en `pollen-robotics/microduck_rl`.

La política se entrenó con un retardo de comando motor de 15–30 ms y se ejecuta en el bucle con escala de acción 0,9 y filtros paso bajo (cabeza 0,5; piernas 0,7). La exportación a ONNX presenta una diferencia máxima absoluta frente a PyTorch de 1,43e-06, lo que indica una conversión fiel. La arquitectura interna de la red (capas, neuronas, funciones de activación) no se detalla en la información disponible.

## Capacidades

- Habilidad motora episódica concreta: desde la pose de pie mantenida por la marcha de Pollen, baja cuello y cabeza, inclina ligeramente el morro hacia abajo y corre hacia delante durante 3,0 s con la cabeza estabilizada (sin oscilación), se detiene y devuelve cabeza y manos a la marcha de Pollen en 1,5 s.
- Seguimiento de comando de velocidad lineal hacia delante (twist vx) en el rango 0,40–0,45 m/s; vy y wz no se usan.
- Estabilización activa de la pose de cabeza durante la carrera (objetivo de pitch de cuello y cabeza de −1,4 rad cada uno).
- Integración con el stack `robotd` / `robotctl` de Microduck mediante manifiesto de política (esquema 2).
- Sin capacidades de generación de texto, visión, audio, tool calling, razonamiento multi-paso ni multilingüismo: es exclusivamente una política de control motor.

## Casos de uso

- Demostración de habilidad agresiva en el robot Microduck: cargar la política con `robotctl policy add charge smudger29uk/microduck-charge --command 0.45,0,0` y ejecutarla con `robotctl robot do charge` para reproducir la carga de 3,0 s con retorno automático a la marcha.
- Base para evaluación sim-to-real: usar el manifiesto y las métricas de simulación como línea base antes de probar en el robot físico (previsto para marzo de 2027), midiendo caídas, distancia recorrida y deriva tras la parada.
- Punto de partida para fine-tuning de nuevas habilidades: el checkpoint `charge_headstill` `model_20000` y el entorno `Mjlab-ChargeHeadstill-Flat-MicroDuck` sirven para añadir recompensas (por ejemplo, otras poses de cabeza) y reentrenar con PPO.
- Referencia de formato de política episódica: sirve como plantilla de `manifest.json` (duración, unwind, escala de acción, pose de entrada, comando constante) para otras habilidades del ecosistema Microduck.
- Validación de la cadena de exportación ONNX: la diferencia de 1,43e-06 frente a PyTorch permite usar el modelo para verificar pipelines de exportación y ejecución en `robotd`.
- Investigación en control bípedo con servos de bajo coste: permite estudiar el efecto del retardo de comando motor (15–30 ms) y de los filtros paso bajo en la estabilidad de una carrera bípeda.

## Benchmarks y rendimiento

Resultados de simulación publicados por el autor (256 entornos, inicio desde la marcha mantenida, comando de 0,45 m/s):

| Metrica | Valor |
|---|---|
| Caidas | 0,0 % (256/256 supervivientes) |
| Distancia hacia delante durante la carga, media (p10) | 982 mm (878 mm) |
| Velocidad alcanzada | 0,327 m/s |
| Deriva tras la parada | 78 mm |
| Inclinacion morro abajo | 6,6° |
| Pitch de cuello / cabeza, absoluto | −1,194 / −1,416 rad (objetivo −1,4 / −1,4) |
| Error medio de pose de cabeza | 0,124 rad |
| Oscilacion de yaw de cabeza (pico a pico) | 0,074 rad |
| Oscilacion de roll del cuerpo (pico a pico) | 0,036 rad |
| Movimiento de cabeza al devolver el control, maximo | 0,30 rad |
| Inclinacion maxima, p90 | 11,6° |
| Diferencia maxima absoluta ONNX vs PyTorch | 1,43e-06 |

No se han publicado resultados de benchmarks en la informacion disponible fuera de estas métricas de simulación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y el modelo es un ONNX de política pequeña, por lo que se espera que quepa en cualquier GPU consumer y probablemente en CPU, aunque no se proporcionan cifras.
- GPU recomendadas: no hay requisitos publicados; el entrenamiento se realizó en una RTX 3070.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer (sin datos de consumo exacto).
- Opciones de despliegue: `robotd` / `robotctl` del stack Microduck (ejecución de `policy.onnx` a 50 Hz); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles; la política debe ejecutarse a 50 Hz (periodo de 20 ms) y se entrenó con retardos de comando motor de 15–30 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `microduck-charge` (este) | Política RL episódica (ONNX) | no disponible | obs 61-D a 50 Hz | 0 % caídas en sim, 0,327 m/s alcanzados | Apache-2.0 | Hugging Face, 0 descargas |
| `charge_headback_wide` `model_17500` | Política RL (checkpoint base) | no disponible | obs 61-D a 50 Hz | no disponible | no disponible en la información | checkpoint local del autor |
| `Stomp-s3 charge` (versión anterior) | Política RL | no disponible | no disponible | caía en el 23 % de ensayos de sim con 40 ms de retardo | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: no se ha probado en un robot real (el Microduck físico llega en marzo de 2027) ni está confirmada como habilidad en duck-sim.
- Velocidad real inferior a la comandada: se comanda 0,45 m/s y se alcanzan 0,327 m/s en simulación; además hay una deriva de unos 78 mm tras la parada.
- Sensibilidad al retardo motor: entrenada con 15–30 ms de retardo; la latencia real comando-motor no se ha medido y la versión anterior (Stomp-s3 charge) caía en el 23 % de los ensayos de simulación con 40 ms.
- Restricción de hardware: asume servos XL330 de serie (metal-gear XL330-M288 en rodillas, pitch de cadera y pitch de cuello); con otros servos el comportamiento puede degradarse.
- Dependencia de la marcha de Pollen: la política es episódica y asume una pose de entrada de pie mantenida por la marcha de Pollen, que debe permanecer en el slot de marcha.
- Comando obligatorio: `robotctl policy add` guarda un twist cero si no se pasa `--command`; sin `--command 0.45,0,0` la habilidad no funciona correctamente.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni garantías de funcionamiento en hardware.
- Sin datos de sesgos, alucinación o multilingüismo porque no es un modelo de lenguaje.

## Enlaces

- Hugging Face: https://huggingface.co/smudger29uk/microduck-charge
- Vídeo de previsualización (simulación): https://huggingface.co/smudger29uk/microduck-charge/resolve/main/media/preview.mp4
- Repositorio Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de políticas de Microduck: https://github.com/pollen-robotics/microduck/blob/main/docs/policy-manifest.md
- Repositorio de entrenamiento RL de Microduck: https://github.com/pollen-robotics/microduck_rl
