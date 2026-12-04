# zhengye8/ecse552-act-lapa-D

## Resumen

El modelo `zhengye8/ecse552-act-lapa-D` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), entrenada sin modificaciones sobre el código original de ACT de Tony Zhao. Lo desarrolla el usuario zhengye8 en el marco del proyecto de la asignatura ECSE 552 de la Universidad McGill, titulado *Learning to Manipulate a New Object from Action-Free Videos*. El modelo resuelve una tarea concreta de manipulación robótica sobre el conjunto de datos `Autobrik/ecse552-ocbench-block`: predecir acciones de articulaciones absolutas a partir únicamente de imágenes, sin estado del robot.

La relevancia es acotada y académica: no es un modelo de lenguaje ni un modelo fundacional, sino un checkpoint de política entrenado para un benchmark específico de manipulación de bloques. La arquitectura es la de ACT original (transformer con decodificación de chunks de acciones), con imágenes como única entrada y 7 dimensiones de acción rellenadas con ceros hasta las 14 que espera el código upstream. El repositorio ocupa 0,7 GB y contiene múltiples ejecuciones organizadas por número de demostraciones y semilla.

No hay información sobre idiomas, contexto textual ni benchmarks estándar de NLP: se trata de un artefacto de aprendizaje por imitación orientado a evaluación experimental en robótica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), implementación original sin modificar |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de NLP; chunk de 20 acciones a 10 Hz) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin entrada/salida de texto) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.ckpt`): `policy_best.ckpt`, `policy_last.ckpt`, `selected.ckpt`; estadísticas en `dataset_stats.pkl` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ACT original de `tonyzhaozh/act`, sin modificaciones en el código del modelo. La entrada son únicamente imágenes (el estado del robot se pone a cero), y las 7 dimensiones de acción del proyecto se rellenan con ceros hasta las 14 dimensiones que espera la implementación upstream. Las acciones son objetivos absolutos de articulaciones. Se usa un chunk de 20 acciones a 10 Hz, lo que equivale a 2 segundos de horizonte, replicando el chunk de 100 a 50 Hz del ACT original. Los episodios son de longitud variable.

El entrenamiento se realizó sobre el dataset `Autobrik/ecse552-ocbench-block` en la revisión `e3d9dc6c4a97d3fe51d86837b86c5ae4ea54a7de`, con la configuración `configs/act_lapa_D.toml` y el adaptador `src/action_free/act_original.py` del repositorio `BrikHMP18/ecse-552-project`. El modelo se ejecuta sobre varias colecciones (la colección oracle (d) y objetivos pseudo-etiquetados para (b)/(c)), listadas en `act_run.json` bajo `data.collections`. No se especifica el número de tokens ni la composición detallada del dataset más allá de las demostraciones por ejecución.

Cada directorio `n<demos>/seed<k>/` contiene una ejecución completa con `policy_best.ckpt` (menor pérdida de validación), `policy_last.ckpt`, `selected.ckpt` (el mejor de los dos según rollouts de validación en el dominio fuente, y el evaluado en test), `dataset_stats.pkl`, `act_run.json` (argumentos, split, datos), `history.json` (pérdidas por época) y `provenance.json`. La carga se realiza con `action_free.act_original.ActPolicy("n300/seed0/selected.ckpt", device)`.

## Capacidades

- Predicción de acciones de articulaciones absolutas (7 dimensiones) a partir de imágenes de entrada.
- Manipulación robótica de bloques en el entorno del benchmark `ecse552-ocbench-block`.
- Aprendizaje por imitación con decodificación de chunks de acciones (20 acciones por chunk a 10 Hz).
- Funcionamiento sin estado del robot: la política es puramente visual.
- Ejecuciones múltiples por número de demostraciones y semilla, lo que permite análisis de varianza y curvas de escalado con datos.
- Selección automática de checkpoint mediante rollouts de validación en el dominio fuente.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control motor, no un modelo generativo de texto.

## Casos de uso

- Evaluación académica de aprendizaje por imitación: el modelo sirve como línea base ACT en el proyecto ECSE 552 para comparar variantes con y sin etiquetas de acción, cargando `selected.ckpt` de cada ejecución.
- Manipulación de bloques en simulación o laboratorio: la política predice objetivos absolutos de articulaciones a 10 Hz para tareas de apilado o colocación sobre el dataset `ecse552-ocbench-block`.
- Estudio de escalado con datos: los directorios `n<demos>/seed<k>/` permiten analizar cómo varía la pérdida de validación y el éxito en test al aumentar el número de demostraciones.
- Análisis de robustez entre semillas: las múltiples semillas por configuración permiten medir la varianza del entrenamiento y la estabilidad de la política.
- Aprendizaje a partir de vídeos sin acciones: las colecciones con objetivos pseudo-etiquetados (b)/(c) permiten evaluar si la política entrenada con pseudo-etiquetas se acerca a la oracle (d).
- Reproducibilidad de experimentos: los ficheros `act_run.json`, `history.json` y `provenance.json` permiten reconstruir exactamente los argumentos, el split y los datos de cada ejecución.
- Integración en pipelines de investigación robótica: la clase `ActPolicy` permite cargar el checkpoint en un bucle de control con `device` configurable para inferencia en GPU o CPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de éxito en tarea, tasas de finalización ni comparaciones numéricas con otras políticas; solo describe la estructura de checkpoints y la selección mediante validación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,7 GB e incluye múltiples checkpoints; un único `selected.ckpt` de ACT suele ser de decenas a pocos cientos de MB, por lo que la inferencia cabe holgadamente en GPU consumer.
- GPU recomendadas: no especificadas por el autor. Por el tamaño típico de ACT, una RTX 3060/4090 o una A100 son suficientes; la carga se hace con `device` explícito en `ActPolicy`.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con varios GB de VRAM; no se aporta una cifra exacta.
- Opciones de despliegue: carga directa con `action_free.act_original.ActPolicy` del repositorio `BrikHMP18/ecse-552-project`; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles. El control opera a 10 Hz con chunks de 20 acciones (2 s), pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entrada | Acciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhengye8/ecse552-act-lapa-D | ACT original | Solo imágenes | 7 dims (padding a 14) | MIT | Hugging Face |
| tonyzhaozh/act (upstream) | ACT original | Imágenes + estado | 14 dims | MIT | GitHub |
| Políticas con estado (variantes del proyecto) | ACT con estado del robot | Imágenes + estado | 7 dims | no disponible | no disponible |

La comparación directa más relevante es con el ACT upstream de Tony Zhao, del que este modelo es una instancia sin modificar en arquitectura pero con entrada solo visual y padding de acciones. No se dispone de datos de rendimiento comparado entre ambos en la información proporcionada.

## Limitaciones y advertencias

- Modelo de nicho académico: entrenado para un único benchmark (`ecse552-ocbench-block`) y un proyecto de asignatura; no es un modelo generalista.
- Entrada solo visual con estado del robot a cero: pierde información proprioceptiva que el ACT original sí utiliza, lo que puede degradar la precisión del control.
- Acciones de 7 dimensiones rellenadas con ceros hasta 14: requiere respetar el formato de padding al integrar con el código upstream.
- Sin datos de benchmarks ni de éxito en tarea: no se puede afirmar su rendimiento en producción ni compararlo cuantitativamente.
- Riesgo de sobreajuste al dominio del dataset y a las condiciones de captura de las demostraciones; no hay evidencia de generalización a otros objetos o entornos.
- Sin información sobre sesgos, alucinación o limitaciones de idioma: no aplican en el sentido de NLP, pero tampoco se documentan sesgos de comportamiento motor.
- Licencia MIT: permite uso comercial y modificación, pero el autor no ofrece garantías ni soporte; el uso en producción requeriría validación propia.
- Dependencia del repositorio externo `BrikHMP18/ecse-552-project` y de la revisión concreta del dataset para reproducir la carga y la evaluación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhengye8/ecse552-act-lapa-D
- Dataset: https://huggingface.co/datasets/Autobrik/ecse552-ocbench-block
- ACT original (Tony Zhao): https://github.com/tonyzhaozh/act
- Código del proyecto: https://github.com/BrikHMP18/ecse-552-project
