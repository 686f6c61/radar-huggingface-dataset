# Younicorn/bge-reranker-v2-m3-CT2

## Resumen

Younicorn/bge-reranker-v2-m3-CT2 es una conversión a CTranslate2 del modelo de reranking BAAI/bge-reranker-v2-m3, publicada por el usuario Younicorn. Se trata de un modelo cross-encoder destinado a la fase de reranking dentro de pipelines de recuperación de información (RAG, búsqueda semántica), donde recibe pares consulta-documento y devuelve una puntuación de relevancia. El modelo base, bge-reranker-v2-m3, es un reranker multilingüe de BAAI ampliamente utilizado en sistemas de búsqueda y generación aumentada por recuperación.

La aportación de esta conversión es el empaquetado en formato CTranslate2 con dos variantes de precisión almacenadas (`float16/` e `int8_float16/`), lo que permite desplegar el reranker con menor huella de memoria y mayor velocidad de inferencia en GPU y CPU sin necesidad de convertir los pesos en tiempo de ejecución. El repositorio ocupa 1,7 GB e incluye ambas carpetas, con la variante int8 ocupando aproximadamente la mitad que la float16.

Es relevante para desarrolladores que integran reranking en producción y necesitan reducir latencia y consumo de VRAM manteniendo una calidad prácticamente idéntica a la del modelo original, según las métricas reportadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer (modelo base BAAI/bge-reranker-v2-m3) |
| Parametros totales | no disponible (repo de 1,7 GB en dos carpetas de precisión) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (int16 para CPU Intel); almacenadas: float16 e int8_float16 |
| Idiomas soportados | no disponible (el modelo base es multilingüe, pero no se detalla en la ficha) |
| Licencia | apache-2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo es una conversión de formato, no un entrenamiento nuevo. El modelo base BAAI/bge-reranker-v2-m3 es un cross-encoder que puntúa la relevancia de un par consulta-documento; esta versión lo empaqueta en CTranslate2 con dos carpetas de precisión almacenada. La carpeta `float16/` (1.163 MB) puede cargarse como float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 o int16 (este último para CPU Intel). La carpeta `int8_float16/` (606 MB) se carga como tipos int8.

No se proporcionan datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) en la información disponible. La innovación técnica de esta publicación es exclusivamente el empaquetado CTranslate2 con selección de tipo de cómputo en tiempo de carga, que permite elegir precisión y consumo de memoria sin reconvertir el modelo.

## Capacidades

- Reranking de pares consulta-documento (cross-encoder) para pipelines de recuperación.
- Puntuación de relevancia para ordenar resultados de búsqueda o de un retriever previo.
- Ejecución en GPU CUDA y en CPU.
- Selección de tipo de cómputo en tiempo de carga entre múltiples precisiones (float16, bfloat16, int8, float32, int16, etc.).
- Integración con CTranslate2, orientado a despliegue de alto rendimiento.
- Capacidades multilingües: no disponibles de forma explícita en la ficha (el modelo base es multilingüe).
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los k documentos más relevantes con un retriever vectorial, el modelo puntúa cada par consulta-documento y reordena los resultados antes de pasarlos al LLM generador, mejorando la precisión de la respuesta final.
- Búsqueda semántica en producción: el modelo puede desplegarse con CTranslate2 para ordenar resultados de un motor de búsqueda interno, aprovechando la variante int8 para reducir el consumo de memoria.
- Atención al cliente basada en base de conocimiento: dado un conjunto de artículos candidatos recuperados, el reranker selecciona los más pertinentes a la consulta del usuario antes de componer la respuesta.
- Sistemas de preguntas y respuestas sobre documentación técnica: el reranker filtra y ordena fragmentos de documentación para que el modelo generador reciba solo el contexto más relevante.
- Evaluación de calidad de recuperación: el modelo puede usarse para medir la relevancia de pares consulta-documento en conjuntos de evaluación (el autor reporta métricas ndcg10 sobre bitext-fr-en y squad-en).
- Despliegue en entornos con GPU de gama media: la variante int8_float16 (606 MB) permite ejecutar el reranker en GPUs con poca VRAM o incluso en CPU, manteniendo una calidad reportada de ndcg10 97,96 % en squad-en.
- Integración en servicios de búsqueda con latencia ajustada: el autor reporta 13,2 queries/s en GPU con la variante int8, adecuado para servicios con requisitos moderados de throughput.

## Benchmarks y rendimiento

Datos reportados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Variante | Tamano | Calidad (ndcg10) | Velocidad | Memoria |
|---|---|---|---|---|
| `float16/` | 1.163 MB | bitext-fr-en: 100,00 % · squad-en: 97,50 % | 10,3 queries/s (GPU) | 1.465 MB |
| `int8_float16/` | 606 MB | bitext-fr-en: 99,82 % · squad-en: 97,96 % | 13,2 queries/s (GPU) | 889 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1.465 MB en la variante float16 y 889 MB en la variante int8_float16, según mediciones del autor en carga ligera (lotes mayores consumen más memoria).
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU, pero por el tamaño del modelo cabe en cualquier GPU consumer con al menos 2 GB de VRAM.
- Cabe en GPU consumer: sí, en cualquier GPU con 2 GB o más de VRAM (la variante int8 requiere menos de 1 GB).
- Ejecución en CPU: soportada en ambas variantes (la carpeta float16 admite int16 para CPU Intel).
- Opciones de despliegue: CTranslate2 (librería nativa del modelo); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 10,3 queries/s (float16) y 13,2 queries/s (int8_float16) en GPU, según el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Formato | Calidad reportada |
|---|---|---|---|---|---|
| Younicorn/bge-reranker-v2-m3-CT2 | Cross-encoder (reranker) | no disponible | apache-2.0 | CTranslate2 | ndcg10 97,50-100 % (según variante y dataset) |
| BAAI/bge-reranker-v2-m3 | Cross-encoder (reranker) | no disponible | apache-2.0 | safetensors (modelo base) | no disponible en esta ficha |
| BAAI/bge-reranker-base | Cross-encoder (reranker) | no disponible | apache-2.0 | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada; la comparativa se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Es una conversión de formato de terceros (usuario Younicorn), no una publicación oficial de BAAI; conviene validar la fidelidad respecto al modelo base antes de usarla en producción.
- No se documentan sesgos conocidos ni riesgos específicos de alucinación (el modelo no genera texto, solo puntúa relevancia).
- La longitud de contexto y los idiomas soportados no se detallan en la ficha; deben consultarse en la model card del modelo base BAAI/bge-reranker-v2-m3.
- Las métricas de calidad y velocidad provienen de una única GPU (RTX 4070 Ti) y de carga ligera; el rendimiento puede variar en otros entornos.
- Licencia apache-2.0: permite uso comercial con las obligaciones de atribución correspondientes.
- El repositorio tiene muy pocas descargas (25) y ningún like, lo que indica una validación comunitaria limitada.
- No se especifica el pipeline en Hugging Face ni la compatibilidad con librerías de alto nivel (solo CTranslate2).

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/bge-reranker-v2-m3-CT2
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
