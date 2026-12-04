# nghiaump/GRACE-reference

## Resumen

GRACE-reference es un adaptador PEFT (LoRA) publicado por el usuario independiente nghiaump sobre el modelo de embeddings Qwen/Qwen3-Embedding-4B. Su propósito declarado, según las etiquetas de la model card, es la similitud semántica de frases en el dominio médico, concretamente en tareas de anamnesis (history-taking) y diagnóstico, con soporte para vietnamita e inglés. Se distribuye como un repositorio de 0,3 GB en formato safetensors bajo licencia Apache 2.0, aunque el acceso está restringido y requiere aceptar las condiciones en Hugging Face.

El modelo se enmarca en el pipeline `sentence-similarity` y está asociado al dataset ViOSCE (nghiaump/ViOSCE), lo que sugiere que el ajuste fino se orientó a emparejar frases clínicas y preguntas de anamnesis con respuestas o diagnósticos plausibles. Al construirse sobre un embedding de 4B parámetros, hereda una longitud de contexto amplia y capacidades multilingües, pero el adaptador en sí no añade generación de texto: produce representaciones vectoriales.

La relevancia actual es acotada pero específica: cubre un nicho poco atendido, el de embeddings clínicos en vietnamita, un idioma con escasa representación en modelos médicos especializados. No obstante, la ausencia de descargas, likes y benchmarks publicados implica que debe evaluarse con cautela antes de cualquier uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre transformer encoder Qwen3-Embedding-4B |
| Parametros totales | No disponible (adaptador sobre base de 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-Embedding-4B) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El modelo es un adaptador de bajo rango (LoRA) entrenado con la librería PEFT sobre Qwen/Qwen3-Embedding-4B, un encoder transformer de la familia Qwen3 orientado a la generación de embeddings densos. El adaptador modifica un subconjunto de pesos del modelo base para especializarlo en similitud semántica de frases del dominio médico, sin reentrenar el backbone completo. El repositorio ocupa 0,3 GB, coherente con un conjunto de matrices LoRA de rango moderado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO. La única referencia al corpus es el dataset ViOSCE, vinculado al autor, que presumiblemente contiene pares de frases clínicas en vietnamita e inglés para tareas de anamnesis y diagnóstico. No se documentan innovaciones técnicas adicionales más allá del ajuste fino con LoRA.

## Capacidades

- Generación de embeddings de frases para similitud semántica (pipeline `sentence-similarity`).
- Recuperación y emparejamiento de frases clínicas en vietnamita e inglés.
- Soporte para tareas de anamnesis: relacionar preguntas del médico con respuestas del paciente o con diagnósticos.
- Búsqueda semántica sobre corpus médicos bilingües (vi/en).
- Clasificación por similitud (zero-shot) mediante comparación de vectores.
- No incluye generación de texto, tool calling, agentes ni razonamiento multi-paso: es un modelo de representación, no un LLM generativo.
- Capacidades multilingües limitadas a los dos idiomas declarados.

## Casos de uso

- Búsqueda semántica en historiales clínicos: indexar notas de anamnesis en vietnamita y recuperar casos similares mediante similitud de embeddings, aprovechando el ajuste específico al dominio.
- Sistemas de preguntas frecuentes médicas: emparejar la consulta libre del paciente con respuestas predefinidas en vietnamita o inglés usando similitud coseno.
- Triaje asistido por similitud: comparar la descripción de síntomas con una base de diagnósticos etiquetados para sugerir categorías candidatas (siempre con revisión humana).
- Deduplicación de registros clínicos: detectar entradas duplicadas o casi duplicadas en bases de datos hospitalarias bilingües.
- Enrutamiento de consultas: clasificar mensajes entrantes hacia el especialista adecuado comparando su embedding con descripciones de especialidades.
- Evaluación de calidad de traducción médica: medir la similitud semántica entre frases originales en vietnamita y sus traducciones al inglés en corpus clínicos.
- Construcción de un RAG clínico: usar el modelo como retriever sobre guías de práctica clínica en vietnamita, alimentando después un LLM generativo separado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA es ligero (0,3 GB), pero requiere cargar el modelo base Qwen3-Embedding-4B; en FP16 se estiman en torno a 8-9 GB de VRAM, y en cuantización de 8 bits aproximadamente 4-5 GB (estimación, no confirmada en la model card).
- GPU recomendadas: A100 o H100 para lotes grandes y baja latencia; RTX 4090 o RTX 3090 para inferencia en FP16.
- GPU de consumo: cabe en tarjetas con 8 GB o más en cuantización de 8 bits; en FP16 requiere al menos 12 GB para margen operativo.
- Opciones de despliegue: Hugging Face Transformers con PEFT, Text Embeddings Inference (TEI) si se fusiona el adaptador, sentence-transformers tras merge, y vLLM en modo embedding.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| GRACE-reference | Adaptador sobre 4B | No disponible | vi, en | Apache 2.0 | Acceso restringido, sin benchmarks |
| Qwen/Qwen3-Embedding-4B | 4B | No disponible | Multilingüe | Apache 2.0 | Modelo base, sin especialización médica |
| Modelos de embeddings médicos publicos (p. ej. BioLORD) | Variable | Variable | Principalmente en | Variable | No cubren vietnamita de forma específica |

La comparación cuantitativa no es posible por la ausencia de métricas publicadas para GRACE-reference.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluaciones independientes; el rendimiento real en tareas clínicas es desconocido.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que limita la reproducibilidad y la auditoría.
- Es un adaptador de similitud, no un modelo generativo: no puede responder preguntas ni razonar; solo produce embeddings.
- Riesgo de sesgo derivado del dataset ViOSCE, de composición y tamaño no documentados.
- Cobertura lingüística limitada a vietnamita e inglés; no se declara soporte para castellano.
- Uso clínico: cualquier aplicación en diagnóstico debe tratarse como apoyo y no sustituir el juicio médico; no hay validación regulatoria conocida.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-Embedding-4B debe verificarse por separado.
- Sin descargas ni likes: no hay evidencia de uso en producción ni de mantenimiento activo.

## Enlaces

- Hugging Face: https://huggingface.co/nghiaump/GRACE-reference
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Dataset asociado: https://huggingface.co/datasets/nghiaump/ViOSCE
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
