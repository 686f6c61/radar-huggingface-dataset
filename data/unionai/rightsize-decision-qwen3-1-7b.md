# unionai/rightsize-decision-qwen3-1.7b

## Resumen

RightSize decision model (`jev-pointer`) es un adaptador LoRA sobre el torso de Qwen3-1.7B desarrollado por UnionAI para una tarea muy concreta: decidir, en una sola pasada hacia delante, la petición de memoria, la petición de CPU y la asignación de GPU (o ninguna) de un pod de Kubernetes a partir del código de la tarea, su pod spec, sus entradas y el histórico de ejecuciones previas. No es un modelo generativo de propósito general: es un clasificador de decisión supervisado entrenado con entropía cruzada sobre las celdas de etiqueta del benchmark RightSize Bench (release k8s-2), y se publica como adaptador PEFT junto con un script de inferencia propio (`rightsize_pointer.py`).

La arquitectura combina el torso de Qwen3-1.7B (sin la cabeza del modelo de lenguaje) con un adaptador LoRA de rango 16 y alpha 32 aplicado a todas las proyecciones, más una cabeza de tipo pointer network por eje. El prompt termina con el bloque de opciones de cada eje y la cabeza compara el estado oculto del último token del prompt con el de cada opción mediante proyecciones query/key de 2.048 a 256 dimensiones, de modo que el modelo puntúa los candidatos escritos en su propio contexto. Las temperaturas por eje se ajustaron en el split de validación (memoria 1,09; CPU 1,04; GPU 1,04).

Su relevancia es acotada pero práctica: el sobredimensionamiento de peticiones en clústeres Kubernetes es un problema de coste recurrente, y este modelo aborda el "rightsizing" como una decisión de clasificación tabular con regret como métrica, no como generación de texto. El repositorio ocupa 0,2 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3-1.7B (torso sin cabeza LM) + adaptador LoRA (rango 16, alpha 32, todas las proyecciones) + cabezas pointer por eje |
| Parametros totales | no disponible (adaptador LoRA sobre un base de 1,7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 3.072 tokens (los prompts mas largos se recortan por la izquierda) |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; inferencia de referencia en fp32 y bf16) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B eliminando la cabeza del modelo de lenguaje y congelando el torso, sobre el que se entrena un adaptador LoRA de rango 16 y alpha 32 en todas las proyecciones. La lectura del prompt se hace con una cabeza pointer por eje (memoria, CPU, GPU): se compara el estado oculto del último token del prompt con el estado oculto del último token de cada opción, previa LayerNorm y proyecciones query/key de 2.048 a 256 dimensiones. Esto convierte la decisión en un scoring sobre las opciones presentes en el contexto, en lugar de una generación autoregresiva. Las temperaturas de calibración por eje se ajustaron en el split de validación (memoria 1,09; CPU 1,04; GPU 1,04).

El entrenamiento es supervisado con entropía cruzada sobre las celdas de etiqueta, usando el split de train de RightSize Bench k8s-2 (27.936 filas según la model card). No se menciona RLHF ni DPO. La model card documenta dos modos de lectura: `decoded` (el consciente del coste, que descarta GPU cuando P(none) supera el umbral ajustado y elige la celda de memoria con menor coste esperado bajo la distribución calibrada) y `argmax`. El repositorio `main` corresponde a la semilla 1; las ramas `seed-2` y `seed-3` contienen los otros dos entrenamientos. El fichero de inferencia reprodujo la petición decodificada del entrenamiento en 6 de 6 prompts de validación (fp32 en CPU; el entrenamiento usó bf16 en una L4).

## Capacidades

- Clasificación de decisión para rightsizing de pods: elige memoria, CPU y GPU (o ninguna) en una sola pasada.
- Lectura de contexto estructurado: código de la tarea, pod spec, entradas y uso histórico de ejecuciones previas.
- Scoring sobre opciones explícitas en el prompt mediante pointer heads, no generación libre.
- Dos modos de lectura calibrados: `decoded` (consciente del coste) y `argmax`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés.
- Capacidades especiales: cabezas pointer por eje y temperaturas de calibración ajustadas en validación.

## Casos de uso

- Rightsizing automático en clústeres Kubernetes: dado el pod spec y el histórico de ejecuciones, el modelo propone memoria, CPU y GPU para cada pod, reduciendo el sobredimensionamiento que encarece el clúster.
- Planificación de recursos en pipelines de datos y jobs batch: para tareas con patrones de ejecución repetidos, la decisión en una pasada permite integrar el modelo en el scheduler o en un admission controller.
- Ajuste de peticiones en plataformas de orquestación tipo Flyte: el benchmark incluye la configuración `flyte_tasks`, por lo que el modelo está pensado para este tipo de cargas.
- Detección de cargas que no necesitan GPU: el modo `decoded` descarta GPU cuando la probabilidad de "none" supera el umbral calibrado, lo que evita reservas innecesarias de aceleradores.
- Análisis de coste y regret en producción: al optimizar regret frente a la petición más barata que ejecuta el pod, sirve para priorizar qué cargas revisar primero.
- Evaluación de políticas de asignación: las tres semillas publicadas permiten medir la varianza de la decisión y comparar políticas antes de desplegarlas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index), regret medio (%) frente a la petición más barata que ejecuta cada pod, en los splits test y unseen del RightSize Bench:

| Lectura | Job, test | Job, unseen | Flyte, test | Flyte, unseen |
|---|---:|---:|---:|---:|
| `jev-pointer` (decoded) | 17,87 | 52,31 | 16,36 | 47,41 |
| `jev-pointer-argmax` | 36,71 | 74,54 | 34,87 | 68,91 |

Los valores no están verificados (`verified: false`). No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa 0,2 GB; el torso Qwen3-1.7B en bf16 requiere aproximadamente 3,4 GB, y en fp32 unos 6,8 GB.
- GPU recomendadas: una L4 fue suficiente para el entrenamiento en bf16; para inferencia basta con GPUs consumer recientes.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en bf16; en fp32 se recomienda 12 GB o más.
- Opciones de despliegue: el script propio `rightsize_pointer.py` con `transformers` + `peft` + `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo generativo.
- Latencia y throughput: no disponibles. La inferencia de referencia se ejecutó en fp32 sobre CPU y en bf16 sobre una L4.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de rightsizing de recursos Kubernetes basados en LLM.

## Limitaciones y advertencias

- Modelo de dominio muy específico: solo decide memoria, CPU y GPU para pods; no es un modelo de propósito general.
- Solo inglés: los prompts y opciones están en inglés.
- Ventana de contexto de 3.072 tokens con recorte por la izquierda; los prompts más largos pierden información.
- El layout del prompt es rígido: el bloque de opciones y la línea de respuesta final deben mantenerse, porque las cabezas localizan las opciones por su offset desde el final.
- Degradación notable en el split unseen (regret de 47,41 a 52,31 frente a 16,36 a 17,87 en test): el modelo generaliza peor a familias de tareas no vistas.
- Los resultados del model-index no están verificados por un tercero.
- Riesgo de sesgo hacia los patrones de uso presentes en el split de entrenamiento de RightSize Bench k8s-2.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-1.7B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionai/rightsize-decision-qwen3-1.7b
- Dataset RightSize Bench: https://huggingface.co/datasets/unionai/rightsize-bench
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Repositorio de código: https://github.com/unionai-oss/model-factory/tree/main/model-factory-resource-tuner
