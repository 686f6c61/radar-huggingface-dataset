# witcheer/microduck-walk-recover

## Resumen

walk-recover es una politica de control por refuerzo (reinforcement learning) para el robot cuadrupedo de codigo abierto microduck, desarrollado por Pollen Robotics. La publica el usuario witcheer en Hugging Face bajo licencia Apache-2.0 y se distribuye como un fichero ONNX listo para cargar en el daemon del robot mediante el comando `robotctl policy load walk`. No es un modelo de lenguaje: es una politica de locomocion que mapea observaciones del robot (61 dimensiones) a acciones de los servos (14 dimensiones) a 50 Hz, de forma continua y perpetua hasta que se le ordena parar.

La version v2, publicada en septiembre de 2026, es un ajuste fino de la v1 entrenado con ±1 grado de holgura mecanica (backlash o juego de engranajes) en cada servo, para hacer la politica mas robusta a imperfecciones reales del hardware. El entrenamiento se realizo en simulacion con el entorno Mjlab-VelStand-Flat-Backlash-MicroDuck: 20.000 iteraciones de la v1 mas 3.000 adicionales con la holgura, 4.096 entornos paralelos y 62 minutos en una sola RTX 5090.

Su relevancia es practica: demuestra un flujo completo de entrenamiento en simulacion y despliegue en robot real para una plataforma de bajo coste, con un formato de pesos estandar (ONNX) y un manifiesto de politica versionado. La limitacion principal es que, segun la propia model card, aun no se ha probado en un microduck fisico y no es capaz de levantarse tras una caida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de reinforcement learning (red neuronal) exportada a ONNX; no se detalla la topologia interna |
| Parametros totales | no disponible (el repositorio ocupa 0.0 GB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observacion de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robotica, sin entrada de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`policy.onnx`) mas `manifest.json` (esquema 2 del manifiesto de politicas de microduck) |

Otros datos tecnicos: frecuencia de control de 50 Hz, 14 acciones (servos), observacion de 61 dimensiones con normalizador integrado en el propio ONNX (se alimentan observaciones en crudo), politica de tipo perpetuo (se ejecuta hasta recibir orden de parada) y slot de politica `walk`.

## Arquitectura y entrenamiento

La model card no describe la topologia de la red (capas, activaciones, numero de parametros). Lo que si documenta es el proceso: la politica se entrena con el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `53b8971b6`) sobre el entorno de simulacion Mjlab-VelStand-Flat-MicroDuck. La v1 se entreno durante 20.000 iteraciones sin holgura mecanica (326 minutos en una RTX 5090). La v2 parte de esa v1 y anade 3.000 iteraciones con ±1 grado de juego de engranajes en cada servo, usando 4.096 entornos en paralelo durante 62 minutos en la misma GPU.

La innovacion tecnica destacable es la incorporacion de backlash en el simulador como tecnica de domain randomization: modelar la holgura de los engranajes durante el entrenamiento para que la politica no dependa de una mecanica perfecta. El resultado medido es que la holgura no rompe la marcha en simulacion y que la v2 no empeora respecto a la v1 (tiempo caido y error de seguimiento de velocidad sin cambios en las ultimas 100 iteraciones; recompensa media un 3% inferior). El export se realizo desde un checkout con cambios sin commitear: el registro de una tarea de levantarse no relacionada en `tasks/__init__.py`, mientras que la tarea de backlash no se modifico.

## Capacidades

- Locomocion continua: genera una marcha perpetua a 50 Hz hasta que se le ordena detenerse.
- Seguimiento de velocidad: el entorno de entrenamiento es de tipo VelStand, orientado a mantener postura y velocidad de referencia.
- Robustez a holgura mecanica: tolera ±1 grado de juego de engranajes en cada servo (validado en simulacion).
- Recuperacion parcial: se mantiene en pie tras perturbaciones mientras no llegue a caer.
- Despliegue directo en robot: integracion con el daemon de microduck via `robotctl`, con normalizador de observaciones embebido en el ONNX.
- Versionado de politicas: soporta carga de versiones concretas (`@v1`) mediante el manifiesto.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues; no es un modelo generativo.

## Casos de uso

- Marcha por defecto del microduck en laboratorio: cargar la politica en el slot `walk` con `robotctl` y usar el robot como plataforma de experimentacion en robotica de bajo coste, gracias a que el ONNX incluye el normalizador y acepta observaciones en crudo.
- Prueba de robustez frente a hardware real: la v2 esta entrenada explicitamente con ±1 grado de holgura por servo, lo que la hace candidata para robots con engranajes economicos o desgastados donde una politica entrenada sin backlash fallaria.
- Validacion de pipelines simulacion-a-realidad: sirve como caso de estudio de domain randomization (backlash) y de exportacion ONNX con manifiesto versionado para comparar v1 y v2 en el mismo robot.
- Docencia y talleres de reinforcement learning: el flujo completo (entorno Mjlab, entrenamiento con 4.096 entornos, export y despliegue) es reproducible en una sola GPU consumer de gama alta.
- Benchmark interno de controladores: al ser una politica perpetua con seguimiento de velocidad, permite comparar controladores clasicos frente a politicas aprendidas en la misma plataforma.
- Base para ajustes finos: al partir de la v1 y anadir solo 3.000 iteraciones, es un punto de partida razonable para reentrenar con otras perturbaciones (friccion, masa, latencia) sin partir de cero.

## Benchmarks y rendimiento

Resultados en simulacion de la model card (v2, 2026-09-26), pruebas de 20 s con `headless_play` en Mjlab-VelStand-Flat-Backlash-MicroDuck con ±1 grado de holgura por servo. Se considera caida cuando el tronco toca el suelo o el episodio termina antes de tiempo:

| Escenario | v2 (con holgura) | v1 (misma sim con holgura) |
|---|---|---|
| Desde de pie, 20 s completos | 6 de 7 pruebas | 6 de 7 pruebas |
| Desde tumbado boca abajo, levantarse | 0 de 3 | 0 de 3 |
| Desde tumbado boca arriba, levantarse | 0 de 3 | 0 de 3 |
| Entrenamiento, ultimas 100 iteraciones | Tiempo caido y error de seguimiento de velocidad sin cambios frente a v1; recompensa media 3% inferior | Referencia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que no aplican a este tipo de modelo. Tampoco hay metricas de exito en robot fisico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la politica es una red pequena (61 entradas, 14 salidas), por lo que la inferencia cabe holgadamente en cualquier GPU, e incluso en CPU.
- GPU recomendadas: no se especifican para inferencia. Para entrenamiento, la model card cita una sola RTX 5090 (62 min para las 3.000 iteraciones de ajuste con 4.096 entornos; 326 min para las 20.000 iteraciones de la v1).
- GPU consumer: si, el entrenamiento documentado se hizo en una RTX 5090; la inferencia es trivial en terminos de memoria.
- Opciones de despliegue: el propio daemon de microduck mediante `robotctl policy load walk witcheer/microduck-walk-recover`; el artefacto es un `policy.onnx` que puede ejecutarse con ONNX Runtime en el robot.
- Latencia y throughput: control a 50 Hz (periodo de 20 ms); no se publican cifras de latencia de inferencia por paso.

## Comparativa con modelos similares

No se dispone de informacion sobre otras politicas comparables en la busqueda realizada. La comparacion mas directa es interna, entre versiones del mismo modelo:

| Modelo | Entrenamiento | Holgura de engranajes | Levantarse tras caida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| walk-recover v2 | 20.000 + 3.000 iteraciones, 4.096 entornos | ±1 grado por servo | No (0 de 3 en cada posicion) | Apache-2.0 | Hugging Face |
| walk-recover v1 | 20.000 iteraciones, sin holgura | No | No (0 de 3 en cada posicion) | Apache-2.0 | Hugging Face (`@v1`) |
| Otras politicas para microduck | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No probado en un microduck fisico: todos los resultados son de simulacion; el comportamiento real puede diferir por friccion, latencia, calibracion o desgaste.
- No se levanta tras una caida: 0 de 3 intentos desde boca abajo y 0 de 3 desde boca arriba, tanto en v2 como en v1. El nombre "recover" se refiere a mantenerse en pie, no a recuperarse de una caida.
- Recompensa media un 3% inferior a v1 en las ultimas 100 iteraciones de entrenamiento, aunque sin cambios en tiempo caido ni en error de seguimiento de velocidad.
- Una de cada siete pruebas desde de pie termino en caida a los 4 s aproximadamente; la fiabilidad no es total ni en simulacion.
- Entrenamiento exportado desde un checkout con cambios sin commitear (registro de una tarea no relacionada); la tarea de backlash si esta sin modificar en el commit indicado.
- Sin datos de sesgos, alucinacion o idioma por no ser un modelo de lenguaje; los riesgos relevantes son de seguridad fisica del robot (caidas) y de calibracion del hardware.
- Licencia Apache-2.0: permite uso comercial y modificacion con atribucion; conviene revisar las condiciones de los repositorios de los que depende (microduck y microduck_rl, tambien Apache-2.0).
- Popularidad muy baja (30 descargas, 0 likes): no hay validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/witcheer/microduck-walk-recover
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento microduck_rl: https://github.com/pollen-robotics/microduck_rl
- Documentacion del manifiesto de politicas (`docs/policy-manifest.md` en el repositorio del daemon): no disponible como URL directa en la informacion proporcionada
- Paper, blog o demo adicionales: no disponible
