# vla-liberoplus/smolvla-liberoplus

## Resumen

SmolVLA fine-tuned on LIBERO-Plus es un checkpoint de política visión-lenguaje-acción (VLA) de aproximadamente 450 millones de parámetros, desarrollado en el marco del proyecto de robustez VLA de WPI y publicado bajo el identificador `vla-liberoplus/smolvla-liberoplus`. Se trata de un ajuste fino del modelo base `lerobot/smolvla_libero` sobre demostraciones generadas por el profesor π₀.₅, con un objetivo explícito de reparar el comportamiento espacial del modelo original.

El modelo recibe una instrucción de tarea en lenguaje natural, dos vistas de cámara y el estado del robot, y predice acciones relativas del robot. Está pensado para aprendizaje por imitación en entornos robóticos de manipulación, concretamente el benchmark LIBERO-Plus, y se distribuye con la librería LeRobot 0.6.1.

Su relevancia radica en que documenta de forma trazable una cadena de versiones (SmolVLA publicado → Combined v3 → reparación espacial final) con identificadores de ejecución y pasos concretos, lo que permite reproducir experimentos y comparar el efecto de distintas estrategias de aumento de datos y destilación desde un profesor más grande. La licencia es Gemma, con acceso restringido mediante aceptación de términos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (SmolVLA), política de imitación sobre LeRobot |
| Parámetros totales | ~450 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (instrucciones de tarea en lenguaje natural; idioma no especificado) |
| Licencia | Gemma (acceso restringido, con política de uso prohibido) |
| Formato de pesos | safetensors (`model.safetensors`) + `config.json` + procesadores JSON y safetensors |

## Arquitectura y entrenamiento

SmolVLA es una política visión-lenguaje-acción de tipo transformer que combina observaciones visuales (dos vistas de cámara), el estado del robot y una instrucción textual para predecir acciones relativas. El checkpoint aquí descrito parte de los pesos publicados de `lerobot/smolvla_libero` (revisión `a24f1f380461b665158d52acd140152c79e8b36d`) y se entrena mediante aprendizaje por imitación sobre demostraciones generadas por el profesor π₀.₅ (`lerobot/pi05_libero_finetuned_v044`, revisión `7152f13e34c6c115d808aea0e5d08aca74eac14b`).

La cadena de versiones documentada incluye: un control con demostraciones sin alterar (4.000 actualizaciones), un ajuste con corrupción de imágenes de cámara (4.000 actualizaciones), un Teacher v2 (100.000 actualizaciones), un Combined v3 (400.000 actualizaciones sobre el conjunto ampliado de demostraciones del profesor), un Spatial-balanced con inicio desde el baseline (20.000 actualizaciones) y, finalmente, la reparación espacial final (`v3_spatial_repair`), que continúa Combined v3 con 20.000 actualizaciones adicionales sobre el conjunto Spatial-balanced y replay. El entrenamiento usa AdamW y el checkpoint completo incluye estado del optimizador y del planificador para reanudar el entrenamiento. No se especifican en la información disponible el número total de tokens, la composición detallada del dataset ni si se aplicaron RLHF o DPO.

## Capacidades

- Predicción de acciones robóticas relativas a partir de instrucción textual, dos vistas de cámara y estado del robot.
- Aprendizaje por imitación para manipulación en el benchmark LIBERO-Plus.
- Procesamiento multimodal: entrada visual (dos cámaras) + estado proprioceptivo + lenguaje.
- Reparación de sesgo espacial mediante ajuste fino sobre el conjunto Spatial-balanced.
- Integración con el ecosistema LeRobot 0.6.1 (adaptador de evaluación SmolVLA incluido en el repositorio del proyecto).
- Soporte de reanudación de entrenamiento gracias al estado del optimizador y del planificador guardados.
- No se documentan en la información disponible capacidades de tool calling, agentes multi-paso, thinking mode, audio ni otras modalidades adicionales.

## Casos de uso

- Investigación en robustez VLA: el checkpoint sirve como referencia para estudiar cómo el ajuste fino con datos del profesor π₀.₅ y el conjunto Spatial-balanced corrige sesgos espaciales respecto al baseline publicado.
- Evaluación comparativa en LIBERO-Plus: permite reproducir los protocolos de evaluación archivados por versión y contrastar resultados entre checkpoints (control, noise, teacher_v2, combined_v3, spatial_repair).
- Destilación de profesor a estudiante: el modelo es un estudiante de 450 M parámetros entrenado sobre demostraciones de un profesor mayor, útil para analizar la transferencia de comportamiento en políticas compactas.
- Estudio de aumento de datos: la versión `noise` con corrupción de imágenes de cámara permite medir el efecto de la augmentación visual en el rendimiento de la política.
- Despliegue en simulación robótica: con el adaptador de LeRobot 0.6.1 se puede ejecutar la política en el simulador LIBERO-Plus para tareas de manipulación con instrucciones en lenguaje natural.
- Base para ajuste fino en dominios robóticos propios: al ser un checkpoint de imitación con procesadores de normalización incluidos, sirve como punto de partida para nuevas tareas de manipulación.
- Reproducibilidad de experimentos: los identificadores de ejecución y paso (por ejemplo, run `2540524`, step `020000`) permiten rastrear exactamente qué pesos corresponden a cada resultado publicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card remite a los protocolos de evaluación archivados por versión en el repositorio del proyecto (`results/smolvla`), pero no incluye cifras concretas de éxito en LIBERO-Plus ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; con ~450 M parámetros, una estimación orientativa en fp16 sería del orden de 1-2 GB de pesos, más memoria para las dos cámaras y el estado del robot, aunque el dato exacto no está publicado.
- GPU recomendadas: no especificadas; el proyecto usa un entorno LeRobot 0.6.1 en clúster, sin detallar el hardware.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible.
- Opciones de despliegue: LeRobot 0.6.1 con el adaptador de evaluación SmolVLA del proyecto; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplicables a una política VLA de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smolvla-liberoplus (este) | ~450 M | no disponible | VLA / imitación en LIBERO-Plus | Gemma (gated) | Hugging Face, acceso restringido |
| lerobot/smolvla_libero | ~450 M | no disponible | VLA / imitación en LIBERO | no disponible en la información | Hugging Face, público (baseline) |
| lerobot/pi05_libero_finetuned_v044 (profesor π₀.₅) | no disponible | no disponible | VLA / imitación en LIBERO | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia Gemma con acceso restringido: es necesario aceptar los Términos de Uso de Gemma y cumplir la política de uso prohibido antes de descargar o usar el checkpoint.
- Modelo especializado en un benchmark concreto (LIBERO-Plus) y en el simulador asociado; su generalización a robots físicos o dominios distintos no está documentada.
- Riesgo de sobreajuste a las demostraciones del profesor π₀.₅ y al conjunto Spatial-balanced, con posible degradación fuera de la distribución de entrenamiento.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- Idioma de las instrucciones no especificado; la cobertura multilingüe es desconocida.
- Checkpoint experimental: la model card indica que para checkpoints experimentales debe incluirse el identificador de ejecución y paso al solicitar acceso; no todos los pesos intermedios están publicados abiertamente.
- Requiere el entorno LeRobot 0.6.1 y los procesadores de normalización/desnormalización guardados; usarlo sin ellos produciría acciones en escala incorrecta.
- No apto para producción fuera del simulador sin validación adicional; no hay datos de latencia ni de robustez en hardware real.

## Enlaces

- Hugging Face: https://huggingface.co/vla-liberoplus/smolvla-liberoplus
- Repositorio del proyecto y código: https://github.com/psraynes/vla-liberoplus
- Datos de evaluación: https://github.com/psraynes/vla-liberoplus/tree/main/results/smolvla
- Baseline SmolVLA publicado: https://huggingface.co/lerobot/smolvla_libero
- Checkpoint profesor π₀.₅: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Adaptador de evaluación SmolVLA: https://github.com/psraynes/vla-liberoplus/tree/main/cluster/smolvla
- Esquema de archivos de checkpoint LeRobot: https://github.com/huggingface/lerobot/blob/v0.6.1/src/leobot/utils/constants.py#L41-L53
- Términos de uso de Gemma: https://gemma.ai/resources/terms/
- Política de uso prohibido de Gemma: https://gemma.ai/resources/prohibited-use/
- Papers referenciados en los tags: arXiv:2506.01844, arXiv:2504.16054, arXiv:2510.13626, arXiv:2306.03310
