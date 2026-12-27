# what-the-sid/tallymem

## Resumen

Tallymem es un modelo de embeddings de texto de 23 millones de parámetros y 768 dimensiones, entrenado específicamente para recuperar hechos almacenados o mensajes previos que responden a una pregunta formulada en lenguaje natural. Lo desarrolla el usuario what-the-sid y actúa como el motor de recuperación de la librería Tallymem, una memoria embebida pensada para aplicaciones y agentes de IA. Está afinado a partir de MongoDB/mdbr-leaf-ir y se distribuye en formato ONNX para ejecutarse en CPU sin necesidad de PyTorch ni GPU.

Su relevancia práctica reside en el tamaño reducido (92 MB en precisión completa, 23 MB en cuantización INT8) y en que resuelve una tarea acotada: buscar en memoria conversacional y hechos cortos. El contexto de entrada máximo se fija en 128 tokens, suficiente para preguntas y turnos breves, y los vectores resultantes se normalizan a longitud unitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (derivado de MongoDB/mdbr-leaf-ir; modelo de embedding ONNX con proyección lineal final y pooling de media) |
| Parametros totales | 23 millones |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 128 tokens |
| Tipos de cuantizacion | FP32 (model.onnx, 92 MB) e INT8 (model_int8.onnx, 23 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model.onnx y model_int8.onnx, junto con tokenizer.json y tallymem_model.json) |

## Arquitectura y entrenamiento

Tallymem se presenta como un modelo de embeddings textuales con salida de 768 dimensiones. El archivo ONNX recibe `input_ids` y `attention_mask`, calcula la media de los vectores de token, la pasa por la capa lineal final del modelo y normaliza el resultado a longitud unitaria. Se recomienda no superar los 128 tokens de entrada. La arquitectura interna concreta del transformer subyacente no se detalla en la información disponible; se especifica únicamente que se parte de MongoDB/mdbr-leaf-ir.

El afinado se realizó durante 8.000 pasos con pérdida contrastiva (negativos en lote más un negativo duro por ejemplo), tamaño de lote 256 y tasa de aprendizaje 2e-5, en una sola GPU. El conjunto de entrenamiento se dividió al 50%: pares de pregunta y hecho construidos a partir de conjuntos de datos públicos, y preguntas sobre conversaciones multisesión sintéticas generadas por modelos de lenguaje. LongMemEval y LoCoMo se reservaron exclusivamente para evaluación, y cada tipo de hecho del conjunto de test de EntityQuestions quedó fuera del entrenamiento.

## Capacidades

- Recuperación de hechos y mensajes previos en conversaciones mediante similitud semántica de embeddings.
- Generación de vectores de 768 dimensiones normalizados a partir de textos de hasta 128 tokens.
- Ejecución en CPU con ONNX Runtime, sin dependencias de PyTorch ni aceleración GPU.
- Integración con la capa de conteo de Tallymem, que adapta el ranking a los datos almacenados sin reentrenamiento.
- Capacidad de rechazo: el conjunto Tallymem detecta preguntas sobre hechos nunca almacenados (99,6% de rechazo en el test de hechos cortos).
- Soporte exclusivo en inglés.

## Casos de uso

- Memoria conversacional para agentes: Tallymem permite almacenar hechos en formato pregunta-respuesta y recuperar el turno relevante en diálogos de cerca de 490 turnos, como confirman los resultados de LongMemEval (96,6% de evidencia en el top 10).
- Asistentes personales con hechos persistentes: almacenar afirmaciones breves como "Maya es vegana" y responder a preguntas derivadas mediante búsqueda por similitud con vectores INT8, manteniendo la latencia propia de un modelo de 23 MB en CPU.
- Recuperación de contexto en aplicaciones de bajo consumo: ejecución en equipos sin GPU y sin PyTorch, reduciendo el coste de memoria en 92 MB (FP32) o 23 MB (INT8).
- Deduplicación y filtrado de candidatos en pipelines de memoria: el modelo actúa como primera etapa de recuperación y la capa de conteo de Tallymem refina el ranking, tal como demuestra la mejora en LoCoMo (de 64,5% solo con el modelo a 76,3% con Tallymem).
- Rechazo de preguntas sobre información no almacenada: útil para evitar respuestas inventadas en asistentes sobre dominios cerrados (99,6% de rechazo en el conjunto de hechos cortos).
- Indexación de hechos cortos a gran escala: resultados de 98,8% de acierto al seleccionar el hecho correcto en almacenes de aproximadamente 600 entradas de EntityQuestions.
- Experimentación en investigación de memoria de agentes: el modelo y su librería ofrecen un punto de partida reproducible y entrenado con datos sintéticos para probar estrategias de recuperación sin coste de GPU.

## Benchmarks y rendimiento

Resultados medidos por el autor en CPU sobre LongMemEval (small, 470 preguntas con respuesta, aproximadamente 490 turnos cada una); se muestra el porcentaje de preguntas cuyo turno de evidencia aparece en el top 5 y top 10:

| Modelo | Top 5 | Top 10 |
|---|---|---|
| BM25 | 79,6 | 86,2 |
| MongoDB/mdbr-leaf-ir | 72,8 | 86,2 |
| Qwen3-Embedding-0.6B | 91,5 | 96,0 |
| Qwen3-Embedding-4B | 89,1 | 95,7 |
| Tallymem (solo este modelo) | 88,7 | 96,6 |
| Tallymem con este modelo | 92,8 | 96,6 |
| Tallymem con model_int8.onnx (lista de palabras anterior) | 90,6 | 96,4 |

Resultados en LoCoMo (1.531 preguntas con evidencia; porcentaje con toda la evidencia en el top 30):

| Modelo | Evidencia completa en top 30 |
|---|---|
| MongoDB/mdbr-leaf-ir | 70,6 |
| Qwen3-Embedding-0.6B | 71,8 |
| Qwen3-Embedding-4B | 68,8 |
| Tallymem (solo este modelo) | 64,5 |
| Tallymem con este modelo | 76,3 |

Resultados en hechos cortos (12.126 hechos de EntityQuestions en almacenes de unos 600 elementos): 98,8% de acierto al seleccionar el hecho correcto y 99,6% de rechazo en preguntas sobre hechos no almacenados.

## Requisitos de hardware

- VRAM estimada: 0 GB; el modelo está diseñado para ejecutarse en CPU con ONNX Runtime.
- Tamaño en memoria: 92 MB en FP32 (model.onnx) y 23 MB en INT8 (model_int8.onnx), más 0,7 MB de tokenizer.
- GPU recomendadas: no aplica; no requiere GPU.
- Cabe en cualquier equipo con CPU moderna y al menos 100 MB de RAM libre.
- Opciones de despliegue: ONNX Runtime (librería Tallymem); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la documentación disponible.
- Latencia y throughput: el autor indica que la versión INT8 es aproximadamente el doble de rápida por pregunta que la FP32, sin cifras absolutas publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LongMemEval Top 10 | LoCoMo (evidencia en top 30) | Licencia | Formato |
|---|---|---|---|---|---|---|
| Tallymem (este modelo) | 23 M | 128 tokens | 96,6% | 64,5% | Apache 2.0 | ONNX |
| MongoDB/mdbr-leaf-ir | No disponible | No disponible | 86,2% | 70,6% | No disponible | No disponible |
| Qwen3-Embedding-0.6B | 0,6 B | No disponible | 96,0% | 71,8% | No disponible | No disponible |
| Qwen3-Embedding-4B | 4 B | No disponible | 95,7% | 68,8% | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta inglés; no cubre otros idiomas.
- La ventana de 128 tokens limita el uso a hechos y turnos cortos; no está pensado para documentos largos ni código.
- En LoCoMo el modelo por sí solo queda por detrás de modelos más grandes y de su propio punto de partida (64,5% frente a 70,6%), porque los nombres de hablante al inicio de cada turno lo confunden; la mejora hasta 76,3% depende de que Tallymem elimine esos nombres antes de consultar al modelo.
- Las preguntas reformuladas de forma poco literal suelen situar el hecho correcto en primer lugar, pero con una puntuación baja.
- Los resultados proceden de dos benchmarks de conversación y un conjunto de hechos cortos, y no han sido reproducidos por terceros; la cifra de 92,8 en LongMemEval corresponde a una única ejecución.
- La fila INT8 se midió con una lista de palabras distinta a la actual; debe compararse con los 91,3/96,6 obtenidos por el modelo completo con esa misma lista.
- No se ha probado en catálogos de productos, documentos extensos ni código.
- Licencia Apache 2.0: permite uso comercial con las condiciones estándar de la licencia; no se han indicado restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/what-the-sid/tallymem
- Modelo base: https://huggingface.co/MongoDB/mdbr-leaf-ir
- Repositorio de Tallymem: https://github.com/what-the-sid/tallymem
