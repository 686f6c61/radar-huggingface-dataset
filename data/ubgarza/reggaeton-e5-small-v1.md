# UBGarza/reggaeton-e5-small-v1

## Resumen

reggaeton-e5-small-v1 es un modelo de embeddings de frases (sentence-transformers) desarrollado por UBGarza, especializado en recuperación semántica de contenido sobre reggaetón en español. Parte del modelo base intfloat/multilingual-e5-small, que cuenta con unos 118 millones de parámetros, vectores de 384 dimensiones y una ventana de hasta 512 tokens, y se ha afinado con pares de búsqueda y fragmentos de artículos de Wikipedia sobre artistas de reggaetón.

El modelo resuelve un problema muy concreto: que las búsquedas de fans sobre artistas, canciones y colaboraciones devuelvan los pasajes correctos aunque no coincidan las palabras exactas. Los resultados publicados por el autor muestran una mejora significativa frente al modelo base en este dominio: en búsquedas cortas simples, coloca el pasaje correcto en primer lugar el 57% de las veces (frente al 39% del base) y entre los 10 primeros el 91% (frente al 72%).

Es relevante porque demuestra cómo el ajuste fino de un modelo multilingüe pequeño y de código abierto (licencia Apache 2.0) puede especializarse en un nicho cultural concreto con un coste computacional mínimo: corre en la CPU de un portátil y se distribuye también en formato ONNX, incluida una versión cuantizada en int8 de unos 118 MB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer, base model intfloat/multilingual-e5-small) |
| Parametros totales | 117.653.760 (~118M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 (ONNX quantized); safetensors en precisión completa |
| Idiomas soportados | es, en (búsquedas en español; pasajes en español y en inglés cuando el artista no tiene artículo en la Wikipedia en español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (~470 MB), ONNX fp32 (~470 MB), ONNX int8 (~118 MB) |
| Dimension de embeddings | 384 |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de la familia multilingual-e5-small, con arquitectura transformer estándar de 118 millones de parámetros y salida de embeddings de 384 dimensiones. Se afinó a partir de intfloat/multilingual-e5-small utilizando pares de búsqueda y fragmentos de artículos de Wikipedia sobre artistas de reggaetón, con fragmentos de entre 100 y 200 palabras, que es el tamaño con el que se entrenó.

Mantiene la convención de prefijos del modelo E5: las consultas deben llevar el prefijo `query: ` y los textos indexados el prefijo `passage: `. El autor advierte que omitir estos prefijos degrada la calidad de los resultados. No se especifica en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO, que en un modelo de embeddings de este tipo no son habituales.

## Capacidades

- Generación de embeddings de frases y pasajes para búsqueda semántica y recuperación de información.
- Similitud semántica entre consultas y documentos, con normalización de embeddings.
- Recuperación en español de contenido sobre artistas, álbumes, canciones y colaboraciones de reggaetón.
- Recuperación de pasajes en inglés cuando el artista no tiene artículo en la Wikipedia en español.
- Funciona con búsquedas cortas e informales (minúsculas, sin acentos, sin signos de interrogación).
- Distribución en ONNX para inferencia en CPU sin PyTorch (entradas `input_ids`, `attention_mask` y `token_type_ids`; salida `last_hidden_state` que el usuario debe promediar y normalizar).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Buscador semántico en un portal de música: indexar artículos de Wikipedia o fichas de artistas como pasajes y responder consultas de fans del tipo "flow la movie que exitos produjo" colocando el fragmento relevante en primer lugar (57% Top-1 en búsquedas cortas según el autor).
- Recomendación de contenido relacionado: dado un pasaje sobre un artista o canción, recuperar fragmentos sobre colaboraciones, álbumes o artistas similares mediante similitud de embeddings.
- Chatbot de preguntas frecuentes sobre reggaetón: el modelo actúa como retriever en un pipeline RAG ligero, devolviendo los pasajes de contexto que un LLM posterior convierte en respuesta.
- Búsqueda dentro de una base documental editorial: para redacciones o wikis internas sobre música urbana, permite encontrar secciones relevantes sin depender de coincidencia exacta de palabras.
- Aplicación móvil o de escritorio sin GPU: la versión ONNX int8 (118 MB) permite ejecutar búsqueda semántica local en CPU con una pérdida de precisión pequeña (0.631 frente a 0.641 en Top-1 en la prueba de 198 preguntas).
- Enriquecimiento de catálogos musicales: generar embeddings de descripciones de canciones y artistas para clustering, deduplicación o etiquetado temático en español.
- Evaluación comparativa de sistemas de recuperación: sirve como baseline especializado de dominio para medir mejoras frente a multilingual-e5-small en tareas de retrieval en español.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (Top 1, con Top 10 entre paréntesis):

| Prueba | reggaeton-e5-small-v1 (normal y ONNX fp32) | ONNX int8 | multilingual-e5-small (base) |
|---|---|---|---|
| Prueba 1: preguntas completas (198 preguntas) | 0.641 (0.914) | 0.631 (0.899) | 0.58 (no disponible Top 10) |
| Prueba 2: búsquedas cortas (773 búsquedas) | 0.569 (0.912) | 0.547 (0.873) | 0.39 (0.72 Top 10) |
| XQuAD en español (español general) | 0.895 (0.992) | 0.887 (0.991) | no disponible en la ficha (el autor indica ~3 puntos por encima del afinado) |

Los resultados se obtuvieron sobre pasajes que el modelo no vio durante el entrenamiento. El autor advierte de que pueden cambiar en versiones futuras y recomienda fijar `revision="v1.0"`.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (modelo de ~470 MB); unos 150-200 MB en la versión ONNX int8.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (por ejemplo RTX 3060 o superior) acelera la codificación por lotes, pero el modelo está pensado para CPU.
- Cabe en cualquier GPU consumer y también en la CPU de un portátil, según indica el autor.
- Opciones de despliegue: sentence-transformers (PyTorch), ONNX Runtime (CPU), text-embeddings-inference (el repositorio incluye el tag `text-embeddings-inference` y `endpoints_compatible`), y cualquier stack compatible con modelos BERT de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada. El tamaño del repo es de 1.1 GB, incluyendo todas las variantes de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension embeddings | Rendimiento en el dominio | Licencia |
|---|---|---|---|---|---|
| reggaeton-e5-small-v1 | ~118M | 512 | 384 | 0.569 Top-1 en búsquedas cortas; 0.641 en preguntas | Apache 2.0 |
| intfloat/multilingual-e5-small (base) | ~118M | 512 | 384 | 0.39 Top-1 en búsquedas cortas; 0.58 en preguntas | MIT (según el modelo base) |
| Otros modelos de retrieval en español | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación natural es con el modelo base multilingual-e5-small: misma arquitectura, mismo tamaño y mismo contexto, pero el afinado mejora 18 puntos porcentuales en Top-1 para búsquedas cortas de reggaetón a costa de unos 3 puntos en XQuAD en español general. No se dispone de datos de otros modelos especializados en música en español para comparar.

## Limitaciones y advertencias

- Dominio muy restringido: entrenado y probado solo con contenido de reggaetón en español procedente de Wikipedia; no es adecuado para búsqueda general en español, otros géneros musicales, letras de canciones ni audio.
- Pérdida de rendimiento en español general: aproximadamente 3 puntos menos que el modelo base en XQuAD.
- Sesgos: al entrenarse con artículos de Wikipedia, hereda los sesgos de cobertura y redacción de esa fuente; no se documentan análisis de sesgo específicos.
- Riesgo de alucinación: al ser un modelo de embeddings no genera texto, pero puede recuperar pasajes irrelevantes o incorrectos si la consulta cae fuera del dominio.
- Es obligatorio usar los prefijos `query: ` y `passage: `; omitirlos degrada los resultados.
- Los textos largos deben trocearse en fragmentos de 100 a 200 palabras; el límite duro es de 512 tokens.
- La versión ONNX int8 pierde algo de precisión (por ejemplo, 0.547 frente a 0.569 en Top-1 de búsquedas cortas).
- Los resultados publicados pueden variar en versiones futuras; fijar `revision="v1.0"` para reproducibilidad.
- Licencia Apache 2.0: permite uso comercial sin restricciones significativas, pero conviene revisar las obligaciones de atribución.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, por lo que no hay validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UBGarza/reggaeton-e5-small-v1
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Paper de referencia citado en los tags (arXiv:2402.05672): https://arxiv.org/abs/2402.05672
- Repositorio de sentence-transformers: no disponible en la información proporcionada
- Demo o espacio asociado: no disponible en la información proporcionada
