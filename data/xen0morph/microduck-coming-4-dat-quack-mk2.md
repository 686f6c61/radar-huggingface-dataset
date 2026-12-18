# xen0morph/microduck-coming-4-dat-quack-mk2

## Resumen

`microduck-coming-4-dat-quack-mk2` es una política de control por aprendizaje por refuerzo (reinforcement learning) publicada por el usuario xen0morph para el robot bípedo de código abierto microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un fichero `policy.onnx` que consume observaciones de 61 dimensiones y produce 14 acciones a 50 Hz, pensado para ser cargado en una ranura de política del demonio `robotctl` y ejecutarse de forma perpetua como marcha (gait).

La contribución concreta de esta versión (mk2) es la incorporación de una penalización exponencial por desplazamiento lateral excesivo durante el entrenamiento, lo que según el autor produce una mejora significativa en la estabilidad de la marcha. El repositorio tiene un tamaño de 0.0 GB y cero descargas, lo que indica un artefacto experimental de bajo perfil dentro del ecosistema microduck.

Su relevancia radica en que ejemplifica el flujo de trabajo de políticas RL portables para robótica de bajo coste: entrenamiento en simulación con mjlab, exportación a ONNX con normalizador de observaciones embebido y despliegue directo en hardware mediante un manifiesto versionado (schema 2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (red neuronal) exportada a ONNX; arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política reactiva de 61-D de observación a 14 acciones) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones embebido, más `manifest.json` (schema 2) |
| Frecuencia de control | 50 Hz |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Modo de ejecucion | perpetuo (política continua hasta ser descargada) |

## Arquitectura y entrenamiento

La política se entrenó con el framework mjlab bajo la tarea `Mjlab-Sprint2m-MicroDuck` (rama `main`, commit `5261d44b5b120f1f00727655a7a5848c4cbb48de`), partiendo del checkpoint 1750 con semilla 1, en una ejecución iniciada el 2026-12-17T23:11:47. El autor no detalla la topología de la red (número de capas, unidades ocultas ni función de activación), por lo que la arquitectura interna debe considerarse no disponible.

La innovación técnica destacada en esta versión es una penalización exponencial en función de la magnitud de la distancia lateral recorrida, añadida a la función de recompensa para desincentivar el desplazamiento sideways excesivo. El artefacto exportado incluye el normalizador de observaciones dentro del propio `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesado adicional.

## Capacidades

- Generación de una marcha continua (gait) para el robot bípedo microduck a 50 Hz.
- Control reactivo a partir de 61 observaciones y emisión de 14 acciones por paso de control.
- Ejecución perpetua: la política permanece activa indefinidamente hasta que se le indique lo contrario.
- Integración con el demonio `robotctl` mediante carga en una ranura de política (`robotctl policy load <slot> ...`).
- Compatibilidad con el manifiesto de políticas microduck schema 2.
- Normalización de observaciones integrada en el grafo ONNX.
- No dispone de generación de texto, visión, tool calling, capacidades multilingües ni razonamiento multi-paso.

## Casos de uso

- Despliegue de marcha en un microduck físico: cargar la política con `sudo robotctl policy load <slot> xen0morph/microduck-coming-4-dat-quack-mk2` y dejar que el robot ejecute la gait de forma continua, gracias a que la política está diseñada para correr de forma perpetua.
- Evaluación de recompensas en simulación: comparar esta política (penalización exponencial lateral) frente a versiones previas del mismo autor para medir el efecto de la penalización sobre la estabilidad de la marcha.
- Investigación en locomoción bípeda de bajo coste: usar el checkpoint 1750 y la configuración de entrenamiento documentada (tarea, commit, semilla) como punto de partida reproducible en mjlab.
- Integración en pipelines de robótica con ONNX Runtime: al ser un grafo ONNX con normalizador embebido, puede ejecutarse en un ordenador de placa reducida o en el propio host del demonio sin dependencias de framework de entrenamiento.
- Pruebas de robustez de controladores: someter la política a perturbaciones laterales para verificar el efecto de la penalización exponencial sobre el desplazamiento sideways.
- Docencia y demostración de RL aplicado a robótica: ejemplo mínimo y autocontenido de política RL entrenada en simulación y desplegada en hardware real mediante un manifiesto versionado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0.0 GB y el modelo es un grafo ONNX de política, por lo que previsiblemente es de muy baja huella, aunque no se documenta.
- GPU recomendadas: no disponible; al ser una política de 61 entradas y 14 salidas a 50 Hz, no requiere GPU dedicada en el despliegue típico.
- Cabe en GPU de consumo: sí previsiblemente (cualquier GPU o incluso CPU), aunque no se aportan cifras verificadas.
- Opciones de despliegue: `robotctl` (demonio de microduck) con `policy.onnx`; cualquier runtime compatible con ONNX (ONNX Runtime) para pruebas fuera del robot.
- Latencia y throughput estimados: no disponibles; el requisito funcional es sostener 50 Hz de control.

## Comparativa con modelos similares

| Modelo | Tipo | Observacion / accion | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-coming-4-dat-quack-mk2 | Política RL ONNX para microduck | 61-D / 14 acciones | 50 Hz | no disponible | Hugging Face (0 descargas) |
| Versiones previas de políticas microduck del mismo autor | Política RL para microduck | no disponible | 50 Hz (según protocolo microduck) | no disponible | Hugging Face |
| Políticas RL para otros robots bípedos de bajo coste | Política RL | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no puede asumirse uso comercial ni redistribución sin consultar al autor.
- Artefacto experimental con 0 descargas y 0 likes; no hay evidencia pública de validación en hardware real más allá de la nota del autor.
- La arquitectura interna de la red y el número de parámetros no están documentados, lo que dificulta auditar el comportamiento o reproducir el entrenamiento.
- El rendimiento depende de la tarea y del simulador de entrenamiento (`Mjlab-Sprint2m-MicroDuck`); no se documenta transferencia sim-a-real ni rangos de robustez.
- La política está diseñada para ejecución perpetua; no se especifican condiciones de parada, recuperación de caídas ni límites de seguridad.
- El autor afirma una "mejora significativa" con la nueva penalización lateral, pero no aporta métricas cuantitativas que la respalden.
- No apta para tareas de lenguaje, visión ni razonamiento; cualquier uso fuera del control del microduck queda fuera de su propósito.

## Enlaces

- Hugging Face: https://huggingface.co/xen0morph/microduck-coming-4-dat-quack-mk2
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Documentación del manifiesto de políticas (referenciada en la model card): `docs/policy-manifest.md` en el repositorio del demonio `robotctl` (URL exacta no disponible)
