# qualiadev/robodojo-deposit-coin-pi05-subtask-stateafter-h32

## Resumen

`qualiadev/robodojo-deposit-coin-pi05-subtask-stateafter-h32` es un fine-tune experimental de pi0.5 (pi05), el modelo vision-language-action (VLA) de Physical Intelligence, adaptado por el autor qualiadev para la tarea `deposit_coin` del simulador RoboDojo. El modelo parte de `lerobot/pi05_base` y se ha entrenado sobre 100 demostraciones expertas (18.366 fotogramas) capturadas en Isaac Sim con un robot dual ARX X5, con el objetivo declarado de servir como referencia ("benchmark") para evaluar políticas de investigación en RoboDojo.

La variante "subtask-stateafter" es una arquitectura jerárquica: primero genera el subtask actual a partir de las imágenes y la tarea sin el estado del robot, y después predice las acciones incorporando el estado. Las acciones se representan en espacio de articulaciones como deltas respecto al estado actual, con chunks de 32 pasos a 25 Hz (1,28 s). La arquitectura subyacente combina gemma_2b y gemma_300m en bfloat16, con pérdidas de flow matching y subtask.

Se trata de un artefacto de investigación muy específico: un único prompt, un único robot simulado, sin evaluación publicada y con licencia "other". Su relevancia es acotada, como checkpoint de referencia reproducible dentro del ecosistema RoboDojo/openpi, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action), gemma_2b + gemma_300m en bfloat16 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | max token length 200 |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (condicionado a un prompt fijo en inglés) |
| Licencia | other |
| Formato de pesos | safetensors (PyTorch) y JAX `params/` |
| Modelo base | lerobot/pi05_base (fine-tune) |
| Biblioteca | openpi |
| Pipeline | robotics |
| Tarea | deposit_coin (RoboDojo, Isaac Sim) |
| Robot | dual_arx_x5 (cabeza + dos muñecas) |
| Espacio de acciones | articulaciones, deltas de 12 dims + 2 grips absolutos; ancho 14 (padding a 32) |
| Chunk de acciones | 32 pasos (1,28 s) a 25 Hz |
| Camaras | base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb |
| Perdidas | flow matching 1.0, subtask 0.15, FAST 0.0 |
| Tamano del repo | 122,8 GB |

## Arquitectura y entrenamiento

El modelo es un VLA pi05 basado en dos componentes Gemma (gemma_2b y gemma_300m) en bfloat16, con un cabezal de acciones entrenado mediante flow matching (peso 1.0) y una pérdida auxiliar de subtask (peso 0.15). La variante "stateafter" es jerárquica: el subtask se predice sin el estado del robot y las acciones se generan después incorporando el estado, siguiendo el esquema de los experimentos `*-subtask-stateafter-h32` de RoboTwin. El estado se introduce como entrada discreta y la longitud máxima de token es 200.

El entrenamiento se realizó sobre el dataset `qualiadev/robodojo-deposit-coin` (LeRobot v2.1, revisión `a62fd7cd0afbf3e69e58a80eccd663e0bb37635d`), con 100 episodios y 18.366 fotogramas, durante 10.000 pasos con batch 32 (aproximadamente 17,4 épocas). El checkpoint final corresponde al paso 9999. Los hiperparámetros parten de la receta de robot real `configs/ml-391-smallbox-subtask-h32-a100.yaml` y el código emplea la rama principal de q-research (`e9dc57ea6`) más un parche no confirmado (`openpi-stateafter.patch`); el autor advierte que debe servirse únicamente con el código de ese worktree. Las acciones se expresan en espacio de articulaciones: 12 dimensiones como delta respecto al estado en el fotograma consultado y los dos grippers como objetivos absolutos; el servidor recompone los objetivos absolutos sumando el estado a cada delta.

## Capacidades

- Generación de acciones robóticas en espacio de articulaciones para el robot dual ARX X5 (14 dimensiones: 6 articulaciones por brazo más dos grippers).
- Predicción jerárquica: generación del subtask actual a partir de imágenes y tarea, seguida de la predicción de acciones con el estado.
- Control a 25 Hz con chunks de 32 acciones (1,28 s de horizonte).
- Percepción multimodal con tres cámaras: vista de cabeza y dos muñecas.
- Condicionamiento por un único prompt de tarea fijo en inglés; el servidor rechaza cualquier otro prompt.
- No soporta tool calling ni function calling.
- No soporta agentes multi-paso fuera de la jerarquía subtask-acción descrita.
- Capacidades multilingües: no disponibles (prompt único en inglés).
- No dispone de thinking mode, visión general, audio ni otras capacidades especiales.

## Casos de uso

- Benchmark de políticas VLA en RoboDojo: sirve como referencia reproducible para comparar políticas de investigación en la tarea `deposit_coin` con el mismo robot y dataset, gracias al checkpoint fijado en el paso 9999 y a la configuración registrada en `checkpoint.json`.
- Evaluación de variantes jerárquicas: permite estudiar el efecto de colocar el estado después del subtask frente a otras variantes (por ejemplo, `subtask-h32`), ya que el autor lo plantea explícitamente como experimento comparativo.
- Investigación en representación de acciones: útil para analizar la formulación de deltas en espacio de articulaciones con máscara `11111101111110` y objetivos absolutos para los grippers.
- Reproducción de pipelines openpi: el repositorio incluye pesos JAX y PyTorch convertidos, lo que facilita validar el conversor JAX→PyTorch y el servidor de políticas de openpi en un caso concreto.
- Generación de datos sintéticos de referencia: las 100 demostraciones y el modelo entrenado pueden servir para estudiar la variabilidad de políticas entrenadas con pocos datos expertos en simulación.
- Estudio de robustez ante cambios de cámara o prompt: dado que el servidor fija los prompts y las cámaras, se puede medir el comportamiento del modelo ante entradas fuera de distribución dentro del simulador.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente "Not evaluated."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El modelo combina gemma_2b y gemma_300m en bfloat16, y el repositorio ocupa 122,8 GB, pero no se detalla la huella de memoria en ejecución.
- GPU recomendadas: no disponibles. La receta de hiperparámetros parte de una configuración etiquetada como A100, lo que sugiere entrenamiento en A100, pero no se confirma el hardware de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: servidor de políticas de openpi mediante `start_policy_server.sh` tras descargar el checkpoint; el autor indica que debe servirse con el código del worktree concreto (`e9dc57ea6` más el parche `openpi-stateafter.patch`).
- Latencia y throughput: no disponibles. El control opera a 25 Hz con chunks de 32 acciones, pero no se publican medidas de latencia real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robodojo-deposit-coin-pi05-subtask-stateafter-h32 | no disponible (gemma_2b + gemma_300m) | 200 tokens | deposit_coin, dual ARX X5, simulación | other | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | VLA base generalista | no disponible | Hugging Face (modelo base) |
| Otras variantes RoboTwin `*-subtask-stateafter-h32` | no disponible | no disponible | tareas RoboTwin | no disponible | no disponible en la información |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: entrenado y pensado para RoboDojo/Isaac Sim; el autor prohíbe explícitamente desplegarlo en hardware real.
- Una única tarea (`deposit_coin`) y un único prompt; el servidor rechaza cualquier prompt distinto del entrenado.
- Entrenado con solo 100 demostraciones expertas, lo que limita la generalización dentro del propio simulador.
- Sin evaluación publicada: no hay métricas de éxito ni comparaciones cuantitativas.
- Licencia "other": es necesario revisar los términos concretos antes de cualquier uso, incluido el comercial; no se especifican restricciones en la información disponible.
- Dependencia fuerte del código: requiere el worktree `q-research` con el parche `openpi-stateafter.patch`; otras revisiones sin `pytorch/` necesitan conversión previa antes de servirse.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al ser un modelo de acciones, el riesgo se traduce en acciones erróneas o inseguras en simulación.
- Idiomas: no disponible; el condicionamiento está fijado en inglés.
- Artefacto experimental con 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robodojo-deposit-coin-pi05-subtask-stateafter-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/qualiadev/robodojo-deposit-coin/tree/a62fd7cd0afbf3e69e58a80eccd663e0bb37635d
- Repositorio openpi (referenciado por la biblioteca y el servidor): no disponible en la información
- Paper de pi0.5 / pi05: no disponible en la información
- Blog o demo de RoboDojo: no disponible en la información
