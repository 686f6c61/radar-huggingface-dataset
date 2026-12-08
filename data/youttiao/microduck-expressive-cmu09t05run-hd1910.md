# youttiao/microduck-expressive-cmu09t05run-hd1910

## Resumen

`microduck-expressive-cmu09t05run-hd1910` es una política de control por refuerzo episódica para el robot cuadrúpedo de bajo coste microduck de Pollen Robotics. El modelo no es un modelo de lenguaje: es una red neuronal exportada a ONNX que traduce una observación de 61 dimensiones en 14 acciones de control a 50 Hz, diseñada para ejecutar una maniobra concreta de tipo `ground_pick` (agacharse y recoger del suelo) con una duración de 3,18 s y retorno a una postura de pie estable.

Lo publica el usuario `youttiao` bajo la librería `microduck` y el pipeline `robotics`, con el identificador de tarea `Mjlab-Expressive-Cmu09T05Run-MicroDuck-HD1910` y entrenado en el repositorio `pollen-robotics/microduck_rl` (rama `develop`, commit `93a150cea`). Se trata de un artefacto de investigación muy específico: un checkpoint (`999`) de un único run de entrenamiento, sin datos de benchmarks ni métricas de éxito publicadas.

Su relevancia es acotada pero clara para quien trabaja con el ecosistema microduck: demuestra el flujo completo de entrenamiento en mjlab, exportación a ONNX con normalizador integrado y despliegue en el daemon del robot mediante `robotctl`. La ficha siguiente documenta sus especificaciones, requisitos y limitaciones a partir de la información disponible en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (detalles internos no disponibles), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política episódica; fase de 4,542857 s) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX con normalizador integrado) |
| Idiomas soportados | no aplica (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas microduck) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Duracion de la maniobra | 3,18 s (episódica, retorna a postura de pie) |
| Periodo de fase de entrenamiento | 4,542857 s |

## Arquitectura y entrenamiento

La información disponible no detalla la topología interna de la red (número de capas, anchura, tipo de activaciones). Lo que sí se documenta es el pipeline: la política se entrenó en mjlab con el identificador de tarea `Mjlab-Expressive-Cmu09T05Run-MicroDuck-HD1910`, dentro del repositorio `pollen-robotics/microduck_rl`, rama `develop`, commit `93a150cea`, en el run `2026-12-08_16-10-20_expressive_cmu09t05run_hd1910` y checkpoint `999`. El entrenamiento es de refuerzo (tag `reinforcement-learning`) sobre una tarea episódica con señal de fase.

Un detalle técnico relevante es el uso de una fase de periodo fijo (4,542857 s) que el robot debe reproducir exactamente: la política fue entrenada con `command.period_s = 4.542857` y espera muestras de fase dentro de ese rango. El normalizador de observaciones está embebido en `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo. La maniobra dura 3,18 s y termina devolviendo al robot a una postura de pie, lo que permite encadenar otras políticas después. No se documentan detalles sobre composición del dataset, recompensas, dominio de aleatorización ni técnicas de RLHF/DPO (no aplicables aquí).

## Capacidades

- Control locomotor episódico del microduck: ejecuta una maniobra `ground_pick` (agacharse, alcanzar el suelo y volver a postura de pie) en 3,18 s.
- Observación de 61 dimensiones y salida de 14 acciones a 50 Hz, compatible con el daemon del robot.
- Normalización de observaciones integrada en el ONNX: acepta observaciones en crudo sin preprocesado externo.
- Sincronización por fase: la política consume una señal de fase que el robot genera a 4,542857 s por ciclo.
- Retorno a postura de pie al final del episodio, lo que facilita el encadenamiento con otras políticas del robot.
- No soporta tool calling, function calling, agentes multi-paso, capacidades multilingües, visión, audio ni modo de razonamiento: es una política de control, no un modelo generativo.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica de bajo coste: sirve como referencia reproducible de un run completo (mjlab → ONNX → daemon) para comparar hiperparámetros, recompensas o periodos de fase en el microduck.
- Demostración de recogida de objetos del suelo en un cuadrúpedo de bajo coste: la política ejecuta la maniobra `ground_pick` completa y vuelve a postura de pie, útil para vídeos de demo o validación de hardware.
- Pruebas de integración del daemon `robotctl`: permite validar el flujo `sudo robotctl policy load ground_pick <repo>` y la configuración de `ground_pick_period` en un robot real o simulado.
- Benchmark interno de robustez de políticas episódicas: al tener un periodo de fase fijo y una duración conocida, se puede medir la sensibilidad a errores de configuración (periodo 0, negativo o demasiado grande) y documentar los modos de fallo.
- Base para fine-tuning o destilación: al estar entrenada en `microduck_rl` (rama `develop`), el checkpoint puede reutilizarse como inicialización para nuevas tareas de manipulación o locomoción.
- Docencia en robótica con RL: ejemplo compacto (61 observaciones, 14 acciones, 50 Hz) para explicar el ciclo observación-fase-acción y el despliegue en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repo (0,0 GB) y la naturaleza de la política (61→14, 50 Hz), la huella es mínima y probablemente quepa en CPU.
- GPU recomendadas: no disponibles; para 50 Hz de control, una CPU moderna o una GPU integrada deberían bastar, pero no hay datos publicados.
- ¿Cabe en GPU de consumo? Sí, con altísima probabilidad, dado el tamaño del artefacto; no se especifica modelo concreto.
- Opciones de despliegue: ONNX Runtime (formato nativo `policy.onnx`) y el daemon `robotctl` del microduck (`robotctl policy load ground_pick ...`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles; la política está pensada para ejecutarse a 50 Hz (20 ms por tick), pero no se publican mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas microduck comparables ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- `ground_pick_period` debe configurarse exactamente a `4.542857` en la configuración del robot; el daemon no lo lee de `manifest.json`. Un valor `0` hace que la fase salte el retorno y la maniobra no se ejecute; un valor negativo impide que la fase llegue al retorno y el robot queda bloqueado en la postura de alcance; un valor mucho mayor alimenta a la red con fases no vistas y puede provocar fallo, cojera o caída.
- Política episódica y específica: no es un modelo general; solo ejecuta la maniobra `ground_pick` para la que fue entrenada.
- Sin datos de licencia publicados: no se puede confirmar el uso comercial; hay que contactar con el autor antes de integrarlo en producto.
- Sin métricas de éxito, robustez ni evaluación en simulación o hardware real publicadas; el checkpoint `999` de un único run no garantiza generalización.
- Sin información sobre sesgos, alucinación o limitaciones de idioma: no aplican en el sentido habitual, pero sí la ausencia de evaluación de seguridad física (caídas, colisiones) en el robot.
- Dependencia del ecosistema microduck: requiere el daemon, la configuración `allow_community = true` y la versión de `robotctl` compatible con el esquema 2 del manifiesto.
- Repositorio de 0,0 GB y sin descargas ni likes en el momento de la consulta: trazabilidad y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/youttiao/microduck-expressive-cmu09t05run-hd1910
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento (referenciado en la model card): `pollen-robotics/microduck_rl`, rama `develop`, commit `93a150cea`
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
