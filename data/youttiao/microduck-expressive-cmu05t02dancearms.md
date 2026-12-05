# youttiao/microduck-expressive-cmu05t02dancearms

## Resumen

`microduck-expressive-cmu05t02dancearms` es una política de control robótico episódica entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de bajo coste microduck, desarrollado por Pollen Robotics. El modelo no es un modelo de lenguaje: es una red neuronal exportada a ONNX que mapea observaciones de 61 dimensiones (estado de sensores y articulaciones del robot) a 14 acciones de control a 50 Hz, con el objetivo de ejecutar una secuencia expresiva de baile con movimiento de brazos durante 25,2 segundos y volver a una postura erguida estable al finalizar.

El autor del repositorio es el usuario `youttiao`, que publica esta política bajo el identificador `Mjlab-Expressive-Cmu05T02DanceArms-MicroDuck`, entrenada en el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`) con el framework Mjlab. La política está diseñada para ocupar el slot `ground_pick` del daemon del robot, lo que implica que el periodo de fase configurado en el robot debe coincidir exactamente con el periodo de entrenamiento (36,0 s) para que la secuencia se reproduzca correctamente.

Su relevancia es acotada pero específica: demuestra el flujo completo de entrenamiento, exportación y despliegue de políticas de RL en un robot cuadrúpedo de código abierto, e ilustra los requisitos de sincronización entre el periodo de fase del entorno de entrenamiento y la configuración del daemon en el robot real. No hay información sobre licencia, idiomas ni benchmarks publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (RL) exportada a ONNX; arquitectura interna no detallada en la model card |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de políticas microduck) |
| Dimensiones de observación | 61 |
| Dimensiones de acción | 14 |
| Frecuencia de control | 50 Hz |
| Duración del episodio | 25,2 s |
| Periodo de fase de entrenamiento | 36,0 s |
| Slot del daemon | `ground_pick` |

## Arquitectura y entrenamiento

La política se entrenó con Mjlab (entorno de RL basado en MuJoCo) sobre la tarea `Mjlab-Expressive-Cmu05T02DanceArms-MicroDuck`, en el repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `1ee313cbe`. El run de entrenamiento es `2026-12-05_03-15-12_expressive_cmu05t02dancearms` y se exportó el checkpoint `999`. La model card no detalla la arquitectura interna de la red (número de capas, tamaño de las capas ocultas ni tipo de activación), por lo que ese dato queda como no disponible.

Un aspecto técnico destacable es el uso de una fase periódica de 36,0 s como entrada de condicionamiento temporal: el robot alimenta a la política muestras de fase que avanzan a ese ritmo, y la política fue entrenada exactamente con ese periodo (`command.period_s = 36.000000`). El normalizador de observaciones está embebido dentro de `policy.onnx`, de modo que el robot debe alimentar observaciones en crudo. La política es episódica: dura 25,2 s y devuelve el robot a una postura erguida, pero el periodo de fase del daemon (36,0 s) es más largo que la duración del episodio, lo que introduce un desfase que el autor documenta explícitamente. La exportación se realizó desde un checkout con cambios sin commitear, lo que añade una advertencia de reproducibilidad.

## Capacidades

- Control locomotor y expresivo de un robot cuadrúpedo microduck a 50 Hz con 14 acciones.
- Ejecución de una secuencia de baile con movimiento de brazos de 25,2 s de duración.
- Retorno automático a una postura erguida al final del episodio.
- Condicionamiento por fase temporal a 36,0 s para sincronizar la secuencia con el daemon del robot.
- Normalización de observaciones integrada en el grafo ONNX (acepta observaciones en crudo).
- Integración con el daemon `robotctl` mediante el slot `ground_pick` y el manifiesto schema 2.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Demostración de baile expresivo en el robot microduck: cargar la política en el slot `ground_pick` con `ground_pick_period = 36.0` permite al robot ejecutar la secuencia de brazos durante 25,2 s y volver a la postura erguida, útil para exhibiciones y vídeos de divulgación.
- Validación del pipeline de entrenamiento a despliegue: sirve como referencia para verificar que una política entrenada en Mjlab se exporta a ONNX, se empaqueta con manifiesto schema 2 y se carga correctamente en `robotctl` con `allow_community = true`.
- Prueba de sincronización de fase: permite comprobar en hardware real cómo afecta el valor de `ground_pick_period` (0, negativo o muy grande) al comportamiento del robot, documentado por el autor como fuente de fallos (movimiento que no arranca, bloqueo en postura de alcance o caída).
- Investigación en RL para robótica de bajo coste: base para comparar políticas episódicas expresivas frente a políticas continuas en el mismo robot y slot.
- Docencia y talleres: ejemplo reproducible de cómo una política de RL condicionada por fase se integra en un daemon de robot real con requisitos estrictos de configuración.
- Desarrollo de variantes: punto de partida para reentrenar con otro periodo de fase o duración de episodio y evaluar el efecto del desfase entre periodo del daemon y duración del episodio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,0 GB y la política es una red pequeña exportada a ONNX, por lo que se espera que quepa en cualquier GPU consumer moderna e incluso en CPU.
- GPU recomendadas: no disponible en la model card; por el tamaño del artefacto, cualquier GPU con soporte ONNX Runtime es suficiente.
- ¿Cabe en GPU consumer? Sí, previsiblemente en cualquier GPU consumer; no se especifica modelo concreto.
- Opciones de despliegue: ONNX Runtime en el propio robot microduck a través del daemon `robotctl` (comando `sudo robotctl policy load ground_pick youttiao/microduck-expressive-cmu05t02dancearms`).
- Latencia y throughput estimados: no disponibles; el control se ejecuta a 50 Hz (periodo de 20 ms por tick).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas microduck comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El periodo de fase `ground_pick_period` debe configurarse exactamente a `36.0` en la configuración del robot; no se lee del `manifest.json`. Un valor de `0` hace que la fase salte el retorno a postura erguida en el primer tick; un valor negativo impide que el ground pick termine y bloquea el robot en la postura de alcance; un valor mucho mayor alimenta a la red con muestras de fase no vistas y puede provocar fallo, cojera o caída.
- El episodio dura 25,2 s pero el periodo de fase es de 36,0 s, por lo que existe un desfase entre la duración del movimiento y el ciclo del daemon; el autor lo documenta pero no lo corrige.
- La exportación se realizó desde un checkout con cambios sin commitear, lo que compromete la reproducibilidad exacta del artefacto.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- No hay información sobre sesgos, alucinación ni limitaciones de idioma porque no es un modelo de lenguaje; los riesgos son de seguridad física del robot (caídas, bloqueos articulares) si la configuración es incorrecta.
- Requiere `allow_community = true` en la configuración del daemon para cargar políticas de la comunidad.
- No apta para producción sin validación previa en hardware real y sin revisión de la licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu05t02dancearms
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `1ee313cbe`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (referenciado en la model card, sin URL directa disponible)
