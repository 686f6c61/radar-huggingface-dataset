# ryusuke8318/JRAG-PathRR-pr4s30

## Resumen
JRAG-PathRR-pr4s30 es un modelo de reranking (reordenación de candidatos) especializado en japonés, desarrollado por el usuario ryusuke8318 y publicado en Hugging Face. Se utiliza como segunda etapa de puntuación en pipelines de recuperación aumentada por generación (RAG) sobre la Wikipedia en japonés, filtrando y ordenando los candidatos que devuelve un recuperador inicial.

El modelo se obtiene mediante un promedio lineal (weight merging) de dos modelos: un 70 % de `cl-nagoya/ruri-v3-reranker-310m`, un reranker modernBERT de 310 millones de parámetros ya entrenado, y un 30 % de "pr4", un modelo en el que el propio autor aplicó entrenamiento BCE sobre pares de consultas compuestas de dos pasos generadas con reglas y candidatos reales de su sistema de búsqueda. Fue creado para el proyecto de fin de curso "LLM講座2 2026", un concurso de RAG sobre Wikipedia japonesa con Qwen3.5-0.8B como generador de respuestas.

Aunque, como cualquier reordenador, no genera texto libre, su papel es crítico dentro de una arquitectura RAG: mejora la precisión de los fragmentos que llegan al LLM generador, lo que reduce alucinaciones y mejora la calidad de las respuestas en un espectro relativamente amplio de recursos (aprox. 315 millones de parámetros, 1,3 GB en pesos safetensors).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder de tipo transformer) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en float; apto para cuantización a 8 bits o 4 bits mediante librerías estándar, aunque no hay datos específicos publicados) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura corresponde a ModernBERT, un transformer encoder de última generación optimizado para secuencias largas (atención con rotación posición y otras mejoras de eficiencia). Hereda de la serie ruri-v3 de cl-nagoya, diseñada para japonés, y se emplea como reranker de clasificación cruzada (cross-encoder) sobre pares (consulta, documento).

El entrenamiento se construye en dos fases: primero, el modelo base `cl-nagoya/ruri-v3-reranker-310m` (Apache 2.0) se usa como punto de partida. Sobre él se entrena una variante intermedia ("pr4") con pérdida BCE (Binary Cross-Entropy) a partir de consultas compuestas generadas mediante reglas (union de dos preguntas mediante el título del artículo) ejecutadas contra el sistema de búsqueda del autor; los candidatos recuperados se etiquetan automáticamente como positivos o negativos. Finalmente, los pesos de ambos modelos se combinan con una media lineal: 70 % del base + 30 % del modelo pr4. Los datos de entrenamiento provienen de JSQuAD (JGLUE), JaQuAD, JEMHopQA, auto-wiki-qa y fragmentos distribuidos en el concurso, todos ellos con licencia CC BY-SA o Apache 2.0 y derivados de la Wikipedia en japonés; el autor indica que las preguntas y fragmentos de su propio conjunto de evaluación no se incluyeron en el entrenamiento.

## Capacidades
- Reordenación de candidatos (reranking) en flujos de recuperación en japonés.
- Puntuación de relevancia entre una consulta y un documento/fragmento mediante un cross-encoder.
- Soporte para consultas compuestas de dos pasos, dado el diseño específico del entrenamiento (no reglas generales, pero alineado con búsquedas complejas).
- Integración con pipelines RAG que usan un recuperador inicial y luego pasan los resultados a un LLM generador (p. ej. Qwen3.5-0.8B).
- No es un modelo generativo: no produce texto ni responde preguntas de forma directa.
- No se documenta tool calling, capacidades multimodales, visión ni audio.

## Casos de uso
- RAG sobre Wikipedia japonesa: el modelo reordena los candidatos devueltos por un buscador (BM25 o denso) y proporciona al LLM generador los fragmentos relevantes, mejorando la coherencia de las respuestas.
- Sistemas de búsqueda en bases documentales en japonés: uso del reranker como segunda etapa para mejorar la precisión de los resultados en dominios como normativa, documentación técnica o soporte interno en japonés.
- Atención al cliente en japonés con base de conocimiento: el modelo prioriza los fragmentos que mejor se alinean con la consulta, reduciendo el ruido que recibe el modelo generador y por tanto las respuestas incorrectas.
- Chats corporativos con documentos internos en japonés: como filtro de recuperación en asistentes de empresa, especialmente cuando el corpus es grande y los buscadores iniciales devuelven mucha materia irrelevante.
- Sistemas de preguntas y respuestas multironda (multi-hop): su entrenamiento con consultas compuestas permite manejar preguntas que requieren combinar información de varios artículos, un caso típico en QA sobre enciclopedias.
- Evaluación offline de sistemas RAG: el modelo puede servir como componente de referencia para medir la calidad de los pipelines de recuperación en japonés y como línea base en experimentos académicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: aproximadamente 1,3 GB en float32 (tamaño del repositorio); alrededor de 0,6 GB en fp16 y alrededor de 0,35 GB en cuantización de 4 bits (estimaciones derivadas del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con > 2 GB de VRAM es suficiente. Para producción en lote se recomienda A10, L4 o RTX 4090 por su rendimiento adicional; A100/H100 no son necesarias pero pueden usarse.
- Cabe en GPUs de consumo (RTX 3060, RTX 2060, GTX 1660 con al menos 4 GB de VRAM; incluso en CPU).
- Opciones de despliegue: vLLM (no aplica, es un encoder), llama.cpp (no aplica para el formato original), se recomienda usar librerías de transformers (AutoModel) con `sentence-transformers` o `FlagEmbedding`, o exportar a ONNX/TensorRT para servidores de inferencia.
- Latencia y throughput: no disponibles (no publicados). Dado el tamaño, la latencia por par consulta-documento debería ser del orden de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| JRAG-PathRR-pr4s30 | 315 M | no disponible | Apache 2.0 | fine-tune japonés de ModernBERT para reranking en RAG |
| cl-nagoya/ruri-v3-reranker-310m | 310 M | no disponible | Apache 2.0 | modelo base, misma arquitectura, sin el ajuste específico de dos pasos |
| BGE-reranker-v2-m3 | ~568 M | no disponible | Apache 2.0 | reranker multilingüe de BAAI, cubre japonés, modelo comparable en tarea |
| jina-reranker-v2-base-multilingual | ~278 M | no disponible | CC-BY-NC-4.0 | reranker multilingüe (no Apache 2.0, restricción no comercial) |

## Limitaciones y advertencias
- Modelo especializado exclusivamente en japonés; su rendimiento en otros idiomas no está garantizado y no ha sido evaluado.
- No es un modelo generativo: no puede usarse como chatbot ni para generar texto.
- Riesgo de sesgo derivado de los datos de entrenamiento (Wikipedia en japonés y datasets JGLUE/JaQuAD/JEMHopQA), lo que puede afectar la cobertura de dominios específicos.
- El autor advierte que el entrenamiento excluyó expresamente su propio conjunto de evaluación, pero al ser un modelo con solo 32 descargas y creado para un concurso específico, la validación por terceros es limitada y puede sobreajustarse a la distribución del corpus de Wikipedia japonesa.
- Licencia Apache 2.0: permite uso comercial con atribución; debe conservarse el aviso de licencia. Tenga en cuenta que algunos datasets fuente son CC BY-SA, lo que puede imponer obligaciones adicionales si se redistribuye el modelo en su conjunto; se recomienda revisar los términos de las fuentes citadas en la model card.
- No se dispone de datos publicados sobre longitud máxima de contexto, latencia o throughput; estos deben medirse en el despliegue real.
- Es un modelo de reordenación: no reemplaza al recuperador inicial ni al generador en un pipeline RAG.

## Enlaces
- Hugging Face: https://huggingface.co/ryusuke8318/JRAG-PathRR-pr4s30
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Licencia CC BY-SA 4.0 (fuente de datasets): https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0 (JaQuAD): https://creativecommons.org/licenses/by-sa/3.0/
