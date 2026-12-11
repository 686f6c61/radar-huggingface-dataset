# Shmuma/gemma-300m

## Resumen

EmbeddingGemma es un modelo de embeddings de texto de 300 millones de parámetros desarrollado por Google DeepMind, construido a partir de Gemma 3 mediante inicialización T5Gemma. Su función no es la generación de texto, sino producir representaciones vectoriales densas de fragmentos de texto para tareas de búsqueda y recuperación: similitud semántica, clasificación, clustering y retrieval aumentado (RAG). La versión alojada bajo el identificador `Shmuma/gemma-300m` es una réplica del modelo original `google/embeddinggemma-300m`, publicada con la librería sentence-transformers y pesos en safetensors.

El modelo destaca por su tamaño reducido (302.863.104 parámetros reales según safetensors) y su enfoque on-device: está pensado para ejecutarse en móviles, portátiles y equipos de escritorio con recursos limitados. Admite una longitud de contexto de entrada de 2048 tokens y genera embeddings de 768 dimensiones que pueden truncarse a 512, 256 o 128 mediante Matryoshka Representation Learning (MRL), renormalizando después el vector truncado.

Es relevante porque ofrece un rendimiento de vanguardia para su categoría de tamaño en un formato abierto bajo licencia Gemma, con soporte para más de 100 idiomas hablados durante el entrenamiento y compatibilidad con text-embeddings-inference y sentence-transformers. El paper asociado (arXiv:2509.20354) documenta el diseño y la evaluación del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer basado en Gemma 3 (inicialización T5Gemma) |
| Parámetros totales | 302.863.104 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens de entrada |
| Tipos de cuantización | no disponible (las activaciones no soportan float16; usar float32 o bfloat16) |
| Idiomas soportados | más de 100 idiomas hablados (según model card) |
| Licencia | Gemma (con gating de acceso y aceptación de términos de Google) |
| Formato de pesos | safetensors |
| Dimensión de salida | 768, truncable a 512, 256 o 128 vía MRL |
| Librería | sentence-transformers |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

EmbeddingGemma es un modelo encoder de tipo transformer derivado de Gemma 3, con inicialización T5Gemma, es decir, se parte de un modelo decoder de Gemma 3 y se adapta a una arquitectura encoder para producir embeddings. La salida es un vector denso de 768 dimensiones que puede truncarse a tamaños menores (512, 256, 128) mediante Matryoshka Representation Learning, técnica que entrena las primeras dimensiones del vector para que sean autosuficientes y permitan renormalizar tras el truncado sin pérdida significativa de calidad.

El entrenamiento utilizó datos en más de 100 idiomas hablados y se apoya en la misma investigación y tecnología empleada en los modelos Gemini. La model card no detalla el número exacto de tokens de entrenamiento ni la composición del dataset, y no se especifica si hubo fases de RLHF o DPO (no disponible). La innovación principal es la combinación de tamaño reducido, MRL para embeddings de dimensión variable y un enfoque explícito en despliegue on-device.

## Capacidades

- Generación de embeddings de texto para similitud semántica, clasificación, clustering y búsqueda semántica.
- Recuperación de información (retrieval) para pipelines RAG, con codificación separada de consultas y documentos (`encode_query` y `encode_document`).
- Embeddings de dimensión variable (768, 512, 256, 128) mediante MRL, con renormalización tras el truncado.
- Soporte multilingüe en más de 100 idiomas hablados.
- Compatibilidad con text-embeddings-inference para despliegue en servidor.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se documentan capacidades de visión ni audio en la información disponible.

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar fragmentos de documentación con `encode_document` y codificar consultas de usuario con `encode_query`; el contexto de 2048 tokens permite indexar párrafos completos sin trocear en exceso.
- RAG en aplicaciones de soporte: usar el modelo como retriever en un pipeline de pregunta-respuesta, recuperando los pasajes más relevantes de una base de conocimiento antes de pasarlos a un LLM generador.
- Clasificación de textos por similitud: comparar embeddings de textos entrantes contra embeddings de prototipos de cada categoría, útil para enrutado de tickets o etiquetado sin entrenamiento adicional.
- Deduplicación y clustering de contenidos: agrupar noticias, reseñas o tickets similares calculando distancias coseno entre embeddings de 256 o 128 dimensiones para reducir coste de almacenamiento.
- Búsqueda multilingüe: al soportar más de 100 idiomas, permite consultar en un idioma y recuperar documentos en otro dentro del mismo espacio vectorial.
- Despliegue on-device: integrar el modelo en aplicaciones móviles o de escritorio para búsqueda local sin conexión, gracias a sus 300M de parámetros y a la opción de embeddings de 128 dimensiones.
- Filtrado previo en pipelines de moderación: calcular similitud contra embeddings de referencia de contenido prohibido para un primer cribado barato antes de modelos más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite al paper arXiv:2509.20354 para los detalles de evaluación, pero no incluye tablas de resultados en el material proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, los 302,8M de parámetros ocupan aproximadamente 1,2 GB de pesos; en bfloat16, unos 0,6 GB. Añadir memoria para activaciones y overhead del runtime.
- Las activaciones no soportan float16; usar float32 o bfloat16 según el hardware.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para bfloat16, incluidas RTX 3060, RTX 4060, RTX 4090, A100 y H100. El modelo cabe holgadamente en GPU de consumo.
- Cabe en CPU y en dispositivos móviles; el enfoque on-device es uno de los objetivos declarados del modelo.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (TEI), Hugging Face Transformers con la implementación Gemma 3.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión de salida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| EmbeddingGemma 300M (este) | 302,8M | 2048 | 768 (MRL a 512/256/128) | Gemma | Hugging Face, Kaggle, Vertex Model Garden |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoría (embeddings de ~300M de parámetros), por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no puede responder preguntas ni generar texto por sí mismo.
- Longitud de contexto limitada a 2048 tokens de entrada; documentos más largos deben trocearse.
- Las activaciones no admiten float16; usar float32 o bfloat16 para evitar errores o degradación.
- Licencia Gemma con gating: el acceso requiere estar autenticado en Hugging Face y aceptar los términos de uso de Google. Revisar las condiciones para uso comercial antes de desplegar en producción.
- Riesgo de sesgos heredados de los datos de entrenamiento multilingües, no cuantificados en la información disponible.
- No se documentan evaluaciones de robustez ni de alucinación (no aplica generación, pero sí posibles recuperaciones irrelevantes en RAG).
- La réplica `Shmuma/gemma-300m` tiene 0 descargas y 0 likes; conviene verificar su equivalencia con el modelo oficial `google/embeddinggemma-300m` antes de usarla en producción.
- No se especifican los idiomas exactos soportados ni su cobertura por idioma.

## Enlaces

- Hugging Face (réplica): https://huggingface.co/Shmuma/gemma-300m
- Modelo oficial: https://huggingface.co/google/embeddinggemma-300m
- Página del modelo en Google: https://ai.google.dev/gemma/docs/embeddinggemma
- Paper: https://arxiv.org/abs/2509.20354
- Términos de uso Gemma: https://ai.google.dev/gemma/terms
- Responsible Generative AI Toolkit: https://ai.google.dev/responsible
- EmbeddingGemma en Kaggle: https://www.kaggle.com/models/google/embeddinggemma/
- EmbeddingGemma en Vertex Model Garden: https://console.cloud.google.com/vertex-ai/publishers/google/model-garden/embeddinggemma
- Documentación de Sentence Transformers: https://www.SBERT.net
- Documentación de Gemma 3 en Transformers: https://huggingface.co/docs/transformers/main/en/model_doc/gemma3
