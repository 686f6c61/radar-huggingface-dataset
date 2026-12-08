# youttiao/microduck-expressive-cmu05t05dancehighkick-hd1910

## Resumen

`microduck-expressive-cmu05t05dancehighkick-hd1910` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje, sino un controlador neuronal que mapea observaciones de 61 dimensiones a 14 acciones de actuadores a 50 Hz, empaquetado en formato ONNX para su ejecución directa en el robot. El autor del artefacto es el usuario de Hugging Face `youttiao`, y el entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`).

La política es de tipo episódico: ejecuta una secuencia de 20,52 segundos que devuelve al robot a una pose de pie, pero está diseñada para operar dentro de una fase de 29,314286 segundos dirigida por el demonio del robot. Esta distinción entre la duración de la política y el periodo de fase es crítica para su correcto funcionamiento. El modelo se asigna a la ranura `ground_pick` del robot, lo que implica que sustituye a la política oficial de esa ranura y requiere ajustar el parámetro `ground_pick_period` en la configuración del robot.

Su relevancia es acotada pero concreta: demuestra el ecosistema de políticas comunitarias del microduck, donde modelos entrenados por terceros pueden desplegarse en hardware real mediante el comando `robotctl policy load`. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo es de 0,0 GB (probablemente contiene solo el ONNX y el manifiesto).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para control robótico (política de RL), empaquetada en ONNX; detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 61 dimensiones por tick) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; la normalización de observaciones está integrada en `policy.onnx`) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La arquitectura interna de la red no está detallada en la model card; se trata de una política neuronal de aprendizaje por refuerzo que consume un vector de observación de 61 dimensiones y produce 14 acciones a una frecuencia de control de 50 Hz. La normalización de las observaciones está horneada dentro del propio `policy.onnx`, por lo que el robot debe alimentar observaciones en crudo. El entrenamiento se realizó con el framework `microduck_rl` de Pollen Robotics, en la tarea `Mjlab-Expressive-Cmu05T05DanceHighKick-MicroDuck-HD1910`, correspondiente a la ejecución `2026-12-08_07-09-13_expressive_cmu05t05dancehighkick_hd1910`, checkpoint 999.

El dato técnico más relevante es el periodo de fase de entrenamiento: 29,314286 segundos, idéntico al `command.period_s` del entorno. La política es episódica (20,52 s de movimiento efectivo) pero opera dentro de esa fase más larga, tras la cual devuelve al robot a una pose de pie. No se dispone de información sobre el número de tokens, composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO (no aplicables en este dominio). La innovación destacable es el mecanismo de fase: el demonio del robot suministra muestras de fase al modelo, y un desajuste en el periodo produce fallos de comportamiento (saltos de fase, bloqueo en pose de alcance o caídas).

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck: genera 14 acciones de actuadores a 50 Hz a partir de 61 observaciones.
- Ejecución de una secuencia expresiva de baile con patada alta (`dancehighkick`), de 20,52 s de duración efectiva.
- Retorno autónomo a una pose de pie al finalizar el episodio.
- Operación dentro de una fase de 29,314286 s dirigida por el demonio del robot, con sincronización temporal estricta.
- Integración con el sistema de ranuras del microduck: ocupa la ranura `ground_pick`.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento: es un controlador motor, no un modelo generativo.

## Casos de uso

- Demostración de baile en robótica de entretenimiento: la política ejecuta una coreografía expresiva con patada alta durante 20,52 s, adecuada para exhibiciones, vídeos de divulgación o eventos con el microduck.
- Investigación en aprendizaje por refuerzo aplicado a robótica: sirve como referencia de política episódica entrenada con `microduck_rl`, útil para comparar curvas de entrenamiento, checkpoints y parametrizaciones de fase.
- Prueba del ecosistema de políticas comunitarias: permite validar el flujo `robotctl policy load` con `allow_community = true` y verificar la integración de manifiestos de esquema 2 en el demonio.
- Docencia en control de robots cuadrúpedos: el modelo ilustra la dependencia crítica entre el periodo de fase de entrenamiento y la configuración del robot, un concepto transferible a otras políticas periódicas.
- Sustitución temporal de la política oficial `ground_pick`: con el `ground_pick_period` correcto, el robot puede ejecutar esta secuencia en lugar de la política de fábrica para esa ranura.
- Validación de despliegue ONNX en hardware embebido: al llevar la normalización integrada, es un caso práctico de inferencia ONNX en el robot sin preprocesado externo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 0,0 GB, lo que sugiere un modelo muy pequeño, pero no se confirma el número de parámetros.
- GPU recomendadas: no disponible; el despliegue está pensado para ejecutarse en el propio robot microduck mediante el demonio `robotctl`, no en GPU de servidor.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: `robotctl policy load ground_pick youttiao/microduck-expressive-cmu05t05dancehighkick-hd1910` en el robot, con `allow_community = true` y `ground_pick_period = 29.314286` en la sección `[policy]` de la configuración.
- Latencia y throughput: frecuencia de control de 50 Hz (20 ms por tick); no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto / observacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-expressive-cmu05t05dancehighkick-hd1910 | Política RL episódica (ONNX) | no disponible | 61-D obs, 14 acciones, 50 Hz | no disponible | Hugging Face (0 descargas) |
| Política oficial `ground_pick` del microduck | Política RL de fábrica | no disponible | misma interfaz de 61-D obs y 14 acciones | no disponible | Incluida en el robot de serie |
| Otras políticas comunitarias microduck | Políticas RL (ONNX) | no disponible | misma interfaz | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- El parámetro `ground_pick_period` debe fijarse exactamente en `29.314286`; con `0` la fase salta el retorno y el movimiento no se ejecuta, con un valor negativo el robot queda bloqueado en la pose de alcance, y con un valor mucho mayor la red recibe muestras de fase no vistas, lo que provoca fallos, cojera o caída.
- El periodo del manifiesto no lo lee el demonio: la configuración del robot prevalece, y en un robot de fábrica el valor por defecto es el de la política oficial, no el de esta.
- Es una política episódica de 20,52 s dentro de una fase de 29,314286 s; no está diseñada para operación continua indefinida.
- Licencia no disponible: no se puede confirmar el uso comercial ni la redistribución.
- No hay información sobre sesgos, pero al ser un controlador motor no aplican sesgos lingüísticos; el riesgo principal es de comportamiento físico (caídas) ante desajustes de configuración.
- Requiere `allow_community = true` en la configuración del robot, lo que implica aceptar políticas de terceros no auditadas por el fabricante.
- Repositorio sin descargas ni validación comunitaria: no hay evidencia externa de robustez en hardware real más allá de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu05t05dancehighkick-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `develop`, commit `c75d5a7a3`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio
