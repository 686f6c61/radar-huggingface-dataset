# Sa74ll/LocalModels-ACT-bimanual

## Resumen

LocalModels-ACT-bimanual es el paquete de envío del equipo LocalModels (Saleh Alsharideh, investigador independiente) al CoRL 2026 RoboEval Diagnostic Bimanual Challenge, una competición de robótica bimanual sobre el simulador RoboEval. No es un modelo de lenguaje generativo, sino una política de control robótico: seis de las siete tareas evaluadas se resuelven con controladores RGB-D diseñados a mano (sin pesos aprendidos) y solo la tarea LiftPot emplea una Action Chunking Transformer (ACT) entrenada con demostraciones y ajustada en simulación mediante GRPO.

El resultado oficial es una puntuación de 0.9873, con 399 de 400 episodios exitosos en semillas 1000-1049. El repositorio incluye el bundle de envío (`submission/` con `metadata.yaml`, `policy/` y `checkpoint/`), el run oficial con los 400 logs de episodios y un fichero `SHA1SUMS.txt` para verificar integridad. Es relevante como referencia reproducible de un enfoque híbrido control clásico + aprendizaje por refuerzo en manipulación bimanual, y porque ilustra cómo un único componente aprendido (ACT + GRPO) puede combinarse con selectores de controlador para maximizar éxito en un benchmark concreto.

La librería asociada es LeRobot y el formato de pesos es safetensors; el tamaño del repositorio es de 0.1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT) para LiftPot + controladores RGB-D diseñados a mano para el resto de tareas (enfoque híbrido) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de control robótico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; modelo de robótica) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

El sistema es un híbrido de control. Para seis tareas (CubeHandover, LiftTray, PackBox, PickSingleBookFromTable, RotateValve, StackSingleBookShelf y StackTwoBlocks) se usan controladores RGB-D diseñados a mano, sin pesos aprendidos, seleccionados mediante ficheros `hybrid.json`. La tarea LiftPot utiliza una Action Chunking Transformer (ACT) entrenada con demostraciones del dataset `helen9975/roboeval_ee_delta_20hz_scaled` y ajustada posteriormente en simulación con GRPO (Group Relative Policy Optimization), usando rollouts propios publicados en `Sa74ll/LocalModels-ACT-bimanual-rollouts`.

El código de la política (`modeling_act.py`) es una modificación de LeRobot bajo licencia Apache-2.0. El repositorio documenta en su informe (Sec. 3) los datos de entrenamiento y cada uso del estado del simulador. No se dispone de información sobre número de tokens, composición del dataset, ni detalles de hiperparámetros de entrenamiento más allá de lo indicado.

## Capacidades

- Control robótico bimanual en simulación sobre RoboEval (tag `corl2026-challenge`).
- Ejecución de siete tareas: CubeHandover, LiftPot, LiftTray, PackBox, PickSingleBookFromTable, RotateValve, StackSingleBookShelf y StackTwoBlocks.
- Política aprendida (ACT) para LiftPot con ajuste por refuerzo (GRPO) en simulación.
- Controladores RGB-D deterministas para el resto de tareas, seleccionados por configuración `hybrid.json`.
- Evaluación reproducible mediante `python -m roboeval.challenge.evaluate`.
- Verificación de integridad de ficheros mediante `SHA1SUMS.txt`.
- No soporta generación de texto, tool calling, agentes, multilingüismo ni visión generativa: es una política de control, no un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible en el benchmark RoboEval: el paquete permite reproducir el run oficial (semillas 1000-1049) con los 400 logs incluidos, útil para comparar métodos de manipulación bimanual bajo condiciones idénticas.
- Línea base para investigación en manipulación bimanual: sirve como referencia fuerte (0.9873) contra la que medir políticas puramente aprendidas o enfoques de control clásico.
- Estudio de enfoques híbridos control + RL: permite analizar cómo combinar controladores deterministas con un componente aprendido (ACT + GRPO) para maximizar éxito en tareas concretas.
- Desarrollo de políticas ACT para tareas de pick-and-place: el componente LiftPot y su configuración de entrenamiento son un punto de partida para tareas de levantamiento de objetos.
- Integración en pipelines de simulación robótica: el bundle se integra con LeRobot y RoboEval, facilitando su uso en entornos de entrenamiento y evaluación automatizados.
- Análisis de robustez y fallos: los 400 logs de episodios permiten estudiar el único fallo registrado (PackBox, 49/50) y caracterizar modos de fallo.
- Reproducibilidad y auditoría de resultados: el fichero `SHA1SUMS.txt` y la documentación de uso del estado del simulador permiten auditar el envío.

## Benchmarks y rendimiento

Resultados del run oficial (semillas 1000-1049):

| Tarea | Política | Éxitos | Puntuación |
|---|---|---|---|
| CubeHandover | controller | 50 | 1.000 |
| LiftPot | ACT | 50 | 1.000 |
| LiftTray | controller | 50 | 1.000 |
| PackBox | controller | 49 | 0.954 |
| PickSingleBookFromTable | controller | 50 | 0.991 |
| RotateValve | controller | 50 | 1.000 |
| StackSingleBookShelf | controller | 50 | 1.000 |
| StackTwoBlocks | controller | 50 | 0.953 |
| Suite | | 399 / 400 | 0.9873 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de robótica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0.1 GB, por lo que los pesos son ligeros, pero no se especifica el consumo de memoria en ejecución.
- GPU recomendadas: no disponible. La evaluación se lanza con `--gpus 0` y `--workers W`, lo que sugiere ejecución en GPU, pero no se indica modelo concreto.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: RoboEval (tag `corl2026-challenge`) con LeRobot; el comando de evaluación es `python -m roboeval.challenge.evaluate --submission submission --workers W --gpus 0`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros envíos o políticas comparables del challenge en la información disponible.

## Limitaciones y advertencias

- El sistema es específico del benchmark RoboEval y de sus siete tareas; no es un modelo generalizable a otras tareas de robótica sin reentrenamiento.
- Seis de las siete tareas dependen de controladores diseñados a mano, no de aprendizaje; el componente aprendido (ACT) solo cubre LiftPot.
- El repositorio documenta usos del estado del simulador (Sec. 3 del informe); conviene revisar esa sección antes de reutilizar el método en entornos reales.
- El bundle de envío se empaquetó sin `checkpoint/`; su `checkpoint_url` apunta a `submission/checkpoint` en este repositorio, por lo que es necesario descargar esa ruta.
- Existen tres ediciones respecto al envío original (sin correo de contacto en `metadata.yaml`, rutas locales acortadas en las configs de LiftPot y aviso de licencia en `modeling_act.py`) que, según el autor, no cambian el comportamiento.
- Licencia Apache-2.0: permite uso comercial con atribución; `modeling_act.py` es una modificación de LeRobot (Apache-2.0).
- No se dispone de información sobre sesgos, alucinación o limitaciones de idioma porque no aplican a este tipo de modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Sa74ll/LocalModels-ACT-bimanual
- Repositorio GitHub: https://github.com/Sa74ll/RoboevalChallenge
- RoboEval Challenge: https://robo-eval.github.io/challenge.html
- Dataset de demostraciones: https://huggingface.co/datasets/helen9975/roboeval_ee_delta_20hz_scaled
- Dataset de rollouts: https://huggingface.co/datasets/Sa74ll/LocalModels-ACT-bimanual-rollouts
