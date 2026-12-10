# zchn/smolvla_green_grip_PG83

## Resumen

PG83 es un policy de robótica basado en SmolVLA, un modelo vision-language-action (VLA) de tipo transformer que combina un codificador visual, un modelo de lenguaje y un decodificador de acciones para controlar brazos robóticos a partir de instrucciones en lenguaje natural e imágenes de cámara. Lo desarrolla el usuario zchn como un fine-tune de `lerobot/smolvla_base`, y está especializado en una única tarea: agarrar la barra azul (la "boca") en un montaje con dos cajas verdes que hacen de ojos, dentro de un proyecto de construcción de caras emoji con un brazo SO-101.

El modelo tiene 450 millones de parámetros y se distribuye en formato safetensors con licencia Apache 2.0. Su relevancia es acotada: se trata de un checkpoint de investigación que demuestra el flujo de trabajo de LeRobot para afinar políticas VLA con datos reales y datos sintéticos de un gemelo digital en MuJoCo (el 75 % de los episodios de entrenamiento provienen del simulador), lo que resulta interesante como evidencia de que la mezcla de datos simulados y reales mejora la tasa de éxito en el mundo físico.

No es un modelo de propósito general ni un asistente conversacional: es una política de control motor entrenada para un hardware, unas cámaras y una mesa concretos, y no está probada para seguridad. Cualquier uso fuera de ese montaje requeriría reentrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action, transformer; fine-tune de lerobot/smolvla_base) |
| Parametros totales | 450.046.176 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible (la tarea se especifica en ingles: "grip the blue box") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA que procesa observaciones multimodales (imágenes de cámara y estado proprioceptivo del robot) junto con una instrucción textual, y genera secuencias de acciones motoras. En este caso, la entrada consta de una cámara frontal fija (`observation.images.front`) y una cámara de muñeca (`observation.images.handeye`) a resolución 480 x 640, más un vector de estado de 24 valores que codifica posiciones, cargas, corrientes y velocidades de las 6 articulaciones. La salida son chunks de acciones, cada una con 6 objetivos articulares.

El entrenamiento parte de `lerobot/smolvla_base` y encadena varios fine-tunes: el checkpoint inicial de esta cadena es PG67 en el paso 6.000 (no publicado), que a su vez deriva de PG52 en el paso 20.000, entrenado 6.000 pasos adicionales sobre 434 episodios reales. PG83 se entrenó 2.500 pasos con batch 4 y tasa de aprendizaje 1e-5 sobre hardware Mac con backend MPS, usando 224 episodios de agarre de barra del dataset DG41, de los cuales el 75 % son datos sintéticos generados en un gemelo MuJoCo del brazo y el resto agarres reales. La configuración completa y la lista de episodios están en `train_config.json`. No se documenta uso de RLHF ni DPO, lo cual es esperable en una política de control motor.

## Capacidades

- Control motor de un brazo SO-101 mediante generación de chunks de acciones de 6 articulaciones a partir de observaciones visuales y de estado.
- Ejecución de una tarea de agarre específica: sujetar la barra azul descrita por la instrucción "grip the blue box".
- Fusión de dos vistas de cámara (frontal fija y de muñeca) con estado proprioceptivo de 24 valores.
- Generalización limitada dentro del montaje entrenado, incluyendo agarres reales y agarres en el gemelo MuJoCo.
- No soporta tool calling, function calling, razonamiento multi-paso, ni capacidades multilingües en el sentido de un LLM; la instrucción de tarea es fija.
- No dispone de modo de razonamiento explícito ni de etiquetas think.

## Casos de uso

- Automatización de una celda de montaje con SO-101: el policy ejecuta el agarre de la barra mientras scripts externos gestionan los transportes y las colocaciones, encajando en una arquitectura de "política para habilidades, scripts para logística".
- Investigación en aprendizaje por imitación con datos simulados: sirve como referencia para medir la ganancia de mezclar episodios de un gemelo MuJoCo con episodios reales (29/40 frente a 15/40 del checkpoint sin datos de simulador).
- Prototipado de pipelines LeRobot 0.6.2: ejemplo funcional de integración de un policy tipo `smolvla` con planificador de descenso previo al punto de agarre.
- Evaluación de robustez sim-to-real: permite estudiar cómo se transfiere una política entrenada mayoritariamente en simulación a un brazo físico con cámaras reales.
- Docencia y demostraciones de VLA en robótica de bajo coste: el tamaño de 450 M parámetros y el formato safetensors facilitan su despliegue en estaciones de trabajo convencionales.
- Generación de datos de evaluación para comparar checkpoints de una misma cadena de fine-tunes (PG52, PG67, PG78, PG83) sobre la misma tarea de agarre.

## Benchmarks y rendimiento

| Metrica | PG83 | PG78 (sin datos de gemelo) |
|---|---|---|
| Agarre de barra en gemelo MuJoCo (exitos / intentos) | 29/40 | 15/40 |
| Caras completadas con dos ojos y barra en brazo real (12-09-2026) | 6/12 | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible; no aplican a una política de control motor.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 450 M parámetros en safetensors, la inferencia cabe holgadamente en GPUs de consumo, aunque el autor entrenó en Mac con MPS, no en CUDA.
- GPU recomendadas: no disponibles; por tamaño, cualquier GPU con 8 GB o más debería alojar los pesos, pero no hay validación publicada.
- Cabe en GPU de consumo: previsiblemente sí (RTX 3060/4060 y superiores), sin datos de latencia publicados.
- Opciones de despliegue: LeRobot 0.6.2 con el tipo de política `smolvla`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no son adecuados para políticas de acción.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zchn/smolvla_green_grip_PG83 | 450 M | no disponible | Agarre de barra en SO-101 | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA base para fine-tune | no disponible en la informacion | Hugging Face |
| PG78 (checkpoint de la misma cadena) | no disponible | no disponible | Agarre de barra en SO-101 sin datos de gemelo | no disponible | No publicado |

No se dispone de datos suficientes para comparar con políticas VLA de otros autores (por ejemplo, familias OpenVLA o RT-2) en parametros, contexto y rendimiento dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no está probado para seguridad.
- Funciona únicamente en el montaje entrenado: un brazo SO-101 concreto, sus cámaras y su mesa; no generaliza a otras configuraciones sin reentrenamiento.
- Requiere que un planificador externo coloque el brazo en el punto de descenso previo al agarre; la política no planifica el movimiento hasta allí.
- Los scripts externos gestionan transportes y colocaciones; el policy solo ejecuta el agarre, por lo que no es un sistema autónomo completo.
- Riesgo de alucinación no aplica en el sentido de un LLM, pero sí existe riesgo de acciones fallidas o imprecisas fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados; el entrenamiento con un 75 % de datos sintéticos puede introducir una brecha sim-to-real no caracterizada más allá de las pruebas citadas.
- La instrucción de tarea es fija y en inglés; no hay soporte multilingüe documentado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de pruebas de seguridad y la dependencia de hardware específico desaconsejan su uso en producción sin validación propia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que refleja una validación comunitaria nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zchn/smolvla_green_grip_PG83
- Dataset de entrenamiento: https://huggingface.co/datasets/zchn/so101_green_grip_DG44
- Modelo base: https://huggingface.co/lerobot/smolvla_base
