# rustam1221/topqir-uzbek-embedding

## Resumen

`topqir-uzbek-embedding` es un modelo de embeddings de frases (sentence-transformers) orientado a recuperacion de informacion, busqueda semantica y pipelines RAG, con foco principal en uzbek y cobertura secundaria de ruso e ingles. Lo publica el usuario `rustam1221` en Hugging Face, con fecha de creacion 18 de diciembre de 2026, y deriva del modelo base `hotchpotch/bekko-embedding-v1-a25m`.

El modelo emplea arquitectura ModernBERT, con 70.745.088 parametros y un repositorio de 0,7 GB. Se distribuye en formatos safetensors, ONNX y OpenVINO, lo que permite desplegarlo tanto en entornos PyTorch como en servicios de inferencia optimizados. Destaca el uso de Matryoshka Representation Learning (embeddings truncables) y destilacion de conocimiento como tecnicas declaradas en sus etiquetas.

Su relevancia actual radica en que el uzbek es un idioma con poca cobertura de modelos de embeddings de calidad. El autor declara resultados de recuperacion en Belebele (uzn_Latn) de 83,1 Accuracy@1 y en un dataset propio de retribucion de noticias en uzbek de 77,7 Accuracy@1, lo que lo convierte en una opcion especifica para sistemas de busqueda y RAG en lenguas turquicas y rusofonas. El acceso esta restringido (gated) y la licencia es una licencia propia, `topqir-evaluation-license`, no una licencia abierta estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer para tareas de embeddings) |
| Parametros totales | 70.745.088 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se incluyen pesos ONNX y OpenVINO, pero el autor no detalla cuantizaciones especificas) |
| Idiomas soportados | Uzbek (uz, latin), ruso (ru), ingles (en) |
| Licencia | topqir-evaluation-license (licencia propia, no open source estandar) |
| Formato de pesos | safetensors, ONNX, OpenVINO |
| Tarea | Sentence similarity / feature extraction / retrieval |
| Libreria | sentence-transformers |
| Acceso | Restringido (gated) en Hugging Face |

## Arquitectura y entrenamiento

El modelo se basa en `hotchpotch/bekko-embedding-v1-a25m`, una arquitectura ModernBERT (encoder transformer optimizado para contextos largos y mayor eficiencia computacional que BERT clasico), adaptada a la extraccion de embeddings de frases. El autor declara Matryoshka Representation Learning, lo que implica que los embeddings pueden truncarse a dimensiones menores con perdida controlada de rendimiento, y destilacion de conocimiento, sugiriendo un proceso de entrenamiento por destilacion desde un modelo mayor o desde representaciones de referencia hacia el modelo final. Las etiquetas indican tambien un proceso de entrenamiento supervisado sobre datasets de recuperacion multilingue y uzbeko.

Los datasets citados en las etiquetas son `Digitaluz/uzbek-language-corpus` y `miracl/miracl`, lo que indica mezcla de corpus linguistico uzbeko y benchmark multilingue de recuperacion. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si hubo fases de RLHF o DPO (en modelos de embeddings estas fases no son habituales). Tampoco se especifica la dimension de embedding final ni si existen variantes Matryoshka con dimensiones concretas documentadas. El modelo tiene asociado el preprint arXiv 2612.01794, aunque no se detallan en la informacion disponible los detalles de dicho paper.

## Capacidades

- Generacion de embeddings de frases para similitud semantica (pipeline `sentence-similarity`).
- Recuperacion de pasajes y documentos para sistemas RAG y busqueda semantica.
- Extraccion de caracteristicas (feature extraction) utilizable como backbone para tareas downstream.
- Soporte de embeddings Matryoshka (truncado de dimensiones) para reducir coste de almacenamiento y busqueda vectorial.
- Cobertura multilingue: uzbek, ruso e ingles, con especial atencion al uzbek latin.
- Compatible con Text Embeddings Inference (etiqueta `text-embeddings-inference`) y endpoints de Hugging Face (etiqueta `endpoints_compatible`).
- Formato ONNX y OpenVINO para despliegue en CPU y aceleradores compatibles.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision ni audio, al ser un modelo puramente de embeddings.

## Casos de uso

- Busqueda semantica en uzbek: indexacion de corpus en uzbek latin y recuperacion de documentos por similitud vectorial, aprovechando la unica especializacion uzbeka del modelo frente a embeddings multilingues genericos como multilingual-e5.
- RAG sobre documentacion en uzbek: generacion aumentada por recuperacion para asistentes que respondan en uzbek o en ruso, usando el modelo como recuperador de pasajes.
- Atencion al cliente multilingue en Uzbekistan: busqueda de respuestas en una base de conocimiento en uzbek y ruso, con embeddings compactos que caben en infraestructura modesta.
- Reranking y busqueda hibrida: combinacion con BM25 para mejorar la recuperacion en portales de noticias en uzbek, escenario para el que el autor declara 77,7 Accuracy@1 en un dataset de retribucion de noticias.
- Sistemas de recomendacion basados en contenido: similitud entre articulos y documentos en uzbek y ruso usando embeddings Matryoshka truncados para reducir el coste de almacenamiento en el indice vectorial.
- Despliegue en CPU via ONNX/OpenVINO: entornos sin GPU donde se necesita un servicio de embeddings de baja latencia, gracias a los formatos optimizados incluidos.
- Clasificacion y clustering de texto en uzbek: uso de los embeddings como caracteristicas para tareas downstream como moderacion, deduplicacion o categorizacion tematica.

## Benchmarks y rendimiento

Resultados declarados por el autor (metricas no verificadas independientemente, campo `verified: false`):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Retrieval | Belebele (uzn_Latn, question to passage) | Accuracy@1 | 83,1 |
| Retrieval | Belebele (rus_Cyrl, question to passage) | Accuracy@1 | 75,0 |
| Retrieval | Belebele (eng_Latn, question to passage) | Accuracy@1 | 90,6 |
| Retrieval | Uzbek news retrieval (Dovud-Asadov/uzbek-embedding-dataset) | Accuracy@1 | 77,7 |

No se han publicado resultados adicionales de benchmarks (MTEB, MIRACL u otros) en la informacion disponible. No se incluyen comparaciones con modelos similares en la model card.

## Requisitos de hardware

- Inferencia en GPU: con 70,7 millones de parametros, el modelo en precision completa (fp32) ocupa aproximadamente 0,28 GB de pesos, y en fp16 aproximadamente 0,14 GB; el cuello de botella sera el batch y la longitud de secuencia, no la memoria.
- Cabe en cualquier GPU consumer: RTX 3060, RTX 4070, RTX 4090 y GPUs integradas con aceleracion ONNX/OpenVINO, con margen amplio.
- GPU de datacenter (A100, H100) solo necesarias para throughput alto en servicios de embeddings a gran escala; el modelo no las requiere por tamano.
- Opciones de despliegue: sentence-transformers (PyTorch), Text Embeddings Inference (TEI), ONNX Runtime, OpenVINO y endpoints compatibles de Hugging Face.
- El repositorio incluye ONNX y OpenVINO, lo que habilita despliegue en CPU; no se dispone de datos de latencia o throughput medidos por el autor.
- Con embeddings Matryoshka truncados se reduce el coste de memoria del indice vectorial y acelera la busqueda (p. ej. dimensiones menores tipicas en esquemas Matryoshka como 256/512, aunque el autor no documenta las dimensiones disponibles).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso | Notas |
|---|---|---|---|---|---|---|
| topqir-uzbek-embedding | 70,7 M | No disponible | uz, ru, en | topqir-evaluation-license | Gated | Matryoshka, ONNX/OpenVINO, ModernBERT |
| hotchpotch/bekko-embedding-v1 | No disponible | No disponible | No disponible | No disponible | Publico (segun autor) | Modelo base del anterior; cobertura de idiomas no detallada |
| intfloat/multilingual-e5-base | 278 M | 512 | Multilingue (100+ idiomas) | MIT | Publico | Mas grande y generico; sin foco uzbeko |
| cohere-ai/cohere-embed-multilingual-v3 (gestionado) | No disponible | No disponible | Multilingue | Servicio propietario | API | Alternativa comercial; coste por uso |

No se dispone de benchmarks comparativos directos entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales.

## Limitaciones y advertencias

- Licencia `topqir-evaluation-license` no es una licencia open source estandar; el uso comercial puede estar restringido o sujeto a condiciones especificas. Hay que leer los terminos antes de usar en produccion.
- Acceso gated: requiere aceptar condiciones en Hugging Face, lo que complica la distribucion automatizada y el uso en pipelines de CI/CD sin gestion de credenciales.
- Resultados de benchmarks declarados por el autor y no verificados de forma independiente; pueden presentar sesgo de seleccion de datos.
- Cobertura de idiomas limitada a uzbek, ruso e ingles; no se garantiza calidad en otras lenguas.
- No se documenta longitud de contexto maxima; puede ser insuficiente para documentos muy largos y requerir chunking.
- No se documentan dimensiones de embedding ni esquemas Matryoshka concretos, lo que dificulta planificar el tamano del indice vectorial.
- No se documentan sesgos evaluados ni robustez frente a dominios fuera del corpus uzbeko/noticias.
- Al ser un modelo de embeddings, no genera texto; cualquier uso generativo debe combinarse con un LLM separado.
- La fecha del preprint (arXiv 2612.01794) y el estado del modelo son recientes, por lo que puede haber cambios en la model card y en la disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/rustam1221/topqir-uzbek-embedding
- Modelo base: https://huggingface.co/hotchpotch/bekko-embedding-v1-a25m
- Preprint: https://arxiv.org/abs/2612.01794
- Dataset uzbeko: https://huggingface.co/datasets/Digitaluz/uzbek-language-corpus
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset de retribucion de noticias en uzbek: https://huggingface.co/datasets/Dovud-Asadov/uzbek-embedding-dataset
- Benchmark Belebele: https://huggingface.co/datasets/facebook/belebele
