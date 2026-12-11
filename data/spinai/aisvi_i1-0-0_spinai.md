# Spinai/AISVI_I1.0.0_SPINAI

## Resumen

AISVI_I1.0.0_SPINAI es un modelo de extracción de características (feature-extraction) desarrollado por Spinai, obtenido mediante fine-tuning del modelo Qwen/Qwen3-Embedding-0.6B de Alibaba. Su propósito declarado es el enrutamiento de herramientas (tool-routing) y el uso de herramientas (tool-use) en pipelines de agentes, es decir, convertir texto de entrada en representaciones vectoriales que permitan decidir qué herramienta o función invocar en un sistema automatizado. Con 595.776.512 parámetros reales (aproximadamente 0,6 mil millones), se posiciona en la gama ligera de modelos de embeddings, lo que facilita su despliegue en infraestructura modesta.

El modelo está especializado en coreano (ko) e inglés (en), y su licencia es propietaria y restrictiva ("aisvi-personal-use"), con acceso restringido en Hugging Face que exige aceptar condiciones antes de la descarga. Su relevancia actual radica en la creciente demanda de componentes especializados para agentes basados en LLM, donde un modelo compacto de enrutamiento puede reducir latencia y coste frente a usar un LLM generativo completo para decidir la herramienta. No obstante, la ausencia de documentación técnica publicada, benchmarks y la naturaleza gated del repositorio limitan seriamente su evaluación previa a producción.

La información disponible es escasa: no se detallan datos de entrenamiento, metodología de fine-tuning ni resultados de evaluación. Esta ficha recoge exclusivamente los datos verificables del repositorio de Hugging Face y del modelo base, indicando explícitamente "no disponible" cuando corresponde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-Embedding-0.6B); detalles específicos no disponibles |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base Qwen3-Embedding-0.6B soporta hasta 32.768 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | aisvi-personal-use (licencia "other" en Hugging Face, de uso personal) |
| Formato de pesos | safetensors |
| Pipeline | feature-extraction |
| Modelo base | Qwen/Qwen3-Embedding-0.6B |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Tamaño del repositorio | 1,2 GB |
| Descargas / likes | 2 / 0 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer de embeddings Qwen3-Embedding-0.6B, diseñado originalmente para generar representaciones densas de texto con soporte de instrucciones. Sobre esa base, Spinai ha aplicado un fine-tuning orientado a tareas de tool-routing y tool-use, según los tags del repositorio. No se especifica si el ajuste fue supervisado, por contraste (contrastive learning) o mediante otra técnica de alineación, ni se detalla la composición del dataset de entrenamiento, el número de tokens utilizados o si se emplearon pares consulta-herramienta anotados manualmente.

Tampoco se documentan innovaciones técnicas adicionales (atención lineal, decodificación especulativa, pooling específico, dimensiones de embedding reducidas mediante Matryoshka, etc.). Cualquier afirmación sobre estos aspectos sería especulativa y, por tanto, se marca como no disponible. El tamaño de 595,78 millones de parámetros coincide con el del modelo base, lo que sugiere que el fine-tuning no alteró la topología de la red.

## Capacidades

- Generación de embeddings de texto para tareas de recuperación y similitud semántica, heredadas de Qwen3-Embedding.
- Enrutamiento de herramientas (tool-routing): clasificación o selección de la herramienta adecuada a partir de una consulta en lenguaje natural, según los tags del modelo.
- Soporte de uso de herramientas (tool-use) en el contexto de pipelines de agentes.
- Capacidades multilingües limitadas al coreano y al inglés.
- Integración declarada con Text Embeddings Inference (TEI) y endpoints compatibles (tags `text-embeddings-inference` y `endpoints_compatible`).
- No se documenta soporte de tool calling generativo, agentes multi-paso, modo thinking, visión ni audio; el pipeline es exclusivamente de extracción de características.

## Casos de uso

- Enrutamiento de herramientas en agentes conversacionales: dado un mensaje del usuario en coreano o inglés, el modelo genera un embedding que se compara contra las representaciones de las herramientas disponibles para seleccionar la más adecuada, reduciendo la latencia frente a usar un LLM generativo para esa decisión.
- Búsqueda semántica en bases de conocimiento coreanas: indexación de documentos y consultas mediante embeddings para sistemas RAG (retrieval-augmented generation) en entornos donde el coreano es el idioma principal.
- Clasificación de intenciones en atención al cliente: agrupación de tickets o mensajes por similitud vectorial para derivarlos al departamento o flujo automatizado correspondiente.
- Deduplicación y clustering de textos: agrupación de consultas o documentos similares en pipelines de limpieza de datos, aprovechando la representación densa del modelo.
- Filtrado de candidatos en sistemas de recomendación de APIs: comparación de la descripción de una tarea con el catálogo de funciones expuestas por un servicio para preseleccionar las relevantes antes de una llamada a un LLM mayor.
- Enrutamiento multilingüe ko-en en asistentes internos: selección de herramientas o flujos según el idioma detectado implícitamente por el embedding, útil en empresas con equipos mixtos coreano-inglés.
- Componente de bajo coste en pipelines de CI/CD para validación semántica: comparación de descripciones de cambios o mensajes de commit contra plantillas conocidas, gracias a su tamaño reducido (0,6 B) y despliegue ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas de recuperación (MTEB, MIRACL), precisión de enrutamiento ni comparaciones con el modelo base. No se deben asumir mejoras sobre Qwen3-Embedding-0.6B sin evidencia publicada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,2 GB de pesos más overhead de activaciones y tokenizador; en la práctica, entre 2 y 4 GB según longitud de secuencia y batch.
- VRAM estimada en cuantización int8: en torno a 0,6-0,8 GB de pesos; no se publican pesos cuantizados oficiales, por lo que requeriría cuantización propia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A10, L4, A100 y H100 son suficientes. Cabe holgadamente en GPU de consumo.
- Despliegue: transformers (librería declarada), Text Embeddings Inference (TEI, tag presente) y endpoints compatibles de Hugging Face. No se confirman integraciones con vLLM, llama.cpp u Ollama, y al ser un modelo de embeddings, llama.cpp no es la vía habitual.
- Latencia y throughput: no disponibles; al tratarse de un modelo de 0,6 B, se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.
- El acceso gated implica que la descarga requiere autenticación con token de Hugging Face y aceptación previa de la licencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Spinai/AISVI_I1.0.0_SPINAI | 595,8 M | no disponible | ko, en | aisvi-personal-use (uso personal) | gated |
| Qwen/Qwen3-Embedding-0.6B | 595,8 M | 32.768 tokens (según model card del base) | multilingüe (incluye ko, en) | Apache 2.0 (según el base) | abierto |
| BAAI/bge-m3 | ~568 M | 8.192 tokens | multilingüe | MIT | abierto |
| intfloat/multilingual-e5-large | ~560 M | 512 tokens | multilingüe | MIT | abierto |

La comparativa se basa en datos públicos de los modelos alternativos; los valores del modelo de Spinai se limitan a lo indicado en su repositorio. No hay benchmarks que permitan comparar rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- Licencia "aisvi-personal-use": restringe el uso, presumiblemente a fines personales; no se autoriza explícitamente el uso comercial. Verificar los términos completos antes de cualquier despliegue en producción.
- Acceso restringido (gated): requiere aceptar condiciones y autenticarse en Hugging Face, lo que añade fricción a la integración automatizada.
- Documentación mínima: sin model card detallada, sin datos de entrenamiento, sin benchmarks y sin guía de uso; el riesgo de comportamiento inesperado es alto.
- Idiomas limitados a coreano e inglés; no se garantiza calidad en castellano ni en otras lenguas.
- Riesgo de sesgos y alucinaciones en la representación: al ser un modelo de embeddings, los sesgos se manifiestan como recuperaciones o enrutamientos sesgados, no como texto generado; no hay auditoría publicada.
- Longitud de contexto no confirmada: aunque el base soporta contextos largos, el fine-tuning podría haber alterado esa capacidad; no asumir 32k tokens sin verificación.
- Popularidad muy baja (2 descargas, 0 likes) y fecha de creación reciente: ausencia de validación por la comunidad.
- No se publican pesos cuantizados ni integraciones con motores de inferencia de alto rendimiento más allá de TEI y transformers.
- Para producción, se recomienda evaluar contra el modelo base Qwen3-Embedding-0.6B y alternativas con licencia permisiva antes de adoptarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Spinai/AISVI_I1.0.0_SPINAI
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
