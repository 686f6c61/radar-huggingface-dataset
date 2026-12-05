# qualiadev/pi05-openarm-shelf-to-tote-varied-v6-20261114

## Resumen

pi05-openarm-shelf-to-tote-varied-v6-20261114 es un modelo de vision-language-action (VLA) especializado en robótica manipulativa, desarrollado por qualiadev. Se trata de un fine-tune del modelo base pi05-openarm-restock-sequences, que a su vez deriva de la arquitectura pi0.5 de Physical Intelligence. El modelo resuelve una tarea concreta: devolver un cartón desde el estante inferior hasta la tote de origen con un brazo robótico OpenArm, partiendo de posiciones físicas variadas y con mayor holgura de elevación.

La arquitectura combina un backbone de lenguaje gemma_2b con un componente de acción gemma_300m en bfloat16, y produce acciones en espacio de articulaciones (joint space) mediante flow matching. El modelo opera a 30 Hz y genera chunks de 35 acciones (1,17 s) con 16 dimensiones de acción, de las cuales 14 son deltas respecto al estado actual y 2 son posiciones absolutas de pinza.

Es relevante como ejemplo de fine-tuning de un VLA sobre un robot concreto (OpenArm) para una tarea de manipulación específica, con un dataset de 56.033 frames y 80 episodios. El checkpoint final (step 4999) reporta éxito del 100% en 20 episodios de validación simulada, aunque el propio autor advierte que no es un test final imparcial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | pi05 (gemma_2b + gemma_300m, bfloat16) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | 200 tokens máximo |
| Tipos de cuantización | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | safetensors (pytorch/), JAX (params/) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi05, que combina un modelo de lenguaje gemma_2b con un módulo de acción gemma_300m. Las pérdidas configuradas son flow matching con peso 1.0, subtask con peso 0.0 y FAST con peso 0.0, lo que indica que el entrenamiento se centra exclusivamente en la generación de acciones mediante flow matching. El estado se introduce de forma discreta (discrete state input: True) y la longitud máxima de token es 200.

El entrenamiento se realizó sobre el dataset qualiadev/openarm-shelf-to-tote-varied-v6-train-20261114 (formato LeRobot v2.1), con 56.033 frames y 80 episodios. El fine-tune parte del checkpoint qualiadev/pi05-openarm-restock-sequences@727526e4 y se ejecutó hasta el step 4999. Las acciones se representan como deltas en espacio de articulaciones (máscara de delta 1111111011111110 sobre 16 dimensiones), con el servidor reconstruyendo los targets absolutos sumando el estado a cada delta. Las condiciones de recolección 1, 5, 6 y 12 se excluyeron del entrenamiento y la normalización, y se reutilizaron para validación del checkpoint.

## Capacidades

- Generación de acciones robóticas en espacio de articulaciones para el robot OpenArm (16 canales: 7 articulaciones + pinza por brazo).
- Control a 30 Hz con chunks de 35 acciones (1,17 s de horizonte).
- Procesamiento de tres cámaras RGB (base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb) como entrada visual.
- Condicionamiento por prompt de lenguaje: el servidor solo acepta el prompt exacto de entrenamiento ("Return the carton from the lower shelf to the source tote.").
- Ejecución de la tarea shelf-to-tote con posiciones iniciales variadas del brazo.
- Brazo izquierdo activo y brazo derecho estacionado (parked).
- No soporta tool calling, function calling ni razonamiento multi-paso general: es un modelo de política robótica especializado.

## Casos de uso

- Evaluación en simulación de manipulación shelf-to-tote: el modelo se usa con los entornos Newton y OVRTX para validar la política antes de cualquier despliegue físico, aprovechando que el autor solo garantiza resultados en simulación.
- Recogida de cartones en almacén simulado: la política devuelve un cartón del estante inferior a la tote de origen, adecuada para pipelines de logística simulada donde se prueba la robustez ante posiciones iniciales variadas del brazo.
- Generación de datos sintéticos de manipulación: al ejecutarse en simulación lockstep, puede producir trayectorias etiquetadas para aumentar datasets de robótica.
- Benchmark de fine-tuning de VLAs: sirve como referencia de cómo adaptar pi05 a un robot concreto (OpenArm) con un dataset pequeño (80 episodios) y evaluar la transferencia.
- Investigación en control en espacio de articulaciones: útil para estudiar la representación de acciones como deltas frente a targets absolutos, dado que el modelo expone explícitamente la máscara de delta y la reconstrucción en servidor.
- Pruebas de integración del servidor openpi: el modelo incluye checkpoint.json con todos los metadatos (nombres de estado, cámaras, crops, fps, prompts), lo que permite validar el pipeline de serving sin configuración adicional de bridge.

## Benchmarks y rendimiento

| Benchmark | Episodios | Métricas | q-sim | Timing |
|---|---|---|---|---|
| shelf-to-tote-settled-start-validation20-v1 arena-final-outcome-v1 | 20 puntuados, 0 inválidos | condition_01: 5 episodios, success_rate 1; condition_05: 5 episodios, success_rate 1; condition_06: 5 episodios, success_rate 1; condition_12: 5 episodios, success_rate 1 | unknown | lockstep |

El autor advierte que estas condiciones se excluyeron del entrenamiento y la normalización, pero se reutilizaron para validación del checkpoint, por lo que no constituyen un test final imparcial. No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 118,2 GB, lo que incluye pesos JAX y PyTorch; los pesos en bfloat16 de gemma_2b + gemma_300m sugieren un requisito de al menos varios GB, pero no se especifica.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: servidor openpi mediante `start_policy_server.sh` sobre pesos PyTorch (pytorch/). El autor indica que las revisiones sin pytorch/ requieren conversión JAX→PyTorch antes del serving.
- Latencia y throughput: control a 30 Hz, chunk de 35 acciones (1,17 s); no se proporcionan medidas de latencia por inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos comparables de la misma categoría (VLAs para manipulación robótica) con parámetros, contexto o rendimiento medibles.

## Limitaciones y advertencias

- Modelo exclusivamente de simulación: el autor declara que es un piloto simulation-only y que no hay validación en robot real.
- Solo brazo izquierdo activo; el brazo derecho permanece estacionado.
- Los inicios móviles son continuaciones en espacio libre con pinza abierta, no ejemplos de recuperación tras fallo de agarre.
- El servidor rechaza cualquier prompt distinto del prompt de entrenamiento exacto.
- Las condiciones de validación (1, 5, 6 y 12) se excluyeron del entrenamiento pero se reutilizaron para validación, por lo que el 100% de éxito reportado no es un test final imparcial.
- Licencia "other": no se especifican términos de uso comercial; debe consultarse el repositorio antes de cualquier uso en producción.
- Sesgos conocidos y riesgo de alucinación: no documentados en la información disponible; al ser un modelo de política, el riesgo se traduce en acciones incorrectas en entornos fuera de distribución.
- Idiomas soportados: no disponible; el condicionamiento por lenguaje se limita al prompt de entrenamiento.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/pi05-openarm-shelf-to-tote-varied-v6-20261114
- Modelo base: https://huggingface.co/qualiadev/pi05-openarm-restock-sequences
- Dataset de entrenamiento: https://huggingface.co/datasets/qualiadev/openarm-shelf-to-tote-varied-v6-train-20261114/tree/7fea169c7b811b7e83601f062c26ccab42a05ebb
- Repositorio de código openpi (referenciado en la model card): no disponible como enlace directo en la información proporcionada
