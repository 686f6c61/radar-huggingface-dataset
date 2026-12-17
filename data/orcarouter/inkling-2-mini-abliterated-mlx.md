# orcarouter/Inkling-2-Mini-abliterated-MLX

## Resumen

Inkling-2-Mini-abliterated-MLX es una versión cuantizada en formato MLX del modelo Inkling-2-Mini de Thinking Machines, publicada por el usuario orcarouter. Se trata de un modelo de arquitectura MoE (Mixture of Experts) multimodal de tipo image-text-to-text, adaptado específicamente para su ejecución en hardware Apple Silicon mediante la librería MLX. La variante "abliterated" indica que se ha aplicado una técnica de ablación de direcciones de rechazo para reducir los mecanismos de negativa del modelo base, orientándolo a un uso menos restrictivo.

El modelo deriva directamente de `thinkingmachines/Inkling-2-Mini` y conserva su licencia Apache 2.0. El repositorio ocupa 27,4 GB en disco, lo que sugiere pesos en precisión mixta (mixed-precision) con componentes NVFP4. Está etiquetado como "uncensored" y "abliterated", y su acceso está restringido (gated), requiriendo aceptar condiciones en Hugging Face antes de la descarga.

La relevancia de esta ficha radica en que cubre un caso poco común: un modelo MoE multimodal cuantizado para Apple Silicon con modificación de alineación. No obstante, la información pública disponible sobre el modelo base y sus benchmarks es muy limitada, por lo que numerosos parámetros se indican como "no disponible".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), multimodal image-text-to-text |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | mixed-precision, NVFP4 (según tags); formato MLX |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

La información disponible confirma que el modelo emplea una arquitectura MoE y que acepta entradas de imagen y texto (`image-text-to-text`), lo que implica un codificador visual acoplado a un backbone de lenguaje con expertos dispersos. Los tags indican cuantización en precisión mixta con componentes NVFP4, una técnica de compresión de pesos que reduce el tamaño del modelo a costa de una posible pérdida de precisión en capas concretas.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si el modelo base utilizó RLHF, DPO u otras técnicas de alineación. La modificación "abliterated" consiste en la ablación de direcciones de activación asociadas al rechazo, un procedimiento que altera los pesos o las activaciones para suprimir respuestas de negativa. Tampoco se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal en la información proporcionada.

## Capacidades

- Generación de texto en inglés con arquitectura MoE.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Capacidad de razonamiento y generación de código: no confirmada explícitamente en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al inglés según el tag de idioma.
- Modo "thinking": no disponible.
- Comportamiento menos restrictivo que el modelo base gracias a la ablación de rechazo (variante abliterated/uncensored).

## Casos de uso

- Análisis de imágenes en local en Apple Silicon: el formato MLX permite ejecutar el modelo directamente en Macs con chip M-series, útil para prototipos de descripción de imágenes o extracción de información visual sin depender de la nube.
- Investigación sobre alineación y seguridad: la variante abliterated sirve como objeto de estudio para comparar el comportamiento de un modelo base frente a uno con direcciones de rechazo ablacionadas.
- Evaluación de cuantización NVFP4 y precisión mixta: útil para medir el impacto de la compresión de pesos en un MoE multimodal sobre tareas de percepción visual y generación de texto.
- Prototipado de asistentes multimodales en entornos de desarrollo con hardware Apple: integrable en aplicaciones macOS o iOS mediante MLX para pruebas de concepto.
- Benchmarking de inferencia en Apple Silicon: el modelo permite comparar throughput y latencia de un MoE multimodal cuantizado frente a alternativas GGUF en el mismo hardware.
- Experimentación con modelos "uncensored" en entornos controlados: para estudiar sesgos y límites de seguridad en investigación académica, siempre con las salvaguardas adecuadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 27,4 GB, por lo que se requiere al menos ~28-32 GB de memoria unificada para cargar los pesos completos; con cuantización adicional podría reducirse, pero no se documenta.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (Mac Studio, MacBook Pro con chip M-series de gama alta). No aplica a GPUs NVIDIA/AMD por el formato MLX.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo estándar por el formato MLX; en Apple Silicon de gama alta (32 GB o más) sí.
- Opciones de despliegue: MLX (librería nativa), potencialmente convertibles a GGUF mediante herramientas de conversión, aunque no se documenta.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-abliterated-MLX | no disponible (MoE) | no disponible | Apache 2.0 | Gated en Hugging Face |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | no disponible | no disponible | Hugging Face |
| Alternativas MoE multimodales abliterated en MLX | no disponible | no disponible | no disponible | no disponible |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La ablación de rechazo ("abliterated") elimina o reduce las negativas del modelo, lo que puede incrementar el riesgo de generar contenido inapropiado o dañino; no es adecuado para producción sin filtros adicionales.
- Riesgo de alucinación: no cuantificado, pero inherente a modelos de lenguaje; la cuantización NVFP4 puede agravarlo.
- Limitación de idioma: solo inglés según los tags; no se garantiza rendimiento en castellano.
- Licencia Apache 2.0 permite uso comercial, pero el acceso al repositorio está restringido (gated) y requiere aceptar condiciones.
- La cuantización en precisión mixta y NVFP4 puede degradar la calidad frente al modelo base en tareas sensibles.
- No hay información sobre el contexto máximo, lo que impide planificar aplicaciones con ventanas largas.
- El formato MLX limita el despliegue a ecosistema Apple; no es directamente compatible con vLLM, TGI o llama.cpp sin conversión.
- El modelo base y sus datos de entrenamiento no están documentados en la información disponible, lo que dificulta evaluar sesgos heredados.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated-MLX
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
