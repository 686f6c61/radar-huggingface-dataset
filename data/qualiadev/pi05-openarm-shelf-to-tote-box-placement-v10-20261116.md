# qualiadev/pi05-openarm-shelf-to-tote-box-placement-v10-20261116

## Resumen

El modelo `qualiadev/pi05-openarm-shelf-to-tote-box-placement-v10-20261116` es un ajuste fino (fine-tune) de un modelo vision-language-action (VLA) de la familia pi0.5, desarrollado por el usuario qualiadev y publicado en Hugging Face. Está especializado en una tarea robótica concreta: recoger un cartón de una estantería de dos alturas (izquierda, centro o derecha, tanto en el estante inferior como en el superior) y devolverlo a la caja de origen, todo ello con el robot bimanual OpenArm en un entorno simulado.

El modelo parte del checkpoint base `qualiadev/pi05-openarm-shelf-to-tote-base-offsets-v9-20261116` y se ha continuado entrenando una única vez sobre 199 demostraciones auditadas de simulador (130 grabaciones de desarrollo reutilizadas y 69 nuevas), según la model card. La arquitectura interna combina gemma_2b y gemma_300m en bfloat16 dentro del framework openpi, con acciones en espacio de articulaciones (joint space) y deltas respecto al estado actual.

Es relevante porque ilustra el flujo de trabajo típico de los VLA aplicados a manipulación bimanual en simulación: prompts de lenguaje cerrados, tres cámaras RGB, 16 canales de articulación/pinza y un control a 30 Hz con chunks de 35 acciones. No obstante, el propio autor advierte que no se ha validado en robot real ni se ha evaluado formalmente, por lo que debe tratarse como un artefacto de investigación en simulación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (VLA basado en gemma_2b + gemma_300m, bfloat16) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (max token length de entrenamiento: 200) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16) |
| Idiomas soportados | no disponible (prompts de entrenamiento en inglés) |
| Licencia | other |
| Formato de pesos | safetensors |
| Tamano del repo | 118.2 GB |
| Pipeline | robotics |
| Libreria | openpi |
| Control rate | 30 Hz |
| Chunk de acciones | 35 pasos (1.17 s) |
| Dimension de estado | 16 (14 articulaciones + 2 pinzas) |
| Dimension de accion | 16 (padded a 32 internamente) |
| Camaras | 3 RGB (base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb) |
| Paso de entrenamiento | 4999 |
| Dataset | qualiadev/openarm-shelf-to-tote-box-placement-v10-train-20261116 (LeRobot v2.1) |
| Modelo base | qualiadev/pi05-openarm-shelf-to-tote-base-offsets-v9-20261116 |

## Arquitectura y entrenamiento

El modelo es un pi0.5 (pi05) implementado en openpi, con un backbone que combina gemma_2b y gemma_300m en bfloat16. La formulación es de flow matching (peso 1.0) con pérdidas de subtask y FAST a 0.0, es decir, sin supervisión auxiliar de subtareas ni de tokenización FAST. La entrada de estado es discreta (discrete state input = True) y la longitud máxima de token es 200. Las acciones se modelan como deltas de 14 dimensiones respecto al estado actual (target − state en el frame consultado) más dos objetivos absolutos de pinza; el servidor reconstruye los objetivos absolutos sumando el estado a cada delta.

El entrenamiento consistió en una continuación única desde el checkpoint inmutable v9 sobre 199 demostraciones auditadas de simulador (130 reutilizadas de desarrollo y 69 nuevas), con el dataset LeRobot v2.1 indicado. Las demostraciones provienen de cinemática inversa en simulador, con variaciones de exposición (mezcla de adaptativa y fija) y variación independiente de intensidad y color de iluminación en las nuevas grabaciones. No se documenta número de tokens ni composición detallada del dataset más allá de los recuentos por prompt (entre 23.235 y 30.949 frames por prompt, 33-34 episodios cada uno). No se menciona RLHF ni DPO.

## Capacidades

- Generación de acciones de manipulación bimanual en espacio de articulaciones para el robot OpenArm.
- Condicionamiento por prompt de lenguaje cerrado: solo acepta seis prompts exactos (tres posiciones del estante inferior y tres del superior); el servidor rechaza cualquier otro.
- Percepción visual con tres cámaras RGB (vista superior y dos muñecas).
- Razonamiento viso-motor multi-paso dentro de un episodio (acercarse, agarrar, levantar, desplazar y depositar en la caja de origen).
- Control a 30 Hz con chunks de 35 acciones (1.17 s) y decodificación de deltas respecto al estado actual.
- Soporte de estado discreto de 16 dimensiones (14 articulaciones + 2 pinzas).
- No se documenta soporte de tool calling, function calling ni agentes multi-turno; no es un modelo de propósito general.
- Capacidades multilingües: no disponibles; los prompts de entrenamiento están en inglés.
- No se documenta modo thinking, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Evaluación en simulación de manipulación bimanual: el modelo se sirve con la escena Newton/OVRTX coincidente y se compara su comportamiento en las seis localizaciones de estante definidas, usando las tres cámaras RGB y los 16 canales de estado.
- Investigación en VLA con espacio de articulaciones: sirve como referencia para estudiar la formulación de deltas respecto al estado y el efecto de reutilizar grabaciones de desarrollo en el ajuste fino.
- Recolección de cartón desde estante inferior: los prompts 0-2 permiten probar la política en las posiciones izquierda, centro y derecha del estante bajo, con devolución a la caja de origen.
- Recolección de cartón desde estante superior: los prompts 3-5 cubren las tres posiciones del estante alto, útil para evaluar alcance y control bimanual en altura.
- Generación de datos sintéticos de trayectorias: las 35 acciones por chunk a 30 Hz pueden usarse para producir rollouts en simulador que alimenten pipelines de evaluación o de aumento de datos.
- Estudio de robustez ante iluminación: las grabaciones nuevas varían intensidad y color con exposición fija, lo que permite analizar la sensibilidad de la política a cambios de iluminación en simulación.
- Base para ajustes finos posteriores: al ser un fine-tune de v9 sobre un dataset LeRobot v2.1 concreto, puede servir como punto de partida para nuevas continuaciones con datos adicionales o para comparar variantes de la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Not evaluated", por lo que no hay métricas de éxito, tasas de agarre ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo pesa 118.2 GB en safetensors, lo que sugiere que la inferencia en bfloat16 requiere un acelerador con memoria amplia; no se documenta una cifra concreta.
- GPU recomendadas: no disponible. Por el tamaño del repo y el uso de bfloat16, es razonable esperar GPUs de centro de datos (A100, H100) o equivalentes, pero el autor no lo especifica.
- Cabe en consumer GPU: no disponible; no se documenta.
- Opciones de despliegue: servidor de políticas de openpi (`start_policy_server.sh` dentro de `policies/openpi` con `CHECKPOINT=<dir>/pytorch`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. Solo se conoce la tasa de control de 30 Hz y el chunk de 35 acciones (1.17 s), que son parámetros de la política, no medidas de rendimiento del servidor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-openarm-shelf-to-tote-box-placement-v10 (este) | no disponible (gemma_2b + gemma_300m) | no disponible (max tokens 200) | Manipulación bimanual OpenArm en simulación | other | Hugging Face, openpi |
| pi05-openarm-shelf-to-tote-base-offsets-v9 | no disponible | no disponible | Base de la que deriva este fine-tune | other | Hugging Face |
| Otros VLA de openpi (pi0, pi0.5) | no disponible | no disponible | Manipulación robótica general | según variante | Hugging Face / openpi |

No se dispone de datos de rendimiento comparables entre estas variantes, por lo que la comparación se limita a linaje, tarea y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente con demostraciones de cinemática inversa en simulador; no hay validación en robot real ni garantía de cobertura cartesiana completa.
- El modelo no ha sido evaluado ("Not evaluated"); el propio autor indica que el entrenamiento no es evidencia de mejora en la calidad de la política.
- Doce configuraciones nuevas reservadas para evaluación no se han ejecutado, por lo que no hay datos de generalización a configuraciones no vistas.
- Las grabaciones históricas de desarrollo se reutilizan para entrenamiento y no pueden tratarse como evaluación no vista.
- Solo se prueba con un único cartón, por lo que no se evalúa la selección entre distractores.
- La iluminación mezcla exposición adaptativa y fija en el histórico; las nuevas grabaciones varían intensidad y color con exposición fija, lo que puede introducir sesgos de dominio.
- Los prompts son cerrados: el servidor rechaza cualquier prompt distinto de los seis entrenados, lo que limita su uso fuera de la tarea.
- Licencia "other": es necesario revisar los términos del autor antes de cualquier uso comercial; no se especifican restricciones concretas en la información disponible.
- Riesgo de alucinación y sesgos: no documentados por el autor; al ser un modelo de acciones, el riesgo se traduce en trayectorias inválidas o agarres fallidos en simulación.
- Limitaciones de idioma: no se documentan capacidades multilingües; los prompts están en inglés.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/pi05-openarm-shelf-to-tote-box-placement-v10-20261116
- Modelo base v9: https://huggingface.co/qualiadev/pi05-openarm-shelf-to-tote-base-offsets-v9-20261116
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/openarm-shelf-to-tote-box-placement-v10-train-20261116/tree/0d5a513768accbe619d6c255e0b84141c56189ab
- Repositorio openpi (referenciado en la model card): no disponible como enlace directo en la información proporcionada.
