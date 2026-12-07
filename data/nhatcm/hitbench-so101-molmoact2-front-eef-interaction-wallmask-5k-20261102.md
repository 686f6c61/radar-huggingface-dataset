# nhatcm/hitbench-so101-molmoact2-front-eef-interaction-wallmask-5k-20261102

## Resumen

SO-101 MolmoAct2 es una política de visión-lenguaje-acción (VLA) para robótica manipulativa, publicada por el usuario nhatcm en Hugging Face bajo el identificador `nhatcm/hitbench-so101-molmoact2-front-eef-interaction-wallmask-5k-20261102`. El modelo resuelve el problema de control de efector final (EEF) de un brazo robótico SO-101 a partir de una única imagen RGB frontal, el estado articular medido y un prompt de tarea, generando secuencias de 50 acciones continuas de 7 dimensiones. Se enmarca en el ecosistema LeRobot y emplea la arquitectura MolmoAct2 como columna vertebral VLA.

El checkpoint alojado corresponde a una ejecución completada de 20.000 actualizaciones de optimizador, entrenada sobre 1.565 segmentos causales (349.611 fotogramas) exportados de 477 trayectorias frontales de las tareas 0-9. Aunque el nombre del repositorio conserva la etiqueta "5k", la model card indica explícitamente que este checkpoint reemplaza al anterior de 5.000 actualizaciones. El modelo tiene 5.601.988.144 parámetros (aproximadamente 5,6 mil millones) y un tamaño de repositorio de 38 GB.

Su relevancia es doble: por un lado, demuestra un pipeline completo de entrenamiento VLA con aumento de datos progresivo y anclajes en fronteras de autoridad semántica; por otro, publica contratos de entrada y salida explícitos (`action_contract.json`, `policy_preprocessor.json`, `eval_contract.json`) que permiten reproducir la inferencia sin ambigüedad. No obstante, es un modelo altamente especializado en una única tarea ("put balloon onto tray") y un único robot, no un modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (MolmoAct2) sobre LeRobot |
| Parametros totales | 5.601.988.144 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible (prompts de tarea en ingles, tres plantillas fijas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada visual | 1 imagen RGB frontal, 256x256, float BCHW en [0,1] |
| Entrada de estado | 6 articulaciones SO-101 (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll, gripper) |
| Salida | 50 acciones continuas de 7D [dx, dy, dz, dRx, dRy, dRz, gripper] |
| Escala de traslacion | 0,004 m por unidad de accion |
| Escala de rotacion | 0,5 rad por unidad de accion (vector rotacion) |
| Libreria | lerobot |
| Tamano del repositorio | 38,0 GB |

## Arquitectura y entrenamiento

La arquitectura es una política VLA basada en MolmoAct2, integrada en el framework LeRobot. El modelo consume una imagen RGB frontal de 256x256, un vector de seis articulaciones medidas y un prompt de tarea textual, y produce un chunk de 50 acciones continuas. La normalización es explícita: identidad para RGB, cuantiles embebidos para las seis articulaciones y identidad para las acciones, según `policy_preprocessor.json`. La decodificación de cada acción se realiza contra la última pose medida del efector final mediante `action_contract.json`, aplicando recorte a [-1, 1], escalado de traslación de 4 mm por unidad, rotación de 0,5 rad por unidad y mapeo del gripper de [-1, 1] a [0, 100] unidades.

El entrenamiento consistió en 20.000 actualizaciones del optimizador con batch efectivo de 8 sobre cuatro GPU. El muestreo combina un 80% de anclajes uniformes por fotograma a nivel global y un 20% de anclajes equilibrados en fronteras de autoridad de las tareas 3 y 5. Se aplicó reemplazo semántico únicamente sobre píxeles de pared etiquetados, un puente RGB sim-real medido en cada ejemplo, y pools de color de cámara, iluminación, desenfoque, ruido y JPEG con rampa lineal según el progreso del optimizador. No se usaron recortes, volteos, deformaciones, máscaras de dropout ni cambios de etiqueta. La pérdida final observada de flujo de acción fue 0,008, que el autor advierte explícitamente que no constituye una medida de éxito físico de la tarea.

## Capacidades

- Control de efector final en espacio cartesiano: genera deltas de posición (dx, dy, dz) y de rotación (dRx, dRy, dRz) más apertura/cierre del gripper.
- Predicción de chunks de acción: devuelve 50 acciones continuas de 7 dimensiones por inferencia mediante `predict_action_chunk`.
- Condicionamiento por prompt de tarea: soporta exactamente tres plantillas causales ("put balloon onto tray" y sus sufijos de objeto liberado y objeto sujeto).
- Integración de estado propioceptivo: incorpora las seis articulaciones medidas del SO-101 como parte de la observación.
- Percepción visual monocular: procesa una única imagen RGB frontal, sin requerir profundidad ni vistas múltiples.
- Compatibilidad con LeRobot: se carga y ejecuta a través de la librería lerobot con sus contratos de preprocesado y evaluación.
- No dispone de tool calling, function calling, razonamiento multi-paso genérico, capacidades multilingües generales ni modalidades de audio o vídeo.

## Casos de uso

- Manipulación pick-and-place con SO-101: el modelo genera los deltas cartesianos necesarios para colocar un objeto en una bandeja a partir de la imagen frontal y el estado articular, adecuado para demostraciones reproducibles de agarre y liberación.
- Investigación en políticas VLA: sirve como referencia de pipeline completo (preprocesado, muestreo, aumento progresivo y contratos de acción) para comparar recetas de entrenamiento en robótica de bajo coste.
- Evaluación de robustez visual: los pools de aumento de color, iluminación, desenfoque, ruido y JPEG permiten estudiar la sensibilidad del modelo a condiciones de cámara variables en entornos simulados o de laboratorio.
- Control con fronteras de autoridad semántica: las tareas 3 y 5 usan sufijos de prompt ligados a eventos de liberación y agarre, útil para investigar cómo el lenguaje condiciona transiciones de fase en la manipulación.
- Reproducción de experimentos en LeRobot: los contratos `train_config.json`, `policy_preprocessor.json` y `eval_contract.json` permiten replicar el entrenamiento y la evaluación con el mismo pipeline.
- Docencia y prototipado en robótica de bajo coste: el brazo SO-101 y una sola cámara RGB reducen el coste de montaje, lo que facilita prácticas de aprendizaje por imitación con políticas VLA.
- Integración en bucles de control cerrado: la decodificación contra la última pose medida del EEF permite reutilizar el chunk de 50 acciones en un controlador que recalcula la acción ejecutada en cada paso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato numérico reportado es la pérdida final de flujo de acción de 0,008, que el autor indica expresamente que no equivale a una medida de éxito físico de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: con 5,6 mil millones de parámetros en safetensors sin cuantizar, se requiere aproximadamente 11-12 GB solo para pesos en fp16, más memoria para activaciones y el codificador visual; en fp32 se superarían los 22 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a escala; RTX 4090 (24 GB) para inferencia en fp16.
- GPU de consumo: cabe en RTX 4090 y, con cuantización adicional no documentada, potencialmente en GPUs de 16 GB; no se han publicado configuraciones de cuantización.
- Opciones de despliegue: la librería lerobot es el camino documentado; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que además no aplican directamente a una política VLA de robótica.
- Latencia y throughput: no disponibles. El entrenamiento usó cuatro GPU con batch efectivo de 8, pero no se reportan tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO-101 MolmoAct2 (este) | 5,6 B | no disponible | Control EEF SO-101, tarea única | no disponible | Hugging Face, lerobot |
| Políticas ACT / Diffusion Policy en LeRobot | no disponible | no disponible | Manipulación por imitación | generalmente abierta | Hugging Face, lerobot |
| OpenVLA | ~7 B | no disponible | VLA generalista de manipulación | abierta (condiciones del autor) | Hugging Face |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada; la comparación se limita a categoría y disponibilidad.

## Limitaciones y advertencias

- Especialización extrema: el modelo está entrenado para una única tarea ("put balloon onto tray") y un único robot (SO-101); no generaliza a otras tareas ni plataformas sin reentrenamiento.
- Prompts cerrados: solo acepta tres plantillas de tarea exactas; los sufijos de liberación y sujeción deben provenir del estado de la tarea y no inferirse de los píxeles.
- Pérdida no equivalente a éxito: el valor 0,008 de pérdida de flujo de acción no mide éxito físico; el autor lo advierte explícitamente.
- Licencia no disponible: no se indica licencia, por lo que el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- Idiomas no declarados: los prompts están en inglés y no se documenta soporte multilingüe.
- Riesgo de alucinación visual: al ser un modelo monocular sin profundidad, puede generar acciones inconsistentes ante oclusiones, cambios de iluminación extremos o escenas fuera de distribución.
- Dependencia de calibración: la decodificación exige aplicar cinemática inversa calibrada del SO-101 y respetar los límites articulares después de decodificar; una calibración incorrecta invalida las acciones.
- Sin datos de sesgo ni evaluación de seguridad física: no se documentan sesgos, protocolos de parada de emergencia ni evaluación de riesgos en entornos reales.
- Nombre del repositorio desactualizado: la etiqueta "5k" no refleja el checkpoint real de 20.000 actualizaciones, lo que puede inducir a error en la trazabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nhatcm/hitbench-so101-molmoact2-front-eef-interaction-wallmask-5k-20261102
- Framework LeRobot: https://github.com/huggingface/lerobot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot
- Brazo SO-101 (proyecto de referencia): https://github.com/TheRobotStudio/SO-ARM100
