# Panda512/rokae_smolvla_8epoch

## Resumen

rokae_smolvla_8epoch es un checkpoint de la familia SmolVLA (Small Vision-Language-Action) desarrollado por el usuario Panda512, orientado al control de un brazo robótico dual de la marca Rokae. Se distribuye como un delta de pesos (`delta_v1`, 664 MB en BF16 para el backbone y FP32 para proyecciones y codificador de condicionamiento) que debe aplicarse sobre la política base `lerobot/smolvla_base` para reconstruir el modelo completo. Corresponde a la época 8 de entrenamiento (paso 38.352) con un error de flow matching (`fm_mse`) de aproximadamente 0,010.

El modelo parte de SmolVLA, una arquitectura que combina un VLM (en este caso `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`) con un experto de acción entrenado mediante flow matching, y lo especializa para tareas de manipulación con dos brazos Rokae. La condicionamiento se realiza mediante 54 ranuras estructuradas de habilidad (arm/shared/skill/pos/obj) que se proyectan a 5 tokens de prefijo, más una frase descriptiva de la tarea.

Es relevante para quienes trabajan en robótica de manipulación con LeRobot: ofrece un punto de partida concreto para un robot dual-arm Rokae, con enmascaramiento de cámaras configurable y aislamiento de brazo inactivo, sobre una base de solo 346,3M parámetros entrenables. Al ser un delta y no un modelo autónomo, su valor práctico depende de disponer del bundle de inferencia `rokae_smolvla_1208` y del checkpoint base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (VLM SmolVLM2-500M + experto de acción con flow matching) |
| Parametros totales | no disponible (346,3M parámetros entrenables) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16 + FP32) |
| Idiomas soportados | no disponible (condicionamiento por frase de tarea) |
| Licencia | no disponible |
| Formato de pesos | delta de checkpoint PyTorch (`delta_v1`, 664 MB) sobre `lerobot/smolvla_base` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura SmolVLA: un backbone VLM (SmolVLM2-500M-Video-Instruct, que aporta tokenizer y configuración) acoplado a un experto de acción que genera trayectorias mediante flow matching con `chunk_size = 40`. El entrenamiento se realizó con el VLM, la visión y el experto de acción descongelados (346,3M parámetros entrenables), batch efectivo de 32 (16x2) y 8 tareas de flow sobre el paquete `source_s`, compuesto por 1.000 segmentos y 153.394 fotogramas.

El condicionamiento combina 54 dimensiones de ranuras estructuradas de habilidad (arm/shared/skill/pos/obj) proyectadas a 5 tokens de prefijo con una frase de tarea a nivel de flow. Se aplica enmascaramiento de cámaras: las habilidades públicas (`approach`, `transport`) usan `public_all_p = 0.8` y en inferencia se enmascaran las 3 cámaras; las habilidades privadas usan un anidamiento `0.15 / 0.05`. Además, se aísla el brazo inactivo poniendo a cero sus 15 dimensiones de estado y calculando la pérdida solo sobre las 15 dimensiones del brazo ejecutor.

## Capacidades

- Generación de acciones robóticas de manipulación bimanual para un robot Rokae dual-arm.
- Condicionamiento por habilidad estructurada (arm/shared/skill/pos/obj) y por frase de tarea.
- Ejecución de 8 tareas de flow entrenadas sobre el paquete `source_s`.
- Aislamiento de brazo inactivo para control mono-brazo dentro de una política dual.
- Robustez parcial a oclusión de cámaras mediante enmascaramiento durante el entrenamiento.
- No dispone de capacidades de texto general, código, matemáticas, visión general ni tool calling: es una política visuomotora, no un LLM de propósito general.

## Casos de uso

- Manipulación bimanual en laboratorio: usar el checkpoint como punto de partida para tareas de recogida y transporte (`approach`, `transport`) con un Rokae dual-arm, aplicando el delta sobre `lerobot/smolvla_base` y ejecutando el bundle `rokae_smolvla_1208`.
- Control mono-brazo con política dual: gracias al aislamiento del brazo inactivo (estado zeroed y pérdida restringida al brazo ejecutor), puede emplearse en configuraciones donde solo un brazo actúa.
- Investigación en flow matching para robótica: sirve como referencia reproducible de un entrenamiento SmolVLA con condicionamiento estructurado y enmascaramiento de cámaras probabilístico.
- Evaluación de robustez a oclusión: el enmascaramiento `public_all_p = 0.8` permite estudiar el comportamiento del modelo cuando faltan cámaras en inferencia.
- Base para fine-tuning en tareas Rokae específicas: al ser un delta de 664 MB, es ligero de versionar y de reentrenar sobre el paquete `source_s`.
- Despliegue en pipelines LeRobot: se integra con la librería `lerobot` y los scripts `selfcheck.py` y `run.py` del bundle de inferencia para validación y ejecución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es el error de flow matching en la época 8: `fm_mse ≈ 0,010` (paso 38.352).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el checkpoint delta ocupa 664 MB y el modelo base SmolVLA parte de un VLM de 500M parámetros, por lo que se espera un consumo moderado, pero no se documenta.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no confirmado; por el tamaño del VLM base (500M) es plausible, pero no hay dato oficial.
- Opciones de despliegue: librería `lerobot` con los scripts `selfcheck.py` y `run.py` del bundle `rokae_smolvla_1208`; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política visuomotora).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rokae_smolvla_8epoch | 346,3M entrenables (delta) | no disponible | fm_mse ≈ 0,010 | no disponible | Hugging Face (delta) |
| lerobot/smolvla_base | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| HuggingFaceTB/SmolVLM2-500M-Video-Instruct | 500M (VLM) | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks ni de licencia de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Es un delta de checkpoint, no un modelo autónomo: requiere `lerobot/smolvla_base` (revisión `c83c3163b8ca9b7e67c509fffd9121e66cb96205`) y el bundle `rokae_smolvla_1208` para funcionar.
- Licencia no especificada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de desplegarlo en producción.
- Entrenado exclusivamente sobre el paquete `source_s` (1.000 segmentos, 153.394 fotogramas, 8 tareas): su generalización fuera de esas tareas y del robot Rokae es incierta.
- Sin información sobre sesgos, alucinación o limitaciones idiomáticas; al ser una política visuomotora, el riesgo relevante es la ejecución de acciones incorrectas fuera de distribución.
- El enmascaramiento de cámaras en inferencia (3 cámaras enmascaradas para habilidades públicas) puede degradar el rendimiento si la configuración real de sensores difiere de la de entrenamiento.
- Sin benchmarks publicados: la única métrica disponible es el `fm_mse` de entrenamiento, que no garantiza el éxito en tareas reales.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Panda512/rokae_smolvla_8epoch
- Modelo base de política: https://huggingface.co/lerobot/smolvla_base
- VLM de referencia: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
