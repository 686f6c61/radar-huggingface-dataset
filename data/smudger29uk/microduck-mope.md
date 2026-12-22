# smudger29uk/microduck-mope

## Resumen

Microduck-mope es una política de control robótico (no un modelo de lenguaje) entrenada mediante aprendizaje por refuerzo para el robot bípedo Microduck de Pollen Robotics. El modelo implementa una habilidad episódica llamada "mope": desde una postura de pie, el robot baja la cabeza y avanza lentamente durante 3,0 segundos a una velocidad comandada de 0,12 m/s, mientras sacude la cabeza de lado a lado al ritmo de sus pasos (yaw de cabeza de 0,426 rad / 24,4° pico a pico, a unos 2,3 Hz), para después detenerse, levantar la cabeza y devolver el control a la marcha estándar de Pollen en 1,5 segundos.

El modelo se ha entrenado con PPO en el simulador mjlab / MuJoCo Warp y se distribuye como un archivo ONNX (`policy.onnx`) con el normalizador de observaciones integrado, acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de Microduck. La observación es un vector de 61 dimensiones en coma flotante de 32 bits y la acción es un vector de 14 dimensiones, a 50 Hz, sin entrada de fase ni reloj.

Es relevante porque muestra el ecosistema incipiente de habilidades robóticas reutilizables y componibles para un robot de bajo coste con servos XL330, publicadas con contrato de observación/acción explícito y verificación numérica de la conversión a ONNX (diferencia máxima absoluta de 2,26e-06 frente a PyTorch). Su principal caveat es que solo se ha validado en simulación: el robot físico no llega hasta marzo de 2027.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control entrenada con PPO (RL); arquitectura interna de la red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política episódica sin memoria de contexto; 61-D de observación por paso) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX en coma flotante de 32 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador integrado; `manifest.json`, `media/preview.mp4`, `SHA256SUMS` |

## Arquitectura y entrenamiento

Se trata de una política de control robótico entrenada con PPO en mjlab sobre MuJoCo Warp, con el modelo de servo BAM XL330 (servos XL330-M288 con engranajes metálicos en rodillas, pitch de cadera y pitch de cuello). La tarea de entrenamiento es `Mjlab-MopeGaitshake-Flat-MicroDuck`, inicializada en caliente desde el checkpoint `model_13494` de `mope_centershake`. La recompensa de yaw de cabeza sigue el balanceo de pitch de cadera con ganancia 0,5, y se mantiene la recompensa de cabeza sin roll (peso 1,0).

El contrato de la política es `obs[1,61] f32 → actions[1,14] f32` a 50 Hz, con normalizador integrado en el ONNX (se alimentan observaciones en bruto). Es de tipo episódica, con `duration_s` de 3,0, `unwind_s` de 1,5, `action_scale` de 0,9 y postura de entrada de pie. En el bucle de ejecución se aplica un filtro paso bajo (cabeza 0,5; piernas 0,7). Durante el entrenamiento se modeló un retardo de comando del actuador de 3 a 6 pasos de física. El entrenamiento se ejecutó en una RTX 3070 local (rama `production-motors` en el commit `b3abde7`, basada en `pollen-robotics/microduck_rl`) y el checkpoint final `mope_gaitshake` `model_14500` se congeló el 21 de diciembre de 2026.

## Capacidades

- Habilidad episódica de locomoción: transición desde postura de pie a marcha lenta con cabeza baja durante 3,0 s a 0,12 m/s.
- Seguimiento de comando de twist: `vx` en el rango entrenado de 0,08 a 0,16 m/s; `vy` y `wz` a cero.
- Sacudida de cabeza sincronizada con la zancada: yaw pico a pico de 0,426 rad (24,4°) a 2,34 Hz (frecuencia dominante 2,38 Hz), con 98,4 % de los entornos alcanzando ambos lados más allá de ±0,15 rad.
- Control de postura de cuello y cabeza: error de pose de cuello de 0,07 rad y de pitch de cabeza de 0,02 rad.
- Retorno controlado: transición de vuelta a la marcha de Pollen en 1,5 s con movimiento máximo de cabeza de 0,14 rad en el traspaso.
- Ejecución determinista y portable mediante ONNX, con equivalencia numérica verificada frente a PyTorch (2,26e-06 de diferencia máxima absoluta).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Demostración de comportamiento expresivo en robótica educativa: la habilidad "mope" sirve como ejemplo reproducible de cómo una política RL puede combinar locomoción y gesto (sacudida de cabeza) para dar personalidad al robot en talleres y ferias.
- Investigación en composición de habilidades: al ser episódica y convivir con la marcha de Pollen en el slot de walk, permite estudiar el traspaso de control entre políticas entrenadas por separado sin reentrenar el controlador base.
- Validación de pipelines de despliegue ONNX en robótica: el contrato `obs[1,61] f32 → actions[1,14] f32` a 50 Hz y la equivalencia numérica verificada lo convierten en un caso de prueba para cadenas `robotctl policy add` / `robotctl robot do` antes de llevar habilidades a hardware real.
- Benchmark de simulación a robot (sim-to-real): con 256 entornos, 0 % de caídas y deriva de 28 mm tras la parada, sirve como línea base para comparar el rendimiento real cuando llegue el Microduck físico en marzo de 2027.
- Estudio de sincronización de ritmo locomotor: la recompensa que acopla el yaw de cabeza al balanceo de pitch de cadera (ganancia 0,5) es un ejemplo reutilizable para diseñar gestos rítmicos en otros robots bípedos pequeños.
- Generación de vídeos de referencia para documentación: el rollout de simulación de 9 s con cámara frontal tres cuartos fija puede usarse como material de evaluación cualitativa y comparación visual entre versiones de la política.

## Benchmarks y rendimiento

Resultados medidos en simulación (256 entornos, inicio desde marcha sostenida, comando de 0,12 m/s):

| Metrica | Valor |
|---|---|
| Caidas | 0,0 % (256/256 sobreviven) |
| Distancia hacia delante durante el mope, media (p10) | 346 mm (305 mm) |
| Velocidad alcanzada | 0,115 m/s |
| Deriva tras la parada | 28 mm |
| Inclinacion (lean) | 0,7° |
| Error de pose de cuello / pitch de cabeza | 0,07 / 0,02 rad |
| Balanceo de yaw de cabeza (pico a pico) | 0,426 rad (24,4°) |
| Frecuencia de sacudida de cabeza | 2,34 Hz (cruce por cero; dominante 2,38 Hz) |
| Entornos que alcanzan ambos lados mas alla de ±0,15 rad de yaw | 98,4 % |
| Yaw medio de cabeza | −0,001 rad |
| Balanceo de roll de cabeza (pico a pico) | 0,024 rad (1,4°) |
| Movimiento de cabeza en el traspaso, maximo | 0,14 rad |
| Inclinacion maxima, p90 | 6,8° |
| Diferencia maxima absoluta ONNX vs PyTorch | 2,26e-06 |

No se han publicado resultados de benchmarks comparativos frente a otras políticas en la informacion disponible.

## Requisitos de hardware

- Inferencia: el modelo es un ONNX de política de control con observación de 61 dimensiones y acción de 14; el tamaño del repositorio es de 0,0 GB, por lo que cabe en cualquier CPU o GPU moderna, incluida una Raspberry Pi o el propio ordenador de a bordo del robot.
- GPU recomendadas: no se requiere GPU para inferencia; el entrenamiento se realizó en una RTX 3070.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo; también en CPU.
- Opciones de despliegue: `robotctl policy add` y `robotctl robot do` sobre el runtime `robotd` de Microduck; ejecución directa de `policy.onnx` con ONNX Runtime; el entrenamiento y la evaluación en simulación usan mjlab / MuJoCo Warp.
- Latencia y throughput estimados: no disponible; el contrato exige 50 Hz y se aplica un filtro paso bajo en el bucle (cabeza 0,5; piernas 0,7), pero no se publican cifras de latencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-mope | Política RL episódica (ONNX) | no disponible | no aplica | 0 % caídas, 346 mm avanzados, yaw de cabeza 24,4° en sim | Apache-2.0 | Hugging Face |
| mope_centershake | Política RL predecesora (checkpoint base) | no disponible | no aplica | no disponible | no disponible | usada como inicialización en caliente |
| Marcha estándar de Pollen (walk slot) | Política RL de locomoción | no disponible | no aplica | no disponible | no disponible | incluida en el ecosistema Microduck |

No se dispone de datos públicos de benchmarks de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo simulación: no se ha probado en un robot real y no está confirmada como habilidad en duck-sim.
- Sacudida de cabeza acoplada a la zancada: la frecuencia queda fijada en torno a 2,3 Hz, por lo que no puede producir una sacudida lenta.
- Deriva de unos 28 mm tras la parada; la deriva lateral no se midió en la evaluación de 256 entornos.
- El entrenamiento asumió un retardo de comando del actuador de 3 a 6 pasos de física; la latencia real comando-motor aún no se ha medido.
- Depende de servos XL330 de serie (XL330-M288 con engranajes metálicos en rodillas, pitch de cadera y pitch de cuello).
- Requiere pasar explícitamente `--command 0.12,0,0` al registrar la política: `robotctl policy add` guarda un twist nulo si no se indica, y la habilidad necesita ese comando de avance.
- Licencia Apache-2.0: permite uso comercial con atribución y sin garantías; al ser una política entrenada en simulación, el uso en hardware real queda bajo responsabilidad del operador.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, tool calling ni multilingüismo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smudger29uk/microduck-mope
- Repositorio Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de políticas: https://github.com/pollen-robotics/microduck/blob/main/docs/policy-manifest.md
- Repositorio de RL para Microduck: https://github.com/pollen-robotics/microduck_rl
- Vídeo de preview (rollout en simulación): https://huggingface.co/smudger29uk/microduck-mope/resolve/main/media/preview.mp4
