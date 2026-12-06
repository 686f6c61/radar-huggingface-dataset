# RKB109/hybrid-semantic-search-20261205-model

## Resumen

El modelo "Hybrid Semantic Search Service Baseline Model", publicado por el usuario RKB109 en Hugging Face, es un prototipo pequeño y transparente orientado a tareas de búsqueda semántica y recuperación de información. No se trata de un transformer neuronal entrenado a gran escala, sino de un modelo léxico ligero que combina pesos por etiqueta (per-label token weights) con recuperación de evidencia ponderada por IDF. Su propósito declarado es servir como línea base reproducible para demostraciones de arquitectura cuando las APIs de embeddings no están disponibles, resultan caras o están restringidas.

El modelo se enmarca en la categoría de sentence-similarity y cubre además tareas de feature-extraction, text-ranking y question-answering según las etiquetas de la model card. Se distribuye bajo licencia MIT y fue generado para experimentación educativa y comparaciones locales de línea base. La evaluación reportada se realizó sobre únicamente 4 ejemplos sintéticos retenidos, con una accuracy de 1, lo que debe interpretarse con cautela dado el tamaño mínimo de la muestra.

Por su naturaleza, no es un modelo generativo ni un LLM: no produce texto libre ni razona de forma multi-paso. Es relevante ahora como ejemplo de referencia transparente y reproducible para pipelines de búsqueda híbrida, útil para validar infraestructura de evaluación antes de escalar a embeddings neuronales de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo léxico híbrido: pesos de token por etiqueta combinados con recuperación de evidencia ponderada por IDF (no es un transformer neuronal) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | JSON (formato de modelo propio según la model card; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

La arquitectura no se basa en un transformer ni en una red neuronal profunda, sino en un esquema léxico híbrido: asigna pesos a tokens por etiqueta y combina esa señal con recuperación de evidencia ponderada por IDF. El modelo "no llama a un LLM alojado", según la model card, y fue generado para demostraciones reproducibles de arquitectura. El repositorio de GitHub vinculado incluye `train.py`, el split exacto del dataset, el código de evaluación y el formato JSON del modelo.

El entrenamiento se realizó sobre un dataset sintético pequeño (RKB109/hybrid-semantic-search-20261205-dataset). No se especifican el número de tokens, la composición del corpus, ni si hubo RLHF, DPO u otras etapas de alineación; estos datos no están disponibles. La evaluación reportada se hizo sobre 4 ejemplos sintéticos retenidos, con accuracy de 1 y métricas previstas de retrieval_accuracy, recall_at_3 y mean_reciprocal_rank.

## Capacidades

- Similitud semántica a nivel de frase (sentence-similarity).
- Extracción de características léxicas (feature-extraction).
- Ranking de textos (text-ranking).
- Question-answering sobre la base de recuperación de evidencia.
- Búsqueda híbrida combinando pesos de token y ponderación IDF.
- Reproducibilidad completa mediante scripts y formato JSON documentados.
- No soporta tool calling ni function calling (no disponible).
- No soporta razonamiento multi-paso ni agentes (no es un modelo generativo).
- Capacidades multilingües: no disponible.

## Casos de uso

- Prototipado de arquitectura de búsqueda: sirve como línea base para validar el diseño de un pipeline de recuperación antes de introducir embeddings neuronales, gracias a su transparencia y reproducibilidad.
- Ejemplos de CI y evaluación: puede integrarse en tests automatizados para comprobar que el pipeline de recuperación funciona de extremo a extremo con un modelo determinista y ligero.
- Comparaciones locales de línea base: permite medir la mejora que aportan embeddings de dominio frente a un enfoque léxico puro en un corpus concreto.
- Experimentación educativa: útil para enseñar conceptos de ponderación IDF, similitud de frases y ranking sin depender de infraestructura de GPU.
- Búsqueda documental interna de bajo coste: en entornos donde las APIs de embeddings están restringidas o son caras, ofrece una alternativa léxica explicable para recuperación inicial.
- Ranking de candidatos en QA: puede usarse como etapa de re-ranking léxico previa a un modelo generativo, aportando evidencia ponderada por IDF.
- Validación de formatos de modelo: el formato JSON documentado facilita probar serialización y carga de modelos en herramientas propias.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Accuracy | 1 | Sobre 4 ejemplos sintéticos retenidos |
| retrieval_accuracy | no disponible | Métrica prevista, sin valor publicado |
| recall_at_3 | no disponible | Métrica prevista, sin valor publicado |
| mean_reciprocal_rank | no disponible | Métrica prevista, sin valor publicado |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato reportado es una accuracy de 1 sobre una muestra de 4 ejemplos sintéticos, insuficiente para extraer conclusiones de rendimiento general.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima o nula; el modelo es léxico y no requiere GPU para funcionar.
- GPU recomendadas: no aplica; puede ejecutarse en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU.
- Opciones de despliegue: al ser un modelo de librería "custom" con formato JSON, se despliega mediante el código propio del repositorio (`train.py` y scripts de evaluación); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hybrid Semantic Search Service Baseline Model (RKB109) | Léxico híbrido (IDF + pesos por etiqueta) | no disponible | no disponible | MIT | Hugging Face, 0 descargas |
| Sentence-transformers (p. ej. all-MiniLM-L6-v2) | Transformer de embeddings | ~22M | 256-512 tokens | Apache 2.0 | Amplia |
| BM25 (implementaciones tipo rank_bm25) | Léxico estadístico | no aplica | no aplica | Apache 2.0 / MIT | Amplia |

La comparación con modelos neuronales de embeddings no es directa: este modelo no produce vectores densos ni se entrena con pares de frases a gran escala. Frente a BM25, añade pesos por etiqueta además de la ponderación IDF. Los datos de rendimiento comparativo no están disponibles.

## Limitaciones y advertencias

- La evaluación se basa en solo 4 ejemplos sintéticos; la accuracy de 1 no es representativa de rendimiento real.
- El dataset es sintético y pequeño; no debe usarse para decisiones con consecuencias sin datos representativos y revisión experta.
- Es una línea base léxica que, según la propia model card, debería sustituirse o compararse con embeddings de dominio a escala.
- No es un modelo generativo: no produce texto, no razona y no soporta agentes ni tool calling.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Sesgos conocidos: no disponibles, aunque al ser léxico hereda los sesgos del corpus sintético de entrenamiento.
- Riesgo de alucinación: bajo en el sentido generativo (no genera texto), pero puede recuperar evidencia irrelevante si los pesos léxicos no generalizan.
- Licencia MIT: permite uso comercial, pero la falta de evaluación de producción desaconseja su uso directo en sistemas críticos.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RKB109/hybrid-semantic-search-20261205-model
- Dataset: https://huggingface.co/datasets/RKB109/hybrid-semantic-search-20261205-dataset
- Repositorio GitHub con `train.py` y código de evaluación: mencionado en la model card, URL no disponible en la información proporcionada.
