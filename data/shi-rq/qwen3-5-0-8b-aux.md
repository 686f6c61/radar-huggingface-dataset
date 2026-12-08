# shi-rq/Qwen3.5-0.8B-AUX

## Resumen

Qwen3.5-0.8B-AUX es un modelo auxiliar de tipo juez (judge model) desarrollado por el usuario shi-rq, obtenido mediante destilación sobre el modelo base Qwen/Qwen3.5-0.8B. Su propósito es actuar como evaluador automático dentro de CaIR, un sistema que no se detalla en la información disponible. El modelo se ha afinado a partir de 24.000 muestras de juicio generadas por un modelo mayor, Qwen3.8-27B, lo que lo convierte en un destilado especializado en tareas de evaluación y comparación de respuestas.

Con 873.438.784 parámetros (aproximadamente 0,87 mil millones), se sitúa en la gama ultraligera, lo que facilita su despliegue en hardware modesto. La model card es extremadamente escueta y no proporciona detalles sobre arquitectura interna, longitud de contexto, composición del dataset de destilación ni proceso de alineación. El pipeline declarado es text-generation, aunque las etiquetas del repositorio incluyen también image-text-to-text, lo que sugiere capacidades multimodales heredadas del modelo base.

La relevancia de este modelo radica en su especialización: en lugar de competir como modelo generalista, está diseñado como componente de evaluación dentro de un pipeline mayor. Su licencia Apache 2.0 y su reducido tamaño lo hacen atractivo para integrarse en sistemas de evaluación automática, aunque la ausencia de benchmarks publicados y de documentación técnica limita la confianza para uso en producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de su pertenencia a la familia Qwen3.5 y su pipeline de text-generation. El modelo base es Qwen/Qwen3.5-0.8B, del que hereda la estructura transformer. Las etiquetas del repositorio incluyen qwen3_5 e image-text-to-text, lo que apunta a una posible capacidad multimodal heredada, aunque no se confirma en la model card.

El entrenamiento consistió en una destilación a partir de 24.000 muestras de juicio generadas por Qwen3.8-27B. No se especifica el número total de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado convencional. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La información sobre el proceso de destilación se limita a la frase de la model card que indica que el modelo base fue destilado a partir de esas 24.000 muestras de juicio.

## Capacidades

- Generación de texto y evaluación de respuestas: el modelo está especializado como juez dentro del sistema CaIR, por lo que su función principal es emitir juicios o valoraciones sobre textos.
- Destilación de capacidades de un modelo mayor: al haberse entrenado con muestras de Qwen3.8-27B, puede reproducir patrones de evaluación aprendidos de un modelo de mayor escala.
- Posible soporte multimodal: la etiqueta image-text-to-text sugiere capacidad de procesar imágenes junto con texto, aunque no se detalla en la model card.
- Conversación: la etiqueta conversational indica soporte para diálogos multi-turno.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (thinking mode, visión, audio): no disponible en la información proporcionada, salvo la posible vertiente image-text-to-text.

## Casos de uso

- Evaluación automática de respuestas en pipelines de generación: el modelo puede actuar como juez que puntúa o compara salidas de otros modelos dentro de CaIR, aprovechando su entrenamiento específico con 24.000 muestras de juicio.
- Filtrado de datos sintéticos: dado su origen como destilado de un modelo juez, puede emplearse para seleccionar o descartar muestras generadas por modelos mayores antes de incorporarlas a un dataset de entrenamiento.
- Control de calidad en sistemas de atención al cliente: puede evaluar la adecuación de respuestas generadas por un modelo conversacional antes de mostrarlas al usuario final, actuando como capa de verificación.
- Evaluación de código generado: si hereda capacidades del modelo base, puede puntuar la corrección de fragmentos de código en pipelines de CI/CD, aunque esta capacidad no está documentada explícitamente.
- Moderación y clasificación de contenido: su función de juez puede adaptarse a la clasificación de textos según criterios definidos, siempre que se valide su comportamiento en el dominio concreto.
- Investigación en destilación de modelos jueces: sirve como caso de estudio para analizar cómo un modelo de 0,87B parámetros puede aproximar el comportamiento evaluador de un modelo de 27B.
- Despliegue en entornos con recursos limitados: su tamaño reducido permite ejecutarlo en una única GPU de consumo para tareas de evaluación en lote, sin necesidad de infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 873 millones de parámetros, en fp16 requiere aproximadamente 1,75 GB solo para pesos; en cuantización de 8 bits, unos 0,9 GB; en 4 bits, unos 0,45 GB. Estas cifras son estimaciones a partir del recuento de parámetros, no datos publicados.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16 con margen para el contexto; una RTX 3060, RTX 4060 o superior es suficiente. Para despliegues en lote de alta concurrencia, una A100 o H100 permitiría mayor throughput.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPU consumer con 4 GB o más de VRAM.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con safetensors, herramientas como vLLM, TGI o llama.cpp previa conversión a GGUF. No se confirma soporte nativo en Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-0.8B-AUX | 873M | no disponible | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | no disponible | Hugging Face |
| Qwen3.8-27B (profesor) | ~27B | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros y licencia; no se conocen modelos jueces comparables de la misma categoría en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados, pero al ser un destilado de Qwen3.8-27B puede heredar los sesgos del modelo profesor.
- Riesgo de alucinación: presente como en cualquier modelo generativo; su función de juez no garantiza evaluaciones correctas sin validación humana.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados, lo que impide garantizar su comportamiento en textos largos o en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B, cuya licencia no se detalla en la información disponible.
- Documentación insuficiente: la model card no incluye detalles de entrenamiento, evaluación ni limitaciones, lo que dificulta su adopción en producción sin pruebas propias.
- Especialización estrecha: está diseñado como juez para CaIR; su uso fuera de ese contexto puede degradar su rendimiento.
- Fecha de creación futura: el repositorio figura creado en diciembre de 2026, lo que puede indicar metadatos inconsistentes y aconseja precaución sobre la madurez del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shi-rq/Qwen3.5-0.8B-AUX
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo profesor (referenciado en la model card): https://huggingface.co/Qwen/Qwen3.8-27B
