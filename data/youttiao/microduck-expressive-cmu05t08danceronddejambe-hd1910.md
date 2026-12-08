# youttiao/microduck-expressive-cmu05t08danceronddejambe-hd1910

## Resumen

`microduck-expressive-cmu05t08danceronddejambe-hd1910` es una política de aprendizaje por refuerzo episódica entrenada para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. El modelo ejecuta una coreografía concreta de danza (rond de jambe, a partir de la captura CMU 05T08) durante 16,16 segundos y devuelve el robot a una pose de reposo al finalizar. No es un modelo de lenguaje: es una red neuronal de control motor exportada a ONNX que se carga en el daemon del robot.

La política opera a 50 Hz, consume observaciones de 61 dimensiones y produce 14 acciones de control articular. El autor la publica como un "slot" de tipo `ground_pick` dentro del ecosistema microduck, lo que implica que el robot la invoca a través de su sistema de políticas comunitarias y no como un comportamiento autónomo general.

Su relevancia es acotada pero ilustrativa: demuestra el flujo completo de entrenamiento con `microduck_rl` (basado en mjlab), exportación a ONNX con normalizador embebido y despliegue en hardware real mediante `robotctl`. Es un artefacto de investigación en robótica con refuerzo, no un modelo de propósito general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (reinforcement learning), exportada a ONNX; topología interna no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por tick |
| Tipos de cuantización | no disponible (pesos ONNX; se desconoce si hay variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 de microduck) |
| Frecuencia de control | 50 Hz |
| Dimensiones de observación | 61 |
| Dimensiones de acción | 14 |
| Duración del episodio | 16,16 s (política) sobre un periodo de fase de 23,085714 s |
| Slot de despliegue | `ground_pick` |

## Arquitectura y entrenamiento

La política se entrenó con el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`) usando mjlab como entorno de simulación y aprendizaje por refuerzo. El run concreto es `2026-12-09_00-00-54_expressive_cmu05t08danceronddejambe_hd1910`, con checkpoint `999`. La tarea se identifica como `Mjlab-Expressive-Cmu05T08DanceRondDeJambe-MicroDuck-HD1910`, lo que sugiere una referencia de movimiento capturado (CMU mocap, clip 05T08) retargeteada al microduck y usada como objetivo de imitación.

El periodo de fase de entrenamiento fue de 23,085714 s, leído de `params/env.yaml` del run, y coincide con `command.period_s`. Esto es crítico: la política espera que el robot avance la fase a esa tasa exacta. El normalizador de observaciones está embebido en `policy.onnx`, por lo que se alimentan observaciones en crudo sin preprocesado externo. La topología exacta de la red (capas, activaciones, número de parámetros) no se detalla en la información disponible.

## Capacidades

- Control motor cuadrúpedo a 50 Hz con 14 acciones articulares y observaciones de 61 dimensiones.
- Ejecución episódica de una coreografía de danza concreta (rond de jambe) de 16,16 s de duración.
- Retorno automático a pose de reposo al final del episodio.
- Integración con el daemon microduck mediante `robotctl policy load` en el slot `ground_pick`.
- Normalización de observaciones interna, lo que simplifica la integración en el robot.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Demostración de danza en el robot microduck: cargar la política en el slot `ground_pick` con `ground_pick_period = 23.085714` y ejecutar la rutina como exhibición en eventos o vídeos de divulgación robótica.
- Validación de la pipeline de entrenamiento `microduck_rl`: servir como referencia reproducible de un run completo (entrenamiento, exportación ONNX, despliegue) para quienes quieran entrenar sus propias políticas.
- Prueba de integración del daemon `robotctl`: verificar que la configuración de `allow_community`, el slot `ground_pick` y el periodo de fase funcionan correctamente en un robot de stock.
- Investigación en imitación de movimiento: usar la política como baseline para comparar técnicas de retargeting de mocap (CMU) a morfología cuadrúpeda.
- Docencia en robótica con refuerzo: ejemplo tangible de cómo una política episódica con fase explícita se despliega en hardware real y qué falla si el periodo no coincide.
- Benchmarking de sim-to-real: medir la fidelidad de la transferencia de una política entrenada en mjlab al microduck físico, comparando la ejecución real con la simulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de recompensa, éxito de imitación, error de tracking articular ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,0 GB y la red es presumiblemente muy pequeña (política de control, no un LLM), por lo que la inferencia en CPU es viable.
- GPU recomendadas: no disponible; no se especifica requisito de GPU. Para entrenamiento se usó mjlab, pero no se detalla el hardware.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño reducido del artefacto, aunque no se confirma en la información disponible.
- Opciones de despliegue: ONNX Runtime a través del daemon microduck (`robotctl policy load`); también podría ejecutarse con cualquier runtime ONNX estándar.
- Latencia y throughput estimados: no disponibles; el control opera a 50 Hz (20 ms por tick), lo que fija un límite superior de latencia por inferencia.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada otras políticas microduck comparables ni modelos de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El periodo `ground_pick_period` debe fijarse exactamente en `23.085714`. Un valor de `0` hace que la fase salte el hand-back en el primer tick y el movimiento nunca se ejecuta; un valor negativo impide que la fase alcance el hand-back y el robot queda bloqueado en la pose de alcance; un valor mucho mayor alimenta a la red con muestras de fase fuera de distribución y puede provocar fallo, cojera o caída.
- El periodo no se lee de `manifest.json`: el daemon lo toma de la configuración del robot, y en un robot de stock por defecto usa la tasa del `ground_pick` oficial, no la de esta política.
- Requiere `allow_community = true` en la configuración del robot para cargar políticas comunitarias.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- Es una política episódica específica de una tarea; no generaliza a otras habilidades ni responde a comandos arbitrarios.
- Riesgo de sim-to-real gap: el comportamiento en hardware físico puede diferir del simulado, especialmente si el robot no está calibrado o el periodo no es exacto.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-08), por lo que no hay validación comunitaria ni reportes de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu05t08danceronddejambe-hd1910
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento microduck_rl: `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.
