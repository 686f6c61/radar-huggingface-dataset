# richardyoung/Qwen3.5-4B-DiM-heretic

## Resumen

Qwen3.5-4B-DiM-heretic es un ajuste fino (finetune) del modelo Qwen/Qwen3.5-4B, publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "abliterated" o "decensored", es decir, un modelo al que se le ha aplicado una intervención sobre sus representaciones internas para reducir los mecanismos de rechazo y moderación aprendidos durante el alineamiento, de modo que responda a peticiones que el modelo base tendería a declinar. El pipeline declarado es image-text-to-text, lo que indica que conserva capacidad de entrada multimodal heredada del modelo base Qwen3.5.

El modelo tiene 4.539.265.536 parámetros según los pesos en safetensors, lo que lo sitúa en la franja de 4B, adecuada para despliegue en GPU de consumo con cuantización. El repositorio ocupa 9,1 GB y emplea el formato transformers con safetensors. La model card menciona el término "DiM", que no se detalla en la información disponible, así como reproducibilidad y compatibilidad con endpoints.

Es relevante para quienes investigan técnicas de abliteration y edición de comportamiento en modelos alineados, así como para desarrolladores que necesitan un modelo multimodal pequeño sin restricciones de rechazo para tareas creativas o de investigación. Conviene señalar que el acceso está restringido (gated) y que el modelo base pertenece a la familia Qwen3.5, con fecha de creación en noviembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), multimodal image-text-to-text; detalles internos no disponibles |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors; cuantizaciones GGUF/AWQ no listadas) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B, un transformer multimodal de la familia Qwen3.5 orientado a tareas image-text-to-text. Sobre esa base se ha aplicado una intervención de tipo abliteration (también etiquetada como "decensored" y "heretic"), una técnica que identifica direcciones en el espacio de activaciones asociadas al rechazo y las proyecta fuera, reduciendo la probabilidad de respuestas de negativa sin reentrenar los pesos desde cero. La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO posteriores a la intervención.

La model card menciona reproducibilidad y compatibilidad con endpoints, lo que sugiere que el proceso de edición se documenta de forma que pueda replicarse. No se dispone de datos sobre innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.) ni sobre la metodología exacta de la intervención DiM. El repositorio ocupa 9,1 GB, coherente con pesos en precisión completa o media para 4,5B parámetros más componentes multimodales.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen3.5.
- Procesamiento de entrada imagen-texto (pipeline image-text-to-text), lo que permite razonamiento sobre imágenes junto a texto.
- Respuestas a peticiones que el modelo base alineado rechazaría, gracias a la intervención de abliteration.
- Razonamiento y generación de código presumiblemente heredados del modelo base, aunque no se documentan explícitamente en la información disponible.
- Soporte de tool calling / function calling: no confirmado en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no confirmadas.
- Capacidades multilingües: no disponibles (los idiomas no están listados).
- Modo "thinking" o etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Investigación sobre abliteration y alineamiento: el modelo sirve como objeto de estudio para comparar el comportamiento de rechazo frente al Qwen3.5-4B original y medir el impacto de la intervención en benchmarks de seguridad.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa con temáticas sensibles que el modelo base declinaría, aprovechando la reducción de rechazos.
- Experimentación multimodal en local: al ser un modelo de 4B con entrada image-text-to-text, puede desplegarse en una GPU de consumo para prototipos de descripción de imágenes o VQA sin depender de API externa.
- Evaluación de robustez y red teaming: útil para probar sistemas de moderación externos frente a un modelo que genera contenido que otros rechazan, midiendo la eficacia de filtros posteriores.
- Asistente conversacional de dominio acotado: para aplicaciones donde el filtrado se gestiona en la capa de aplicación y se prefiere un modelo pequeño y rápido con contexto conversacional.
- Reproducción de experimentos: dado que la model card enfatiza la reproducibilidad, sirve para replicar pipelines de edición de modelos y validar metodologías de decensoring en la familia Qwen3.5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, los 4,54B parámetros requieren aproximadamente 9 GB solo para pesos, más overhead de activaciones y KV cache; en cuantización de 8 bits, en torno a 5-6 GB; en 4 bits, aproximadamente 3-4 GB, aunque estas cifras son estimaciones y las cuantizaciones no están listadas en el repositorio.
- GPU recomendadas: A100 o H100 para despliegue en FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con margen; RTX 3090/4080 para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB o superiores con cuantización, y en RTX 4090 sin cuantizar; no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada); vLLM, llama.cpp, Ollama o TGI no están confirmados para esta variante, y al no haber pesos GGUF publicados, llama.cpp/Ollama requerirían conversión propia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Acceso | Notas |
|---|---|---|---|---|---|
| Qwen3.5-4B-DiM-heretic | 4,54B | no disponible | apache-2.0 | gated | Variante abliterated/decensored multimodal |
| Qwen/Qwen3.5-4B (base) | ~4B | no disponible | apache-2.0 | público | Modelo original alineado, con rechazos estándar |
| Otras variantes abliterated de la familia Qwen | variable | variable | variable | variable | Existen múltiples forks comunitarios; no se dispone de datos concretos en la información proporcionada |

No se dispone de datos de rendimiento comparado para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- Al ser un modelo decensored, carece de los mecanismos de rechazo del modelo base, lo que incrementa el riesgo de generar contenido dañino, ofensivo o ilegal; requiere filtrado externo en producción.
- Riesgo de alucinación: no cuantificado; los modelos de 4B tienden a alucinar más que modelos mayores, y la intervención podría afectar a la calibración.
- Idiomas soportados no documentados; el rendimiento multilingüe es incierto.
- Longitud de contexto no disponible, lo que dificulta planificar aplicaciones con documentos largos.
- Licencia apache-2.0 declarada, pero el acceso es restringido (gated) y requiere aceptar condiciones en Hugging Face; conviene verificar que las condiciones del modelo base Qwen3.5-4B se respetan.
- La técnica de abliteration puede degradar capacidades de razonamiento o coherencia; no hay benchmarks publicados que lo confirmen o descarten.
- El término "DiM" no está explicado en la información disponible; su significado e impacto técnico son desconocidos.
- Solo 70 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado, sin evidencia comunitaria de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/richardyoung/Qwen3.5-4B-DiM-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencia arXiv citada en los tags: arxiv:2611.17846 (paper no verificado en la información proporcionada)
