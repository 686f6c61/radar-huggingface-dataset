# UMCU/MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_cosine

## Resumen

MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_cosine es un modelo de embeddings de frases (sentence transformer) especializado en texto biomédico en neerlandés, desarrollado por el University Medical Center Utrecht (UMCU). Se construye sobre el modelo base CLTL/MedRoBERTa.nl, un RoBERTa adaptado al dominio médico neerlandés, y se entrena con una arquitectura bi-encoder para producir representaciones densas de oraciones y párrafos comparables mediante similitud coseno.

El modelo resuelve el problema de la búsqueda semántica y la recuperación de información en literatura biomédica en neerlandés, un dominio y un idioma con escasa cobertura en modelos de embeddings generalistas. Se ha afinado sobre el dataset UMCU/PubmedAbstracts_Dutch_v1_with_MeSH, compuesto por 373.843 pares derivados de resúmenes de PubMed traducidos al neerlandés y anotados con términos MeSH (Medical Subject Headings), lo que lo orienta a tareas de similitud entre textos científicos y etiquetas de indexación médica.

Con 125.978.112 parámetros, un tamaño de repositorio de 0,5 GB y licencia AGPL-3.0, es un modelo compacto pensado para despliegue en infraestructura moderada. Su relevancia actual radica en la combinación de dominio médico, idioma neerlandés y una formulación bi-encoder con función de pérdida de regresión de embeddings, orientada a la recuperación semántica en pipelines de documentación clínica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bi-encoder (RoBERTa) con pooling y similitud coseno |
| Parametros totales | 125.978.112 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | neerlandés (nl) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de sentence-transformers con un backbone RoBERTa (CLTL/MedRoBERTa.nl), adaptado previamente al dominio biomédico neerlandés. La configuración indicada en el nombre incluye embeddings GloVe de 840B, una capa de activación tanh y similitud coseno como métrica de comparación entre embeddings. Se trata de un bi-encoder: cada texto se codifica de forma independiente en un vector denso, lo que permite precalcular embeddings de un corpus y realizar búsquedas por similitud de forma eficiente.

El entrenamiento se realizó sobre 373.843 ejemplos del dataset UMCU/PubmedAbstracts_Dutch_v1_with_MeSH, con la función de pérdida EmbeddingRegressionLoss, según los metadatos del repositorio. No se dispone de información sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron fases de RLHF o DPO. La formulación de regresión de embeddings sugiere un objetivo de alineación entre representaciones de texto y términos MeSH asociados, orientado a la recuperación y clasificación semántica en el dominio médico.

## Capacidades

- Generación de embeddings densos de oraciones y párrafos en neerlandés para tareas de similitud semántica.
- Recuperación de información biomédica: búsqueda semántica sobre resúmenes y documentos médicos en neerlandés.
- Extracción de características (feature-extraction) para pipelines de clasificación y clustering posteriores.
- Alineación semántica entre texto clínico y terminología MeSH, gracias al entrenamiento sobre pares anotados.
- Soporte de similitud coseno como métrica estándar para comparar embeddings.
- Compatible con Text Embeddings Inference (TEI) y con endpoints, según los tags del repositorio.
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo de representación, no generativo.
- Capacidades multilingües limitadas al neerlandés; no se documenta soporte para otros idiomas.

## Casos de uso

- Búsqueda semántica en repositorios de literatura médica en neerlandés: se indexan los resúmenes de PubMed traducidos y se consultan por similitud vectorial, aprovechando el entrenamiento específico sobre este corpus.
- Indexación automática con MeSH: el modelo puede generar embeddings de textos clínicos y compararlos con embeddings de términos MeSH para sugerir descriptores de indexación.
- Deduplicación y clustering de documentos biomédicos: agrupación de resúmenes con contenido similar mediante similitud coseno sobre embeddings precalculados.
- Sistemas de recomendación de artículos científicos: recuperación de publicaciones afines a un abstract o a una consulta clínica dada.
- Enrutamiento de consultas en atención al cliente sanitaria: clasificación semántica de consultas de pacientes hacia el servicio o especialidad adecuada, siempre que el corpus esté en neerlandés.
- Construcción de bases de conocimiento médico: extracción de relaciones semánticas entre entidades clínicas mediante comparación de embeddings de menciones y conceptos.
- Evaluación de similitud entre informes clínicos: detección de duplicados o de informes con contenido equivalente en entornos hospitalarios neerlandeses.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en precisión FP32 (125,9 M de parámetros); inferior a 0,3 GB en FP16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una NVIDIA T4, RTX 3060 o superior es suficiente para lotes grandes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 2060, RTX 4090, etc.).
- También puede ejecutarse en CPU para volúmenes moderados, dado el reducido tamaño del modelo.
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), Hugging Face Inference Endpoints; no se documenta soporte explícito de vLLM, llama.cpp u Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UMCU/MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_cosine | 125.978.112 | no disponible | neerlandés | AGPL-3.0 | Hugging Face |
| CLTL/MedRoBERTa.nl (modelo base) | no disponible | no disponible | neerlandés | no disponible | Hugging Face |
| Modelos de embeddings multilingües generalistas (p. ej. familia sentence-transformers) | variable | variable | multilingüe | variable | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en neerlandés; su uso en otros idiomas producirá embeddings de baja calidad.
- No es un modelo generativo: no puede responder preguntas ni producir texto, solo representar oraciones como vectores.
- Riesgo de sesgo heredado del corpus de PubMed traducido y de los términos MeSH, que pueden sobrerrepresentar ciertas áreas biomédicas.
- Posible degradación en textos clínicos no científicos (notas clínicas informales, jerga local) por el dominio de entrenamiento.
- Licencia AGPL-3.0: el uso comercial requiere revisar las obligaciones de copyleft y distribución del código fuente; puede ser incompatible con productos propietarios cerrados.
- Longitud máxima de contexto no documentada; secuencias muy largas pueden truncarse y perder información.
- No se han publicado benchmarks, por lo que el rendimiento real en tareas específicas debe validarse empíricamente antes de producción.
- Modelo con muy pocas descargas y sin likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/UMCU/MedRoBERTa.nl_MeSH_biencoder_GloVe840b_tanh_cosine
- Modelo base: https://huggingface.co/CLTL/MedRoBERTa.nl
- Dataset de entrenamiento: https://huggingface.co/datasets/UMCU/PubmedAbstracts_Dutch_v1_with_MeSH
- Paper de Sentence-BERT (arxiv:1908.10084): https://arxiv.org/abs/1908.10084
