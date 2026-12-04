# zhengye8/ecse552-act-lapa-E

## Resumen

El modelo `zhengye8/ecse552-act-lapa-E` es una política de manipulación robótica basada en Action Chunking Transformer (ACT), el algoritmo de imitación propuesto por Tony Zhao y colaboradores en 2023. Lo entrena el usuario de Hugging Face zhengye8 como parte del proyecto de la asignatura ECSE 552 de la Universidad McGill, titulado *Learning to Manipulate a New Object from Action-Free Videos*. El modelo parte del código original de ACT sin modificaciones arquitectónicas y se entrena sobre el dataset `Autobrik/ecse552-ocbench-block` para controlar un brazo robótico en una tarea de manipulación de bloques.

La relevancia del modelo es acotada y académica: no es un modelo de lenguaje ni un modelo fundacional generalista, sino un checkpoint de investigación que ilustra el uso de aprendizaje por imitación (imitation learning) con datos derivados de vídeos sin acciones etiquetadas. El modelo consume únicamente imágenes (el estado del robot se pone a cero) y predice secuencias de acciones en forma de chunks de 20 pasos a 10 Hz, lo que equivale a 2 segundos de trayectoria por inferencia.

Con un tamaño de repositorio de 0,7 GB y licencia MIT, el modelo está pensado para reproducir experimentos de investigación en robótica de manipulación, no para despliegue comercial. No se dispone de información sobre número de parámetros, longitud de contexto ni idiomas, ya que su naturaleza es robótica y no lingüística.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Action Chunking Transformer (ACT), transformer basado en CVAE con codificador de imágenes ResNet y decodificador de acciones |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación de imágenes, chunk de 20 acciones a 10 Hz = 2 s) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch `.ckpt`, no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | checkpoints PyTorch (`.ckpt`: `policy_best.ckpt`, `policy_last.ckpt`, `selected.ckpt`) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ACT original de tonyzhaozh/act sin modificaciones en el código del modelo. ACT combina un codificador de visión (típicamente ResNet) con un transformer que implementa un autoencoder variacional condicional (CVAE): un codificador de estilo procesa la secuencia de acciones durante el entrenamiento y un decodificador genera chunks de acciones futuras condicionados por las observaciones de imagen. La innovación principal de ACT es la predicción de chunks de acciones (action chunking) en lugar de acciones individuales, lo que reduce el error de acumulación y suaviza las trayectorias.

Las adaptaciones respecto al ACT original son de integración con el proyecto: se usan únicamente imágenes (el estado del robot se pone a cero), las 7 dimensiones de acción del proyecto se rellenan con ceros hasta las 14 del ACT original, los episodios son de longitud variable y el chunk es de 20 acciones a 10 Hz (2 segundos), equivalente al chunk de 100 a 50 Hz del ACT original. Las acciones son objetivos articulares absolutos. El entrenamiento se realiza sobre el dataset `Autobrik/ecse552-ocbench-block` en la revisión `e3d9dc6c4a97d3fe51d86837b86c5ae4ea54a7de`, con múltiples ejecuciones organizadas por número de demos y semilla (`n<demos>/seed<k>/`), y se selecciona el checkpoint con mejor rendimiento en rollouts de validación sobre el conjunto fuente (`selected.ckpt`). No se documentan el número de tokens, la composición exacta del dataset ni el uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Generación de chunks de acciones de control para un brazo robótico: 20 acciones por inferencia a 10 Hz (2 segundos de trayectoria).
- Aprendizaje por imitación a partir de demostraciones, incluyendo configuraciones con objetivos pseudo-etiquetados derivados de vídeos sin acciones.
- Control basado únicamente en imágenes (sin estado del robot), lo que permite operar con entradas visuales.
- Predicción de objetivos articulares absolutos de 7 dimensiones.
- Soporte de múltiples colecciones de datos de entrenamiento (oráculo y pseudo-etiquetadas), registradas en `act_run.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking), visión general, audio ni generación de texto.

## Casos de uso

- Reproducción de experimentos académicos: cargar `selected.ckpt` con `action_free.act_original.ActPolicy` y evaluar la política en el entorno `ecse552-ocbench-block` para replicar los resultados del proyecto ECSE 552.
- Investigación en aprendizaje por imitación: comparar el rendimiento de políticas entrenadas con distintas cantidades de demos (`n<demos>`) y semillas (`seed<k>`) para estudiar la sensibilidad al tamaño del dataset.
- Estudio de aprendizaje desde vídeos sin acciones: usar las ejecuciones con objetivos pseudo-etiquetados para analizar hasta qué punto el modelo aprende de datos sin etiquetas de acción.
- Manipulación de bloques en laboratorio: desplegar la política en un brazo robótico real o simulado para tareas de pick-and-place sobre el objeto del dataset, aprovechando los chunks de 2 segundos.
- Docencia en robótica: emplear el checkpoint como ejemplo práctico de ACT en cursos de aprendizaje automático aplicado a robótica, con código y configuración disponibles.
- Análisis de selección de checkpoints: estudiar la diferencia entre `policy_best.ckpt` (menor pérdida de validación) y `selected.ckpt` (mejor en rollouts) para entender la relación entre pérdida y rendimiento real en control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de éxito en tareas, tasas de éxito ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; el repositorio ocupa 0,7 GB, lo que sugiere que el checkpoint cabe holgadamente en GPUs de consumo, pero no se documenta el consumo real.
- GPU recomendadas: no disponible; por el tamaño del repo, una GPU consumer (por ejemplo, RTX 3060 o superior) podría ser suficiente, aunque no está confirmado.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repositorio, pero no hay datos oficiales.
- Opciones de despliegue: carga mediante PyTorch con la clase `action_free.act_original.ActPolicy("n300/seed0/selected.ckpt", device)` del repositorio del proyecto; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zhengye8/ecse552-act-lapa-E | no disponible | no aplica | no disponible | MIT | Hugging Face |
| ACT original (tonyzhaozh/act) | no disponible | no aplica | resultados publicados en el paper original | MIT | GitHub |
| Diffusion Policy (referencia) | no disponible | no aplica | no disponible en esta ficha | MIT | GitHub |

La comparación cuantitativa con alternativas como Diffusion Policy o VINN no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación académica: no está validado para producción ni para uso comercial más allá de lo que permite la licencia MIT.
- Entrenado sobre un único dataset (`Autobrik/ecse552-ocbench-block`) y una tarea concreta de manipulación de bloques; no generaliza a otras tareas sin reentrenamiento.
- El estado del robot se pone a cero: la política depende exclusivamente de imágenes, lo que puede degradar el control en condiciones de oclusión o iluminación adversas.
- Las 7 dimensiones de acción se rellenan con ceros hasta 14, lo que introduce dimensiones no informativas en el espacio de acciones.
- Riesgo de sobreajuste a las condiciones del dataset; no se documentan evaluaciones fuera de distribución.
- No dispone de capacidades lingüísticas, de razonamiento general ni de tool calling; no debe evaluarse con benchmarks de lenguaje.
- No se documentan sesgos, pero al ser un modelo robótico los sesgos relevantes serían los del dataset de demostraciones (posiciones, objetos y entorno concretos).
- Riesgo de alucinación no aplica en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inseguras en el robot real.
- Sin garantías de soporte ni mantenimiento por parte del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhengye8/ecse552-act-lapa-E
- Dataset: https://huggingface.co/datasets/Autobrik/ecse552-ocbench-block
- Repositorio del proyecto: https://github.com/BrikHMP18/ecse-552-project
- ACT original: https://github.com/tonyzhaozh/act
