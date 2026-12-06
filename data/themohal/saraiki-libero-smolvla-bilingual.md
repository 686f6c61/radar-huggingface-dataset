# themohal/saraiki-libero-smolvla-bilingual

## Resumen

Saraiki Libero SmolVLA Bilingual es una política visión-lenguaje-acción (VLA) obtenida por ajuste fino del modelo base `lerobot/smolvla_base` sobre el conjunto de datos `themohal/saraiki-libero`. Lo desarrolla el usuario de Hugging Face `themohal` y su propósito es controlar un brazo robótico Franka Panda (tipo `panda`) a partir de dos cámaras RGB de 256x256 píxeles y un vector de estado de 8 dimensiones, emitiendo acciones de 7 dimensiones. Se enmarca en el ecosistema LeRobot de Hugging Face, que estandariza el entrenamiento y despliegue de políticas robóticas.

El modelo pertenece a la familia SmolVLA, presentada en el artículo arXiv 2506.01844 como una VLA compacta y eficiente capaz de ejecutarse en hardware de consumo. Con 604.934.176 parámetros (aproximadamente 0,6 mil millones), se sitúa muy por debajo de las VLA convencionales de varios miles de millones de parámetros, lo que reduce los requisitos de cómputo en inferencia.

Su rasgo diferencial es el multilingüismo: las instrucciones de las tareas están redactadas en saraiki (una lengua indoaria hablada principalmente en la provincia de Punyab, Pakistán), con variantes ortográficas y léxicas repartidas entre las distintas descripciones. Esto lo convierte en un caso de estudio interesante sobre la capacidad de las VLA compactas para seguir instrucciones en lenguas de bajos recursos, aunque el modelo no está pensado para generación de texto general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Visión-lenguaje-acción (VLA) compacta de la familia SmolVLA, sobre LeRobot |
| Parámetros totales | 604.934.176 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible como campo formal; las instrucciones del dataset están en saraiki |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `lerobot/smolvla_base`, una política VLA que combina un codificador visual, un codificador de lenguaje y un decodificador de acciones entrenado por imitación (behavior cloning) sobre demostraciones teleoperadas. La model card no detalla la composición interna de los bloques ni la estrategia exacta de fusión multimodal; solo confirma la arquitectura SmolVLA referenciada en el artículo 2506.01844. Las entradas son dos imágenes de 256x256 (features `observation.images.image` y `observation.images.image2`), un vector de estado de 8 dimensiones (`observation.state`) y una instrucción en lenguaje natural; la salida es un vector de acción de 7 dimensiones.

El entrenamiento se realizó sobre el dataset `themohal/saraiki-libero`, con 1.693 episodios y 273.465 fotogramas a 10 FPS (unas 7,6 horas de datos efectivos). Las tareas cubren manipulaciones domésticas de tipo LIBERO: colocar tazas en platos, introducir objetos en el microondas, encender el fogón, abrir cajones, guardar libros en una estantería o depositar una botella de vino en una rejilla. Las instrucciones aparecen en saraiki con múltiples paráfrasis por tarea (entre cinco y seis variantes por objetivo), lo que aporta robustez frente a la variabilidad lingüística. No se documenta el uso de RLHF, DPO ni decodificación especulativa.

## Capacidades

- Control robótico de un Franka Panda a partir de instrucciones en lenguaje natural en saraiki.
- Percepción visual dual: procesa simultáneamente dos cámaras RGB de 256x256.
- Fusión de estado propioceptivo de 8 dimensiones y observaciones visuales para generar acciones de 7 dimensiones.
- Ejecución de tareas de manipulación doméstica: apilar, colocar, abrir cajones, accionar el microondas o el fogón, guardar objetos.
- Seguimiento de instrucciones con paráfrasis: el dataset incluye entre cinco y seis formulaciones distintas por tarea.
- No dispone de tool calling, function calling, agentes multi-paso ni modo de razonamiento explícito.
- No se documentan capacidades de generación de texto, código, matemáticas, visión general, audio ni diálogo multilingüe más allá de la comprensión de instrucciones de control.

## Casos de uso

- Automatización de laboratorio de robótica: servir como política de referencia para reproducir las tareas LIBERO en un Franka Panda real o simulado, con dos cámaras y estado articular de 8 dimensiones.
- Investigación en VLA de bajos recursos: evaluar hasta qué punto un modelo de 0,6 mil millones de parámetros puede seguir instrucciones en saraiki, una lengua con escasa representación en corpus de entrenamiento.
- Prototipado de asistentes domésticos: el modelo puede ejecutar tareas como colocar un objeto en una estantería, abrir un cajón o introducir recipientes en el microondas, útiles para demostrar flujos de manipulación en entornos de cocina.
- Estudio de robustez lingüística: comparar el rendimiento con instrucciones en saraiki frente a traducciones al urdu o al inglés para medir la transferencia entre lenguas.
- Base para ajuste fino adicional: al estar bajo licencia Apache 2.0 y en formato LeRobot, puede reentrenarse con nuevos datasets de manipulación sin restricciones de uso comercial.
- Docencia y divulgación: su tamaño reducido y su integración con LeRobot lo hacen adecuado para cursos de robótica de imitación y para demostraciones en hardware de consumo.
- Evaluación de sesgos de instrucción: analizar cómo responde el modelo a variantes ortográficas y dialectales del saraiki presentes en el dataset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 604,9 millones de parámetros, los pesos en fp32 ocupan aproximadamente 2,4 GB, en fp16 unos 1,2 GB y en int8 unos 0,6 GB, sin contar activaciones ni buffers de las cámaras.
- GPU recomendadas: no disponibles en la documentación; por tamaño, una GPU consumer con 8 GB o más debería ser suficiente para inferencia en fp16, aunque no se confirma oficialmente.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo y la orientación de SmolVLA a hardware de consumo, pero no se aportan cifras oficiales.
- Opciones de despliegue: LeRobot (librería nativa), con soporte de `lerobot` para carga y ejecución de políticas; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Saraiki Libero SmolVLA Bilingual | 604.934.176 | no disponible | VLA para Franka Panda | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible en la información | no disponible | VLA base SmolVLA | no disponible en la información | Hugging Face |
| Otros ajustes LIBERO de SmolVLA | no disponible | no disponible | VLA para manipulación | variable | Hugging Face |

No se dispone de datos de benchmarks ni de especificaciones completas de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- El modelo está especializado en un único robot (Franka Panda) y en un conjunto cerrado de tareas domésticas; no generaliza a otros brazos ni a otros dominios sin reentrenamiento.
- Las instrucciones de entrenamiento están en saraiki; no se documenta el comportamiento con instrucciones en otros idiomas, por lo que el soporte multilingüe efectivo es desconocido.
- Riesgo de sobreajuste a las paráfrasis del dataset: las cinco o seis variantes por tarea pueden no cubrir la diversidad real de formulaciones de un usuario.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con demostraciones teleoperadas hereda las limitaciones de la distribución de datos (posiciones, iluminación, objetos concretos).
- Riesgo de alucinación en el sentido de ejecutar acciones no solicitadas o fallar ante instrucciones fuera de distribución; no hay evaluación publicada de robustez.
- La licencia Apache 2.0 permite uso comercial, pero el modelo depende del ecosistema LeRobot y de sus dependencias, cuyas licencias deben verificarse por separado.
- El repositorio ocupa 61,6 GB, lo que puede dificultar su descarga y almacenamiento en entornos con recursos limitados.
- No se han publicado métricas de éxito en tareas (success rate), latencia ni pruebas en hardware real, lo que limita su uso directo en producción sin validación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/themohal/saraiki-libero-smolvla-bilingual
- Dataset de entrenamiento: https://huggingface.co/datasets/themohal/saraiki-libero
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Artículo SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
