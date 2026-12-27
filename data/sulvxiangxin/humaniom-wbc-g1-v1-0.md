# SuLvXiangXin/Humaniom-WBC-G1-v1.0

## Resumen

Humaniom-WBC-G1-v1.0 es una política densa de control de cuerpo completo (whole-body control) para el robot humanoide Unitree G1, orientada al seguimiento de movimiento (motion tracking). El modelo está publicado por el usuario SuLvXiangXin en Hugging Face y se distribuye como un artefacto ONNX acompañado de un fichero YAML de configuración que define el layout de observaciones, el orden de articulaciones, las escalas de acción y las ganancias PD.

Fue entrenado con SuperMimic durante 60 000 iteraciones y las evaluaciones publicadas se han realizado con el pipeline de scoring Sim2Real en CPU, obteniendo 128/128 movimientos completados en el conjunto de Locomotion + Manipulation con un error de posición corporal de 23,36 mm, y 220/228 en el conjunto completo de los cuatro grupos con 36,27 mm de error.

Su relevancia radica en que proporciona una política de despliegue ligera y directamente exportable a ONNX para un robot comercial como el Unitree G1, sin necesidad de GPU, lo que facilita la evaluación y el despliegue en entornos de simulación y hardware real. El repositorio no tiene descargas ni likes en el momento de la consulta y la ficha del modelo no declara licencia ni idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política densa de control para robot humanoide Unitree G1; arquitectura de red neuronal no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de política robótica, no de lenguaje) |
| Tipos de cuantizacion | no disponible; el artefacto publicado es ONNX con pesos EMA |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con fichero de configuración `policy.yaml` |

## Arquitectura y entrenamiento

El modelo es una política densa de seguimiento de movimiento de cuerpo completo diseñada para el robot Unitree G1. Según la model card, se entrenó con SuperMimic durante 60 000 iteraciones. La política publicada utiliza pesos de media móvil exponencial (EMA), y su interfaz de despliegue se compone de dos ficheros: `policy.onnx` y `policy.yaml`, que deben permanecer en el mismo directorio. El YAML especifica el layout de observaciones, el orden de articulaciones, las escalas de acción y las ganancias PD.

No se detallan en la información disponible el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o episodios vistos, ni si se emplearon técnicas de RL, imitación o ajuste posterior. Tampoco se especifica la arquitectura interna de la red más allá de ser una política densa.

## Capacidades

- Seguimiento de movimiento de cuerpo completo (whole-body motion tracking) en el humanoide Unitree G1.
- Control conjunto de locomoción y manipulación en tareas de seguimiento de referencia.
- Ejecución de movimientos de los grupos Locomotion, Manipulation, Ground y Dance (según la evaluación publicada).
- Exportación a ONNX para inferencia en CPU sin dependencias de GPU.
- Configuración explícita de observaciones, articulaciones, escalas de acción y ganancias PD mediante YAML.
- Uso de pesos EMA para estabilidad de la política desplegada.
- No se han documentado capacidades de generación de texto, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Despliegue en el robot Unitree G1 real: la política en ONNX se carga junto con `policy.yaml` para ejecutar seguimiento de movimiento en el hardware, usando los pesos EMA y las ganancias PD definidas en la configuración.
- Evaluación en simulación con Sim2Real: permite reproducir los resultados publicados (128/128 en Locomotion + Manipulation, 220/228 en los cuatro grupos) mediante el código de scoring oficial.
- Investigación en control de humanoides: sirve como política base para comparar métodos de whole-body control en el leaderboard de Sim2Real.
- Integración en pipelines de robótica basados en ONNX Runtime: al ser ONNX y funcionar en CPU, se integra en stacks de despliegue sin requisitos de GPU.
- Prototipado en entornos con recursos limitados: la inferencia en CPU permite probar la política en equipos sin acelerador hardware.
- Generación de movimientos de danza y manipulación: cubre los cuatro grupos evaluados (Locomotion, Manipulation, Ground, Dance) con pesos iguales por grupo.
- Benchmarking de políticas de tracking: el error de posición corporal (23,36–36,27 mm) y la tasa de completado permiten medir mejoras frente a otras políticas en el mismo leaderboard.

## Benchmarks y rendimiento

Resultados de la evaluation de MotionDecode con la política EMA, ejecutada localmente en CPU con el código de scoring Sim2Real:

| Evaluation set | Completed | Body position error ↓ | Tracking return ↑ | Progress ↑ |
| --- | ---: | ---: | ---: | ---: |
| Locomotion + Manipulation | 128/128 | 23,36 mm | 1,9219 | 100,00 % |
| All four groups | 220/228 | 36,27 mm | 1,8269 | 99,00 % |

Cada grupo de movimiento tiene el mismo peso en la evaluación. El conjunto completo añade Ground y Dance a Locomotion y Manipulation. No se han publicado otros resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: la evaluación publicada de MotionDecode se realizó localmente en CPU, por lo que el modelo no requiere GPU para su despliegue.
- VRAM estimada: no disponible; al ser un artefacto ONNX ejecutado en CPU, no se publica requisito de VRAM.
- GPU recomendadas: no disponible; el modelo está pensado para ejecución en CPU.
- Encaje en GPU de consumo: no aplica según la información disponible.
- Opciones de despliegue: ONNX Runtime con `policy.onnx` y `policy.yaml` en el mismo directorio; el pipeline de Hugging Face es `robotics`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni licencia de este modelo, por lo que la comparativa cuantitativa no está disponible. El único punto de comparación referenciado es el leaderboard oficial de Sim2Real, que permite contrastar los resultados de esta política (128/128 completados en Locomotion + Manipulation, 220/228 en los cuatro grupos) con otras políticas de tracking de movimiento para humanoides.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Humaniom-WBC-G1-v1.0 | no disponible | no aplica | 128/128 completados (Locomotion + Manipulation), 23,36 mm error | no disponible | Hugging Face, ONNX |
| Alternativas del leaderboard Sim2Real | no disponible | no aplica | no disponible en la información proporcionada | no disponible | leaderboard Sim2Real |

## Limitaciones y advertencias

- No se declara licencia: no se puede asumir uso comercial sin consultar al autor.
- No se declara información de idiomas ni de sesgos; el modelo es una política robótica y no un modelo de lenguaje.
- No se documentan número de parámetros ni arquitectura interna, lo que dificulta estimar coste computacional y capacidad.
- Los resultados publicados corresponden a evaluación en simulación (Sim2Real scoring); no hay datos de despliegue en hardware real ni de robustez frente a perturbaciones.
- El error de posición corporal empeora al incluir Ground y Dance (36,27 mm frente a 23,36 mm) y dos de los 228 movimientos no se completan en el conjunto completo.
- El despliegue depende de mantener `policy.onnx` y `policy.yaml` en el mismo directorio con la configuración correcta de observaciones, articulaciones, escalas y ganancias PD.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia externa de uso en producción.
- No se han publicado benchmarks adicionales más allá de la evaluación de MotionDecode.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SuLvXiangXin/Humaniom-WBC-G1-v1.0
- Código de scoring Sim2Real: https://github.com/EGalahad/sim2real/tree/0ea97bb67b5135a1c671bf3ed3ad80fcd32554b7
- Leaderboard oficial de Sim2Real: https://haoyangweng.pages.dev/sim2real/leaderboard/
