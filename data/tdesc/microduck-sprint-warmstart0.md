# tdesc/microduck-sprint-warmstart0

## Resumen

microduck-sprint-warmstart0 es una política de control motriz (locomoción) entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador neuronal que recibe observaciones de 61 dimensiones (estado de articulaciones, sensores inerciales y demás señales proprioceptivas) y emite 14 acciones de control a 50 Hz, pensado para ejecutarse de forma continua en el propio robot ("perpetual policy"). El autor lo publica bajo el identificador tdesc y lo integra en el ecosistema de políticas del daemon de microduck mediante un manifiesto y un fichero ONNX con la normalización de observaciones incorporada.

El modelo se entrenó con el framework mjlab (versión 0.1.0) sobre la tarea Mjlab-Sprint2m-MicroDuck, un escenario de sprint de 2 metros, usando PPO con 512 entornos paralelos y 750 iteraciones máximas, con semilla 1 y arranque en caliente (warm start) desde una política caminante de referencia. Según la model card, ha completado 5 de 5 semillas en el arena oficial con un mejor tiempo de 4,982 s a 0,55 m/s, lo que sitúa la velocidad media en torno a 0,40 m/s en ese recorrido.

Su relevancia es acotada pero específica: es un ejemplo reproducible de pipeline de RL para robótica de bajo coste, con instrucciones exactas de reproducción (commit, lockfile, comando), licencia no declarada y un tamaño de repositorio prácticamente nulo (0,0 GB), lo que sugiere un artefacto compacto tipo ONNX más manifiesto. No debe confundirse con un modelo fundacional: es una política especializada de una sola tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (entrenada con PPO sobre mjlab); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; observación de 61 dimensiones por paso, control a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de control motor, sin entrada/salida de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (schema 2 del manifiesto de políticas de microduck) |

## Arquitectura y entrenamiento

La política sigue el paradigma estándar de RL para locomoción: un agente PPO que mapea observaciones proprioceptivas de 61 dimensiones a 14 acciones articulares a 50 Hz, entrenado en simulación con mjlab (basado en MuJoCo) y transferido al robot real. La model card no detalla el número de capas ni el ancho de la red; solo indica que la normalización de observaciones está embebida en `policy.onnx`, de modo que el consumidor debe alimentar observaciones en crudo. El entrenamiento usó 512 entornos paralelos, un máximo de 750 iteraciones, semilla 1 y arranque en caliente desde el checkpoint `model_ref.pt` de la política de referencia (`warmstart_ref`), sobre la base `mjlab-microduck 0.1.0 @ 1efd853be`.

La innovación destacable no está en la arquitectura sino en la ingeniería de reproducibilidad: el autor fija commit (`f2f183853`), `uv.lock`, comando exacto y semilla, y advierte explícitamente de que el RL en GPU no es bit-reproducible entre máquinas, por lo que una repetición produce una política "comparable, no idéntica". El checkpoint publicado es el 0 de la ejecución `sprint_ws2`, con fine-tuning PPO en curso según la propia model card.

## Capacidades

- Locomoción cuadrúpeda continua: genera una marcha ("gait") que se ejecuta indefinidamente hasta que se le indique lo contrario, cargada en una ranura de política del daemon.
- Control reactivo a 50 Hz a partir de 61 observaciones proprioceptivas y 14 acciones articulares.
- Integración nativa con el daemon de microduck mediante `robotctl policy load <slot> tdesc/microduck-sprint-warmstart0`.
- Normalización de observaciones incorporada en el grafo ONNX, lo que simplifica el despliegue (sin preprocesado externo).
- Ejecución en el propio robot (inferencia ONNX), no requiere servidor externo.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: es un controlador motor, no un modelo generativo.

## Casos de uso

- Demostración de sprint en el arena de microduck: la política está registrada en la competición sprint-2m y puede reproducirse en el event board para comparar tiempos entre políticas; es su uso principal y documentado.
- Validación de pipelines de RL en robótica de bajo coste: sirve como referencia para comprobar que un flujo mjlab + PPO + exportación ONNX + manifiesto funciona de extremo a extremo antes de entrenar tareas propias.
- Arranque en caliente de nuevos entrenamientos: al ser una política caminante ya funcional, puede usarse como `load_run`/`load_checkpoint` para fine-tuning de tareas derivadas (giros, terrenos irregulares) partiendo de una marcha estable.
- Pruebas de integración del daemon `robotctl`: permite verificar la carga de políticas en ranuras, el cumplimiento del schema 2 del manifiesto y la realimentación de observaciones en crudo.
- Benchmark interno de velocidad: con 0,55 m/s como mejor marca y 4,982 s en 2 m, ofrece una línea base cuantitativa contra la que medir políticas nuevas.
- Docencia y divulgación: ejemplo compacto (repo de 0,0 GB) para explicar el ciclo simulación-a-realidad en cuadrúpedos sin necesidad de infraestructura pesada.

## Benchmarks y rendimiento

Los únicos datos publicados son los del arena de microduck para la tarea sprint-2m:

| Metrica | Resultado |
|---|---|
| Mejor tiempo (sprint-2m) | 4,982 s |
| Velocidad de referencia | 0,55 m/s |
| Semillas completadas | 5/5 |
| Checkpoint evaluado | 0 (warm start desde la política caminante de referencia) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ni tiene sentido aplicarlos a un modelo de control motor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y el artefacto es un ONNX compacto, por lo que la huella debe ser mínima (inferencia en CPU del propio robot).
- GPU recomendadas: no aplica para inferencia; para reentrenar, el comando de reproducción usa `--gpu-ids None`, lo que sugiere entrenamiento en CPU o configuración sin GPU explícita con 512 entornos paralelos.
- Cabe en GPU de consumo: previsiblemente sí para inferencia (ONNX de tamaño despreciable); no confirmado para entrenamiento.
- Opciones de despliegue: ONNX Runtime a través del daemon de microduck (`robotctl policy load`); no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: control a 50 Hz (periodo de 20 ms); latencia real de inferencia no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/salida | Contexto/control | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-warmstart0 | Política RL para microduck | 61 obs / 14 acciones | 50 Hz, perpetua | no disponible | Hugging Face, 30 descargas |
| Política caminante de referencia (`model_ref.pt`, warmstart_ref) | Política RL base para microduck | no disponible | no disponible | no disponible | Referenciada en el repo de entrenamiento |
| Otras políticas del arena microduck | Políticas RL para la misma tarea | no disponible | no disponible | no disponible | Espacio microduck-arena |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas de otros ecosistemas (p. ej., políticas para Unitree o ANYmal), por lo que la comparativa se limita al propio ecosistema microduck.

## Limitaciones y advertencias

- Licencia no declarada: no hay autorización explícita de uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Especialización extrema: solo ejecuta la tarea sprint-2m; no generaliza a otras tareas ni terrenos sin reentrenamiento.
- Reproducibilidad limitada: el propio autor advierte de que el RL en GPU no es bit-reproducible; los pesos no se pueden regenerar de forma idéntica.
- Rendimiento modesto y en evolución: 0,55 m/s de mejor marca y fine-tuning PPO aún en curso según la model card; no es una política final pulida.
- Sin documentación de arquitectura interna, número de parámetros ni datos de entrenamiento (tokens, composición del dataset), lo que dificulta auditar el comportamiento.
- Riesgo de fallo en simulación-a-realidad: no se documentan métricas de robustez ante perturbaciones, fricción variable o terreno irregular.
- Sin soporte de texto, visión ni herramientas: cualquier caso de uso generativo queda fuera de su alcance.
- Repositorio prácticamente vacío en tamaño (0,0 GB) y solo 30 descargas: ecosistema pequeño, poca validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tdesc/microduck-sprint-warmstart0
- Repositorio de entrenamiento: https://github.com/tdesc/microduck-challenges.git (commit f2f183853)
- Proyecto microduck: https://github.com/pollen-robotics/microduck
- Arena de microduck: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)
