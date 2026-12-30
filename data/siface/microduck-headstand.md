# SiFace/microduck-headstand

## Resumen

SiFace/microduck-headstand es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot bípedo de bajo coste Microduck de Pollen Robotics. La política permite que el robot, partiendo de posición de pie, se vuelque, haga el pino apoyándose sobre la cabeza con las patas en el aire y consiga volver a levantarse. Se distribuye como un único archivo ONNX (`policy.onnx`) que combina la habilidad de headstand con la política de levantado de Pollen Robotics (`velstand.onnx`), sin necesidad de seleccionar configuración.

El desarrollo corre a cargo del usuario SiFace, construido sobre la librería `microduck-lab` de Jonathan Hawkins, y utiliza un esquema de 61 observaciones y 14 acciones a 50 Hz con normalización integrada. Es relevante para la comunidad de robótica open source porque demuestra cómo habilidades complejas de equilibrio y manipulación postural se pueden entrenar en simulación y encapsular en un solo archivo ONNX, aunque el propio autor advierte de que solo se ha validado en simulación y nunca en un Microduck real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de red neuronal para control robótico (RL), sin arquitectura de tipo transformer ni LLM |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (entrada de 61 observaciones, salida de 14 acciones a 50 Hz) |
| Tipos de cuantización | No disponible (distribución en ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 (vídeo bajo CC BY-NC-SA 4.0 por uso de modelos 3D de Pollen Robotics) |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política recibe 61 observaciones y emite 14 acciones a una frecuencia de 50 Hz, con el normalizador de observaciones embebido dentro de `policy.onnx`. Fue entrenada con aprendizaje por refuerzo en macOS usando `microduck-lab` de Jonathan Hawkins, partiendo de una lección de headstand existente, y practicando de forma simultánea sobre el cuerpo de producción del Microduck y sobre el del simulador online de Pollen Robotics. El entrenamiento incorpora los motores de engranajes metálicos del robot real, una mezcla de suelos con distintos rozamientos y blanduras, un aterrizaje más suave y el suavizado de movimiento propio del robot.

La temporización de la habilidad (cuánto mantener el pino antes de levantarse) se resuelve mediante un contador de pasos codificado en los últimos dígitos de dos salidas de la cabeza (menos de 0,03 rad), de modo que la red no necesita memoria ni entradas adicionales. La fase de incorporación proviene de la política `velstand.onnx` de Pollen Robotics, embebida sin modificaciones en el mismo archivo.

## Capacidades

- Habilidad de headstand: vuelco desde posición de pie, equilibrio sobre la cabeza con las patas en el aire y vuelta a la posición de pie.
- Control en lazo cerrado a 50 Hz con 61 observaciones y 14 acciones.
- Temporización autónoma mediante contador de pasos codificado en salidas de cabeza.
- Integración directa con el robot real a través de `robotctl` y con el simulador online de Pollen Robotics.
- Compatibilidad con ambos cuerpos (Microduck real y simulador antiguo) en un único archivo sin parámetros de selección.
- No dispone de tool calling, razonamiento multilingüe ni capacidades de lenguaje.

## Casos de uso

- Demostración de aprendizaje por refuerzo en robots bípedos de bajo coste: la política sirve para mostrar cómo un modelo RL entrenado en simulación ejecuta una secuencia compleja (vuelco, equilibrio, recuperación) en un robot educativo tipo Microduck, útil para docencia e investigación en robótica blanda.
- Investigación en transferencia sim-to-real: como el autor documenta las diferencias entre su entrenamiento y el simulador de Pollen, la política es un caso de estudio real sobre el impacto de motores, suelos y suavizado de movimiento en el rendimiento transferido.
- Pruebas de ingeniería de conjuntos de habilidades (skill composition): integrar una habilidad nueva (`headstand`) junto a una existente (`velstand`) en un único archivo ONNX permite experimentar con la combinación de políticas de RL en el mismo robot.
- Benchmarking de condiciones de suelo: la tabla de resultados por tipo de suelo (normal, goma, baldosa, moqueta, pendientes, mojado) puede usarse en laboratorio para validar la robustez de políticas RL ante variaciones de fricción y rigidez.
- Prototipado en el simulador online de Pollen Robotics: permite probar la habilidad antes de tener hardware real, ejecutando la política en el entorno web con la tecla R y observando el equilibrio autolimitado a unos 2 segundos.
- Evaluación de riesgos de seguridad en robótica blanda: el autor documenta la fuerza de impacto (caída equivalente a 2–9 cm en suelo normal, hasta ~50 cm en moqueta gruesa) y el esfuerzo en los servos (0,12 Nm en equilibrio, 0,8–1,1 Nm en los servos de pitch, yaw y roll de la cabeza durante la incorporación), lo que permite diseñar protocolos de seguridad antes de desplegar.

## Benchmarks y rendimiento

Resultados en el Microduck de producción simulado (100 intentos por suelo, con la ganancia y el suavizado del robot):

| Suelo | Equilibrio ≥ 3 s | De pie al final |
|---|---|---|
| Normal | 100 | 100 |
| Goma | 99 | 100 |
| Baldosa | 97 | 99 |
| Moqueta | 97 | 100 |
| Pendiente 3° | 94 | 99 |
| Mojado | 79 | 87 |
| Pendiente 6° | 63 | 96 |
| Moqueta gruesa y blanda | 36 | 96 |

Resultados en el simulador online de Pollen Robotics:

| Entorno | Intentos | Se levanta | Equilibrio ≥ 2 s |
|---|---|---|---|
| Copia offline de su física | 320 | 319 | 288 |
| Página del simulador | 30 | 30 | 23 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) por tratarse de un modelo de robótica.

## Requisitos de hardware

- No requiere GPU: el modelo es un archivo ONNX de política de RL, ejecutable en el robot Microduck o en un simulador en CPU.
- En el robot real, el requisito es un Microduck de Pollen Robotics con firmware compatible con `robotctl` y el comando `robotctl policy add`.
- En simulación, permite ejecutarse en macOS con `microduck-lab` y en el simulador online de Pollen Robotics desde el navegador.
- No hay datos publicados de latencia o throughput; la frecuencia de control documentada es de 50 Hz.
- No se recomienda su ejecución en robots reales sin revisión previa de seguridad (ver limitaciones).

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Librería | Licencia | Notas |
|---|---|---|---|---|---|
| SiFace/microduck-headstand | Política RL para headstand + incorporación | ONNX | microduck | Apache-2.0 | Combina headstand nuevo con `velstand.onnx` de Pollen |
| pollen-robotics/microduck-policies | Políticas base de Microduck | No disponible en la información | No disponible | No disponible | Modelo base del que deriva (relación merge) |
| microduck-lab (Jonathan Hawkins) | Entorno/lecciones de entrenamiento | No aplica (repo) | No disponible | No disponible | Origen del entrenamiento del headstand |

No se dispone de información sobre otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: el autor declara que no lo ha probado en un Microduck real.
- Riesgo de daño físico: la cabeza (con la cámara dentro) impacta contra el suelo en cada intento y el cuerpo rueda sobre el suelo; el impacto equivalente documentado es de 2 cm típico y hasta 9 cm (y ~50 cm en moqueta gruesa). Puede dañar el robot.
- Esfuerzo mecánico: los servos de pitch, yaw y roll de la cabeza alcanzan 0,8–1,1 Nm (en o cerca de su límite) durante el vuelco y la incorporación.
- No se ha comprobado si la carcasa de la cabeza, la cámara, los engranajes o los cables soportan este uso.
- La protección anti-caída del robot se desactiva mientras se ejecuta la habilidad.
- Rendimiento reducido en mojado (79 % de equilibrio ≥ 3 s), pendientes de 6° (63 %) y moqueta gruesa y blanda (36 %).
- No se simulan el calentamiento de servos, la caída de tensión de la batería con el tiempo, la holgura de engranajes ni el desgaste.
- Uso recomendado solo en superficies planas, firmes y ligeramente acolchadas, con espacio libre y preparación para atrapar al robot.
- El vídeo se distribuye bajo CC BY-NC-SA 4.0 (no comercial) por incluir modelos 3D de Pollen Robotics, aunque el archivo ONNX es Apache-2.0.

## Enlaces

- Hugging Face: https://huggingface.co/SiFace/microduck-headstand
- Vídeo de demostración: https://huggingface.co/SiFace/microduck-headstand/resolve/main/replay.mp4
- Repositorio Microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Políticas base de Pollen Robotics: https://huggingface.co/pollen-robotics/microduck-policies
- Simulador online de Pollen Robotics: https://pollen-robotics-microduck-simulator.hf.space/?move=SiFace/microduck-headstand
- Repositorio microduck-lab (Jonathan Hawkins): https://github.com/jonathanhawkins/microduck-lab
- Licencia CC BY-NC-SA 4.0 (vídeo): https://creativecommons.org/licenses/by-nc-sa/4.0/
