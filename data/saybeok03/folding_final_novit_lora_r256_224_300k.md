# saybeok03/folding_final_novit_lora_r256_224_300k

## Resumen

Este repositorio contiene una política de visión-lenguaje-acción (VLA) denominada `folding_final_novit_lora_r256_224_300k`, un ajuste fino del modelo base `lerobot/pi05_base` (π₀.₅ de Physical Intelligence) realizado con la librería LeRobot de Hugging Face. El modelo está especializado en una única tarea robótica de manipulación: doblar una camiseta correctamente ("Fold the T-shirt properly"), sobre un robot bimanual de tipo `bi_openarm_follower` equipado con tres cámaras (base, muñeca izquierda y muñeca derecha).

La relevancia de esta ficha no reside en el modelo en sí como modelo generativo de propósito general, sino como ejemplo de flujo de trabajo de imitación robótica: se parte de un VLA preentrenado para generalización en mundo abierto, se recogen 50 episodios de demostración (135 351 fotogramas a 30 FPS) y se ajusta la política durante 300 000 pasos con un LoRA de rango 256, según sugiere el nombre del repositorio. El resultado es una política de comportamiento que asigna observaciones multimodales (estado de 16 dimensiones y tres imágenes RGB de 224×224) a acciones de 16 dimensiones.

El modelo se distribuye con licencia Apache 2.0, en formato safetensors, con un tamaño de repositorio de 1,9 GB y cero descargas en el momento de la consulta. No se han publicado resultados de evaluación en robot real, por lo que su rendimiento efectivo en la tarea no está verificado de forma pública.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (pi05) de Physical Intelligence, implementación LeRobot |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; el ajuste se realizó con LoRA de rango 256 según el nombre del repo) |
| Idiomas soportados | no disponible (modelo orientado a robótica, no a generación de texto libre) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | bi_openarm_follower |
| Cámaras | base, left_wrist, right_wrist |
| Entrada `observation.state` | STATE, shape (16,) |
| Entrada `observation.images.*` | VISUAL, shape (3, 224, 224) por cámara |
| Salida `action` | ACTION, shape (16,) |
| Dataset de entrenamiento | saybeok03/full_folding_pi05_224 |
| Episodios / fotogramas | 50 episodios / 135 351 fotogramas a 30 FPS |
| Pasos de entrenamiento | 300 000 |
| Batch size | 32 |
| Optimizador | AdamW |
| Learning rate | 3,75e-05 |
| Semilla | 1000 |
| Versión de LeRobot | 0.6.1 |
| Tamaño del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de π₀.₅ (pi05), un VLA de Physical Intelligence diseñado para generalizar a entornos y situaciones no vistos durante el entrenamiento, evolucionando el π₀ original. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI de Physical Intelligence. La arquitectura combina un codificador visual (tres cámaras a 224×224), un codificador de estado propioceptivo de 16 dimensiones y un decodificador de acciones también de 16 dimensiones, siguiendo el paradigma de políticas de imitación condicionadas por lenguaje (la tarea se especifica como instrucción textual: "Fold the T-shirt properly").

El entrenamiento se realizó por imitación supervisada sobre el dataset `saybeok03/full_folding_pi05_224`, compuesto por 50 episodios y 135 351 fotogramas a 30 FPS de demostraciones de doblado de camiseta. La configuración reportada incluye 300 000 pasos, batch de 32, optimizador AdamW con learning rate 3,75e-05 y semilla 1000, sobre LeRobot 0.6.1. El nombre del repositorio (`lora_r256`) sugiere el uso de adaptación de bajo rango con r=256 sobre el modelo base, aunque la model card no detalla la configuración exacta del LoRA ni la composición del dataset más allá de la tarea. No se reportan datos sobre RLHF, DPO ni innovaciones técnicas adicionales en la información disponible.

## Capacidades

- Control robótico bimanual de manipulación: genera acciones de 16 dimensiones para un robot `bi_openarm_follower` a partir de observaciones multimodales.
- Percepción visual multi-cámara: procesa simultáneamente las vistas base, muñeca izquierda y muñeca derecha a resolución 224×224.
- Condicionamiento por instrucción en lenguaje natural: la tarea se especifica mediante un prompt textual ("Fold the T-shirt properly").
- Ejecución de una tarea especializada de plegado de camiseta, aprendida por imitación de 50 demostraciones.
- Integración con el ecosistema LeRobot: comandos `lerobot-rollout` y `lerobot-train` para despliegue y reentrenamiento.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general, código, matemáticas, visión general, audio ni modo thinking.

## Casos de uso

- Automatización de plegado de ropa en laboratorio: desplegar la política sobre un `bi_openarm_follower` con las tres cámaras calibradas para ejecutar la tarea de doblado en un entorno controlado, usando `lerobot-rollout` con `--strategy.type=base`.
- Base para ajuste fino en nuevas tareas de manipulación: partir de `lerobot/pi05_base` y reentrenar con un dataset propio siguiendo la configuración reportada (300 000 pasos, batch 32, AdamW a 3,75e-05) para tareas como plegado de otras prendas o clasificación de objetos.
- Investigación en imitación robótica: utilizar el par política-dataset como referencia reproducible de un pipeline completo de recogida de datos (50 episodios, 135 351 fotogramas) y entrenamiento con LeRobot 0.6.1.
- Evaluación de técnicas de adaptación eficiente: el nombre `lora_r256` sugiere un ajuste con LoRA de rango 256 sobre el VLA base, útil para estudiar el compromiso entre capacidad de especialización y coste de entrenamiento.
- Prototipado de estaciones de doblado en entornos domésticos o de lavandería: la política consume estado de 16 dimensiones y tres cámaras, un hardware asequible comparado con configuraciones de más sensores.
- Docencia y formación en robótica de manipulación: el repositorio incluye instrucciones de despliegue y entrenamiento reproducibles, adecuadas para cursos prácticos de aprendizaje por imitación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No se reportan tasas de éxito en robot real, número de ensayos ni condiciones de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 1,9 GB en safetensors, lo que da una cota inferior del peso de los pesos, pero no se especifica el número de parámetros ni el consumo en GPU.
- GPU recomendadas: no disponible. El comando de entrenamiento de la model card emplea `--policy.device=cuda`, sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? No disponible. Dado el tamaño del repositorio (1,9 GB) es plausible que quepa en GPUs de consumo con suficiente VRAM, pero no hay confirmación en la documentación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles. La política opera a 30 FPS según la tasa de captura del dataset, pero no se reporta latencia de inferencia medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| saybeok03/folding_final_novit_lora_r256_224_300k | no disponible | no disponible | Plegado de camiseta (bi_openarm_follower) | Apache 2.0 | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | VLA base para generalización en mundo abierto | no disponible en la información | Hugging Face (modelo base) |
| π₀ (pi0) de Physical Intelligence | no disponible | no disponible | VLA predecesor de π₀.₅ | no disponible en la información | OpenPI (open source) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a la relación de derivación (este modelo es un ajuste fino de `lerobot/pi05_base`, que a su vez implementa π₀.₅) y a la licencia declarada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada para una única tarea ("Fold the T-shirt properly") y un único tipo de robot (`bi_openarm_follower`); no se espera que generalice a otras tareas, objetos o morfologías sin reentrenamiento.
- Sin evaluación publicada: no hay tasas de éxito ni ensayos en robot real, por lo que el rendimiento efectivo es desconocido.
- Dataset pequeño: 50 episodios y 135 351 fotogramas son una base limitada; la política puede sobreajustar a las condiciones de iluminación, posiciones de objeto y configuración de cámara del dataset.
- Dependencia de calibración: las cámaras deben coincidir con los nombres y la configuración de las observaciones de entrenamiento (`base`, `left_wrist`, `right_wrist`) y el robot debe estar calibrado; desviaciones degradan el comportamiento.
- Riesgo de alucinación en el sentido de acciones erróneas o inseguras: como toda política de imitación, puede producir trayectorias no vistas que no completen la tarea o que colisionen con objetos.
- Idiomas: no se documenta soporte multilingüe; la instrucción de tarea está en inglés y no hay evidencia de que el condicionamiento funcione en castellano.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el modelo base `lerobot/pi05_base` y la implementación OpenPI pueden tener condiciones adicionales que conviene verificar antes de un despliegue comercial.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa del repositorio.
- Fecha de creación futura (2026-12-04) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de confiar en él para producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/saybeok03/folding_final_novit_lora_r256_224_300k
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/saybeok03/full_folding_pi05_224
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=saybeok03/full_folding_pi05_224
- Blog de π₀.₅: https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía LeRobot pi05: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
