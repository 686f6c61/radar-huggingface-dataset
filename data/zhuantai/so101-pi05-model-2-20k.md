# zhuantai/so101-pi05-model-2-20k

## Resumen

SO101 π0.5 Model 2 (20k) es un checkpoint de posentrenamiento para robótica del proyecto SO101 π0.5, publicado por el usuario zhuantai. Se trata de un modelo de visión-lenguaje-acción (VLA) derivado de π0.5, la arquitectura de Physical Intelligence construida sobre el backbone multimodal PaliGemma, y ajustado mediante aprendizaje por imitación sobre 89 episodios de un robot SO101. El paquete contiene 3.353.433.872 parámetros en FP32 (unos 12,49 GiB de pesos) exportados como 51 arrays en un formato propio denominado streamed-npy-pytree-v1.

El modelo resuelve el problema de mapear observaciones multimodales (dos cámaras RGB y el estado articular del robot) a comandos de acción absolutos para un brazo de seis ejes. Es relevante porque publica de forma auditable el checkpoint de 20.000 pasos, la configuración de entrenamiento, las estadísticas de normalización y las particiones de datos, algo poco habitual en modelos robóticos de posentrenamiento. No es un checkpoint nativo de Transformers, LeRobot ni Orbax, y requiere el runtime JAX específico del proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en π0.5, con backbone multimodal PaliGemma |
| Parámetros totales | 3.353.433.872 (51 arrays en FP32) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (exportación en FP32 únicamente) |
| Idiomas soportados | en, zh |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | streamed-npy-pytree-v1 (51 arrays NPY; no es safetensors, GGUF ni Orbax) |

## Arquitectura y entrenamiento

El modelo parte de la inicialización `gs://openpi-assets/checkpoints/pi05_base` de OpenPI y aplica un posentrenamiento de parámetros completos en FP32 con batch de tamaño 1 y acumulación de gradiente 1 durante 20.000 actualizaciones del optimizador. El calendario de aprendizaje usa 500 pasos de warmup, una tasa inicial de 1e-5 con decaimiento coseno hasta 1e-6 y validación cada 250 pasos. La entrada visual consiste en dos cámaras RGB redimensionadas y letterboxed a 224 píxeles; el estado se condiciona mediante tokens discretos de estado de π0.5.

El espacio de acción tiene un horizonte de 50 pasos y seis dimensiones activas (shoulder_pan, shoulder_lift, elbow_flex, wrist_flex, wrist_roll y gripper) rellenadas hasta 32 dimensiones. Las cinco primeras articulaciones se expresan en grados calibrados y el gripper como porcentaje de posición de 0 a 100; las acciones son objetivos absolutos, no deltas ni fuerza de agarre. El muestreador publicado mantiene las 26 dimensiones extra a cero en cada paso de denoising para coincidir con el entrenamiento, y la normalización en tiempo de ejecución aplica las estadísticas q01/q99 calculadas solo sobre entrenamiento exactamente una vez.

Los datos de entrenamiento son el snapshot de 89 episodios `zhuantai/so101-pi05-latest-ab` (revisión `3d899d3c4904d81938ae70d21d015658a1f5bf6d`, v1.0), con 50 episodios de la partición A y 39 de la B: 79 para entrenamiento (A40+B39), 5 de validación y 5 de test, ambos solo de la partición A. El episodio B028 se excluyó por inconsistencia entre instrucción y color de soporte. Este modelo corresponde al `model_03` interno de los registros históricos, renombrado como Model 2 público.

## Capacidades

- Generación de acciones robóticas de 50 pasos y 6 dimensiones a partir de observaciones visuales y estado articular.
- Condicionamiento multimodal con dos cámaras RGB a 224 píxeles y tokens discretos de estado.
- Aprendizaje por imitación sobre instrucciones en inglés y chino (idiomas declarados en la model card).
- Control de brazo de seis ejes con objetivos absolutos en grados calibrados y porcentaje de apertura de gripper.
- Inferencia determinista verificada: con una observación real y semilla fija, el checkpoint original y el exportado producen predicciones de acción 50×6 idénticas (diferencia absoluta máxima 0,0).
- No incluye soporte de tool calling, agentes, modo thinking, visión generalista ni generación de texto libre: es un paquete de inferencia específico de política robótica.

## Casos de uso

- Manipulación de laboratorio con robot SO101: el modelo traduce observaciones de las dos cámaras y el estado articular en trayectorias de 50 pasos, adecuado para tareas de pick-and-place repetitivas sobre el mismo banco de trabajo.
- Investigación en aprendizaje por imitación: al publicarse las particiones de entrenamiento, validación y test junto con las estadísticas q01/q99, sirve como referencia reproducible para comparar métodos de posentrenamiento sobre π0.5.
- Evaluación de exportaciones de checkpoints: el paquete incluye `validation.json` y `CHECKSUMS.sha256`, por lo que es útil para validar pipelines de conversión de pesos JAX/Orbax a formatos portables.
- Automatización de tareas de ensamblaje con gripper: las acciones absolutas en porcentaje de apertura permiten controlar la pinza en secuencias de agarre y liberación dentro del horizonte de 50 pasos.
- Despliegue en banco de pruebas con hardware supervisado: el flujo documentado (comprobaciones solo de configuración y preflight de solo lectura antes de uso con hardware) encaja en protocolos de puesta en marcha de robots.
- Docencia y formación en robótica: el proyecto proporciona entornos JAX y de control separados y scripts de descarga con verificación SHA256, lo que facilita reproducir el pipeline completo en un entorno académico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evidencia numérica es la equivalencia de exportación: sobre una observación real y semilla fija, el checkpoint original y el exportado generan predicciones de acción 50×6 idénticas con diferencia absoluta máxima de 0,0. El autor indica explícitamente que esta prueba no establece tasa de éxito en tareas ni identidad numérica entre máquinas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 12,49 GiB solo de pesos en FP32, más overhead de activaciones y del runtime JAX; el repositorio completo ocupa 13,4 GB.
- GPU recomendadas: no disponible en la información proporcionada; el autor no publica requisitos mínimos ni GPU de referencia.
- Cabe en GPU de consumo: no disponible; con 12,49 GiB de pesos en FP32, las tarjetas de 24 GB (por ejemplo, RTX 4090) serían el mínimo razonable, pero no hay confirmación del autor.
- Opciones de despliegue: runtime propio `control/posttrain_openpi_runtime.py` del proyecto, con `scripts/run_policy.py --model 2 --bundle /path/to/model_2_20k`; requiere entornos JAX y de control separados, calibración propia, rutas de cámara, instalación de OpenPI y tokenizer. No es compatible con `from_pretrained` genérico ni con inferencia alojada automática.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SO101 π0.5 Model 2 (20k) | 3.353.433.872 (FP32) | no disponible | streamed-npy-pytree-v1 | gemma | Hugging Face, inferencia solo local |
| π0.5 base (lerobot/pi05_base) | no disponible | no disponible | LeRobot | no disponible en la información | Hugging Face |
| SO101 π0.5 Model 1 (20k) | no disponible | no disponible | mismo formato del proyecto | gemma | Hugging Face, ejecución de entrenamiento separada |
| PaliGemma 3B PT 224 | aproximadamente 3B | no disponible | safetensors (Transformers) | Gemma | Hugging Face |

La comparación con π0.5 base y PaliGemma es de ascendencia, no de equivalencia funcional: este paquete es un posentrenamiento específico para el robot SO101 y no carga con APIs genéricas. Model 1 es una ejecución de entrenamiento distinta, no una continuación de Model 2.

## Limitaciones y advertencias

- El paquete es solo de inferencia: no incluye estado del optimizador, metadatos de reanudación, grabaciones del dataset ni ficheros del tokenizer, y no puede pasarse a la opción `--resume` del entrenador.
- No es un checkpoint nativo de Transformers, LeRobot safetensors ni Orbax; las APIs `from_pretrained` genéricas no cargan este directorio y la inferencia alojada automática está desactivada.
- Las estadísticas de normalización `data/norm_stats.json` son específicas del entrenamiento de este modelo y no deben mezclarse entre modelos.
- La calibración del dataset describe el robot grabado; copiar offsets de homing de otro robot no es una solución general de despliegue, y los valores de encoder de suelo de cierre son específicos de cada dispositivo.
- La partición B no tiene episodios reservados de validación ni test, por lo que la evaluación fuera de la partición A es limitada.
- La equivalencia de exportación se verificó solo para una entrada de prueba, sin conexión de serie, cámaras ni motores; no demuestra tasa de éxito ni identidad numérica entre máquinas.
- Riesgo de sobreajuste a las condiciones de iluminación, cámara y banco de trabajo de los 89 episodios; no hay datos publicados sobre generalización a entornos nuevos.
- Licencia Gemma: el uso comercial está sujeto a los Gemma Terms of Use enlazados en la model card.
- El modelo declara idiomas en y zh, pero las capacidades lingüísticas se limitan al condicionamiento por instrucción; no es un modelo de propósito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhuantai/so101-pi05-model-2-20k
- Proyecto GitHub: https://github.com/zhantaicigu/so101-pi05-posttraining
- Revisión de código de validación: https://github.com/zhantaicigu/so101-pi05-posttraining/tree/5109ed8b3372a3e692c8ea27729379f869d76d04
- Otra versión del modelo: https://huggingface.co/zhuantai/so101-pi05-model-1-20k
- OpenPI (Physical Intelligence): https://github.com/Physical-Intelligence/openpi
- Model card de referencia π0.5: https://huggingface.co/lerobot/pi05_base
- PaliGemma 3B PT 224: https://huggingface.co/google/paligemma-3b-pt-224
- Dataset de entrenamiento: https://huggingface.co/datasets/zhuantai/so101-pi05-latest-ab
- Licencia Gemma: https://ai.google.dev/gemma/terms
