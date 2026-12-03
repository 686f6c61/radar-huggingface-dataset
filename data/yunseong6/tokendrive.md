# Yunseong6/TokenDrive

## Resumen

TokenDrive V3 es una política de conducción autónoma basada en visión, desarrollada por el usuario Yunseong6 y descrita en el trabajo *Real-Time Closed-Loop Driving with Structured Decision Tokens*. El modelo resuelve el problema de la conducción en bucle cerrado (closed-loop) dentro del simulador CARLA: recibe una imagen de cámara frontal, un comando de conducción de alto nivel y la velocidad del vehículo, y predice tokens estructurados de contexto de velocidad, contexto de ruta, acción lateral y acción longitudinal. A partir de esas predicciones devuelve 10 waypoints de velocidad de corto horizonte y 64 waypoints de ruta de largo horizonte, ambos en 2D, que el agente de Bench2Drive utiliza para el control del vehículo.

La arquitectura combina un codificador de imagen InternViT-300M-448px (preentrenado por OpenGVLab) con proyección de características de parches, un Action Conditioning Module (ACM) con modulación FiLM y cabezas MLP para los waypoints. La versión V3 añade penalizaciones de suavidad de segundo orden sobre las dos secuencias de waypoints, con pesos de 0,1 en ambas y el codificador sin congelar durante el entrenamiento.

El checkpoint liberado corresponde a la época 19 de la ejecución `td_v3_smooth_seed42` (semilla de entrenamiento 42) y se distribuye con licencia Apache-2.0. Su relevancia radica en que ofrece un policy de conducción cerrada con resultados reproducibles en Bench2Drive (Driving Score medio de 88,43 sobre tres semillas) y un pipeline de evaluación documentado, algo poco habitual en modelos de conducción autónoma publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de visión InternViT-300M-448px + proyección de parches + Action Conditioning Module (FiLM) + cabezas MLP de waypoints |
| Parametros totales | no disponible (el repositorio contiene 400 tensores FP16; el codificador base es InternViT-300M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; procesa una imagen frontal, un comando y la velocidad) |
| Tipos de cuantizacion | no disponible (checkpoint distribuido en FP16) |
| Idiomas soportados | no disponible (modelo de percepción y control, sin interfaz de lenguaje natural) |
| Licencia | Apache-2.0 (codificador InternViT-300M-448px bajo MIT de OpenGVLab) |
| Formato de pesos | PyTorch (`mp_rank_00_model_states.pt` dentro de `best.ckpt/checkpoint/`), más `SHA256SUMS` y `.hydra/config.yaml` |

## Arquitectura y entrenamiento

TokenDrive V3 es una política de visión para conducción en bucle cerrado. El front-end es el codificador InternViT-300M-448px, cuyos parches se proyectan y se combinan con la señal de comando de alto nivel y la velocidad del ego mediante un Action Conditioning Module con modulación FiLM. Sobre esa representación condicionada, varias cabezas MLP predicen los tokens estructurados de decisión (contexto de velocidad, contexto de ruta, acción lateral y acción longitudinal) y las dos secuencias de waypoints: 10 de velocidad a corto horizonte y 64 de ruta a largo horizonte, ambas en 2D.

El entrenamiento utiliza el dataset de conducción de CARLA al estilo SimLingo junto con las etiquetas estructuradas propias de TokenDrive, con los pueblos antiguos y Town13 habilitados en la configuración. La innovación de la V3 son las penalizaciones de suavidad de segundo orden aplicadas a las dos secuencias de waypoints, con ambos pesos fijados a 0,1, y el codificador sin congelar (`encoder freezing: false`). El checkpoint publicado corresponde a la época 19 de la ejecución `td_v3_smooth_seed42` (semilla 42) y contiene los 400 tensores FP16 del modelo, incluido el codificador; se excluyen los shards del optimizador, el estado del entrenador y los logs.

## Capacidades

- Predicción de tokens estructurados de decisión: contexto de velocidad, contexto de ruta, acción lateral y acción longitudinal.
- Generación de 10 waypoints de velocidad de corto horizonte en 2D.
- Generación de 64 waypoints de ruta de largo horizonte en 2D.
- Control de vehículo en bucle cerrado dentro de CARLA 0.9.15 mediante el agente de Bench2Drive.
- Percepción visual a partir de una única cámara frontal (imagen de entrada al codificador InternViT-300M-448px).
- Condicionamiento por comando de conducción de alto nivel y por la velocidad del ego.
- Soporte de tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Soporte de agentes y razonamiento multi-paso: no disponible en el sentido de agentes LLM; el bucle de control lo gestiona el agente de Bench2Drive.
- Capacidades multilingües: no aplica.
- Capacidades especiales: penalización de suavidad de segundo orden en las secuencias de waypoints (V3), modulación FiLM para acondicionar la representación visual.

## Casos de uso

- Evaluación de investigación en conducción cerrada: el modelo se integra en el agente de Bench2Drive sobre CARLA 0.9.15 para reproducir los resultados publicados (Driving Score 88,43 ± 0,30; Success Rate 68,03 % ± 0,43 pp) y servir como línea base en experimentos académicos.
- Desarrollo de políticas de waypoints: al predecir simultáneamente waypoints de velocidad a corto plazo y de ruta a largo plazo, es útil para estudiar el equilibrio entre reactividad y planificación en arquitecturas de conducción.
- Estudio de suavidad de trayectorias: las penalizaciones de segundo orden de la V3 permiten analizar cómo afecta la regularización temporal a la estabilidad del control y al confort de conducción.
- Benchmarking de codificadores visuales: al apoyarse en InternViT-300M-448px, sirve para comparar el rendimiento de distintos backbones de visión en tareas de conducción cerrada dentro del simulador.
- Prototipado de módulos de acondicionamiento: el Action Conditioning Module con FiLM puede reutilizarse como componente en otras políticas que necesiten fusionar comandos de alto nivel con características visuales.
- Reproducibilidad de experimentos con semillas: el checkpoint está identificado con la semilla de entrenamiento 42 y evaluado con las semillas de Traffic Manager 1, 2 y 3, lo que facilita la verificación de resultados por terceros.
- Formación y docencia en conducción autónoma: el pipeline documentado (Conda, SimLingo, CARLA, Bench2Drive) permite montar un entorno de prácticas completo con un modelo de referencia.

## Benchmarks y rendimiento

Resultados de Bench2Drive publicados en la model card. Las tres filas evalúan el mismo checkpoint de entrenamiento (época 19, ejecución `td_v3_smooth_seed42`); cada ejecución contiene 220 resultados de ruta.

| Semilla de evaluación | Driving Score | Success Rate |
|---|---:|---:|
| 1 | 88,05 | 67,73 % |
| 2 | 88,44 | 67,73 % |
| 3 | 88,79 | 68,64 % |
| Media ± desviación estándar poblacional | 88,43 ± 0,30 | 68,03 % ± 0,43 pp |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros), que además no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,6 GB y el checkpoint contiene 400 tensores FP16, por lo que el modelo en FP16 requiere del orden de 1 GB o menos de memoria para los pesos; a ello hay que sumar la memoria del simulador CARLA.
- GPU recomendadas: no disponible en la documentación. Al tratarse de un codificador de 300M de parámetros más cabezas MLP, una GPU consumer moderna es suficiente para la inferencia del modelo; el cuello de botella real es CARLA y su renderizado.
- GPU consumer: el modelo en sí cabe con holgura en GPUs consumer; los requisitos concretos de CARLA 0.9.15 no se detallan en la información disponible.
- Opciones de despliegue: el pipeline documentado usa PyTorch con el repositorio TokenDrive, el entorno Conda de SimLingo, CARLA 0.9.15 y Bench2Drive. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La model card describe el modelo como de tiempo real en el título del trabajo, pero no se proporcionan cifras de latencia ni de FPS.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos cuantitativos de otros modelos de conducción cerrada (por ejemplo, variantes de SimLingo u otras políticas de Bench2Drive) para construir una comparativa rigurosa. La model card solo referencia SimLingo como origen del estilo del dataset, sin cifras comparativas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TokenDrive V3 | no disponible (codificador de 300M + cabezas) | no aplica | Driving Score 88,43; Success Rate 68,03 % en Bench2Drive | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado exclusivamente en el simulador CARLA con el dataset de estilo SimLingo; no hay evidencia de transferencia a conducción real.
- La evaluación se limita a Bench2Drive con tres semillas de Traffic Manager sobre un único checkpoint; la varianza entre semillas es baja (0,30 en Driving Score), pero no se reportan otros entornos ni condiciones.
- El Success Rate medio del 68,03 % implica que aproximadamente una de cada tres rutas no se completa con éxito.
- El repositorio no incluye el dataset ni los assets de CARLA y Bench2Drive, que se distribuyen por separado y bajo sus propios términos; su disponibilidad es un requisito para reproducir los resultados.
- La licencia Apache-2.0 cubre el checkpoint, pero el codificador InternViT-300M-448px se distribuye bajo MIT de OpenGVLab y debe conservarse el aviso correspondiente.
- El cargador depende de que el codificador InternViT esté disponible en Hugging Face o en caché local, ya que se inicializa desde el modelo preentrenado antes de aplicar el checkpoint.
- No se publican datos sobre sesgos, robustez ante condiciones meteorológicas adversas, iluminación extrema u oclusiones; se desconoce el comportamiento fuera de la distribución del dataset de entrenamiento.
- No es un modelo de lenguaje: no soporta tool calling, razonamiento multi-paso ni interacción en lenguaje natural, por lo que no debe evaluarse con benchmarks de LLM.
- El uso en producción fuera del simulador requeriría validación adicional y cumplimiento de la normativa aplicable a sistemas de asistencia a la conducción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yunseong6/TokenDrive
- Repositorio de código y configuración de TokenDrive: https://github.com/jackkim777/TokenDrive
- Guía de evaluación: https://github.com/jackkim777/TokenDrive/blob/main/docs/USAGE.md#evaluation
- Codificador base InternViT-300M-448px: https://huggingface.co/OpenGVLab/InternViT-300M-448px
- Aviso de licencia MIT de InternViT: https://huggingface.co/Yunseong6/TokenDrive/blob/main/licenses/InternViT-MIT.txt
- Artículo de referencia: *Real-Time Closed-Loop Driving with Structured Decision Tokens* (no se proporciona URL en la información disponible)
