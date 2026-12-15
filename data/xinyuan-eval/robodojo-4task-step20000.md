# xinyuan-eval/robodojo-4task-step20000

## Resumen

`xinyuan-eval/robodojo-4task-step20000` es un conjunto de cuatro checkpoints de microajuste independientes del modelo AW-0 (Agentic World Action Model), un modelo de accion y mundo agente desarrollado por xinyuan-eval que genera de forma conjunta codigo, video futuro y acciones para control robotico. Cada checkpoint corresponde a una de cuatro tareas de simulacion del benchmark RoboDojo: `insert_tubes`, `fill_egg_holder`, `cover_blocks` y `stack_bowls`.

El modelo parte del checkpoint preentrenado de AW-0 y se microajusta con 100 demostraciones por tarea del dataset RoboDojo (formato LeRobot v2.1), sobre un robot de doble brazo ARX X5 con acciones en espacio articular. El entrenamiento dura 20.000 pasos con batch global de 32 (8 GPU x 4), tasa de aprendizaje 1e-4 y `infer_code_tokens=128`.

Su relevancia es acotada pero tecnica: documenta un resultado negativo reproducible (0% de exito en tres de las cuatro tareas y 3/50 en `stack_bowls`) bajo un protocolo de evaluacion concreto en Isaac Sim 5.1, lo que lo convierte en una referencia util para investigar fallos de generalizacion en politicas guiadas por codigo generado. El repositorio ocupa 39,8 GB y la licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Agentic World Action Model (AW-0): generacion conjunta de codigo, video futuro y acciones; detalles internos no disponibles |
| Parametros totales | no disponible (peso por checkpoint: aproximadamente 10 GB en `step_020000.pt`) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia en bf16 segun la model card) |
| Idiomas soportados | no disponible (instrucciones de tarea en ingles) |
| Licencia | no disponible |
| Formato de pesos | PyTorch (`step_020000.pt`), mas `config.yaml` y `dataset_stats_eef64.json` por tarea |

## Arquitectura y entrenamiento

AW-0 es un modelo multimodal de tipo agentic world-action que, en una misma pasada, produce codigo de planificacion, una prediccion de video del futuro y una secuencia de acciones. En esta ficha no se detallan el numero de capas, la dimension oculta ni el mecanismo de atencion, por lo que la arquitectura interna debe considerarse no disponible. El pipeline de inferencia usa difusion: cada planificacion predice 32 pasos de accion, ejecuta los 24 primeros y replanifica, con 6 pasos de denoising.

El microajuste se realiza por tarea de forma independiente, no de forma conjunta. Cada checkpoint se entrena sobre 100 demostraciones del dataset `RoboDojo-Benchmark/RoboDojo` en formato LeRobot v2.1, con episodios 0-94 para entrenamiento y 95-99 para validacion. Las etiquetas de codigo provienen de plantillas de fase generadas unicamente a partir del estado del gripper y de la posicion del efector final, sin intervencion de un VLM; `stack_bowls` emplea la plantilla v2 y el resto la v1. Hiperparametros: 20.000 pasos, batch global 32 (8 GPU x 4 por GPU), learning rate 1e-4 e `infer_code_tokens=128`. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generacion conjunta de codigo de planificacion, prediccion de video y acciones en espacio articular.
- Control de robot de doble brazo ARX X5 con `action_type=joint`.
- Ejecucion de tareas de manipulacion de horizonte largo con instrucciones en lenguaje natural (por ejemplo, "Stack the three bowls together").
- Replanificacion periodica: 32 acciones predichas, 24 ejecutadas antes de replanificar.
- Inferencia en bf16 con semilla de ruido configurable (`AGENTICWAM_NOISE_SEED`).
- No se documenta soporte de tool calling, function calling, agentes multi-paso genericos, vision general ni audio.

## Casos de uso

- Evaluacion reproducible de politicas robotica en simulacion: los cuatro checkpoints permiten reproducir el protocolo exacto (seed 0, layouts 0-49, limites de pasos oficiales) y comparar resultados con otras aproximaciones en Isaac Sim 5.1.
- Analisis de fallos de generalizacion: dado que tres tareas obtienen 0% de exito, el modelo sirve como caso de estudio para diagnosticar por que un microajuste por tarea con 100 demostraciones no transfiere a layouts no vistos.
- Linea base para investigacion en world-action models: los resultados publicados (2,8 / 7,9 / 0,0 / 12,3 de puntuacion media) actuan como referencia minima frente a la que medir mejoras en arquitectura o datos.
- Estudio de planificacion guiada por codigo: las etiquetas de codigo generadas por plantilla a partir de gripper y efector final permiten aislar el efecto del codigo intermedio frente a politicas puramente reactivas.
- Pruebas de infraestructura de evaluacion: el modelo ejercita el adaptador AgenticWAM de XPolicyLab, incluyendo la gestion de timeouts de compilacion (`AGENTICWAM_FAST_JOINT_NO_COMPILE=1`) y la separacion de render y policy server en GPU distintas.
- Validacion de pipelines de datos LeRobot v2.1: el uso de `dataset_stats_eef64.json` para normalizar estado y accion lo convierte en un ejemplo practico de integracion de estadisticas de normalizacion en despliegue.

## Benchmarks y rendimiento

Resultados publicados en la model card bajo el protocolo descrito (Isaac Sim 5.1, seed 0, layouts 0-49, bf16, replanificacion cada 24 de 32 acciones, 6 pasos de denoising):

| Tarea | Episodios validos | Exitos | Puntuacion media x100 | Limite de pasos |
|---|---|---|---|---|
| insert_tubes | 50/50 | 0 | 2,8 | 500 |
| fill_egg_holder | 46/50 | 0 | 7,9 | 700 |
| cover_blocks | 50/50 | 0 | 0,0 | 800 |
| stack_bowls | 50/50 | 3 | 12,3 | 800 |

En `fill_egg_holder`, los layouts 28, 35, 37 y 46 fueron descartados automaticamente por inestabilidad fisica segun las reglas de RoboDojo. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 10 GB de pesos por checkpoint en bf16, mas el consumo del servidor de politica y del render de Isaac Sim; no se proporciona una cifra total.
- GPU recomendadas: el entrenamiento uso 8 GPU con 4 muestras por GPU (global batch 32); no se especifica el modelo de GPU. Para evaluacion, la model card indica que el render de simulacion y el policy server deben ir en GPU distintas.
- GPU de consumo: no disponible; con 10 GB de pesos en bf16, una GPU de 24 GB podria alojar el policy server, pero no se confirma en la informacion.
- Opciones de despliegue: adaptador AgenticWAM del repositorio `agentic-wam` (ruta `deploy/robodojo/AgenticWAM`) con XPolicyLab sobre Isaac Sim 5.1. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se documenta que el primer episodio puede superar el timeout de cliente de 120 segundos si se activa `torch.compile`, motivo por el que se recomienda `AGENTICWAM_FAST_JOINT_NO_COMPILE=1`.

## Comparativa con modelos similares

| Modelo | Enfoque | Parametros | Contexto | Resultado en RoboDojo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| xinyuan-eval/robodojo-4task-step20000 | AW-0 microajustado por tarea (4 checkpoints) | no disponible (~10 GB por checkpoint) | no disponible | 0-3 exitos sobre 50 por tarea | no disponible | Hugging Face |
| AW-0 preentrenado | Modelo base agentic world-action | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion |
| Entradas del ranking principal de RoboDojo | Un unico modelo entrenado en todas las tareas | no disponible | no disponible | no disponible | no disponible | RoboDojo |

La comparacion directa con el ranking principal de RoboDojo no es valida segun la propia model card, porque este repositorio entrena un modelo independiente por tarea mientras que el ranking evalua un modelo unico entrenado conjuntamente en todas las tareas.

## Limitaciones y advertencias

- Rendimiento muy bajo: 0% de exito en `insert_tubes`, `fill_egg_holder` y `cover_blocks`, y 3/50 en `stack_bowls`; no es apto para uso en produccion.
- Entrenamiento por tarea: cada checkpoint solo conoce su tarea; no hay un modelo unificado que cubra las cuatro.
- Datos de entrenamiento muy reducidos: 100 demostraciones por tarea, con solo 5 episodios de validacion.
- Etiquetas de codigo generadas por plantilla a partir de gripper y efector final, sin VLM; esto limita la generalidad del codigo intermedio.
- Licencia no declarada: no se puede asumir uso comercial permitido.
- Idiomas y sesgos no documentados.
- Riesgo de alucinacion en la prediccion de video futuro no evaluado en la informacion disponible.
- Dependencia estricta del fichero `dataset_stats_eef64.json` para normalizar estado y accion; su ausencia invalida la inferencia.
- Requiere Isaac Sim 5.1 y el adaptador AgenticWAM; no es desplegable en entornos de inferencia de texto convencionales.
- El primer episodio puede perderse por timeout de 120 segundos si se activa `torch.compile`.

## Enlaces

- Hugging Face: https://huggingface.co/xinyuan-eval/robodojo-4task-step20000
- Dataset RoboDojo: https://huggingface.co/datasets/RoboDojo-Benchmark/RoboDojo
- Repositorio agentic-wam (ruta de despliegue `deploy/robodojo/AgenticWAM`): no disponible como URL en la informacion proporcionada
- XPolicyLab: no disponible como URL en la informacion proporcionada
