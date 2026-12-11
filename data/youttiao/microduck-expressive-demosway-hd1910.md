# youttiao/microduck-expressive-demosway-hd1910

## Resumen

El modelo `youttiao/microduck-expressive-demosway-hd1910` es una política de control robótico episódica entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. No se trata de un modelo de lenguaje ni de un modelo generativo de propósito general: es una red neuronal que mapea observaciones de 61 dimensiones del robot a 14 acciones de control, ejecutada a 50 Hz y exportada en formato ONNX para su despliegue directo sobre el hardware. El modelo fue publicado por el usuario youttiao y se distribuye a través del pipeline `robotics` de Hugging Face.

La política implementa un comportamiento concreto denominado "expressive demosway", que se ejecuta durante 14,96 segundos y devuelve al robot a una postura de pie al finalizar. Está diseñada para ocupar el slot `ground_pick` del sistema de políticas del daemon de microduck, lo que implica que su ejecución está acoplada a la configuración del robot: el período de fase debe ajustarse a 21,371429 segundos para que la secuencia se reproduzca correctamente.

La relevancia de este modelo radica en su carácter de artefacto de investigación reproducible dentro del ecosistema microduck: incluye metadatos completos de entrenamiento (repositorio, commit, run, checkpoint) y sigue el esquema 2 del manifiesto de políticas del daemon. Con apenas 29 descargas y publicado en diciembre de 2026, es un modelo de nicho orientado a la experimentación con aprendizaje por refuerzo en robótica de bajo coste, no a aplicaciones de producción generalistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos exportados a ONNX) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

Especificaciones adicionales del entorno de control:

| Parametro | Valor |
|---|---|
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Duracion del episodio | 14,96 s |
| Periodo de fase de entrenamiento | 21,371429 s |
| Slot de politica | `ground_pick` |
| Checkpoint | 999 |
| Task ID | `Mjlab-Expressive-DemoSway-MicroDuck-HD1910` |

## Arquitectura y entrenamiento

El modelo es una política de aprendizaje por refuerzo entrenada para el robot microduck, un cuadrúpedo de bajo coste de Pollen Robotics. La política recibe un vector de observación de 61 dimensiones y produce 14 acciones de control a 50 Hz, lo que corresponde a un controlador de bajo nivel de las articulaciones del robot. La normalización de las observaciones está integrada dentro del propio archivo `policy.onnx`, de modo que el despliegue acepta observaciones en crudo sin preprocesamiento externo. No se dispone de información sobre el número de capas, el tamaño de las capas ocultas ni el total de parámetros de la red.

El entrenamiento se realizó en el repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `93a150cea`, en la ejecución `2026-12-08_02-52-39_expressive_demosway_hd1910`, con el checkpoint 999. El período de fase de entrenamiento fue de 21,371429 segundos, idéntico al valor de `command.period_s` en el `params/env.yaml` de la ejecución, lo que indica que el robot debe conducir la fase al mismo ritmo con el que se entrenó la política. No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento, el algoritmo de RL empleado (PPO, SAC u otro) ni si se aplicaron técnicas de ajuste fino posteriores.

La innovación técnica destacable es el acoplamiento explícito entre la política y el período de fase del daemon: la política es episódica y sensible a la fase, de forma que un período mal configurado provoca fallos de ejecución (salto de la secuencia, bloqueo en postura de alcance o caída del robot). El manifiesto sigue el esquema 2 documentado en `docs/policy-manifest.md` del repositorio del daemon.

## Capacidades

- Control robótico de bajo nivel: genera 14 acciones articulares a 50 Hz a partir de 61 observaciones del robot.
- Ejecución de una secuencia episódica de "expressive demosway" de 14,96 segundos que finaliza devolviendo al robot a una postura de pie.
- Integración con el daemon de microduck mediante el slot `ground_pick` y el manifiesto de políticas en esquema 2.
- Normalización de observaciones integrada en el modelo ONNX, lo que simplifica el despliegue.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni capacidades multilingües.
- No dispone de soporte de tool calling, function calling ni razonamiento multi-paso en el sentido de los modelos de lenguaje.
- No dispone de modo de pensamiento ni etiquetas think.

## Casos de uso

- Demostración de locomoción expresiva en el robot microduck: la política reproduce una secuencia de movimiento de 14,96 segundos que puede emplearse en demostraciones públicas o vídeos de presentación del robot, aprovechando que devuelve al robot a una postura estable al finalizar.
- Prueba de integración del pipeline de políticas del daemon: sirve para validar la carga de políticas comunitarias mediante `sudo robotctl policy load ground_pick` y para verificar la configuración de `allow_community` y `ground_pick_period` en el robot.
- Investigación en aprendizaje por refuerzo para robótica de bajo coste: el modelo incluye metadatos completos de entrenamiento (repositorio, commit, run, checkpoint) que permiten reproducir o auditar el proceso en `pollen-robotics/microduck_rl`.
- Referencia para el desarrollo de nuevas políticas episódicas: el acoplamiento explícito entre período de fase y política sirve como ejemplo de diseño para quienes entrenen políticas destinadas al slot `ground_pick`.
- Docencia y talleres de robótica: el modelo puede utilizarse en entornos educativos para ilustrar el despliegue de políticas de RL en hardware real mediante ONNX y el daemon de microduck.
- Validación de robustez frente a configuración de fase: permite experimentar con los modos de fallo documentados (período cero, negativo o excesivamente grande) para entender la sensibilidad de las políticas episódicas al reloj del sistema.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB, lo que sugiere un modelo de tamaño muy reducido, pero no se especifica el número de parámetros ni el tamaño exacto del archivo ONNX.
- GPU recomendadas: no disponible. Por el tamaño del repositorio y la naturaleza del modelo (control a 50 Hz en un robot de bajo coste), es probable que la inferencia se ejecute en la CPU del propio robot, pero este dato no está confirmado en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el despliegue previsto es mediante el daemon de microduck con `sudo robotctl policy load ground_pick youttiao/microduck-expressive-demosway-hd1910`, usando el archivo `policy.onnx` y el `manifest.json` en esquema 2. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la política opera a 50 Hz por requisito del entorno de control, pero no se publican mediciones de latencia de inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otros modelos de política para el robot microduck ni alternativas comparables de la misma categoría (políticas de RL episódicas para cuadrúpedos de bajo coste) con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Sensibilidad crítica al período de fase: `ground_pick_period` debe configurarse exactamente a 21,371429. Un valor de 0 hace que la fase salte el retorno y el movimiento nunca se ejecute; un valor negativo impide que la secuencia termine y deja al robot bloqueado en la postura de alcance, rechazando otros movimientos; un valor mucho mayor alimenta a la red con muestras de fase no vistas durante el entrenamiento, lo que puede provocar fallos, cojera o caída.
- El período del manifiesto no es leído por el daemon: el valor correcto debe tomarse de la configuración del robot, no de `manifest.json`.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier despliegue productivo.
- Idiomas no disponibles: el modelo no procesa lenguaje, por lo que las limitaciones multilingües no aplican, pero tampoco ofrece capacidades de interacción verbal.
- Riesgo de alucinación: no aplica en el sentido de los modelos de lenguaje, pero existe riesgo de comportamiento errático del robot si las observaciones o la fase no coinciden con las condiciones de entrenamiento.
- Sesgos conocidos: no disponibles; no se documentan sesgos de comportamiento ni restricciones de seguridad más allá de los modos de fallo de la fase.
- Modelo de nicho con muy baja adopción (29 descargas, 0 likes) y publicado recientemente (diciembre de 2026): la validación comunitaria es mínima.
- Dependencia del ecosistema microduck: el modelo solo es utilizable con el robot microduck y su daemon, y requiere habilitar `allow_community = true` en la configuración.
- No se especifican los parámetros de la red ni el tamaño del archivo ONNX, lo que dificulta estimar requisitos de cómputo con precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-demosway-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon de microduck
