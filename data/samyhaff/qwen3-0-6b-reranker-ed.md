# samyhaff/qwen3-0.6b-reranker-ed

## Resumen

qwen3-0.6b-reranker-ed es un modelo de reranking pointwise especializado en desambiguación de entidades (entity disambiguation, ED), desarrollado por Samy Haffoudhi en el marco de un trabajo académico publicado en Findings de EACL 2027. Parte de Qwen3-Reranker-0.6B, en su conversión a clasificación de secuencias, y se ha afinado con LoRA (fusionado posteriormente) sobre el conjunto de datos ZELDA para puntuar pares (mención en contexto, entidad candidata).

El modelo resuelve un problema concreto dentro de pipelines de entity linking: dada una mención marcada con corchetes en un texto y una lista de entidades candidatas con sus descripciones, asigna una puntuación a cada par y permite seleccionar la entidad correcta o construir una lista corta para un modelo de selección posterior. Con 595.777.536 parámetros, es lo bastante pequeño para desplegarse en hardware modesto y para integrarse en flujos de recuperación con latencia baja.

Su relevancia actual reside en que evalúa explícitamente si el razonamiento ayuda en ED con modelos pequeños, tanto en dominio (ZELDA) como bajo cambio de distribución (ZESHEL en zero-shot). Los resultados reportados por el autor son 78,7 de accuracy en ZELDA y 66,0 de accuracy normalizada en ZESHEL, lo que lo sitúa como una pieza práctica para pipelines de linking y como referencia para estudiar la transferibilidad de rerankers pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con cabeza de clasificación de secuencias para scoring de pares |
| Parametros totales | 595.777.536 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con text-embeddings-inference y vLLM) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-Reranker-0.6B, un transformer decoder-only de la familia Qwen3 adaptado a reranking mediante una cabeza de clasificación de secuencias (la conversión seq-cls de tomaarsen). Sobre esa base se aplicó un ajuste fino con LoRA que posteriormente se fusionó en los pesos, dando lugar a un reranker pointwise: cada par (mención en contexto, candidato con descripción) se puntúa de forma independiente, y las puntuaciones se comparan para elegir la entidad o construir una lista corta.

El entrenamiento se realizó sobre ZELDA, un conjunto de datos de desambiguación de entidades. La evaluación del autor incluye ZELDA en dominio y ZESHEL en un régimen descrito como zero-shot verdadero, con accuracy normalizada. El prompt de inferencia sigue el formato de Qwen3-Reranker con etiquetas de sistema y usuario, una instrucción específica de ED y etiquetas think vacías en la respuesta del asistente, de modo que el modelo emite una puntuación de relevancia en lugar de texto libre.

## Capacidades

- Puntuación pointwise de pares (texto con mención marcada entre corchetes, entidad candidata con descripción).
- Desambiguación de entidades: selección de la entidad correcta entre candidatos o generación de una lista corta (top 10) para un modelo de selección posterior.
- Integración en pipelines de entity linking como etapa de reranking tras la recuperación de candidatos.
- Soporte de scoring por lotes mediante vLLM con runner de pooling y mediante text-embeddings-inference.
- Evaluación en dominio (ZELDA) y bajo cambio de distribución (ZESHEL zero-shot).
- No se documentan capacidades de generación libre, tool calling, agentes, visión ni audio; el modelo está especializado en clasificación/scoring.

## Casos de uso

- Entity linking en pipelines de extracción de información: tras recuperar candidatos de una base de conocimiento, el modelo puntúa cada par mención-candidato y selecciona el más probable, reduciendo errores de linking en textos periodísticos o científicos.
- Construcción de listas cortas para un modelo de selección: se conservan las 10 mejores entidades según la puntuación y se pasan a un selector más costoso, equilibrando precisión y coste computacional.
- Desambiguación en dominios con cambio de distribución: su rendimiento en ZESHEL zero-shot lo hace adecuado para dominios no vistos durante el entrenamiento, como textos técnicos o de nicho.
- Enriquecimiento de bases de conocimiento: procesamiento por lotes de menciones en corpus grandes para asignar entidades y poblar grafos de conocimiento con enlaces verificados.
- Búsqueda semántica con entidades: integración como etapa de reranking en sistemas de recuperación que necesitan resolver menciones ambiguas antes de responder.
- Evaluación y experimentación académica: reproducción de los experimentos del paper sobre el papel del razonamiento en ED con modelos pequeños, usando el pipeline publicado en el repositorio del autor.
- Filtrado de candidatos en asistentes documentales: cuando una consulta menciona una entidad ambigua (por ejemplo, un topónimo o un nombre propio), el modelo ayuda a fijar la interpretación correcta antes de generar la respuesta.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ZELDA | Accuracy | 78,7 |
| ZESHEL (zero-shot verdadero) | Accuracy normalizada | 66,0 |

No se han publicado en la informacion disponible resultados adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, aproximadamente 1,2 GB de pesos mas overhead de activaciones y KV cache; en cuantizaciones de 8 bits o 4 bits, por debajo de 1 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para fp16 con lotes moderados; A100, H100 o L40S para throughput alto por lotes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, especialmente con cuantizacion.
- Opciones de despliegue: vLLM con runner de pooling (ejemplo oficial de la model card), text-embeddings-inference, y transformers con la cabeza de clasificación de secuencias.
- Latencia y throughput: no disponibles en la informacion proporcionada; el tamano reducido del modelo sugiere latencias bajas por par, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samyhaff/qwen3-0.6b-reranker-ed | 595.777.536 | No disponible | Reranking pointwise para ED | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-0.6B | No disponible en la informacion | No disponible | Reranking general | No disponible en la informacion | Hugging Face |
| tomaarsen/Qwen3-Reranker-0.6B-seq-cls | No disponible en la informacion | No disponible | Reranking en formato seq-cls | No disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento de los modelos base en las mismas condiciones de evaluacion (ZELDA, ZESHEL), por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en desambiguacion de entidades y reranking; no es un modelo generativo de proposito general.
- El rendimiento cae bajo cambio de distribucion: 66,0 de accuracy normalizada en ZESHEL zero-shot frente a 78,7 en ZELDA en dominio.
- Riesgo de errores en menciones ambiguas o candidatos con descripciones escasas; la calidad depende de la cobertura y precision de las descripciones de las entidades candidatas.
- No se documentan sesgos especificos ni cobertura linguistica; los idiomas soportados no estan disponibles, por lo que conviene validar el comportamiento en el idioma objetivo antes de produccion.
- Licencia Apache 2.0, que permite uso comercial con las obligaciones habituales de atribucion y aviso de licencia.
- El modelo se evalua con un formato de prompt concreto (etiquetas de sistema, instruccion y etiquetas think vacias); desviarse de ese formato puede degradar las puntuaciones.
- No se han publicado cifras de latencia ni de throughput, por lo que el dimensionamiento en produccion requiere medicion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samyhaff/qwen3-0.6b-reranker-ed
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Conversion seq-cls: https://huggingface.co/tomaarsen/Qwen3-Reranker-0.6B-seq-cls
- Paper (arXiv): https://arxiv.org/abs/2611.30334
- Repositorio del pipeline y evaluacion: https://github.com/samyhaff/ed-study
- Coleccion de modelos del estudio: https://huggingface.co/collections/samyhaff/ed-study
