# Panda512/rokae_smolvla_source_o_6epoch

## Resumen

`rokae_smolvla_source_o_6epoch` es un checkpoint de política robótica (vision-language-action, VLA) publicado por el usuario Panda512 en Hugging Face. Se trata de un *delta checkpoint* en formato `delta_v1` (backbone en BF16 y proyecciones en FP32, 664 MiB) que representa el estado del modelo en la época 6 de entrenamiento (paso 29.562, con un error `fm_mse ≈ 0,0143`) de una política SmolVLA para un robot de doble brazo Rokae.

El modelo se construye sobre `lerobot/smolvla_base` (revisión `c83c3163b8ca9b7e67c509fffd9121e66cb96205`) y utiliza como tokenizador y configuración de VLM `HuggingFaceTB/SmolVLM2-500M-Video-Instruct`. Está pensado para control robótico de manipulación, no para generación de texto general, y se distribuye dentro del ecosistema LeRobot, por lo que su uso requiere el *bundle* de inferencia `rokae_smolvla_1208`.

Su relevancia es acotada: es un artefacto de investigación asociado a un paquete de datos concreto (`source_o`), sin model card extensa, sin benchmarks publicados y sin licencia declarada. Resulta útil para reproducir el entrenamiento de una política VLA ligera sobre un robot Rokae de dos brazos, pero no es un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action) sobre SmolVLM2-500M-Video-Instruct; backbone VLM + Vision + Action Expert |
| Parametros totales | no disponible (346,2M parametros entrenables reportados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; checkpoint en BF16 (backbone) y FP32 (proyecciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | delta checkpoint `delta_v1` (664 MiB); se usa como `epoch_006.pt` con el bundle `rokae_smolvla_1208` |

## Arquitectura y entrenamiento

La política sigue la arquitectura SmolVLA de LeRobot: un modelo de visión-lenguaje (SmolVLM2-500M-Video-Instruct) que actúa como backbone, combinado con un codificador visual y un *Action Expert* que genera las acciones. En este checkpoint el VLM, la visión y el Action Expert están descongelados, con 346,2M parámetros entrenables. La salida se produce en *chunks* de 40 acciones (`chunk_size = 40`).

El entrenamiento se realizó sobre el paquete `source_o`: 200 flujos continuos, 157.663 fotogramas y 8 tareas de manipulación, sin segmentación por habilidades. El condicionamiento es únicamente una frase de tarea a nivel de flujo (`cond_dim = 0`, sin *slots* estructurados). No se aplica *dropout* aleatorio de cámaras; solo se oculta la cámara de muñeca del brazo inactivo. Además, se aísla el brazo inactivo poniendo a cero sus 15 dimensiones de estado y calculando la pérdida solo sobre las 15 dimensiones del brazo que ejecuta. El entrenamiento usó un *batch* efectivo de 32 (16x2). El checkpoint corresponde a la época 6 (paso 29.562) con `fm_mse ≈ 0,0143`.

## Capacidades

- Control robótico de manipulación de doble brazo sobre un robot Rokae, con 15 dimensiones de estado por brazo.
- Ejecución de 8 tareas de flujo continuo definidas por una frase de tarea.
- Aislamiento de brazo: el modelo puede operar con un solo brazo activo mientras el otro permanece inactivo (estado a cero y cámara de muñeca oculta).
- Generación de acciones en *chunks* de 40 pasos.
- Condicionamiento por lenguaje natural a nivel de tarea (frase de tarea), sin *slots* estructurados.
- No se documentan capacidades de tool calling, agentes multi-paso, visión general, audio ni modo *thinking*.

## Casos de uso

- Reproducción de experimentos de SmolVLA: cargar `epoch_006.pt` con el bundle `rokae_smolvla_1208` y ejecutar `selfcheck.py --policy s0` para validar que la política se inicializa y produce acciones coherentes antes de desplegarla.
- Manipulación de doble brazo en laboratorio: usar el modelo para ejecutar tareas de flujo continuo sobre un Rokae, aprovechando el aislamiento de brazo para tareas de un solo brazo mientras el otro queda inactivo.
- Comparación de checkpoints intermedios: evaluar el estado en época 6 frente a otras épocas del mismo entrenamiento para estudiar la curva de aprendizaje (`fm_mse`) y el efecto del sobreajuste.
- Investigación en condicionamiento por lenguaje: al usar solo una frase de tarea (`cond_dim = 0`), sirve para estudiar cómo afecta la ausencia de *slots* estructurados al rendimiento en tareas de manipulación.
- *Baseline* de referencia: como *baseline* de flujo único nativo (`source_o`) para comparar con variantes con segmentación por habilidades o condicionamiento estructurado.
- Validación de *pipelines* de LeRobot: integrar el checkpoint en flujos de entrenamiento e inferencia de LeRobot para probar la compatibilidad del formato `delta_v1` y del *bundle* de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado es el error de entrenamiento `fm_mse ≈ 0,0143` en el paso 29.562 (época 6), que no es comparable con métricas estándar de benchmarks.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El checkpoint ocupa 664 MiB en disco, pero el modelo base SmolVLM2-500M y el Action Expert requieren memoria adicional; se estima que cabe en GPU de consumo, aunque no hay cifras oficiales.
- GPU recomendadas: no disponible. Por el tamaño del backbone (500M) es plausible su ejecución en GPUs de consumo tipo RTX 3090/4090, pero no está confirmado en la información proporcionada.
- Cabe en GPU de consumo: probablemente sí, sin cifras confirmadas.
- Opciones de despliegue: LeRobot con el bundle `rokae_smolvla_1208` (`selfcheck.py`, `run.py`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de política.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rokae_smolvla_source_o_6epoch | no disponible (346,2M entrenables) | no disponible | `fm_mse ≈ 0,0143` (entrenamiento) | no disponible | Hugging Face (repo 0,7 GB) |
| lerobot/smolvla_base | ~500M (VLM base) | no disponible | no disponible | no disponible | Hugging Face |
| Otras políticas VLA de LeRobot (p. ej. variantes SmolVLA) | variable | no disponible | no disponible | variable | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Modelo específico de un robot y un paquete de datos (`source_o`); no es transferible directamente a otros robots o tareas sin reentrenamiento.
- Sin licencia declarada: no se puede asumir uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Sin benchmarks publicados: el único indicador es el error de entrenamiento, que no garantiza buen rendimiento en el robot real.
- Entrenado solo con frases de tarea a nivel de flujo (`cond_dim = 0`), lo que limita la generalización a instrucciones más complejas o estructuradas.
- Riesgo de sobreajuste a las 8 tareas y 200 flujos del paquete de entrenamiento.
- No se documentan sesgos, idiomas ni comportamiento fuera de distribución; se desconoce su robustez ante cambios de iluminación, posición de cámara o configuración del robot.
- Requiere el bundle de inferencia `rokae_smolvla_1208` y el formato `delta_v1`; no es un checkpoint autónomo en formato estándar (safetensors/GGUF).
- Repo con 0 descargas y 0 likes en el momento de la consulta: sin validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Panda512/rokae_smolvla_source_o_6epoch
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- VLM tokenizador/config: https://huggingface.co/HuggingFaceTB/SmolVLM2-500M-Video-Instruct
- LeRobot (librería): https://github.com/huggingface/lerobot
