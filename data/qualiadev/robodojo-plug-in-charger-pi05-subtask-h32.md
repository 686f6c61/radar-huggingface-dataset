# qualiadev/robodojo-plug-in-charger-pi05-subtask-h32

## Resumen

Robodojo-plug-in-charger-pi05-subtask-h32 es un fine-tune del modelo vision-language-action pi0.5 (pi05) desarrollado por qualiadev sobre la base `lerobot/pi05_base`. Está especializado en una única tarea de manipulación robótica: enchufar un cargador en una regleta, ejecutada por un robot bimanual dual ARX X5 dentro del simulador Isaac Sim, como parte del banco de pruebas RoboDojo. El modelo genera primero el subtask actual y después la secuencia de acciones (arquitectura jerárquica), y se entrenó sobre 100 demostraciones expertas (23.115 frames).

La relevancia es acotada y muy específica: sirve como referencia de política de investigación (q-research) para comparar métodos en RoboDojo, no como modelo de propósito general. Emplea acciones en espacio de articulaciones (joint space) con deltas respecto al estado actual, un chunk de 32 acciones a 25 Hz y tres cámaras (cabeza y dos muñecas). El checkpoint publicado corresponde al paso 9999 de entrenamiento.

No se trata de un modelo de lenguaje ni de un VLA desplegable en hardware real: el propio autor advierte que es solo simulación, una sola tarea y que no debe usarse en robots físicos. Su interés técnico reside en la receta de fine-tuning jerárquica sobre pi05 y en la integración con el servidor de políticas de openpi.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (vision-language-action; gemma_2b + gemma_300m, bfloat16) |
| Parametros totales | no disponible (componentes: Gemma 2B + Gemma 300M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 tokens maximos |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (condicionado a prompts en ingles) |
| Licencia | other |
| Formato de pesos | safetensors (PyTorch) y JAX (`params/`) |
| Acciones | chunk de 32 pasos, 14 dimensiones, delta mask `11111101111110` |
| Frecuencia de control | 25 Hz (chunk de 1,28 s) |
| Camaras | `base_0_rgb`, `left_wrist_0_rgb`, `right_wrist_0_rgb` |
| Robot | dual ARX X5 (bimanual) |
| Tamano del repo | 122,7 GB |
| Paso de entrenamiento | 9999 |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi05_base`, un VLA que combina un backbone de lenguaje Gemma 2B con un componente Gemma 300M, y añade una cabeza de acciones entrenada con flow matching (peso 1.0). La variante es jerárquica: primero predice el subtask actual y después genera las acciones, con una pérdida de subtask de peso 0.15 y FAST en 0.0. La entrada de estado es discreta (discrete state input) y la longitud máxima de token es 200.

El fine-tuning se realizó sobre el dataset `qualiadev/robodojo-plug-in-charger` (LeRobot v2.1), con 100 episodios expertos y 23.115 frames, durante 10.000 pasos con batch 32 (aproximadamente 13,8 épocas). Las acciones se representan en espacio de articulaciones: el dataset almacena posiciones absolutas y el modelo predice un chunk de 32 acciones donde 12 dimensiones son deltas respecto al estado consultado y las dos pinzas son objetivos absolutos; el servidor reconstruye los objetivos absolutos sumando el estado. Los hiperparámetros parten de la receta de robot real `ml-391-smallbox-subtask-h32-a100`. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación jerárquica de subtask y acciones para una tarea de manipulación concreta (enchufar cargador en regleta).
- Control bimanual en espacio de articulaciones con 14 dimensiones (6 por brazo más pinza).
- Percepción multimodal con tres cámaras: cabeza (`base_0_rgb`) y dos muñecas (`left_wrist_0_rgb`, `right_wrist_0_rgb`).
- Predicción de chunks de 32 acciones a 25 Hz para control a corto plazo.
- Condicionamiento estricto a un prompt: el servidor rechaza cualquier prompt distinto de "Plug the charger into the power strip.".
- No soporta tool calling, function calling, agentes multi-paso ni capacidades multilingües; no es un modelo de texto general.
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera de la política robótica.

## Casos de uso

- Benchmark de políticas en RoboDojo: se usa como referencia fija para comparar el rendimiento de otras políticas q-research en la tarea plug_in_charger dentro del simulador, gracias a su checkpoint reproducible y a los prompts documentados.
- Evaluación de recetas de fine-tuning jerárquico: permite medir el efecto de la predicción de subtask (peso 0.15) frente a políticas planas sobre la misma base pi05.
- Pruebas de integración del servidor openpi: el `checkpoint.json` anuncia automáticamente nombres de estado, cámaras, recortes, fps y prompts, lo que facilita validar el pipeline `start_policy_server.sh` sin configuración de bridge.
- Estudio de representación de acciones en joint space: sirve para analizar el uso de deltas respecto al estado frente a objetivos absolutos en tareas de inserción.
- Reproducción de experimentos de simulación: con el dataset y la revisión de código fijados, permite replicar el entrenamiento y el checkpoint paso 9999 en Isaac Sim.
- Docencia e investigación en VLA: como ejemplo documentado de conversión JAX→PyTorch y de despliegue de políticas pi05 en un simulador con robot dual ARX X5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Evaluation: Not evaluated" y el directorio `eval/` solo contiene resultados cuando el modelo ha sido evaluado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; los pesos se distribuyen en bfloat16 y el repo ocupa 122,7 GB, por lo que se requiere almacenamiento amplio y GPU con memoria suficiente para Gemma 2B más el componente de 300M.
- GPU recomendadas: no disponible; la receta de entrenamiento de referencia se denomina `a100`, lo que sugiere A100 para entrenamiento, pero no se confirma hardware de inferencia.
- ¿Cabe en GPU de consumo? No disponible; no se documenta.
- Opciones de despliegue: servidor de políticas de openpi (`policies/openpi/start_policy_server.sh`) con pesos PyTorch en `pytorch/`; las revisiones sin `pytorch/` requieren conversión JAX→PyTorch previa.
- Latencia y throughput: no disponibles; solo se conoce la frecuencia de control de 25 Hz y el chunk de 32 acciones (1,28 s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robodojo-plug-in-charger-pi05-subtask-h32 | Gemma 2B + 300M | 200 tokens | Enchufar cargador (simulación, dual ARX X5) | other | Hugging Face (repo de 122,7 GB) |
| lerobot/pi05_base | Gemma 2B + 300M | no disponible | VLA base generalista | no disponible | Hugging Face |
| Otras políticas de RoboDojo | no disponible | no disponible | Tareas del benchmark RoboDojo | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: entrenado y pensado para Isaac Sim; el autor advierte explícitamente de no desplegarlo en hardware real.
- Una única tarea y un único prompt: el servidor rechaza cualquier prompt distinto de "Plug the charger into the power strip.".
- Entrenado con solo 100 demostraciones expertas, lo que limita la generalización dentro de la propia tarea.
- Sin evaluar: no hay resultados de benchmarks publicados, por lo que se desconoce su tasa de éxito.
- Sesgos conocidos: no documentados; al derivar de un dataset de simulación concreto, hereda las distribuciones y artefactos del simulador.
- Riesgo de alucinación: no aplica en el sentido textual, pero la política puede generar acciones no válidas fuera de la distribución de entrenamiento.
- Idiomas: no disponible; el condicionamiento es en inglés y no se documenta soporte multilingüe.
- Licencia "other": no se detallan términos de uso comercial; debe consultarse antes de cualquier uso productivo.
- El repo es muy grande (122,7 GB) y las revisiones sin carpeta `pytorch/` requieren conversión antes de servirse.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robodojo-plug-in-charger-pi05-subtask-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/qualiadev/robodojo-plug-in-charger/tree/5a4436c68111a864fb1916f46e0f3997b52e9c58
- Repositorio de código openpi (referenciado en la model card): no disponible como URL en la información proporcionada
