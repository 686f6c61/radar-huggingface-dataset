# RLinf/Lento-1.0

## Resumen

Lento-1.0 es un modelo de visión-lenguaje (VLM) especializado en robótica y agentes encarnados, desarrollado por RLinf. Se construye como un fine-tuning del modelo base Qwen/Qwen3.8-27B y está orientado a tareas de "robot-use-agent": interpretación de imágenes y texto para la toma de decisiones en entornos físicos, control de robots y razonamiento multi-paso en dominios de IA encarnada. El modelo se distribuye bajo licencia Apache 2.0, aunque con acceso restringido (gated) en Hugging Face.

Con aproximadamente 27.780 millones de parámetros (27,78 B) y un tamaño de repositorio de 55,6 GB en formato safetensors, Lento-1.0 se posiciona en la categoría de VLMs de gran escala. Su pipeline declarado es "robotics", y los tags incluyen referencias a ecosistemas propios del autor como RLinf, RPent y RUAInfer, lo que sugiere un stack de inferencia y entrenamiento específico para agentes robóticos.

La relevancia de este modelo radica en su especialización: frente a VLMs generalistas, Lento-1.0 está afinado para el razonamiento encarnado y la interacción con entornos físicos, un nicho en crecimiento dentro de la IA open source. No obstante, la información pública disponible es muy limitada (0 descargas, 0 likes, sin benchmarks publicados), por lo que muchas especificaciones deben marcarse como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (VLM, basado en Qwen3.8-27B); detalles específicos no disponibles |
| Parametros totales | 27.781.427.952 (≈27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.8-27B |
| Pipeline | image-text-to-text (robotics) |
| Acceso | Restringido (gated) |
| Tamaño del repositorio | 55,6 GB |

## Arquitectura y entrenamiento

Lento-1.0 es un fine-tuning del modelo Qwen/Qwen3.8-27B, un VLM de aproximadamente 27,78 B de parámetros. La arquitectura subyacente es un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). El modelo está etiquetado con el tag `qwen3_5`, lo que sugiere que el base model pertenece a la familia Qwen3.5/3.8. No se dispone de información pública sobre la composición del dataset de entrenamiento, el número de tokens utilizados, ni si se aplicaron técnicas de RLHF, DPO o aprendizaje por refuerzo específico para robótica.

Los tags `robot-use-agent`, `embodied-ai`, `rlinf`, `rpent` y `ruainfer` indican que el modelo fue entrenado o adaptado dentro de un ecosistema de agentes encarnados. Es probable que el fine-tuning incluya datos de trayectorias robóticas, instrucciones de manipulación y razonamiento multi-paso, aunque estos detalles no están confirmados en la información disponible. No se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal.

## Capacidades

- Procesamiento multimodal imagen-texto: interpretación conjunta de imágenes y lenguaje para tareas de percepción y decisión.
- Razonamiento encarnado (embodied reasoning): planificación de acciones en entornos físicos y control de agentes robóticos.
- Agentes multi-paso: capacidad declarada como "robot-use-agent", orientada a la ejecución de secuencias de acciones.
- Generación de texto y descripciones visuales.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Capacidades multilingües: limitadas al inglés según el campo `languages`.
- Modo thinking: no confirmado; no se mencionan etiquetas think en la información disponible.
- Visión: sí (pipeline image-text-to-text).
- Audio: no disponible.

## Casos de uso

- Control de robots manipuladores: el modelo puede recibir imágenes de cámaras y comandos en lenguaje natural para generar secuencias de acciones de manipulación, aprovechando su especialización en embodied-ai.
- Navegación de agentes móviles: interpretación de escenas visuales para decidir trayectorias y evitar obstáculos en entornos controlados.
- Automatización de tareas de pick-and-place: integración en pipelines de robótica industrial donde se requiere razonamiento visual y planificación de movimientos.
- Asistencia a operadores remotos: el modelo puede describir escenas captadas por cámaras y sugerir acciones, actuando como copiloto para teleoperación.
- Evaluación de políticas robóticas: uso como modelo de referencia o juez en entornos de simulación para comparar trayectorias generadas por otros agentes.
- Investigación en IA encarnada: fine-tuning adicional o experimentación con el ecosistema RLinf/RPENT para estudiar razonamiento multi-paso en robótica.
- Generación de instrucciones paso a paso a partir de imágenes: útil en documentación técnica o entrenamiento de operarios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 27,78 B de parámetros, en FP16 se requieren aproximadamente 55,6 GB de VRAM (coincide con el tamaño del repo). En cuantización de 8 bits, ~28 GB; en 4 bits, ~14-16 GB (estimaciones teóricas, no confirmadas por el autor).
- GPU recomendadas: A100 80 GB, H100 80 GB para FP16; A6000 48 GB o L40S 48 GB para 8 bits; RTX 4090 24 GB solo en cuantización de 4 bits (estimación).
- ¿Cabe en consumer GPU? Solo en configuraciones de cuantización agresiva (4 bits) en GPUs de 24 GB como la RTX 4090; no cabe en FP16.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados. El tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| Lento-1.0 | ≈27,78 B | no disponible | Apache 2.0 | Robótica / embodied-ai | Gated en HF |
| Qwen3.8-27B (base) | ≈27,78 B | no disponible | no disponible | VLM generalista | no disponible |
| Otros VLMs de ~27B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer comparativas cuantitativas con alternativas de la misma categoría. Se recomienda consultar la model card del base model Qwen/Qwen3.8-27B para obtener datos de referencia.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.
- Riesgo de alucinación: como todo VLM, puede generar descripciones o planes de acción incorrectos, especialmente en escenas no vistas durante el entrenamiento.
- Sesgos: no documentados; al derivar de Qwen3.8-27B, puede heredar sesgos del modelo base.
- Especialización estrecha: su fine-tuning para robótica puede degradar capacidades generalistas de conversación o código.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el acceso gated y los términos del base model deben verificarse.
- Caveat para producción: la falta de documentación sobre cuantización, contexto y latencia dificulta su despliegue en entornos reales sin evaluación previa.
- Fecha de creación (2026-12-13) y 0 descargas: modelo muy reciente y sin validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/RLinf/Lento-1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio del autor (RLinf): no disponible en la información proporcionada
- Paper: no disponible
- Blog o demo: no disponible
