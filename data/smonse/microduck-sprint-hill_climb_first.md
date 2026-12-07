# SmonSE/microduck-sprint-hill_climb_first

## Resumen

microduck-sprint-hill_climb_first es una política de control motriz entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje ni un transformer generativo: es una política neuronal exportada a ONNX que traduce observaciones de 61 dimensiones en 14 acciones de control a 50 Hz, pensada para ejecutarse en el propio robot en tiempo real. La tarea concreta para la que fue entrenada es `Mjlab-HillClimb1m5-MicroDuck`, un escenario de locomoción en el que el robot debe ascender por una pendiente o subida de 1,5 metros de desnivel.

El autor del checkpoint publicado en Hugging Face es el usuario SmonSE, que lo ha subido como resultado de un entrenamiento reproducible sobre el repositorio oficial de retos de microduck. La política es de tipo «perpetuo»: una vez cargada en una ranura de política del daemon del robot, se ejecuta de forma continua hasta que se le indique lo contrario, comportándose como una marcha o gait predefinida.

Su relevancia es acotada pero clara dentro del ecosistema de robótica open source: demuestra el flujo completo de entrenamiento con mjlab (simulación basada en MuJoCo), exportación a ONNX con normalizador de observaciones embebido y despliegue en hardware real mediante el comando `robotctl policy load`. No hay información pública sobre arquitectura de red, número de parámetros ni licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (política neuronal de RL exportada a ONNX; arquitectura interna no especificada) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (política de control reactiva; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | No disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de control robótico, sin entrada o salida de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas de microduck |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Tamano del repositorio | 0,0 GB (checkpoint de politica de muy bajo peso) |

## Arquitectura y entrenamiento

La política se entrenó con mjlab, el framework de entrenamiento de aprendizaje por refuerzo basado en MuJoCo, sobre la tarea `Mjlab-HillClimb1m5-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`. El entrenamiento se ejecutó con 1024 entornos simulados en paralelo, un máximo de 500 iteraciones del agente, semilla 1 y registro en TensorBoard bajo el nombre de ejecución `first`. El checkpoint exportado corresponde al paso 499, es decir, prácticamente al final del presupuesto de iteraciones configurado. La base de software fue `mjlab-microduck 0.1.0` en el commit `1efd853be`, y el checkpoint se exportó desde un checkout con cambios sin confirmar.

El detalle técnico más relevante es que el normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo sin preprocesar. El modelo se acompaña de un `manifest.json` conforme al esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon. El autor advierte explícitamente de que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no idéntica. No se documenta la arquitectura de red (capas, activaciones, tamaño), ni el número de tokens o muestras de entrenamiento, ni si se aplicaron técnicas de regularización o curriculum.

## Capacidades

- Locomoción cuadrúpeda continua: genera 14 acciones de control a 50 Hz para el robot microduck a partir de 61 observaciones por paso.
- Marcha perpetua: la política se ejecuta de forma indefinida hasta que el daemon la descarga o la sustituye.
- Ascenso de pendientes: entrenada específicamente para la tarea de subida de 1,5 metros (`HillClimb1m5`).
- Despliegue en hardware real: se carga en una ranura de política mediante `robotctl policy load <slot> SmonSE/microduck-sprint-hill_climb_first`.
- Inferencia autocontenida: el normalizador de observaciones va incluido en el ONNX, lo que simplifica la integración con el daemon.
- Sin capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso: es exclusivamente una política de control motor.

## Casos de uso

- Demostración de ascenso de pendientes en microduck: cargar la política en una ranura del daemon y ejecutar el robot sobre una rampa de hasta 1,5 metros de desnivel para validar el comportamiento entrenado en simulación.
- Benchmark de referencia para nuevos entrenamientos: usar este checkpoint como línea base al comparar políticas propias entrenadas con la misma tarea `Mjlab-HillClimb1m5-MicroDuck` y el mismo presupuesto de iteraciones.
- Prueba de integración del pipeline mjlab a robot: sirve para verificar de extremo a extremo el flujo entrenamiento en simulación, exportación a ONNX con normalizador embebido, publicación en Hugging Face y carga con `robotctl`.
- Reproducción de experimentos de RL: el comando documentado con `uv sync`, commit `5cee942d8`, 1024 entornos y semilla 1 permite regenerar políticas comparables y estudiar la varianza entre ejecuciones.
- Validación de robustez del hardware: al ser una marcha perpetua, permite someter al robot a sesiones largas de locomoción continua para observar deriva, calentamiento de actuadores o degradación del comportamiento.
- Material docente en robótica con RL: ejemplo compacto y de bajo peso (repositorio de 0,0 GB) para ilustrar el ciclo completo de una política de locomoción entrenada en MuJoCo y desplegada en un cuadrúpedo de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa, tasas de éxito en la tarea, ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, por lo que se trata de un modelo de muy pequeño tamaño que previsiblemente cabe en cualquier dispositivo con unos pocos megabytes de memoria.
- GPU recomendadas: no disponibles. Al ejecutarse como política ONNX a 50 Hz sobre 61 observaciones, es plausible su ejecución en CPU del propio robot o en hardware embebido, pero el autor no lo documenta.
- GPU de consumo: no se especifica compatibilidad con RTX 4090 u otras; el cuello de botella no parece ser de cómputo sino de integración con el daemon del robot.
- Opciones de despliegue: el método documentado es `robotctl policy load` sobre el daemon de microduck; al ser ONNX, podría ejecutarse con ONNX Runtime, pero no se documentan otras vías.
- Latencia y throughput: no disponibles. El único dato es la frecuencia de control de 50 Hz (periodo de 20 ms por paso).

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-sprint-hill_climb_first | Política RL ONNX | Locomoción y ascenso de pendientes en microduck | No disponible | No aplica | No disponible | Hugging Face (58 descargas) |
| Otras políticas de microduck en Hugging Face | Políticas RL ONNX | Distintas tareas de locomoción | No disponible | No aplica | No disponible | No verificado en la información proporcionada |
| Políticas de cuadrúpedos tipo ANYmal (papers académicos) | Políticas RL | Locomoción robusta | No disponible | No aplica | Generalmente no abiertas | No disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- Licencia no especificada: no consta licencia en la model card ni en los metadatos, lo que impide confirmar si el uso comercial está permitido. Debe contactarse con el autor antes de cualquier uso en producción.
- Especialización estrecha: la política está entrenada para una única tarea (`HillClimb1m5`) y un único robot (microduck); no se espera que generalice a otras morfologías, terrenos o velocidades.
- Sin reproducibilidad bit a bit: el propio autor advierte de que reentrenar con la misma semilla produce pesos distintos, lo que complica la auditoría y la depuración de comportamientos.
- Checkpoint exportado desde un checkout con cambios sin confirmar: el estado exacto del código en el momento de la exportación no está garantizado por el commit documentado, lo que añade incertidumbre a la reproducción.
- Sin métricas publicadas: no hay datos de tasa de éxito, recompensa media ni robustez ante perturbaciones, por lo que el rendimiento real en hardware no está cuantificado.
- Dependencia del daemon y del manifiesto: el despliegue requiere el esquema 2 del manifiesto de políticas de microduck y la herramienta `robotctl`; cambios de versión en el daemon pueden romper la compatibilidad.
- Riesgo de comportamiento inseguro en hardware real: al ser una marcha perpetua sin mecanismos de parada documentados en la ficha, debe supervisarse la ejecución física del robot.
- Sin soporte de lenguaje ni de tareas cognitivas: no debe evaluarse con criterios de modelos generativos (MMLU, HumanEval, GSM8K) porque no aplica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SmonSE/microduck-sprint-hill_climb_first
- Repositorio de microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Commit de entrenamiento: `5cee942d8` en el repositorio anterior
- Base de software: `mjlab-microduck 0.1.0` en el commit `1efd853be`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
