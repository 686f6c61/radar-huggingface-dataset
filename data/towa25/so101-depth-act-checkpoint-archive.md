# Towa25/so101-depth-act-checkpoint-archive

## Resumen

SO101 Depth ACT checkpoint archive es una colección de checkpoints experimentales del algoritmo ACT (Action Chunking with Transformers) entrenados para una tarea de manipulación robótica simulada: trasladar un cubo a un cuenco con el brazo SO101. El autor, Towa25, publica cada ejecución de entrenamiento en una carpeta independiente con sus pesos de política y los procesadores de profundidad y de articulaciones ya guardados.

El interés del repositorio es práctico: permite reanudar entrenamientos originales (las carpetas con `training_state/` incluyen tensores del optimizador y la revisión del dataset) o reutilizar políticas ya entrenadas para inferencia. La entrada de profundidad métrica y la geometría de cámara esperada deben coincidir con la configuración almacenada, lo que convierte al archivo en un artefacto muy sensible a la configuración.

No es un modelo de lenguaje: es un conjunto de políticas robóticas basadas en ACT, con pesos en safetensors y librería LeRobot. El tamaño del repositorio (95,4 GB) refleja la acumulación de múltiples ejecuciones y pasos de entrenamiento, no un único modelo de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política robótica |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM) |
| Tipos de cuantizacion | no disponible; pesos en safetensors sin cuantización publicada |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors (carpetas `pretrained_model/` con pesos y procesadores) |

## Arquitectura y entrenamiento

ACT es un transformer que predice secuencias de acciones (action chunks) a partir de observaciones visuales y del estado de las articulaciones. En esta variante se añade profundidad métrica como entrada, procesada por un procesador de profundidad guardado junto a los pesos. La política genera comandos de articulación para el brazo SO101 en una tarea simulada de cubo a cuenco.

El entrenamiento se organiza en ejecuciones independientes, cada una con sus checkpoints por paso. Algunas ejecuciones conservan `training_state/` y tensores del optimizador, lo que permite reanudar el entrenamiento con la revisión de dataset registrada y el software de entrenamiento SO101 correspondiente. No se especifican en la información disponible el número de tokens, la composición del dataset ni si hubo ajuste por refuerzo o preferencias.

## Capacidades

- Control robótico de manipulación: predice secuencias de acciones para el brazo SO101 en la tarea simulada de cubo a cuenco.
- Percepción con profundidad: consume mapas de profundidad métrica junto con las observaciones de cámara.
- Action chunking: emite bloques de acciones en lugar de comandos individuales, lo que reduce la frecuencia de inferencia.
- Reanudación de entrenamiento: los checkpoints con estado del optimizador permiten continuar el entrenamiento original.
- Inferencia con LeRobot: integración con la librería LeRobot para cargar políticas y procesadores.
- No soporta tool calling, agentes conversacionales ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos: cargar una ejecución concreta desde `<run>/checkpoints/<step>/pretrained_model/` para replicar los resultados originales con la misma revisión de dataset.
- Reanudación de entrenamiento: usar las carpetas con `training_state/` para continuar un entrenamiento interrumpido sin perder el estado del optimizador.
- Evaluación comparativa de checkpoints: comparar pasos de entrenamiento dentro de una misma ejecución para analizar la evolución de la política.
- Punto de partida para ajuste fino: reutilizar una política entrenada como inicialización en variantes de la tarea o cambios de geometría de cámara, respetando la configuración de profundidad.
- Docencia e investigación en robótica: estudiar el efecto de la profundidad métrica en políticas ACT sobre un entorno simulado controlado.
- Validación de pipelines LeRobot: probar la carga de políticas, procesadores de profundidad y procesadores de articulaciones en un flujo de inferencia completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; depende del tamaño concreto de la política ACT, no indicado.
- GPU recomendadas: no disponible; al tratarse de políticas ACT de tamaño moderado, es habitual usar GPU consumer, pero no hay dato confirmado en la información.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: LeRobot (carga de políticas y procesadores); no se documentan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.
- Almacenamiento: el repositorio completo ocupa 95,4 GB; conviene descargar solo la carpeta del checkpoint necesario.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SO101 Depth ACT checkpoint archive | Política ACT con profundidad | no aplica | no disponible | Hugging Face, LeRobot |
| Políticas ACT estándar (LeRobot) | Política ACT sin profundidad | no aplica | según repositorio | Hugging Face, LeRobot |
| Otros checkpoints SO101 | Políticas para brazo SO101 | no aplica | según repositorio | Hugging Face |

No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Sensibilidad a la configuración: la profundidad métrica y la geometría de cámara deben coincidir exactamente con la configuración almacenada; cualquier desviación invalida la política.
- Ámbito restringido: entrenado para una tarea simulada concreta (cubo a cuenco) y un brazo SO101; no generaliza a otras tareas sin reentrenamiento.
- Licencia no disponible: no se puede asumir uso comercial; hay que contactar con el autor o consultar el repositorio.
- Sin datos de benchmarks: no hay evidencia publicada de tasa de éxito ni de robustez.
- Riesgo de sobreajuste al simulador: el comportamiento en hardware real no está validado en la información disponible.
- Tamaño del repositorio: 95,4 GB dificultan la descarga completa; conviene seleccionar carpetas concretas.
- Idiomas y sesgos: no aplica como modelo de lenguaje, pero no hay información sobre sesgos de política ni sobre diversidad de condiciones de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Towa25/so101-depth-act-checkpoint-archive
