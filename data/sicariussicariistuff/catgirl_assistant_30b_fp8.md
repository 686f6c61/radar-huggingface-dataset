# SicariusSicariiStuff/Catgirl_Assistant_30B_FP8

## Resumen
Catgirl_Assistant_30B_FP8 es una cuantización en FP8 de Catgirl_Assistant_30B, un modelo de tipo vision-lenguaje (pipeline image-text-to-text) publicado por SicariusSicariiStuff. El modelo original cuenta con aproximadamente 29.776 millones de parámetros y está orientado a conversación en inglés, recibiendo como entrada imágenes y texto para producir respuestas de texto.

La versión publicada aquí reduce el peso del modelo a formato FP8 mediante compressed-tensors, con un tamaño de repositorio de 34,4 GB, lo que facilita su despliegue en GPUs con menos VRAM que el modelo en precisión completa. Está integrada con la librería transformers y es compatible con endpoints.

La ficha se ha elaborado con los metadatos del Hub y la model card disponible en el momento de la consulta; no hay datos sobre benchmarks, licencia explícita ni composición del entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de transformers, family muse_glimmer según metadatos) |
| Parametros totales | 29.776.626.688 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (formato compressed-tensors) |
| Idiomas soportados | inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors, FP8) |

## Arquitectura y entrenamiento
No se dispone de información detallada sobre la arquitectura interna más allá de su naturaleza multimodal de tipo image-text-to-text y de la librería de despliegue (transformers). Los metadatos indican que el modelo base es SicariusSicariiStuff/Catgirl_Assistant_30B, del que esta versión es una cuantización FP8, pero no se especifica el tipo de transformer, si es MoE, ni detalles como el número de capas o cabezas.

Tampoco hay información pública sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni innovaciones técnicas en la cuantización más allá del uso de compressed-tensors para FP8. No se ha publicado información sobre estas fases en la documentación disponible.

## Capacidades
- Generación de texto en inglés, orientada a conversación.
- Procesamiento de entradas de imagen y texto (image-text-to-text): el modelo recibe imágenes junto con texto y genera respuestas.
- Conversación multi-turno (el pipeline se etiqueta como conversational).
- Integración con transformers y endpoints.
- Capacidades de tool calling, agentes, razonamiento matemático y código: no disponibles en la documentación proporcionada.
- Capacidades multilingües: el modelo está etiquetado como en; no se documentan otros idiomas.

## Casos de uso
- Ayudante conversacional multimodal: el modelo puede recibir imágenes y texto para describir, responder preguntas o mantener una conversación en inglés sobre el contenido visual, adecuado para asistentes de escritorio o aplicaciones de chat.
- Análisis y descripción de imágenes en prototipos: en pipelines de investigación que requiere un modelo de 30B con buena calidad lingüística y capacidad visual, sin tanto énfasis en restricciones de licencia.
- Evaluación de cuantizaciones FP8 en investigación: sirve como caso práctico para comparar rendimiento del modelo original frente a la versión comprimida en compressed-tensors.
- Despliegue con endpoints compatibles: el modelo está marcado como endpoints_compatible, por lo que puede utilizarse en servicios gestionados o propios que soporten el formato sin cuantización manual.
- Generación de respuestas asistidas en aplicaciones de diseño o edición: la combinación de entrada visual y conversación permite proponer descripciones o sugerencias sobre una imagen cargada por el usuario.
- Asistente de accesibilidad: el modelo puede convertir descripciones de imágenes en texto legible para aplicaciones de accesibilidad, siempre que la licencia se aclare antes de producción.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia del peso en FP8: aproximadamente 30 GB para el modelo en sí, más overhead de contexto y activaciones; se recomienda al menos 40 GB de VRAM para un funcionamiento cómodo.
- GPUs recomendadas: NVIDIA H100, A100 80GB, o GPUs con al menos 40 GB de VRAM con soporte de operaciones FP8 (por ejemplo, Ada Lovelace o Hopper).
- Consumer GPU: el modelo de 30B en FP8 no cabe en GPUs de consumo típicas (RTX 4090 de 24 GB, RTX 3090 de 24 GB) sin técnicas adicionales de offloading o cuantización más agresiva.
- Opciones de despliegue: transformers como librería principal; al estar en formato compressed-tensors, es necesaria compatibilidad con ese formato (por ejemplo, vLLM o TGI en versiones que lo soporten). llama.cpp y Ollama no se han indicado como soportados en la documentación.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de información suficiente para comparar con modelos concretos de la misma categoría. Se puede mencionar que el modelo base SicariusSicariiStuff/Catgirl_Assistant_30B es la referencia natural frente a esta cuantización FP8, pero no hay datos de rendimiento comparativo ni de licencias que permitan una tabla rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Catgirl_Assistant_30B_FP8 | 29,78B | no disponible | no disponible | Hugging Face (transformers) |
| Catgirl_Assistant_30B | no disponible | no disponible | no disponible | Hugging Face (base) |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La licencia no está indicada en el Hub ni en la model card: no se puede asumir uso comercial sin confirmación del autor.
- El modelo está etiquetado solo en inglés; no hay garantía de rendimiento en castellano ni en otros idiomas.
- Al ser una cuantización FP8, puede haber degradación sutil de calidad frente al modelo base; no se han publicado evaluaciones que lo cuantifiquen.
- No hay información sobre sesgos ni sobre el origen de los datos de entrenamiento.
- Riesgo de alucinación: no cuantificado, aunque es esperable en modelos de lenguaje conversacionales de 30B sin documentación de RLHF.
- La longitud de contexto no está disponible, lo que dificulta planificar aplicaciones con entradas largas o conversaciones extensas.
- El modelo lleva poco tiempo publicado (creado en diciembre de 2026) y no tiene descargas ni valoraciones, por lo que conviene validar el comportamiento antes de llevarlo a producción.

## Enlaces
- [SicariusSicariiStuff/Catgirl_Assistant_30B_FP8](https://huggingface.co/SicariusSicariiStuff/Catgirl_Assistant_30B_FP8)
- Modelo base: [SicariusSicariiStuff/Catgirl_Assistant_30B](https://huggingface.co/SicariusSicariiStuff/Catgirl_Assistant_30B)
