# Younicorn/ms-marco-MiniLM-L-6-v2-CT2

## Resumen

ms-marco-MiniLM-L-6-v2-CT2 es una conversión a CTranslate2 del modelo cross-encoder/ms-marco-MiniLM-L-6-v2, publicada por el usuario Younicorn. Se trata de un modelo BERT de tipo cross-encoder destinado a la tarea de reranking (text-ranking): recibe una consulta y un documento y devuelve una puntuación de relevancia. El repositorio incluye dos carpetas de pesos preconvertidos en formato CTranslate2, con precisión float16 e int8_float16, de modo que el tipo de cómputo se selecciona en tiempo de carga.

El modelo base, ms-marco-MiniLM-L-6-v2, es un cross-encoder MiniLM de 6 capas afinado sobre el conjunto MS MARCO para reranking en inglés. La conversión a CTranslate2 reduce el tamaño del repositorio a 0,1 GB y permite desplegar el modelo con el runtime de CTranslate2, que ofrece inferencia optimizada en CPU y GPU con cuantización int8.

Su relevancia práctica radica en que permite ejecutar un reranker en inglés de calidad casi idéntica a la versión float16 original (ndcg10 de 95,69 % en reranking squad-en en ambas precisiones) con la mitad del tamaño de descarga en la variante int8, lo que facilita su integración en pipelines de búsqueda y recuperación aumentada (RAG) en entornos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (MiniLM-L6, cross-encoder) |
| Parametros totales | no disponible (el modelo base MiniLM-L6 tiene aproximadamente 22,7 M) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16 (Intel CPU) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas float16/ e int8_float16/) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en BERT de 6 capas (MiniLM-L6), derivado de cross-encoder/ms-marco-MiniLM-L-6-v2. Un cross-encoder procesa conjuntamente la consulta y el documento como una única secuencia y produce una puntuación de relevancia, a diferencia de los bi-encoders que codifican ambos por separado. El modelo base fue afinado sobre el corpus MS MARCO para la tarea de ranking de pasajes en inglés.

La conversión a CTranslate2 no modifica los pesos en términos de calidad: según la model card, ambas precisiones (float16 e int8_float16) obtienen un ndcg10 de 95,69 % en el benchmark de reranking squad-en. El repositorio almacena dos carpetas de modelos; el tipo de cómputo se elige al cargar el modelo. La carpeta float16/ admite los tipos float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este último para CPU Intel); la carpeta int8_float16/ ocupa la mitad y admite los tipos int8.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en el modelo base dentro de la información proporcionada.

## Capacidades

- Reranking de pasajes: puntúa la relevancia de un documento respecto a una consulta en inglés.
- Clasificación de texto: el pipeline declarado es text-ranking y los tags incluyen text-classification.
- Inferencia optimizada con CTranslate2 en CPU y GPU, con soporte de cuantización int8.
- Soporte multilingüe: limitado al inglés (en).
- No dispone de tool calling, function calling, capacidades de agente ni modo de razonamiento extendido.
- No dispone de capacidades de visión ni audio.

## Casos de uso

- Reranking en pipelines de búsqueda y RAG: tras una primera fase de recuperación con un bi-encoder (por ejemplo, FAISS o BM25), el cross-encoder reordena los candidatos según su relevancia real respecto a la consulta, mejorando la precisión del contexto entregado al modelo generador.
- Búsqueda documental en inglés: puntuación de pares consulta-documento para ordenar resultados en un motor de búsqueda interno o corpus técnico en inglés.
- Filtrado de candidatos en sistemas de preguntas y respuestas: selección de los pasajes más relevantes de MS MARCO o colecciones similares antes de la fase de generación.
- Evaluación de relevancia en pipelines de anotación: uso del score del modelo como señal automática para priorizar revisiones humanas en tareas de etiquetado.
- Despliegue en entornos con recursos limitados: la variante int8_float16 (25 MB) permite ejecutar el reranker en CPU o en GPU de consumo con un consumo de memoria de proceso de 281 MB en carga ligera.
- Integración en servicios de moderación o clasificación binaria de pares texto-consulta: el modelo puede adaptarse como clasificador de relevancia en flujos de atención al cliente en inglés.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Carpeta | Tamano | Ejecucion | Calidad (reranking squad-en, ndcg10, %) | Velocidad | Memoria |
|---|---|---|---|---|---|
| float16/ | 47 MB | CUDA, CPU | 95,69 | 32,8 queries/s (GPU) | 281 MB |
| int8_float16/ | 25 MB | CUDA, CPU | 95,69 | 28,4 queries/s (GPU) | 281 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 281 MB de memoria de proceso en carga ligera según la model card (una batch mayor incrementa el consumo).
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la GPU de referencia en las mediciones; cualquier GPU CUDA con al menos 1 GB de VRAM libre es suficiente para la carga ligera.
- Cabe en GPU de consumo: sí, el modelo es muy pequeño (25-47 MB de pesos) y funciona en cualquier GPU consumer con CUDA.
- Opciones de despliegue: CTranslate2 (runtime nativo del formato), con soporte de CPU y CUDA. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: 32,8 queries/s en GPU con float16 y 28,4 queries/s en GPU con int8_float16, medidos en RTX 4070 Ti.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (squad-en ndcg10) | Licencia | Formato |
|---|---|---|---|---|---|
| ms-marco-MiniLM-L-6-v2-CT2 (este) | MiniLM-L6 (~22,7 M) | no disponible | 95,69 % | Apache 2.0 | CTranslate2 |
| cross-encoder/ms-marco-MiniLM-L-6-v2 | MiniLM-L6 (~22,7 M) | no disponible | no disponible en la informacion | Apache 2.0 | PyTorch/safetensors |
| cross-encoder/ms-marco-MiniLM-L-12-v2 | MiniLM-L12 (~33 M) | no disponible | no disponible en la informacion | Apache 2.0 | PyTorch/safetensors |

La comparativa se limita al modelo base del que deriva esta conversión y a la variante de 12 capas de la misma familia; no se dispone de datos de rendimiento de las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo está entrenado y evaluado únicamente en inglés; su uso en castellano u otros idiomas no está soportado.
- Sesgos: no se dispone de información sobre sesgos conocidos en la información proporcionada; al derivar de MS MARCO, puede heredar los sesgos del corpus.
- Alucinación: al ser un modelo de ranking y no generativo, no produce texto; el riesgo se limita a puntuaciones de relevancia erróneas.
- Licencia: Apache 2.0, permite uso comercial con atribución y sin restricciones copyleft.
- Caveat de producción: el modelo requiere el runtime CTranslate2 para cargar los pesos; no es directamente compatible con frameworks como transformers sin conversión previa.
- La memoria indicada (281 MB) corresponde a carga ligera; batches mayores incrementan el consumo.
- No se especifica la longitud máxima de secuencia de entrada en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/ms-marco-MiniLM-L-6-v2-CT2
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
