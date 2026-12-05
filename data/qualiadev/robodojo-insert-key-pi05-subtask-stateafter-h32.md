# qualiadev/robodojo-insert-key-pi05-subtask-stateafter-h32

## Resumen

robodojo-insert-key-pi05-subtask-stateafter-h32 es un ajuste fino del modelo vision-language-action pi0.5 (pi05) desarrollado por el usuario qualiadev, orientado a la manipulación robótica bimanual en simulación. Se trata de un experimento de investigación que adapta el modelo base lerobot/pi05_base a una única tarea del simulador RoboDojo: insertar una llave en una cerradura con dos brazos ARX X5, empleando 100 demostraciones expertas (17.832 fotogramas) grabadas en Isaac Sim.

El modelo emplea una arquitectura jerárquica: primero predice el subtarea actual a partir de las imágenes y el prompt de tarea (sin estado del robot), y después genera una secuencia de acciones condicionada por el estado. La arquitectura interna combina gemma_2b y gemma_300m en bfloat16, con pérdidas de flow matching (1.0) y de subtarea (0.15). Genera trozos de 32 acciones en espacio articular a 25 Hz, con 14 dimensiones (12 en delta respecto al estado actual y 2 de pinza absolutas).

Es relevante como pieza de referencia para quien investiga políticas VLA jerárquicas y para la evaluación comparativa de políticas en RoboDojo. No obstante, es un checkpoint puramente experimental: solo simulación, una única tarea, sin evaluación publicada y sin validez demostrada en hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action jerárquica; gemma_2b + gemma_300m en bfloat16) |
| Parametros totales | no disponible (el modelo base pi05 no declara el recuento en la información proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; longitud máxima de token configurada: 200 |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; safetensors) |
| Idiomas soportados | no disponible (condicionado por prompts en inglés) |
| Licencia | other |
| Formato de pesos | safetensors (JAX en `params/` y PyTorch en `pytorch/` con `config.json`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de lerobot/pi05_base, una política VLA que combina un backbone de lenguaje gemma_2b con un componente gemma_300m. La variante entrenada aquí es jerárquica y de tipo "state after subtask": el prompt sigue el esquema `Task: ..; Subtask: <low>.;<eos>\nState: ..;\nAction: `, de modo que el subtarea se predice sin el estado del robot y las acciones se generan después incorporando el estado. La cabeza de acciones usa flow matching (peso 1.0) junto con una pérdida de subtarea (peso 0.15); la pérdida FAST está desactivada (0.0). La entrada de estado es discreta y la longitud máxima de token es 200.

El entrenamiento parte del dataset qualiadev/robodojo-insert-key (LeRobot v2.1, commit 0309c478), con 100 episodios y 17.832 fotogramas, durante 10.000 pasos con batch 32 (aproximadamente 17,9 épocas). El checkpoint final es el paso 9999. Las acciones se representan en espacio articular: 14 dimensiones (6 articulaciones por brazo más pinza), con máscara delta `11111101111110`, de modo que 12 dimensiones son deltas respecto al estado consultado y las pinzas son objetivos absolutos. El servidor reconstruye los objetivos absolutos sumando el estado a cada delta. La tasa de control es de 25 Hz y cada trozo cubre 32 acciones (1,28 s). El modelo consume tres cámaras (`base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb`) sin recorte adicional. No se documenta RLHF ni DPO.

## Capacidades

- Generación de acciones motoras bimanuales en espacio articular para el robot dual ARX X5 (14 dimensiones, trozos de 32 pasos).
- Predicción jerárquica de subtarea a partir de imágenes y prompt de tarea, sin estado del robot.
- Condicionamiento multimodal: tres vistas de cámara (contexto, muñeca izquierda, muñeca derecha) más prompt textual.
- Control a 25 Hz con horizonte de 1,28 s por trozo de acción.
- Seguimiento de una instrucción de tarea concreta ("Pick up the key, hand it over to the other hand, insert it into the keyhole, then turn it.").
- No soporta tool calling, function calling, agentes multietapa generales, visión fuera del dominio robótico ni capacidades de audio.
- Multilingüismo: no disponible; los prompts de entrenamiento están en inglés y el servidor rechaza cualquier prompt distinto del registrado.

## Casos de uso

- Evaluación de políticas en RoboDojo: sirve como referencia para comparar políticas de investigación en la tarea insert_key con el robot dual ARX X5 en Isaac Sim, gracias a que el servidor anuncia en su saludo todos los hechos de entrenamiento (nombres de estado, cámaras, fps, prompts).
- Estudio de políticas VLA jerárquicas: permite analizar el efecto de predecir el subtarea sin estado del robot (variante "state after subtask") frente a variantes planas, reutilizando el mismo dataset y configuración.
- Reproducción de experimentos de ajuste fino: el repositorio incluye `checkpoint.json`, pesos JAX y PyTorch, y estadísticas de normalización, lo que facilita repetir el entrenamiento desde el worktree y la revisión de código indicados.
- Desarrollo de bridges de simulación: el servidor lee la configuración del checkpoint y no requiere configuración de bridge, lo que simplifica la integración con entornos de evaluación propios.
- Pruebas de representación de acciones en espacio articular: el esquema de deltas con máscara `11111101111110` y reconstrucción absoluta en el servidor es un caso práctico para validar pipelines de control a 25 Hz.
- Docencia e investigación en manipulación bimanual simulada: como ejemplo acotado y reproducible de un pipeline completo (dataset LeRobot, entrenamiento openpi, servidor de política) para una única tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Evaluation: Not evaluated" y no incluye métricas de éxito en la tarea ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 122 GB, pero incluye pesos JAX y PyTorch duplicados, además de assets y estadísticas; el peso efectivo en inferencia no se declara.
- GPU recomendadas: no disponible. El entrenamiento usó una receta de referencia para A100 (`configs/ml-391-smallbox-subtask-h32-a100.yaml`), lo que sugiere A100 como plataforma de referencia, pero no se confirma el hardware de inferencia.
- ¿Cabe en GPU de consumo? no disponible; sin datos de tamaño efectivo de pesos no puede determinarse.
- Opciones de despliegue: servidor de política de openpi (`policies/openpi && CHECKPOINT=<dir>/pytorch ./start_policy_server.sh`), con pesos PyTorch convertidos desde JAX mediante el conversor de openpi.
- Latencia y throughput: no disponible; solo se conoce la tasa de control de 25 Hz y el horizonte de 32 acciones (1,28 s) del lado de la política.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robodojo-insert-key-pi05-subtask-stateafter-h32 | no disponible (base pi05) | máx. 200 tokens | insert_key, dual ARX X5, simulación | other | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | política VLA general (base) | no disponible | Hugging Face |
| Otras variantes pi05 de RoboDojo (p. ej. robodojo-subtask-h32) | no disponible | no disponible | insert_key, dual ARX X5 | no disponible | mencionadas en la configuración, sin enlace directo |

No se dispone de datos de rendimiento comparado entre estas variantes; la comparación se limita a la configuración de entrenamiento y al esquema de prompting.

## Limitaciones y advertencias

- Solo simulación: entrenado y pensado para RoboDojo/Isaac Sim; no se ha probado en ningún robot real y la model card advierte explícitamente de no desplegarlo en hardware.
- Una única tarea y un único prompt: el servidor rechaza cualquier prompt distinto del registrado; no hay generalización a otras instrucciones.
- Dataset pequeño: 100 demostraciones expertas y 17.832 fotogramas, con riesgo de sobreajuste a la distribución de la simulación.
- Sin evaluación: no hay métricas de éxito publicadas, por lo que se desconoce su rendimiento real incluso en la tarea objetivo.
- Licencia "other": no se detallan los términos; es necesario revisar las condiciones antes de cualquier uso, incluido el comercial.
- Dependencia de código no fusionado: requiere el worktree y el parche `openpi-stateafter.patch` (revisión `e9dc57ea6268bd0d92af1b975f76876363b49d5f-dirty`); servir con otro código puede romper la coherencia del formato de prompt y de acciones.
- Riesgo de alucinación y sesgos: no documentados; al ser una política de acciones, el riesgo se manifiesta como acciones incorrectas o inseguras en simulación.
- Idiomas: no disponible; los prompts están en inglés.
- Conversión de pesos: las revisiones sin carpeta `pytorch/` requieren conversión JAX→PyTorch antes de servirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robodojo-insert-key-pi05-subtask-stateafter-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/qualiadev/robodojo-insert-key/tree/0309c47832c19a1feaee5b8b882f3121dfdd5f71
