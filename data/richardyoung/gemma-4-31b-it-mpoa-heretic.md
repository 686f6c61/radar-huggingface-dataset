# richardyoung/gemma-4-31B-it-MPOA-heretic

## Resumen

Gemma-4-31B-it-MPOA-heretic es un ajuste fino del modelo multimodal google/gemma-4-31B-it, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "heretic" (también etiquetada como uncensored, decensored y abliterated), es decir, un modelo al que se le ha aplicado una intervención sobre sus pesos o sobre su comportamiento para reducir los mecanismos de rechazo y filtrado de contenido, manteniendo la arquitectura y el conocimiento del modelo original. El resultado es un modelo image-text-to-text de 31.273.086.512 parámetros (aproximadamente 31,3 mil millones) que conserva la capacidad de procesar imágenes y texto.

El modelo se distribuye en formato safetensors bajo la librería transformers, con un tamaño de repositorio de 62,6 GB, lo que sugiere pesos en precisión de 16 bits (bf16/fp16) sin cuantizar. La licencia declarada en los metadatos es apache-2.0, aunque el acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face. El pipeline es image-text-to-text, por lo que hereda del modelo base la capacidad de razonamiento multimodal.

La relevancia de esta ficha radica en que documenta una variante de la familia Gemma 4 de Google, un modelo de 31B con capacidades multimodales, y en que advierte de las implicaciones de usar una versión "abliterated" en producción: menor alineación, mayor riesgo de contenido inapropiado y una licencia que debe verificarse cuidadosamente antes de un uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parámetros totales | 31.273.086.512 (aproximadamente 31,3B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible en la información; el repo contiene safetensors (62,6 GB, compatible con bf16/fp16) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 (según metadatos); acceso gated |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base google/gemma-4-31B-it más allá de que se trata de un transformer multimodal de tipo image-text-to-text. El modelo derivado conserva esa arquitectura y añade una intervención de tipo "heretic"/"abliterated", cuyo método exacto (ablación de direcciones de rechazo, fine-tuning con datos descensurados o una combinación) no se especifica en los metadatos. Los tags incluyen "reproducible", lo que sugiere que el autor documenta el procedimiento, pero el contenido de esa documentación no está disponible en la información proporcionada.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el ajuste fino. Tampoco se confirman innovaciones técnicas específicas como decodificación especulativa o atención lineal. Los identificadores arXiv:2607.02770 y arXiv:2611.17846 aparecen en los tags, pero no se ha podido verificar su contenido en la información disponible.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Gemma 4 de 31B.
- Procesamiento de imagen y texto (pipeline image-text-to-text): puede recibir imágenes junto con instrucciones textuales y generar respuestas.
- Capacidad de conversación multi-turno (tag "conversational").
- Comportamiento "decensored": reduce los rechazos ante peticiones que el modelo base filtraría, lo que cambia el perfil de respuestas.
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio especial: la visión está confirmada por el pipeline; el resto no disponible.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo cambia el comportamiento de un modelo de 31B al eliminar sus mecanismos de rechazo, comparándolo con el base en tareas controladas.
- Generación de contenido creativo sin restricciones temáticas: útil para escritura de ficción, guiones o narrativa que el modelo base rechazaría por sus filtros, con revisión humana posterior.
- Análisis de imágenes en entornos de investigación: al ser image-text-to-text, puede describir, clasificar o extraer información de imágenes en pipelines de experimentación.
- Evaluación de robustez de filtros: sirve como modelo de referencia para probar clasificadores de contenido y sistemas de moderación frente a un modelo menos alineado.
- Prototipado de asistentes conversacionales multi-turno: el tag "conversational" y el contexto heredado del base permiten construir demos de diálogo, siempre con salvaguardas externas.
- Experimentación con cuantización y despliegue: sus 31,3B parámetros y 62,6 GB en safetensors lo convierten en un caso de prueba para técnicas de cuantización y serving en hardware limitado.
- Estudio comparativo de variantes "heretic": permite medir la degradación de capacidades (razonamiento, matemáticas, código) respecto al modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 62-65 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para comodidad.
- Cuantización a 8 bits: aproximadamente 31-35 GB de VRAM; cabe en una A100 40GB o H100 40GB con margen limitado.
- Cuantización a 4 bits: aproximadamente 16-20 GB; viable en RTX 4090 (24 GB) y GPUs consumer de gama alta.
- GPU recomendadas: A100 80GB, H100 80GB para precisión completa; A100 40GB o L40S para 8 bits; RTX 4090/3090 para 4 bits.
- Despliegue: transformers (librería declarada), vLLM, TGI o llama.cpp/Ollama si se generan versiones GGUF (no confirmadas en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-MPOA-heretic | 31,3B | no disponible | imagen-texto | apache-2.0 (metadatos) | gated |
| google/gemma-4-31B-it (base) | 31,3B | no disponible | imagen-texto | según Google Gemma | gated |
| Otras variantes "heretic"/abliterated de la familia Gemma | variable | no disponible | texto o multimodal | variable | variable |

No se dispone de datos de rendimiento comparado ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo "abliterated"/"heretic": reduce deliberadamente los rechazos, por lo que puede generar contenido inapropiado, ofensivo o inseguro; no es adecuado para aplicaciones orientadas al público sin moderación externa.
- Riesgo de alucinación: no se han publicado evaluaciones específicas; se desconoce si la intervención degrada la fiabilidad factual respecto al base.
- Licencia: los metadatos indican apache-2.0, pero al derivar de google/gemma-4-31B-it deben respetarse también los términos de la licencia del modelo base; verificar antes de uso comercial.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la reproducibilidad y el despliegue automatizado.
- Idiomas y contexto: no documentados; no asumir un rendimiento multilingüe o de contexto largo sin validación.
- Sin benchmarks ni datos de entrenamiento publicados: difícil justificar su uso en producción frente al modelo base.
- Trazabilidad limitada: autor individual, 62 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-MPOA-heretic
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Paper referenciado (tag): https://arxiv.org/abs/2607.02770
- Paper referenciado (tag): https://arxiv.org/abs/2611.17846
