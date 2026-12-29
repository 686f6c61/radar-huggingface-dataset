# opinion-ai/MINA-SUT-Bilge

## Resumen

MINA-SUT-Bilge es un modelo de embeddings de frases en turco desarrollado por opinion-ai, obtenido mediante ajuste fino (fine-tuning) del modelo base BILGEM-AI/Bilge-embedding-1B. Está orientado a tareas de recuperación de información (retrieval), extracción de características y similitud semántica en dominios especializados como salud y legal en idioma turco. Con 1.268.058.112 parámetros, se publica en formato safetensors bajo la librería sentence-transformers y emplea una arquitectura basada en Llama.

El modelo resulta relevante porque cubre una nicho concreto: embeddings de alta calidad para turco en sectores regulados (sanitario y jurídico), donde los modelos multilingües genéricos suelen rendir peor por falta de vocabulario y terminología especializada. Al derivar de un backbone de 1B parámetros, ofrece mayor capacidad representacional que los modelos de embeddings clásicos de 300-500M, a costa de un mayor coste de inferencia. Su acceso está restringido (gated) y su licencia es la bilge-community-1.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformerencoder-based, según tag `llama`) |
| Parametros totales | 1.268.058.112 (~1.27B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (categoría `license:other`, acceso gated) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

MINA-SUT-Bilge se construye sobre BILGEM-AI/Bilge-embedding-1B, un modelo de embeddings con backbone Llama de aproximadamente 1.27B parámetros. El ajuste fino está orientado a la generación de representaciones vectoriales para similitud semántica y retrieval, con especialización en dos dominios: salud (healthcare) y legal. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens empleados, ni si se aplicaron técnicas como RLHF, DPO o contrastive learning (habitual en modelos de embeddings). Tampoco se especifican innovaciones técnicas como pooling, decodificación especulativa o atención lineal.

Los tags del repositorio indican compatibilidad con `text-embeddings-inference` y endpoints, lo que sugiere que el modelo puede desplegarse mediante la infraestructura estándar de Hugging Face Text Embeddings Inference. El modelo requiere `custom_code`, es decir, no es un checkpoint estándar de arquitectura pura y necesita el código personalizado incluido en el repositorio para cargarse correctamente.

## Capacidades

- Generación de embeddings de frases y documentos en turco para similitud semántica (pipeline `sentence-similarity`).
- Recuperación de información (retrieval) sobre corpus en turco, incluosos dominios especializados.
- Extracción de características vectoriales (`feature-extraction`) para pipelines de búsqueda y clustering.
- Especialización declarada en terminología sanitaria y jurídica en turco.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, visión o audio (no es un modelo generativo de chat, sino de embeddings).

## Casos de uso

- Búsqueda semántica en expedientes clínicos en turco: indexar informes médicos y recuperar casos similares mediante similitud vectorial, aprovechando la especialización en dominio sanitario.
- RAG sobre documentación jurídica turca: generar embeddings de contratos, sentencias y normativa para alimentar un sistema de recuperación aumentada en un asistente legal interno.
- Duplicado y clustering de documentos legales: agrupar contratos o cláusulas similares detectando embeddings cercanos, útil en auditorías de cumplimiento.
- Recomendación de contenido en turco: calcular similitud entre artículos o publicaciones para motores de recomendación basados en vectores.
- Moderación y clasificación semántica: construir clasificadores por similitud a prototipos en un corpus turco (por ejemplo, detección de mensajes de salud pública o términos legales).
- Enrutamiento de consultas a departamentos: dado un texto de usuario en turco, asignarlo al sector (médico, legal, general) según la distancia coseno a embeddings de referencia.
- Evaluación de calidad de FAQs o bases de conocimiento: detectar preguntas solapadas o mal segmentadas comparando embeddings.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 2.5-3 GB solo para pesos (1.27B × 2 bytes), más overhead de activaciones según longitud de secuencia; con quantization 8-bit bajaría a ~1.5 GB (tipos de cuantización no documentados).
- GPU recomendadas: cualquier GPU con ≥4 GB VRAM para fp16 en cargas ligeras; A100/H100 no necesarias dado el tamaño, pero útiles para alto throughput en batch.
- Cabe en GPU consumer: sí, en RTX 3060 (12 GB), RTX 4070/4090 y similares; también en GPUs de 6-8 GB con cuantización.
- Opciones de despliegue: `text-embeddings-inference` (TEI), `sentence-transformers`, endpoints de Hugging Face; despliegue con vLLM/llama.cpp no confirmado (modelo de embeddings, no generativo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MINA-SUT-Bilge | ~1.27B | no disponible | tr | bilge-community-1.0 (gated) | HF gated |
| BILGEM-AI/Bilge-embedding-1B (base) | ~1.27B | no disponible | tr | no disponible | no disponible en la búsqueda |
| Embeddings multilingües tipo e5/BGE | 300M-1.5B aprox. | no disponible | multilingüe | MIT/Apache en muchos casos | abiertos |

Nota: no se dispone de datos verificados de modelos comparables en la información proporcionada; la comparación con alternativas multilingües genéricas es solo de categoría y disponibilidad, no de rendimiento. El detalle de contexto, benchmarks y licencias de los comparables debe consultarse en sus fichas oficiales.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face antes de descargar el modelo.
- Licencia bilge-community-1.0 (categoría `license:other`): no es una licencia permisiva estándar; revisar los términos antes de uso comercial, ya que puede imponer restricciones de atribución, uso o redistribución.
- Solo idioma turco: no está entrenado ni evaluado para otros idiomas; su uso fuera del turco degradará la calidad de los embeddings.
- Requiere `custom_code`: la carga no funciona con un cargador automático estándar sin el código del repositorio, lo que complica integraciones.
- Riesgo de sesgo y alucinación de semántica: en dominios sanitario y legal, los embeddings pueden reflejar sesgos del corpus de entrenamiento y producir similitudes engañosas; validar con datos propios.
- Sin longitud de contexto documentada: no se conoce la ventana máxima de entrada; asumir secuencias cortas hasta confirmarlo.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas; realizar evaluación propia en la tarea objetivo.
- Poca adopción: 27 descargas y 0 likes en el momento de la consulta, lo que implica escasa validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/opinion-ai/MINA-SUT-Bilge
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
