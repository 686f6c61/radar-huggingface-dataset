# zhengye8/ecse552-act-lapa-A

## Resumen

ecse552-act-lapa-A es un checkpoint de política robótica basado en ACT (Action Chunking with Transformers), el método de imitación por troceado de acciones publicado por Tony Zhao y colaboradores en 2023. Lo publica el usuario zhengye8 en el contexto del proyecto de la asignatura ECSE 552 de la Universidad McGill, titulado *Learning to Manipulate a New Object from Action-Free Videos* (aprendizaje de manipulación de un objeto nuevo a partir de vídeos sin acciones). El modelo no introduce modificaciones en la arquitectura original de ACT: es un entrenamiento concreto sobre el dataset Autobrik/ecse552-ocbench-block, orientado a una tarea de manipulación concreta.

La relevancia es acotada y de carácter académico. No se trata de un modelo de lenguaje ni de un modelo fundacional de robótica, sino de una política de control entrenada para un entorno y un conjunto de demostraciones específicos. Su interés radica en que ilustra el flujo completo de imitación con ACT adaptado a un escenario de investigación: imágenes como única entrada, acciones absolutas de articulaciones, episodios de longitud variable y acción troceada de 20 pasos a 10 Hz.

El repositorio ocupa 1,3 GB y contiene múltiples ejecuciones organizadas por número de demostraciones y semilla, con checkpoints seleccionados por validación y metadatos de procedencia. La licencia es MIT y el pipeline declarado en Hugging Face es `robotics`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer de imitación con decodificador de troceado de acciones; implementación original de tonyzhaozh/act sin modificar |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible; ventana de observación de imágenes y horizonte de acción de 20 pasos a 10 Hz (2 s) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robótico, sin entrada ni salida de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.ckpt`: `policy_best.ckpt`, `policy_last.ckpt`, `selected.ckpt`), más `dataset_stats.pkl`, `act_run.json`, `history.json` y `provenance.json` |
| Entrada | imágenes únicamente (el estado del robot se pone a cero) |
| Dimension de acciones | 7 dimensiones, rellenadas con ceros hasta las 14 de la implementación original |
| Frecuencia y troceado | 20 pasos de acción a 10 Hz (2 s), equivalente a los 100 pasos a 50 Hz de ACT |
| Tipo de acciones | objetivos absolutos de articulaciones |
| Dataset de entrenamiento | Autobrik/ecse552-ocbench-block, revisión `e3d9dc6c4a97d3fe51d86837b86c5ae4ea54a7de` |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

La arquitectura es ACT en su versión original, sin modificaciones respecto al repositorio de referencia. ACT combina un codificador visual (backbone tipo ResNet) con un transformer que predice un trozo de acciones futuras en lugar de una única acción por paso, lo que reduce el error de acumulación típico de las políticas de imitación y suaviza la ejecución. El modelo consume imágenes y, en la formulación estándar, el estado de las articulaciones; en este entrenamiento el estado se anula y la política depende solo de la observación visual.

Las adaptaciones respecto a ACT son de integración con el proyecto, no de arquitectura: episodios de longitud variable, acciones de 7 dimensiones rellenadas con ceros hasta las 14 de la implementación original, troceado de 20 pasos a 10 Hz para cubrir el mismo horizonte temporal de 2 s que ACT consigue con 100 pasos a 50 Hz, y acciones expresadas como objetivos absolutos de articulaciones. El dataset de entrenamiento es Autobrik/ecse552-ocbench-block, y el modelo se ejecuta sobre varias colecciones de datos (etiquetas oracle para la variante (d) y objetivos pseudo-etiquetados para (b)/(c)), listadas en el fichero `act_run.json` bajo `data.collections`. No se dispone de información sobre el número de tokens, la composición exacta del dataset, ni sobre si se aplicaron etapas de RLHF o DPO, algo por otra parte ajeno a este tipo de política.

Cada directorio `n<demos>/seed<k>/` contiene una ejecución independiente: `policy_best.ckpt` (menor pérdida de validación), `policy_last.ckpt`, `selected.ckpt` (el mejor de los dos según rollouts de validación en el dominio fuente, y el evaluado en test), `dataset_stats.pkl` con las estadísticas de normalización, `act_run.json` con argumentos, partición y datos, `history.json` con las pérdidas por época y `provenance.json`. La carga se realiza con `action_free.act_original.ActPolicy("n300/seed0/selected.ckpt", device)`.

## Capacidades

- Control robótico por imitación: genera secuencias de 20 acciones absolutas de articulaciones a partir de observaciones visuales, a 10 Hz.
- Manipulación de un objeto nuevo aprendida de vídeos sin acciones, mediante el flujo de etiquetado oracle o pseudo-etiquetado descrito en el proyecto.
- Ejecución sobre episodios de longitud variable, sin asumir horizontes fijos.
- Política puramente visual: no requiere el estado de las articulaciones como entrada, ya que se anula durante el entrenamiento.
- Múltiples ejecuciones disponibles por número de demostraciones y semilla, lo que permite analizar la variabilidad del aprendizaje y el efecto del volumen de datos.
- Selección de checkpoint basada en validación (`selected.ckpt`) para desplegar la variante con mejor rendimiento en rollouts.
- No soporta tool calling, function calling, razonamiento multi-paso simbólico, ni capacidades multilingües, de visión general o de audio.

## Casos de uso

- Reproducción de experimentos académicos: cargar `selected.ckpt` con `ActPolicy` y ejecutar rollouts en el entorno de referencia para replicar los resultados del proyecto ECSE 552.
- Estudio del efecto del número de demostraciones: comparar los directorios `n<demos>` para medir cómo escala el éxito de la política con el volumen de datos de imitación.
- Análisis de variabilidad entre semillas: usar los distintos `seed<k>` para cuantificar la estabilidad del entrenamiento de ACT en una tarea de manipulación concreta.
- Aprendizaje a partir de vídeos sin acciones: servir de base para evaluar la calidad de las pseudo-etiquetas frente a las etiquetas oracle en las variantes (b)/(c) del proyecto.
- Docencia y formación en robótica: ejemplo completo y reproducible de un pipeline de imitación con ACT, con checkpoints, estadísticas de normalización e historial de pérdidas incluidos.
- Punto de partida para ajuste fino: reentrenar o adaptar la política a un objeto o entorno distinto usando el mismo código y configuración (`configs/act_lapa_A.toml`, `src/action_free/act_original.py`).
- Comparación de estrategias de selección de checkpoint: analizar `policy_best.ckpt` frente a `policy_last.ckpt` y su relación con el rendimiento en test.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de acción ni comparaciones numéricas con otras políticas; únicamente describe la organización de las ejecuciones y los ficheros de resultados (`history.json`, `selection.json`).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio pesa 1,3 GB e incluye varios checkpoints, por lo que un único checkpoint es sustancialmente menor. Una política ACT típica con backbone ResNet y transformer de troceado cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo, una RTX 3090, RTX 4090 o superior es suficiente; para entrenamiento conviene una A100 o H100 si se procesan lotes grandes de imágenes.
- GPU de consumo: sí, previsiblemente en tarjetas con 8-24 GB de VRAM, aunque el dato no está confirmado en la información disponible.
- Opciones de despliegue: carga mediante PyTorch con `action_free.act_original.ActPolicy`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La política está pensada para operar a 10 Hz, lo que fija un presupuesto de 100 ms por paso de control.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ecse552-act-lapa-A | no disponible | troceado de 20 pasos a 10 Hz | Manipulación concreta sobre Autobrik/ecse552-ocbench-block | MIT | Hugging Face (zhengye8) |
| ACT original (tonyzhaozh/act) | no disponible | troceado de 100 pasos a 50 Hz | Imitación general en tareas ALOHA | MIT | GitHub |
| Diffusion Policy | no disponible | horizonte configurable | Imitación visomotora con políticas de difusión | MIT | GitHub / papers |

No se dispone de datos de rendimiento comparables entre estas alternativas en la información proporcionada; la comparación se limita a arquitectura, horizonte de acción y licencia.

## Limitaciones y advertencias

- Modelo de propósito muy específico: entrenado para un único dataset y una única tarea; no generaliza a otros objetos, entornos o morfologías sin reentrenamiento.
- Dependencia exclusiva de imágenes: al anular el estado del robot, la política puede ser más frágil ante oclusiones, cambios de iluminación o variaciones de cámara.
- Sin datos publicados de tasa de éxito ni de robustez; no se puede afirmar su fiabilidad en producción.
- Riesgo de sobreajuste a las demostraciones y a las condiciones del dataset Autobrik/ecse552-ocbench-block.
- Las variantes con pseudo-etiquetas (b)/(c) pueden arrastrar errores de etiquetado que degraden la política frente a la variante oracle (d).
- Sin soporte de texto, tool calling ni razonamiento simbólico; no es un modelo de lenguaje y no debe evaluarse como tal.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; conviene conservar los avisos de copyright.
- El repositorio incluye múltiples checkpoints (1,3 GB en total); es necesario seleccionar explícitamente `selected.ckpt` para reproducir la evaluación en test.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhengye8/ecse552-act-lapa-A
- Dataset: https://huggingface.co/datasets/Autobrik/ecse552-ocbench-block
- ACT original: https://github.com/tonyzhaozh/act
- Código del proyecto: https://github.com/BrikHMP18/ecse-552-project
