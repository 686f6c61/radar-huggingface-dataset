# sari-abdan/vial-sort-pi05-v5-30000

## Resumen

`vial-sort-pi05-v5-30000` es un checkpoint de política robótica de tipo vision-language-action (VLA) publicado por el usuario sari-abdan en Hugging Face. Se trata de un fine-tune del modelo base `lerobot/pi05_base` (π0.5, desarrollado por Physical Intelligence) sobre el conjunto de datos `vial-sort-v5-ee-rgb`, compuesto por 150 demostraciones de una tarea concreta de clasificación de viales con un brazo robótico SO-101. El modelo está entrenado durante 30.000 pasos con batch de 16 y acciones expresadas en el espacio del efector final.

El modelo no es un producto ni un modelo de propósito general: es una copia de seguridad de pesos ("weights-only backup") de un checkpoint de investigación. Como tal, no incluye el estado del entrenador (optimizador, scheduler, RNG), por lo que puede usarse para inferencia o para iniciar un nuevo fine-tune, pero no permite reanudar el entrenamiento desde ese punto. Su relevancia es acotada: sirve como referencia reproducible para quien quiera replicar o partir de este experimento de manipulación robótica.

Con 4.143.404.816 parámetros (≈4,14 mil millones) y un tamaño de repositorio de 9,4 GB, el modelo se distribuye en formato safetensors bajo la librería LeRobot. No se dispone de información sobre arquitectura interna, longitud de contexto, idiomas o cuantizaciones en la información proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (política VLA π0.5, según model card) |
| Parámetros totales | 4.143.404.816 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible indica que se trata de una política `pi05` (π0.5) del ecosistema LeRobot, inicializada desde `lerobot/pi05_base` y afinada durante 30.000 pasos con batch de 16 sobre el dataset `vial-sort-v5-ee-rgb`. Este dataset contiene 150 demostraciones capturadas con tres cámaras (`cam_top`, `cam_side`, `cam_wrist`) y acciones en el espacio del efector final. El entrenamiento se realizó en agosto de 2026 y los checkpoints de los pasos 8.000, 12.000 y 16.000 de la misma ejecución están publicados por separado.

No se dispone de detalles sobre la arquitectura interna (número de capas, mecanismo de atención, codificador visual, etc.), el número de tokens de entrenamiento, la composición del dataset más allá de las 150 demostraciones, ni si se aplicaron técnicas de RLHF o DPO. El repositorio contiene el directorio `pretrained_model/` con configuración, pesos, procesadores con sus estadísticas de normalización y `train_config`, pero no el `training_state/`.

## Capacidades

- Control robótico de manipulación: ejecuta políticas de acción sobre un brazo SO-101 para la tarea de clasificación de viales.
- Percepción visual multi-cámara: consume entradas de tres cámaras (`cam_top`, `cam_side`, `cam_wrist`).
- Acciones en espacio del efector final: genera comandos de movimiento del efector final.
- Inferencia lista para usar: puede cargarse con LeRobot para ejecutar rollouts.
- Punto de partida para fine-tuning: permite iniciar un nuevo entrenamiento desde estos pesos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Modo thinking, visión general o audio: no disponible.

## Casos de uso

- Reproducción de experimentos de manipulación: cargar el checkpoint con LeRobot y ejecutar rollouts sobre la tarea de clasificación de viales para validar resultados publicados.
- Punto de partida para fine-tuning: iniciar un nuevo entrenamiento desde estos pesos sobre un dataset propio, aprovechando que el checkpoint es funcional aunque no reanudable.
- Comparación de checkpoints: contrastar el rendimiento en el paso 30.000 con los publicados en los pasos 8.000, 12.000 y 16.000 para estudiar la evolución del aprendizaje.
- Investigación en políticas VLA: usar el modelo como referencia en estudios sobre el comportamiento de π0.5 en tareas de clasificación con múltiples cámaras.
- Docencia y divulgación: ejemplo práctico de pipeline LeRobot con un brazo SO-101 y dataset de demostraciones.
- Auditoría de datos de entrenamiento: analizar las estadísticas de normalización y la configuración incluidas en `pretrained_model/` para entender el preprocesado aplicado.
- Integración en entornos de simulación o banco de pruebas: evaluar la política en un setup controlado antes de desplegarla en hardware real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con 4,14 mil millones de parámetros en safetensors (9,4 GB de repo) cabe esperar un requisito en torno a 8-10 GB en precisión completa, pero es una estimación no confirmada.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU de consumo? No confirmado; por tamaño de parámetros sería plausible en GPUs con 12-16 GB o más, pero no hay dato oficial.
- Opciones de despliegue: LeRobot (librería declarada); otras opciones como vLLM, llama.cpp u Ollama no están indicadas y probablemente no apliquen a una política robótica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vial-sort-pi05-v5-30000 | 4.143.404.816 | no disponible | gemma | Hugging Face (sari-abdan) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | Hugging Face (lerobot) |
| vial-sort-pi05-v5-8000 / 12000 / 16000 | no disponible | no disponible | gemma | Hugging Face (sari-abdan) |

No se dispone de datos de rendimiento para comparar; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint de investigación, no un producto: el autor lo describe explícitamente como "not a product".
- Entrenado exclusivamente para la tarea de clasificación de viales con un brazo SO-101; no generaliza a otras tareas ni a otro hardware sin reentrenamiento.
- No incluye `training_state/`: no se puede reanudar el entrenamiento, solo iniciar uno nuevo.
- Dataset muy reducido (150 demostraciones), lo que limita la robustez y aumenta el riesgo de sobreajuste al entorno de captura.
- Licencia `gemma`: conviene revisar los términos de la licencia Gemma antes de cualquier uso comercial.
- No hay información sobre sesgos, alucinaciones o comportamiento fuera de distribución; en robótica, estos riesgos se traducen en movimientos erróneos o inseguros.
- Idiomas y contexto no disponibles; no es un modelo de lenguaje de propósito general.
- Fecha de creación indicada como 2026-12-03, posterior a la fecha de entrenamiento (agosto de 2026); verificar metadatos antes de confiar en ellos.

## Enlaces

- Hugging Face: https://huggingface.co/sari-abdan/vial-sort-pi05-v5-30000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Checkpoint paso 8.000: https://huggingface.co/sari-abdan/vial-sort-pi05-v5-8000
- Checkpoint paso 12.000: https://huggingface.co/sari-abdan/vial-sort-pi05-v5-12000
- Checkpoint paso 16.000: https://huggingface.co/sari-abdan/vial-sort-pi05-v5-16000
- Dataset: https://huggingface.co/datasets/sari-abdan/vial-sort-v5-ee-rgb
- LeRobot: https://github.com/huggingface/lerobot
