# Supernova11c/Supernova-teraillm-Embedding-V2

## Resumen

Supernova TeraLLM Embedding V2 es un modelo de embeddings de tipo feature-extraction desarrollado por Supernova11c dentro del proyecto de investigación Supernova TeraLLM. Con 6.978.688 parámetros (aproximadamente 7 millones), se posiciona como una arquitectura de embeddings ligera orientada a recuperación semántica, con especial énfasis en el idioma nepalí y soporte secundario de inglés. Su relevancia radica en cubrir un nicho poco atendido: la recuperación de información en nepalí con un coste computacional mínimo.

El modelo se presenta como la segunda generación de la familia Supernova, descrita por el autor como la variante de "recuperación semántica más fuerte" frente a V1 (equilibrada), V3 (arquitectura alternativa) y V4 (ligera y de alta velocidad). No se trata de un modelo generativo, sino de un encoder que produce representaciones vectoriales para búsqueda semántica, coincidencia de documentos y pipelines de RAG.

La ficha se basa exclusivamente en la model card publicada y en los metadatos de Hugging Face. El autor no detalla la arquitectura interna, el volumen de datos de entrenamiento ni resultados numéricos de benchmarks, por lo que varios apartados técnicos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Supernova V2 (encoder de embeddings de segunda generación; detalles internos no disponibles) |
| Parametros totales | 6.978.688 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en pytorch_model.bin; safetensors declarado en tags) |
| Idiomas soportados | Nepalí (ne), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | pytorch_model.bin (PyTorch); safetensors declarado en los tags del repositorio |

## Arquitectura y entrenamiento

La model card describe el modelo como "Supernova V2", una arquitectura de embeddings ligera de segunda generación para recuperación semántica. No se especifica si se trata de un transformer, un modelo basado en pooling sobre un encoder preentrenado o una arquitectura propia; tampoco se indica el número de capas, la dimensión de los embeddings ni el mecanismo de atención. El tamaño del repositorio (0,1 GB) es coherente con los ~7 millones de parámetros en precisión FP32.

El entrenamiento se enmarca en el proyecto de investigación Supernova de recuperación semántica. El autor indica que el proceso de evaluación incluye Recall@1, Recall@3, Recall@5, MRR, evaluación sobre datos no vistos, pruebas de velocidad y comparación contra Sentence Transformers. No se publican el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de contraste (por ejemplo, pérdidas tipo InfoNCE) o ajuste con datos sintéticos. Tampoco se documenta el tokenizador utilizado, aunque el autor señala que la cobertura del tokenizador es uno de los factores que afectan al rendimiento.

## Capacidades

- Generación de embeddings de frases y documentos para búsqueda semántica y similitud vectorial.
- Recuperación de información en nepalí, con soporte adicional de inglés.
- Coincidencia de documentos (document matching) mediante similitud entre representaciones.
- Base para pipelines de retrieval-augmented generation (RAG).
- Extracción de características (feature-extraction) como tarea principal del pipeline.
- Evaluación orientada a Recall@k y MRR, según el protocolo descrito por el autor.
- No se documentan capacidades de tool calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Búsqueda semántica en nepalí: indexar un corpus de documentos en nepalí y recuperar los fragmentos más relevantes ante una consulta en el mismo idioma, usando similitud coseno sobre los embeddings generados por el modelo.
- RAG para asistentes en nepalí: usar el modelo como retriever en un pipeline de generación aumentada, recuperando pasajes de una base documental antes de pasarlos a un modelo generativo.
- Deduplicación y coincidencia de documentos: comparar embeddings de pares de documentos para detectar duplicados o near-duplicates en repositorios bilingües nepalí-inglés.
- Búsqueda en catálogos y bases de conocimiento: implementar búsqueda por similitud en aplicaciones de atención al ciudadano o portales de contenido en nepalí, donde los motores léxicos tradicionales rinden peor.
- Prototipado rápido de sistemas de recuperación: al tener ~7 millones de parámetros y un repositorio de 0,1 GB, permite experimentar en entornos con recursos limitados, incluso en CPU.
- Filtrado previo en pipelines multilingües: usar el modelo como primera etapa de recuperación de bajo coste antes de un reranker más pesado, reduciendo el número de candidatos a evaluar.
- Investigación comparativa de embeddings: servir como línea base ligera frente a Sentence Transformers en experimentos académicos sobre recuperación en lenguas de bajos recursos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que la evaluación incluye Recall@1, Recall@3, Recall@5, MRR, pruebas sobre datos no vistos, pruebas de velocidad y comparación con Sentence Transformers, pero no incluye cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (6,98 M de parámetros ocupan ~28 MB de pesos); el resto del consumo depende del tamaño de lote y de la longitud de las secuencias.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; el modelo es viable incluso en GPUs integradas o en CPU.
- Cabe en cualquier GPU de consumo (GTX 1050, RTX 3060, RTX 4090) y en entornos sin GPU.
- Opciones de despliegue: inferencia directa con PyTorch cargando `pytorch_model.bin` mediante `torch.load` y `load_state_dict`, tal como indica la model card. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles. El autor menciona pruebas de velocidad en su protocolo de evaluación, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supernova TeraLLM Embedding V2 | 6,98 M | No disponible | ne, en | Apache 2.0 | Hugging Face |
| Supernova TeraLLM Embedding V1 | No disponible | No disponible | ne, en (presumible) | Apache 2.0 (presumible) | Hugging Face (misma familia) |
| Supernova TeraLLM Embedding V4 | No disponible | No disponible | ne, en (presumible) | Apache 2.0 (presumible) | Hugging Face (misma familia) |
| Sentence Transformers (familia) | Variable (desde ~22 M en all-MiniLM-L6-v2) | Variable | Multilingüe en variantes | Apache 2.0 / MIT según modelo | Hugging Face |

La comparación con Sentence Transformers es la referencia que el propio autor menciona en su protocolo de evaluación, pero no se aportan resultados numéricos que permitan establecer una comparación cuantitativa. Los datos de V1 y V4 no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Modelo de investigación: el autor lo califica explícitamente como research model, sin garantías de robustez en producción.
- Rendimiento dependiente del dominio y del dataset: la calidad de la recuperación puede variar según la distribución de candidatos, el estilo de las consultas y la cobertura del tokenizador.
- Cobertura lingüística limitada a nepalí e inglés; no se documenta comportamiento en otras lenguas.
- No se especifica la longitud máxima de secuencia, lo que impide planificar el truncado de documentos largos con precisión.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí riesgo de recuperaciones irrelevantes o falsos positivos en la similitud semántica.
- Sesgos: no se documenta ningún análisis de sesgos del corpus de entrenamiento ni de las representaciones resultantes.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero el autor no ofrece garantías ni soporte.
- Existencia de una versión posterior (V3) declarada en el campo `new_version`, lo que sugiere que V2 puede quedar obsoleta.
- El código de ejemplo de la model card hace referencia a una clase `SupernovaV2()` que no se define en el repositorio, lo que puede dificultar la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Supernova11c/Supernova-teraillm-Embedding-V2
- Versión posterior declarada por el autor: https://huggingface.co/Supernova11c/Supernova-teraillm-Embedding-V3
