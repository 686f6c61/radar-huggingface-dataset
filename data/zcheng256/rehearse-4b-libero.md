# zcheng256/Rehearse-4B-LIBERO

## Resumen

Rehearse-4B-LIBERO es un modelo vision-lenguaje de tipo image-text-to-text desarrollado por el usuario zcheng256, consistente en una política (policy) para manipulación robótica en bucle cerrado derivada de Qwen/Qwen3.5-4B. El modelo recibe dos vistas de cámara (cámara fija y cámara de muñeca), el estado del robot y el historial de interacción, y emite un comando de efector final en formato JSON con siete componentes. Su propósito es actuar como agente robótico ("robot-use-agent") sobre el benchmark LIBERO.

La relevancia del modelo radica en su coste de entrenamiento: según la model card, 10,69 horas-GPU en A100 de post-entrenamiento supervisado (2.656 actualizaciones sobre 169.984 respuestas supervisadas) bastaron para completar el 87,15 % de 2.000 episodios de LIBERO, con una ganancia de +1,75 puntos porcentuales sobre un control que pasa directamente de mid-training de lenguaje a SFT robótico. La inferencia medida en una sola A100 es de 0,692 s por decisión de media sobre 320 decisiones.

El modelo está publicado con licencia Apache 2.0, pesos en safetensors, 5.174.964.736 parámetros totales (metadatos del Hub), tamaño de repositorio de 10,4 GB y soporte declarado únicamente para inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen/Qwen3.5-4B (transformers, pipeline image-text-to-text) |
| Parametros totales | 5.174.964.736 (metadatos del Hub) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; la model card usa BF16 en el ejemplo de carga) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamaño de repo: 10,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se adapta como política de manipulación robótica en bucle cerrado. El formato de conversación está definido por tres roles: un mensaje de sistema que fija la interfaz del robot, las convenciones de cámara y la tarea; un mensaje de usuario con el estado actual, el recordatorio de acción y dos imágenes RGB de 512 × 512 etiquetadas `[agentview]` (cámara fija) y `[wrist]` (cámara de muñeca); y un mensaje de asistente que devuelve un único comando JSON cercado con siete cambios, donde la traslación del brazo y la apertura del gripper usan convenciones de representación específicas (el texto de la model card queda truncado en ese punto).

El entrenamiento es totalmente supervisado y se divide en tres etapas según la model card: mid-training de lenguaje (32 actualizaciones, 0,545 horas-GPU A100) para convertir instrucciones y objetivos recordados en comandos relativos; mid-training visual (64 actualizaciones, 0,486 horas-GPU A100) para inferir movimiento, predecir resultados y responder a acciones fallidas; y SFT multi-turno (2.560 actualizaciones, 9,663 horas-GPU A100) para completar tareas largas y recuperarse de errores en 2,5 pasadas. El total son 2.656 actualizaciones y 169.984 respuestas supervisadas, con un coste acumulado de 10,694 horas-GPU A100. En ocho A100 de 80 GB las actualizaciones registradas tardaron 1 h 20 min 12 s, excluyendo preentrenamiento base, preparación de datos, inferencia del profesor, extracción de características y ejecuciones de desarrollo.

El dataset zcheng256/RunUp-4B-Data incluye los diálogos originales, las imágenes, las máscaras de supervisión y el orden de los lotes. La model card menciona además un conjunto de resultados de evaluación LIBERO y una página de leaderboard (RUA Leaderboard) con el identificador rehearse-4b.

## Capacidades

- Generación de comandos de acción robótica: emite un único comando JSON cercado con siete cambios a partir del estado del robot y dos imágenes.
- Percepción visual multi-cámara: procesa simultáneamente una vista de cámara fija y una vista de muñeca, ambas de 512 × 512 RGB.
- Razonamiento en bucle cerrado: la model card menciona capacidad de "responder a acciones fallidas" y de recuperarse de errores en tareas multi-turno.
- Planificación multi-paso: el SFT multi-turno se orientó a completar tareas largas y recuperarse de errores a lo largo de múltiples pasos.
- Seguimiento de historial de interacción: el prompt incluye el historial de interacción además del estado y el recordatorio de acción.
- Control de modo de razonamiento: la model card indica "Thinking disabled" en la demo, por lo que el modelo puede operar con el modo de pensamiento desactivado (no se detalla la etiqueta ni el comportamiento exacto).
- Idiomas: inglés únicamente según los metadatos.
- Tool calling / function calling: no disponible como capacidad declarada; la salida es un comando JSON estructurado, no una llamada a herramienta de propósito general.

## Casos de uso

- Manipulación robótica en bucle cerrado sobre LIBERO: el modelo actúa como política que recibe estado y dos vistas de cámara y devuelve el siguiente comando de efector final; es su caso de uso principal y está evaluado sobre 40 tareas con 50 inicios cada una.
- Tareas de manipulación de objetivos largos: la model card muestra que las tareas "Long" son donde se concentra la ganancia (+4,4 puntos porcentuales frente al control), con 22 de los 35 éxitos adicionales, lo que lo hace adecuado para secuencias extensas como abrir un cajón, colocar un bol y cerrarlo (demo de 19 acciones).
- Investigación en post-entrenamiento eficiente: sirve como referencia reproducible de un pipeline de tres etapas (mid-training de lenguaje, mid-training visual y SFT multi-turno) con 10,694 horas-GPU A100 documentadas y dataset público con máscaras de supervisión y orden de lotes.
- Evaluación comparativa de agentes robóticos: el modelo está asociado a una entrada en el RUA Leaderboard y a trazas de evaluación públicas, por lo que puede usarse como línea base en comparativas de políticas robóticas.
- Desarrollo de demos de manipulación en una sola GPU: el repositorio RUA-RunUp incluye un benchmark de latencia y una demo en GPU única; el modelo responde en 0,692 s por decisión de media (mediana 0,672 s, percentil 95 de 0,792 s) en una A100.
- Recuperación de errores en ejecución: al haberse entrenado explícitamente para predecir resultados y responder a acciones fallidas en el historial, encaja en escenarios donde el robot debe corregir una acción anterior fallida antes de continuar la tarea.
- Integración mediante Transformers: puede cargarse con `AutoModelForImageTextToText` y `AutoProcessor` en BF16 sobre GPU, lo que permite incrustarlo en pipelines de investigación en Python existentes.

## Benchmarks y rendimiento

Resultados de LIBERO reportados en la model card (40 tareas, 50 inicios por tarea, un intento por inicio):

| Tasa de exito (%) | Spatial | Object | Goal | Long | LIBERO |
|---|---:|---:|---:|---:|---:|
| Language + SFT | 87.8 | 97.8 | 86.2 | 69.8 | 85.40 |
| RunUp-4B | 88.8 | 98.8 | 86.8 | 74.2 | 87.15 |
| Ganancia (puntos porcentuales) | +1.0 | +1.0 | +0.6 | +4.4 | +1.75 |

Completados: 1.743 de 2.000 episodios (frente a 1.708 del control Language + SFT). El control pasa del mid-training de lenguaje directamente al SFT robótico; la variante evaluada recibe 64 actualizaciones visuales adicionales antes de los mismos lotes de SFT y el mismo calendario de tasa de aprendizaje.

Latencia de inferencia declarada: 0,692 s por decisión de media sobre 320 decisiones de 80 inicios en una A100, con mediana de 0,672 s y percentil 95 de 0,792 s, sin optimizaciones específicas de la política. En la demo del cajón se combinan 13,45 s de tiempo de decisión medido con 10,60 s de movimiento a 20 Hz, excluyendo simulación y renderizado.

No se han publicado en la información disponible resultados de benchmarks generales de texto como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Los pesos suman 5.174.964.736 parámetros y el repositorio ocupa 10,4 GB en safetensors, lo que corresponde a pesos de tamaño cercano a 8 GB en BF16; el ejemplo oficial usa `dtype=torch.bfloat16` y `device_map="cuda:0"`, sin indicar la VRAM mínima.
- GPU recomendadas: A100, usada tanto para el entrenamiento (ocho A100 de 80 GB, 1 h 20 min 12 s de actualizaciones) como para la evaluación y la medición de latencia en una sola A100.
- Consumer GPU: no se documenta prueba en GPU de consumo en la información disponible.
- Opciones de despliegue: Transformers 5.10.4 con PyTorch, Accelerate, Pillow y Hugging Face Hub (ejemplo de carga verificado por el autor). La model card menciona el tag endpoints_compatible. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni TGI, ni versiones cuantizadas GGUF.
- Latencia y throughput: 0,692 s por decisión de media (mediana 0,672 s, p95 0,792 s) en una A100 sobre 320 decisiones; no se publica throughput en tokens/s. El movimiento del robot en la demo se reproduce a 20 Hz.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Rehearse-4B-LIBERO | 5.174.964.736 | no disponible | 87,15 % (variante RunUp-4B, 2.000 episodios) | apache-2.0 | Hugging Face (85 descargas, 1 like) |
| Control Language + SFT | Derivado de Qwen/Qwen3.5-4B | no disponible | 85,40 % | no disponible | no disponible como checkpoint independiente en la información proporcionada |

No se dispone en la información proporcionada de datos de otras políticas robóticas comparables (por ejemplo, enfoques basados en VLA) para una comparación cuantitativa; por tanto, la única referencia documentada es el control interno Language + SFT y la variante RunUp-4B enlazada desde la model card. La comparativa con Qwen/Qwen3.5-4B como modelo base no se puede cuantificar en tareas de texto porque no se publican benchmarks generales.

## Limitaciones y advertencias

- Alcance restringido: es una política robótica especializada en manipulación y el benchmark LIBERO, no un asistente generalista; el formato de conversación espera sistema con interfaz de robot, estado, recordatorio de acción y dos imágenes de 512 × 512.
- Idioma: solo inglés según los metadatos, por lo que las instrucciones en castellano no están soportadas oficialmente.
- Datos incompletos: la model card se corta en la descripción de las convenciones de traslación del brazo y apertura del gripper, y no detalla longitud de contexto, cuantización ni requisitos mínimos de VRAM.
- Métricas de evaluación limitadas: las cifras publicadas corresponden a una evaluación LIBERO de 2.000 episodios descrita como cercana al benchmark RunUp-4B; no hay MMLU, HumanEval ni GSM8K, así que no hay evidencia publicada de capacidades generales de texto, código o matemáticas.
- Riesgo de alucinación y ecológico: al derivar de un modelo de lenguaje, puede generar comandos JSON mal formados o planes inconsistentes si la observación visual está mal alineada; no se documentan tasas de fallo de parsing ni de acciones inválidas.
- Sesgos: no se documenta ningún análisis de sesgos, de cobertura de escenas reales fuera de simulación ni de robustez a cambios de cámara o de iluminación.
- Licencia: Apache 2.0 permite uso comercial, pero la disponibilidad de terceros requiere cumplir las condiciones de atribución; no se añaden restricciones de uso adicionales en la model card.
- Estado del repositorio: la información de la ficha hace referencia a la variante Rehearse-4B-LIBERO, mientras que los enlaces de la model card apuntan a RunUp-4B y al dataset RunUp-4B-Data; conviene verificar que los pesos y las métricas corresponden exactamente a la misma versión.
- Entrenamiento no reproducible por completo: las 10,694 horas-GPU A100 excluyen preentrenamiento base, preparación de datos, inferencia del profesor y extracción de características, por lo que no es un coste total.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zcheng256/Rehearse-4B-LIBERO
- Variante RunUp-4B: https://huggingface.co/zcheng256/RunUp-4B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de entrenamiento: https://huggingface.co/datasets/zcheng256/RunUp-4B-Data
- Resultados de evaluación LIBERO: https://huggingface.co/datasets/zcheng256/runup-4b-libero-eval-results
- Directorio de resultados emparejados: https://huggingface.co/datasets/zcheng256/RunUp-4B-Data/tree/main/outcomes
- Repositorio RUA-RunUp: https://github.com/JayCheng113/RUA-RunUp
- Repositorio, sección de entrenamiento: https://github.com/JayCheng113/RUA-RunUp#training
- Repositorio, sección de evaluación: https://github.com/JayCheng113/RUA-RunUp#evaluation
- Benchmark y demo en GPU única: https://github.com/JayCheng113/RUA-RunUp#single-gpu-latency-and-drawer-demo
- Leaderboard RUA: https://leaderboard.ieai.cc/model/rehearse-4b/
- Demo de vídeo: https://huggingface.co/zcheng256/RunUp-4B/resolve/main/assets/drawer.mp4
- Póster de la demo: https://huggingface.co/zcheng256/RunUp-4B/resolve/main/assets/drawer.jpg
