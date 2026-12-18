# Younicorn/bge-reranker-v2-m3-CT2

## Resumen

Younicorn/bge-reranker-v2-m3-CT2 es una conversión a CTranslate2 del modelo de reranking BAAI/bge-reranker-v2-m3, un cross-encoder basado en arquitectura XLM-RoBERTa orientado a la reordenación de resultados en pipelines de recuperación de información (RAG, búsqueda semántica y sistemas de preguntas y respuestas). El modelo original puntúa pares consulta-documento para asignar una relevancia numérica, y esta conversión añade cuantización int8 y formatos optimizados para inferencia con CTranslate2 en CPU y GPU.

El repositorio almacena dos variantes de precisión: una en float16 (1.163 MB) y otra en int8_float16 (606 MB), permitiendo elegir el tipo de cómputo en el momento de la carga. Es relevante porque ofrece una alternativa ligera y desplegable en hardware modesto (medido en una RTX 4070 Ti de 12 GB) con pérdida de calidad mínima respecto al original: NDCG@10 de 99,82 % en bitext-fr-en y 97,96 % en squad-en para la versión int8, frente a 100,00 % y 97,50 % en float16.

La licencia Apache 2.0 y el soporte multilingüe lo hacen adecuado para entornos de producción que necesiten reranking de bajo coste computacional sin depender de GPUs de gran tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder, text-classification) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | float16, int8_float16 (carga configurable: float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32, int16) |
| Idiomas soportados | multilingue (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (carpetas `float16/` e `int8_float16/`) |

## Arquitectura y entrenamiento

El modelo base BAAI/bge-reranker-v2-m3 es un cross-encoder construido sobre XLM-RoBERTa que recibe un par (consulta, documento) y produce una puntuación de relevancia mediante clasificación de texto. Esta conversión no modifica la arquitectura: únicamente transforma los pesos al formato de CTranslate2 y aplica cuantización int8 en la variante `int8_float16/`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo original empleó RLHF o DPO. La model card de esta conversión tampoco detalla el proceso de cuantización más allá de indicar que cada carpeta se carga con su propio tipo de cómputo y que `int8_float16/` ocupa la mitad del espacio y se carga con los tipos int8. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Reranking de pares consulta-documento mediante puntuación de relevancia (pipeline `text-classification`).
- Reordenación de resultados de búsqueda semántica y de pipelines RAG.
- Soporte multilingüe declarado en la model card (etiqueta `multilingual`).
- Inferencia en CPU y GPU mediante CTranslate2 con CUDA.
- Carga configurable del tipo de cómputo en tiempo de ejecución (float16, bfloat16, int8 y variantes).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.

## Casos de uso

- Reranking en pipelines RAG: el modelo puntúa los documentos recuperados por un retriever vectorial y reordena los candidatos antes de pasarlos al LLM generador, mejorando la precisión de las respuestas con un coste de inferencia bajo (13,2 queries/s en GPU según la model card).
- Búsqueda empresarial multilingüe: al estar basado en XLM-RoBERTa y etiquetado como multilingüe, puede reordenar resultados en corpus con varios idiomas, aunque la lista concreta de idiomas no está disponible.
- Sistemas de preguntas y respuestas sobre documentos: la variante int8 obtiene NDCG@10 de 97,96 % en squad-en, lo que la hace adecuada para seleccionar el pasaje más relevante antes de la generación.
- Despliegue en servidores sin GPU: CTranslate2 permite ejecutar la variante float16 o int8 en CPU, con lo que se puede integrar el reranker en entornos de producción con recursos limitados.
- Servicios de atención al cliente con base de conocimiento: el reranker filtra y ordena los artículos candidatos recuperados antes de componer la respuesta, reduciendo el ruido en el contexto enviado al modelo generativo.
- Evaluación y filtrado de resultados en motores de búsqueda internos: la puntuación de relevancia permite descartar documentos por debajo de un umbral y priorizar los más pertinentes en la interfaz.
- Procesamiento por lotes en pipelines de análisis documental: la carga en float16 o int8 con CTranslate2 facilita el reordenamiento masivo de pares consulta-documento en tareas offline.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con CTranslate2 y CUDA:

| Variante | Tamano | NDCG@10 bitext-fr-en | NDCG@10 squad-en | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|
| `float16/` | 1.163 MB | 100,00 % | 97,50 % | 10,3 queries/s | 1.465 MB |
| `int8_float16/` | 606 MB | 99,82 % | 97,96 % | 13,2 queries/s | 889 MB |

La model card indica que la memoria medida corresponde a una carga ligera y que un batch mayor consume más memoria. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 1.465 MB para `float16/` y 889 MB para `int8_float16/` en carga ligera (medido en RTX 4070 Ti de 12 GB); batches mayores incrementan el consumo.
- GPU recomendadas: cualquier GPU con CUDA; el autor midió en una RTX 4070 Ti de 12 GB. No se especifican modelos como A100 o H100.
- Cabe en GPU de consumo: sí, con amplio margen, dado el bajo consumo de memoria (menos de 1,5 GB en carga ligera).
- Opciones de despliegue: CTranslate2 con backend CUDA o CPU; el formato de pesos es específico de CTranslate2, no GGUF ni safetensors estándar.
- Latencia y throughput: 10,3 queries/s en float16 y 13,2 queries/s en int8_float16 sobre RTX 4070 Ti con CUDA.
- Tipos de cómputo admitidos en carga: `float16/` acepta float16, bfloat16, int8_float16, int8_bfloat16, int8_float32, int8, float32 e int16 (este último para CPU Intel); `int8_float16/` acepta los tipos int8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | NDCG@10 (squad-en) | Licencia | Formato |
|---|---|---|---|---|---|
| Younicorn/bge-reranker-v2-m3-CT2 (int8) | no disponible | no disponible | 97,96 % | Apache 2.0 | CTranslate2 int8 |
| Younicorn/bge-reranker-v2-m3-CT2 (float16) | no disponible | no disponible | 97,50 % | Apache 2.0 | CTranslate2 float16 |
| BAAI/bge-reranker-v2-m3 (original) | no disponible | no disponible | no disponible | Apache 2.0 | safetensors (no confirmado) |

No se dispone de datos de parámetros, contexto ni benchmarks de modelos alternativos en la información proporcionada, por lo que la comparativa con otras familias de rerankers queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al derivar de XLM-RoBERTa, hereda los sesgos del corpus de entrenamiento del modelo base, no detallado.
- Riesgo de alucinación: el modelo es un clasificador de relevancia, no un generador; el riesgo se limita a puntuaciones erróneas sobre pares consulta-documento.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está indicada y la lista concreta de idiomas soportados no está disponible, solo la etiqueta `multilingual`.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y avisos de licencia; no se indican restricciones adicionales.
- Caveats para producción: el formato CTranslate2 no es directamente compatible con frameworks como Transformers sin conversión; la memoria medida corresponde a carga ligera y aumenta con el tamaño de batch; el repositorio tiene 64 descargas y 0 likes, por lo que no cuenta con validación comunitaria extensa.
- La model card no documenta el procedimiento de cuantización ni la calibración empleada, lo que limita la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/bge-reranker-v2-m3-CT2
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
