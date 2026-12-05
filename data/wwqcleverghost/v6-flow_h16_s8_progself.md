# wwqcleverghost/v6-flow_h16_s8_progself

## Resumen

v6-flow_h16_s8_progself es una política de control visuomotor para robótica entrenada con LeRobot, la librería de Hugging Face para aprendizaje por imitación. El modelo sigue el enfoque de Diffusion Policy, que trata el control visuomotor como un proceso generativo de difusión: en lugar de predecir una única acción, genera trayectorias de acción multim paso suaves y coherentes, lo que resulta especialmente adecuado para tareas de manipulación con contacto físico rico.

El autor es el usuario wwqcleverghost y el modelo se publicó el 12 de noviembre de 2026 bajo licencia Apache 2.0. Cuenta con 271.332.028 parámetros (unos 271 millones) almacenados en formato safetensors, con un tamaño de repositorio de 1,1 GB. El nombre del checkpoint sugiere una configuración con horizonte de predicción de 16 pasos (h16) y 8 pasos de acción ejecutables (s8), con una variante de entrenamiento "progself" que probablemente hace referencia a retroalimentación de progreso auto-supervisada, según la nota de la model card sobre "stage progress feedback".

Se trata de un modelo muy específico y de nicho: no es un modelo de lenguaje ni un modelo multimodal generalista, sino una política entrenada sobre un dataset local concreto (v6-handover-curated-cumprog) para una tarea de manipulación robótica. Su relevancia radica en que ejemplifica el flujo de trabajo de LeRobot para entrenar políticas de difusión reproducibles y desplegables en robots de bajo coste como el SO-100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (política de difusión para control visuomotor), implementada en LeRobot |
| Parametros totales | 271.332.028 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; es una política robótica, no un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica; el modelo no procesa lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo implementa una Diffusion Policy, un paradigma presentado en el paper arXiv:2303.04137 que formula el control visuomotor como un proceso de difusión generativo. La política aprende a generar secuencias de acciones condicionadas a observaciones (típicamente imágenes de cámaras e información propioceptiva del robot), produciendo trayectorias multim paso suaves que mejoran el comportamiento en tareas de manipulación con contacto. El nombre del checkpoint indica un horizonte de predicción de 16 pasos (h16) y una ejecución de 8 pasos de acción (s8), una configuración habitual para equilibrar suavidad y reactividad.

El entrenamiento se realizó con LeRobot el 8 de noviembre de 2026, usando la revisión git 5c82a505, que según la model card incorpora "stage progress feedback" (retroalimentación de progreso por etapas), presumiblemente relacionada con la variante "progself" del nombre. Se entrenaron 140.000 pasos sobre un dataset local que no está publicado en Hugging Face, aunque la model card referencia el identificador wwqcleverghost/v6-handover-curated-cumprog. No se dispone de información sobre el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este contexto). La model card incluye además un ejemplo de entrenamiento que usa `--policy.type=act`, lo que podría ser una plantilla genérica de LeRobot y no reflejar necesariamente la arquitectura final del checkpoint.

## Capacidades

- Generación de trayectorias de acción multim paso para control visuomotor robótico, con especial énfasis en tareas de manipulación con contacto.
- Aprendizaje por imitación a partir de demostraciones, sin necesidad de recompensas explícitas.
- Control reactivo basado en observaciones visuales y propioceptivas del robot.
- Ejecución de políticas entrenadas en entornos LeRobot, con soporte para robots tipo SO-100 (so100_follower).
- Evaluación y grabación de episodios mediante `lerobot-record`.
- No soporta tool calling, function calling, razonamiento multi-step simbólico ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento explícito (thinking mode), visión general, audio ni otras capacidades de modelos fundacionales.

## Casos de uso

- Manipulación robótica con contacto: el modelo genera trayectorias suaves y multim paso adecuadas para tareas como ensamblaje, inserción de piezas o manipulación de objetos deformables, donde las políticas que predicen una sola acción sufren más errores.
- Transferencia de habilidades por imitación: un operador graba demostraciones con un robot SO-100 y entrena una política de difusión con LeRobot para reproducir la tarea de forma autónoma.
- Investigación en aprendizaje por imitación: sirve como checkpoint de referencia para comparar variantes de Diffusion Policy (horizontes, pasos de ejecución, esquemas de retroalimentación de progreso) en un mismo dataset.
- Automatización de tareas de pick-and-place: la política puede ejecutar secuencias de agarre y colocación condicionadas a la imagen de la cámara, útil en laboratorios y líneas de montaje de bajo coste.
- Evaluación reproducible de políticas: con `lerobot-record` y el prefijo `eval_` en el dataset, se pueden grabar episodios de evaluación y medir la tasa de éxito de la política en el robot real.
- Docencia y prototipado en robótica: al ser un modelo pequeño (271 M de parámetros, 1,1 GB) y con licencia Apache 2.0, es adecuado para cursos y proyectos que necesiten desplegar una política de difusión en hardware asequible.
- Desarrollo de pipelines de aprendizaje por imitación: el checkpoint puede integrarse en flujos de entrenamiento y evaluación de LeRobot para validar configuraciones de horizonte y pasos de acción antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 271 M de parámetros en safetensors (aproximadamente 1,1 GB en precisión de 32 bits), la inferencia cabe holgadamente en GPUs de consumo; una estimación conservadora sitúa el uso en torno a 2-4 GB de VRAM incluyendo activaciones y buffers de difusión.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 8 GB de VRAM es suficiente; para entrenamiento se recomienda una RTX 3090/4090 o superior, y para producción en laboratorio una A100 o H100 si se entrenan varias políticas en paralelo.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090, entre otras.
- Opciones de despliegue: LeRobot (`lerobot-record`, `lerobot-train`), con soporte para CUDA; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles; dependen del robot, la frecuencia de control y el número de pasos de difusión configurados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| v6-flow_h16_s8_progself | 271 M | no aplica | Diffusion Policy para manipulación | Apache 2.0 | Hugging Face (20 descargas) |
| Políticas ACT de LeRobot | variable (habitualmente decenas de millones) | no aplica | Aprendizaje por imitación con transformer de acciones | Apache 2.0 | Hugging Face / LeRobot |
| Diffusion Policy original (paper 2303.04137) | variable según implementación | no aplica | Control visuomotor generativo | según implementación | Repositorios de investigación |

La comparación con políticas ACT es la más directa dentro del ecosistema LeRobot: ACT suele ser más ligera y rápida de entrenar, mientras que Diffusion Policy tiende a producir trayectorias más suaves y a manejar mejor el contacto, a costa de una inferencia más costosa por los pasos de difusión. No se dispone de datos de rendimiento comparativo publicados para este checkpoint concreto.

## Limitaciones y advertencias

- El modelo está entrenado sobre un dataset local no publicado, lo que impide reproducir el entrenamiento y limita la generalización a otras tareas o entornos.
- No es un modelo de lenguaje ni multimodal general: no procesa texto, no responde preguntas y no tiene capacidades de razonamiento simbólico.
- Riesgo de sobreajuste al entorno de entrenamiento: cambios en la iluminación, la cámara, la posición de los objetos o el robot pueden degradar el rendimiento.
- La model card incluye un ejemplo de entrenamiento con `--policy.type=act`, lo que puede inducir a confusión sobre la arquitectura real del checkpoint; conviene verificar la configuración antes de reutilizarlo.
- No se documentan sesgos conocidos, pero al ser una política entrenada con demostraciones humanas, puede heredar sesgos de las trayectorias demostradas.
- Licencia Apache 2.0: permite uso comercial y modificación, pero no se ofrece ninguna garantía sobre el comportamiento del modelo en producción.
- El número de descargas (20) y la ausencia de likes indican que es un modelo de nicho con poca validación externa; no se recomienda usarlo en producción sin una evaluación propia en el robot objetivo.
- No se dispone de información sobre cuantizaciones ni sobre el rendimiento en hardware específico.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wwqcleverghost/v6-flow_h16_s8_progself
- Paper de Diffusion Policy: https://huggingface.co/papers/2303.04137
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de entrenamiento de LeRobot: https://huggingface.co/docs/lerobot/il_robots#train-a-policy
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Dataset referenciado (identificador): wwqcleverghost/v6-handover-curated-cumprog
