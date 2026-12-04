# Yuanbao-Search/Yuanbao-Reranker-8B

## Resumen

Yuanbao-Reranker-8B es un modelo de reranking (reordenación de resultados de búsqueda) desarrollado por Yuanbao-Search, construido sobre el backbone Qwen3-8B. Dado un par consulta-documento junto con una instrucción de tarea, el modelo emite una puntuación de relevancia fina en el rango [0, 1], calculada como la probabilidad normalizada sobre los tokens de decisión "yes" y "no". Forma parte de una familia de tres tamaños (0.6B, 4B y 8B) orientada a pipelines de recuperación aumentada por generación (RAG) y motores de búsqueda.

El modelo cubre escenarios de recuperación en chino, inglés multilingüe, documentos largos de hasta 8.192 tokens y recuperación de código. Su entrenamiento combina síntesis de datos anclada en documentos con destilación de preferencias, lo que le permite alcanzar un promedio de 74,21 en cinco paneles de evaluación (CMTEB-R, MMTEB-R, BEIR, MLDR y MTEB-Code), superando en 1,53 puntos a Qwen3-Reranker-8B.

Es relevante porque ofrece una alternativa de pesos abiertos (licencia Apache 2.0) para la etapa de reranking en arquitecturas de dos fases recuperación-reordenación, con soporte de despliegue en vLLM y sentence-transformers, y sin sobrecoste de inferencia derivado de su método de fusión de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), fine-tune para ranking |
| Parametros totales | 8.188.548.096 (8B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; cuantizaciones de la comunidad no confirmadas) |
| Idiomas soportados | chino (zh), ingles (en), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-8B, un transformer decoder-only de 36 capas, y se especializa como cross-encoder para ranking: recibe una instrucción de tarea, una consulta y un documento candidato, y produce una probabilidad de relevancia normalizada sobre los tokens "yes" y "no". La entrada se estructura con etiquetas de rol tipo chat (instrucción, consulta, documento) y una secuencia de etiquetas think vacías antes de la respuesta, lo que estabiliza el formato de decisión.

El entrenamiento se apoya en 2,75 millones de grupos de ranking con proporción 1:3 (un positivo y tres negativos), construidos mediante síntesis guiada por tipo de consulta y síntesis "answer-first". Sobre esos datos se aplica un embudo de curación en tres etapas: verificación por modelo profesor, deduplicación semántica y asignación de cuotas por fuente y longitud. La minería de negativos se estratifica por dificultad (niveles Hard, Medium y Moderate) tras filtrado del profesor con umbral Δ > 1. La optimización combina entropía cruzada puntual sobre "yes"/"no" con un objetivo hinge pairwise unilateral acotado (minimum-gap preference distillation), seguido de una fusión de modelos layerwise mediante Adaptive LERP que no añade coste en inferencia.

## Capacidades

- Puntuación de relevancia consulta-documento en [0, 1] para reordenar resultados de recuperación.
- Recuperación de texto en chino, inglés y escenarios multilingües.
- Recuperación de código (code retrieval) con instrucciones específicas de tarea.
- Manejo de documentos largos de hasta 8.192 tokens.
- Soporte de instrucciones de tarea configurables (web_search, code_search y otras instrucciones recomendadas).
- Integración como CrossEncoder en sentence-transformers (métodos predict y rank).
- Uso directo con Hugging Face Transformers y con vLLM sin wrapper externo.
- Paquete propio yuanbao-reranker para integración en pipelines.
- No dispone de modo de razonamiento extendido, visión ni audio: es un modelo de ranking, no de generación abierta.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial densa o híbrida, el modelo reordena los candidatos y mejora la precisión del contexto entregado al generador, aprovechando su ventana de 8.192 tokens para pasajes largos.
- Búsqueda web empresarial: integrado como segunda etapa sobre los resultados de un motor léxico o vectorial, con la instrucción web_search por defecto para priorizar pasajes que responden a la consulta.
- Búsqueda de código en repositorios: con la instrucción code_search, ordena fragmentos de código según su utilidad para una consulta técnica, útil en asistentes de desarrollo y documentación interna.
- Atención al cliente con base de conocimiento: selecciona los artículos más relevantes de la base documental antes de que un LLM componga la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Sistemas de búsqueda multilingües: permite consultas en un idioma y documentos en otro dentro de colecciones mixtas chino-inglés, con puntuaciones calibradas entre pares.
- Evaluación y filtrado de datasets: puntúa pares consulta-documento para construir conjuntos de entrenamiento o validar la calidad de corpus de recuperación.
- Motores de búsqueda legal o académica: reordena pasajes extensos de sentencias o artículos científicos gracias al soporte de documentos de hasta 8.192 tokens.

## Benchmarks y rendimiento

| Panel | Yuanbao-Reranker-8B | Qwen3-Reranker-8B |
|---|---|---|
| Cinco paneles (media) | 74,21 | 72,68 |
| CMTEB-R | mejor de la comparativa (sin cifra publicada) | no disponible |
| MMTEB-R | mejor de la comparativa (sin cifra publicada) | no disponible |
| BEIR | mejor de la comparativa (sin cifra publicada) | no disponible |
| MLDR | mejor de la comparativa (sin cifra publicada) | no disponible |
| MTEB-Code | mejor de la comparativa (sin cifra publicada) | no disponible |

Comparativa interna de la familia (media de cinco paneles): 0.6B con 70,96; 4B con 73,63; 8B con 74,21. No se han publicado en la información disponible las cifras desagregadas por panel ni resultados de MMLU, HumanEval o GSM8K, que no aplican a la tarea de ranking.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: en torno a 16-17 GB solo para pesos, más overhead de activaciones y KV cache según longitud de secuencia; se recomienda 24 GB o más para lotes pequeños con contexto largo.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) viable en BF16 con lotes reducidos.
- Cuantización a 8 bits o 4 bits permitiría ajustar en GPUs consumer de 16 GB (RTX 4080, 4070 Ti Super) y 12 GB (RTX 3060/4070) respectivamente, aunque no hay cuantizaciones oficiales publicadas.
- Opciones de despliegue: vLLM (soportado de forma nativa), Hugging Face Transformers, sentence-transformers (CrossEncoder) y el paquete yuanbao-reranker.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un cross-encoder, el coste escala linealmente con el número de pares consulta-documento a puntuar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media cinco paneles | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yuanbao-Reranker-8B | 8B | 8.192 | 74,21 | Apache 2.0 | Hugging Face |
| Yuanbao-Reranker-4B | 4B | 8.192 | 73,63 | Apache 2.0 | Hugging Face |
| Yuanbao-Reranker-0.6B | 0,6B | 8.192 | 70,96 | Apache 2.0 | Hugging Face |
| Qwen3-Reranker-8B | 8B | no disponible | 72,68 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Es un modelo de ranking, no de generación abierta: no debe emplearse para producir respuestas ni texto libre.
- El rendimiento fuera de los dominios evaluados (chino, inglés, multilingüe, código) no está documentado; el soporte de otros idiomas es incierto.
- La puntuación se normaliza sobre los tokens "yes"/"no", por lo que la calibración entre consultas distintas puede variar; conviene validar umbrales en el dominio propio.
- Riesgo de sesgo heredado de Qwen3-8B y de los datos de síntesis; no se documentan evaluaciones de sesgo o toxicidad.
- El contexto máximo es de 8.192 tokens; documentos más largos deben truncarse o dividirse, lo que puede perder información relevante.
- No hay cuantizaciones oficiales publicadas; el uso en GPUs de menos de 16 GB requiere cuantización de la comunidad no validada por el autor.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Qwen3-8B para uso comercial en producción.
- El repositorio tiene pocas descargas (350) y un solo like en el momento de la consulta, lo que limita la evidencia de uso en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-8B
- Repositorio GitHub (código y evaluación): https://github.com/Yuanbao-Search/Yuanbao-Reranker
- Colección de la familia en Hugging Face: https://huggingface.co/collections/Yuanbao-Search/yuanbao-reranker-6aeda9e8d327ee5c9b20c9d6
- Modelo 0.6B: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-0.6B
- Modelo 4B: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
