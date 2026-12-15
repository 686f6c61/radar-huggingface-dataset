# SemyonXu616/ESC-policies

## Resumen

ESC policies es un conjunto de cuatro politicas de vision-language-action (VLA) para robotica, publicadas por SemyonXu616 (autoria del paper: Changhua Xu, En Yu, Junyu Xuan, Guangquan Zhang y Jie Lu) bajo licencia Apache-2.0. No es un modelo de lenguaje al uso, sino un paquete de pesos completos de PyTorch (`full_weights.pt`) obtenidos tras un post-entrenamiento con refuerzo por aprendizaje (PPO) y recompensas basadas en hitos (milestone rewards) sobre politicas previamente ajustadas por SFT.

El paquete cubre dos familias de modelos base: una politica basada en π0.5 para la tarea LIBERO-Long y tres politicas basadas en OpenVLA-OFT para tareas de manipulacion en RoboTwin (Handover Block, Pick Dual Bottles y Stack Bowls Two). El objetivo es mejorar la tasa de exito en tareas de manipulacion robotica de horizonte largo mediante una senal de recompensa mas densa que la recompensa binaria de exito/fracaso.

Su relevancia radica en que demuestra que el RL con recompensas por hitos puede aplicarse a politicas VLA ya entrenadas por imitacion, elevando las tasas de exito reportadas en el paper hasta el 88,0 % en LIBERO-Long y entre el 55 % y el 72 % en las tareas de RoboTwin. El repositorio ocupa 53,5 GB y no incluye adaptadores LoRA, sino los pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA): politica π0.5 para LIBERO y OpenVLA-OFT para RoboTwin |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos completos en `full_weights.pt`) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (materiales upstream sujetos a sus terminos originales) |
| Formato de pesos | PyTorch (`full_weights.pt` por directorio) |

## Arquitectura y entrenamiento

Las politicas son modelos VLA que combinan un backbone visual-lenguaje con una cabeza de accion para control robotico. La politica de LIBERO se construye sobre π0.5; las tres de RoboTwin sobre OpenVLA-OFT. El repositorio no detalla el numero de parametros, la composicion del dataset de SFT ni la longitud de contexto de los backbones, por lo que esos datos deben consultarse en los modelos SFT publicos correspondientes y en el paper.

El entrenamiento consta de dos fases: un ajuste supervisado (SFT) previo sobre demostraciones, seguido de un post-entrenamiento con PPO guiado por recompensas de hitos. La innovacion tecnica principal es precisamente ese esquema de recompensa por hitos descrito en el paper "Credit Where Credit Is Due: Milestone-Guided Reinforcement Learning for Vision-Language-Action Models" (arXiv:2612.09598), que proporciona credito intermedio durante el episodio en lugar de una recompensa binaria al final. Cada directorio contiene pesos completos, no adaptadores, y requiere el modelo SFT publico correspondiente para la configuracion y las estadisticas de normalizacion.

## Capacidades

- Ejecucion de politicas de manipulacion robotica en simulacion para tareas LIBERO-Long y RoboTwin.
- Control de tareas de horizonte largo (LIBERO-Long) con una tasa de exito reportada del 88,0 %.
- Tareas especificas de RoboTwin: Handover Block (55 %), Pick Dual Bottles (65 %) y Stack Bowls Two (72 %).
- Integracion con los entornos de simulacion LIBERO y RoboTwin (SAPIEN 3.0.1 y Open Image Denoise 2.3.3).
- Post-entrenamiento por RL (PPO) con recompensas por hitos, reutilizable como referencia metodologica.
- No se documentan capacidades de generacion de texto, codigo, tool calling, agentes conversacionales ni multilingueismo.

## Casos de uso

- Evaluacion de investigacion en manipulacion robotica: cargar `libero_long_pi05/full_weights.pt` en el script de evaluacion con el modelo SFT de π0.5 para reproducir la tasa de exito del 88,0 % en LIBERO-Long y comparar con lineas base.
- Benchmark de tareas de RoboTwin: usar los tres checkpoints (`robotwin_handover`, `robotwin_pick`, `robotwin_stack`) con el modelo SFT de OpenVLA-OFT para medir tasas de exito en Handover Block, Pick Dual Bottles y Stack Bowls Two.
- Estudio de metodos de RL para VLA: comparar el esquema de recompensas por hitos frente a recompensas binarias usando los pesos publicados como punto de partida reproducible.
- Desarrollo de pipelines de entrenamiento: integrar los checkpoints en el codigo de Every Step Counts (paso 3 del README) para validar la reproducibilidad del post-entrenamiento con PPO.
- Generacion de datos de verificacion: combinar los checkpoints con el dataset `SemyonXu616/ESC-verifier-data` (listas de escenas y referencias de RoboTwin) para construir conjuntos de evaluacion.
- Prototipado en simulacion antes de transferencia a robot real: usar las politicas en SAPIEN 3.0.1 para validar estrategias de agarre y apilado antes de desplegar en hardware.
- Auditoria de integridad de artefactos: verificar las descargas con `sha256sum -c SHA256SUMS` y los valores de `FILES.md` en entornos de investigacion con requisitos de trazabilidad.

## Benchmarks y rendimiento

Tasas de exito reportadas en el paper para cada checkpoint:

| Directorio | Tarea | Modelo base | Tasa de exito (paper) |
|---|---|---|---|
| `libero_long_pi05` | π0.5 on LIBERO-Long | π0.5 | 88,0 % |
| `robotwin_handover` | Handover Block | OpenVLA-OFT | 55 % |
| `robotwin_pick` | Pick Dual Bottles | OpenVLA-OFT | 65 % |
| `robotwin_stack` | Stack Bowls Two | OpenVLA-OFT | 72 % |

No se han publicado en la informacion disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ni comparativas numericas frente a lineas base sin RL.

## Requisitos de hardware

- El repositorio ocupa 53,5 GB en disco; se recomienda reservar al menos ese espacio mas margen para el modelo SFT correspondiente y los entornos de simulacion.
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del backbone (π0.5 u OpenVLA-OFT) y del modelo SFT asociado, no solo de los pesos publicados.
- GPU recomendadas: no disponible. El README menciona que las tasas de exito pueden variar ligeramente segun GPU y drivers, y que deben usarse las opciones de recursos del README del codigo en GPUs compartidas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: evaluacion mediante el script del repositorio Every Step Counts (variable `CKPT_PATH` apuntando a `full_weights.pt`) con el modelo SFT publico correspondiente; simulacion RoboTwin con SAPIEN 3.0.1 y Open Image Denoise 2.3.3. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ESC policies (este) | VLA post-entrenado con PPO + hitos | no disponible | no disponible | 88,0 % LIBERO-Long; 55-72 % RoboTwin | Apache-2.0 | Hugging Face, 53,5 GB |
| π0.5 (modelo base LIBERO) | VLA | no disponible en la informacion | no disponible | no disponible | no disponible | modelo SFT publico referenciado |
| OpenVLA-OFT (modelo base RoboTwin) | VLA | no disponible en la informacion | no disponible | no disponible | no disponible | modelo SFT publico referenciado |

No se dispone en la informacion proporcionada de datos comparativos con otras politicas VLA (por ejemplo, variantes de OpenVLA o pi0) mas alla de los modelos base citados.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas conversacionales; su uso esta restringido a control robotico en simulacion.
- Requiere el modelo SFT publico correspondiente para configuracion y normalizacion; los pesos no son autonomos.
- Las tasas de exito pueden variar ligeramente segun GPU y drivers, y los resultados por escena individual pueden no coincidir con los del paper.
- Dependencias de simulacion especificas: RoboTwin exige SAPIEN 3.0.1 y Open Image Denoise 2.3.3.
- Licencia Apache-2.0 para las contribuciones de ESC, pero los materiales upstream (π0.5, OpenVLA-OFT) conservan sus terminos originales; revisar `LICENSE` y `THIRD_PARTY_NOTICES.md` antes de uso comercial.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de idioma porque el modelo no es linguistico; no obstante, el rendimiento en escenas fuera de la distribucion de entrenamiento no esta cuantificado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica ausencia de validacion comunitaria independiente.
- Verificar la integridad de las descargas con `sha256sum -c SHA256SUMS` antes de usar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/SemyonXu616/ESC-policies
- Paper: https://arxiv.org/abs/2612.09598
- Codigo e instrucciones: https://github.com/Jyugo-15/Every-Step-Counts
- Dataset de verificacion: https://huggingface.co/datasets/SemyonXu616/ESC-verifier-data
