# vitalyff/Qwen3-Reranker-4B-GGUF

## Resumen

Qwen3-Reranker-4B-GGUF es la conversión a formato GGUF del modelo Qwen3-Reranker-4B, un reranker (modelo de reordenación de pasajes) desarrollado originalmente por el equipo Qwen de Alibaba. La conversión la firma el usuario vitalyff y está pensada para su uso con llama.cpp en modo reranking, de modo que puede servirse a través del endpoint `/v1/rerank` de `llama-server`. El modelo resuelve el problema de ordenar una lista de pasajes candidatos por relevancia respecto a una consulta, una pieza clave en pipelines de recuperación aumentada (RAG).

El modelo base tiene 4.021.789.696 parámetros (aproximadamente 4B) y deriva de la familia Qwen3, por lo que hereda su arquitectura transformer densa. La conversión no altera los pesos: solo transforma el formato a GGUF f16 mediante `convert_hf_to_gguf.py` del repositorio llama.cpp (commit `b1b770d90`). El conversor detecta que el modelo es un reranker y conserva las filas "yes"/"no" de la capa de salida como cabeza clasificadora (`cls.output.weight`, de dimensiones 2560 × 2).

La relevancia de esta ficha es práctica: permite desplegar un reranker de 4B en infraestructura basada en llama.cpp, con licencia Apache 2.0, sin necesidad de frameworks de inferencia específicos de transformers. El repositorio ocupa 8,0 GB y acumula 430 descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3), con cabeza clasificadora de 2 clases (yes/no) |
| Parametros totales | 4.021.789.696 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | f16 (unica variante publicada en este repo) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (f16) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Reranker-4B es un transformer denso de la familia Qwen3 reutilizado como clasificador de relevancia. En lugar de generar texto libre, el modelo evalúa un par consulta-pasaje y produce una puntuación de relevancia. La conversión a GGUF conserva la cabeza clasificadora original: las filas "yes"/"no" de la capa de salida se almacenan como `cls.output.weight` con forma 2560 × 2, lo que confirma una dimensión oculta de 2560 en la capa de salida.

El proceso de conversión, realizado con `convert_hf_to_gguf.py --outtype f16` en el commit `b1b770d90`, no modifica los pesos, solo el contenedor. El conversor también almacena la plantilla de prompt de reranking con la instrucción por defecto del modelo: "Given a web search query, retrieve relevant passages that answer the query". En llama.cpp, para esta arquitectura el pooling de ranking termina con un softmax, de modo que la puntuación devuelta es la probabilidad de "yes" (entre 0 y 1), no un logit en bruto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Reordenación de pasajes: puntúa pares consulta-pasaje y devuelve una probabilidad de relevancia entre 0 y 1.
- Integración con llama.cpp: funciona en modo reranking de `llama-server` y expone el endpoint `/v1/rerank`.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere compatibilidad con APIs de inferencia estándar.
- Plantilla de prompt incorporada: incluye la instrucción por defecto para búsqueda web, reutilizable o sustituible.
- Naturaleza conversacional: la etiqueta `conversational` indica que el modelo base maneja formato de diálogo, aunque su uso aquí es de ranking.
- Multilingüismo: no confirmado en la información disponible; el modelo base Qwen3 es multilingüe, pero este repo no declara idiomas.
- No es un modelo generativo: no produce texto libre ni razonamiento multi-paso; su salida es una puntuación de relevancia.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un retriever vectorial (por ejemplo, embeddings), el modelo reordena los N pasajes candidatos por probabilidad de respuesta a la consulta, mejorando la precisión del contexto que se pasa al LLM generador.
- Búsqueda web con reordenación: la plantilla por defecto ("Given a web search query, retrieve relevant passages that answer the query") está pensada para ordenar fragmentos de resultados web según su utilidad para responder la consulta del usuario.
- Atención al cliente con base de conocimiento: en un sistema de soporte, el reranker selecciona los artículos más pertinentes de la base documental antes de que un modelo generativo redacte la respuesta, reduciendo alucinaciones por contexto irrelevante.
- Búsqueda documental interna: en repositorios de normativa, contratos o manuales, el modelo ordena los fragmentos recuperados para que el usuario vea primero los más relevantes, sin necesidad de un LLM generativo en el bucle.
- Filtrado de candidatos en sistemas de recomendación de contenido: dado un conjunto de artículos o publicaciones recuperadas por palabras clave, el reranker prioriza las que mejor responden a la intención expresada en la consulta.
- Evaluación de calidad de recuperación: en investigación sobre sistemas de búsqueda, el modelo sirve como juez de relevancia para medir métricas como nDCG o MRR sobre conjuntos de pares consulta-pasaje.
- Despliegue ligero en CPU o GPU modesta: al estar en GGUF f16 y ejecutarse con llama.cpp, puede correr en entornos sin pilas de inferencia pesadas, integrándose en servicios existentes que ya usan `llama-server`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al estar en f16, los pesos ocupan aproximadamente 8 GB (el repo completo mide 8,0 GB); se necesita margen adicional para el contexto y el estado de inferencia.
- GPU recomendadas: una GPU con 12-16 GB de VRAM (por ejemplo, RTX 4080, RTX 4090, A10, L4) puede alojar el modelo en f16 con contexto moderado; en A100 o H100 sobra capacidad y se puede aumentar el tamaño de lote.
- Cabe en GPU de consumo: sí, en tarjetas con al menos 12 GB de VRAM en f16; en tarjetas de 8 GB habría que recurrir a cuantizaciones menores, que este repo no publica.
- Opciones de despliegue: llama.cpp mediante `llama-server --reranking`, que sirve el modelo en `/v1/rerank`; también es posible usar otras herramientas compatibles con GGUF, aunque la información disponible solo confirma llama.cpp.
- Latencia y throughput: no disponibles. Al ser un modelo de 4B en f16, se espera una latencia por par consulta-pasaje del orden de decenas de milisegundos en GPU moderna, pero no hay mediciones publicadas en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-Reranker-4B-GGUF (este) | 4,02B | No disponible | GGUF f16 | Apache 2.0 | Conversion para llama.cpp, endpoint `/v1/rerank` |
| Qwen3-Reranker-4B (original) | 4,02B | No disponible | safetensors | Apache 2.0 | Modelo base en transformers; requiere pila Hugging Face |
| bge-reranker-v2-m3 | No disponible en la informacion | No disponible | safetensors, ONNX | MIT (segun su model card publica) | Reranker multilingue popular; no se dispone de datos comparativos verificados aqui |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se publica la variante f16: no hay cuantizaciones Q4, Q5 u Q8 en este repositorio, lo que limita el despliegue en hardware con poca VRAM.
- La puntuación es una probabilidad (softmax sobre "yes"/"no"), no un logit; los umbrales deben calibrarse en consecuencia y no son comparables directamente con los de otros rerankers.
- No es un modelo generativo: no puede responder preguntas ni razonar; solo ordena pasajes.
- Idiomas soportados no declarados: aunque el modelo base Qwen3 es multilingüe, no hay confirmación en este repo de un rendimiento equilibrado fuera del inglés.
- Riesgo de sesgo heredado del modelo base y de los datos de entrenamiento originales, no documentado en esta conversión.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de falsos positivos: pasajes irrelevantes pueden recibir puntuaciones altas si comparten vocabulario con la consulta.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-Reranker-4B por si añaden términos adicionales.
- Conversión de un tercero: aunque el autor afirma que los pesos no se modifican, la integridad debe validarse contra el modelo original antes de usarlo en producción.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento con pasajes largos sin pruebas propias.

## Enlaces

- Repositorio GGUF: https://huggingface.co/vitalyff/Qwen3-Reranker-4B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Repositorio llama.cpp (conversor y servidor): https://github.com/ggml-org/llama.cpp
