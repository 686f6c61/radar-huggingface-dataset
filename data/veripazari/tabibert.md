# veripazari/TabiBERT

## Resumen

TabiBERT es un modelo de lenguaje de tipo encoder-only basado en la arquitectura ModernBERT, desarrollado por el laboratorio TABILAB de la Universidad del Bósforo (boun-tabilab) con el apoyo de VNGRS. Resuelve la necesidad de un modelo fundacional específicamente optimizado para turco que combine contexto largo (hasta 8.192 tokens) con capacidades multilingües turco-inglés, incluyendo código y matemáticas. Es relevante porque establece un nuevo estado del arte en la evaluación de modelos turcos, superando al mejor modelo anterior por 1,62 puntos en el benchmark TabiBench.

El modelo cuenta con 149,5 millones de parámetros totales y adopta las innovaciones arquitectónicas de ModernBERT: embeddings posicionales rotatorios (RoPE), atención alterna local-global y técnicas de eficiencia como unpadding y Flash Attention. Está preentrenado sobre 86.000 millones de tokens de un corpus diverso que incluye texto turco, inglés, código con comentarios en inglés y problemas matemáticos en inglés.

La ficha corresponde a la réplica alojada por el usuario `veripazari`, que archiva y traduce la documentación original al turco. El modelo original se distribuye bajo licencia Apache 2.0 y está diseñado para tareas de comprensión de lenguaje natural, recuperación semántica y clasificación, no para generación de texto libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (ModernBERT-base), pre-norm, activaciones GeGLU |
| Parametros totales | 149.507.584 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (preentrenado inicialmente a 1.024 y extendido a 8.192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TabiBERT es un transformer encoder-only con normalización previa (pre-norm) y activaciones GeGLU, construido sobre la arquitectura ModernBERT-base. Incorpora embeddings posicionales rotatorios (RoPE) para soportar contexto largo, un mecanismo de atención alterna local-global que mejora la eficiencia en entradas extensas, y optimizaciones de inferencia como unpadding y Flash Attention. El modelo se preentrenó inicialmente con secuencias de hasta 1.024 tokens y posteriormente se extendió a 8.192 tokens.

El preentrenamiento utilizó 86.000 millones de tokens de un corpus combinado que incluye una gran colección de texto turco (literatura, noticias, redes sociales, Wikipedia y textos académicos), además de texto en inglés, código con comentarios en inglés y problemas matemáticos en inglés; aproximadamente el 13 % de los tokens no son turcos. La optimización empleó StableAdamW con planificación de tasa de aprendizaje trapezoidal y decaimiento de raíz cuadrada, sobre 8 GPUs H100. No se menciona en la información disponible el uso de RLHF, DPO ni otras fases de alineación, lo cual es coherente con un modelo encoder-only orientado a representaciones.

## Capacidades

- Comprensión de lenguaje natural en turco: clasificación de texto, análisis de sentimiento, inferencia de lenguaje natural (NLI) y respuesta a preguntas extractiva.
- Comprensión multilingüe turco-inglés.
- Recuperación de código y aprendizaje de representaciones para código con comentarios en inglés.
- Razonamiento matemático y simbólico a nivel de representación (no generación).
- Tareas de contexto largo: clasificación de documentos, recuperación y búsqueda semántica sobre entradas de hasta 8.192 tokens.
- Relleno de máscaras (fill-mask / masked language modeling) mediante `AutoModelForMaskedLM` o el pipeline `fill-mask`.
- No soporta tool calling ni function calling (es un modelo encoder-only, no generativo).
- No soporta agentes ni razonamiento multi-paso generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Clasificación de documentos largos: el modelo puede procesar contratos, informes o artículos de hasta 8.192 tokens en una sola pasada gracias a su contexto extendido, lo que evita la fragmentación y pérdida de contexto en tareas de categorización.
- Búsqueda semántica y recuperación de información en turco: al generar embeddings de calidad, se puede integrar como codificador en sistemas RAG o motores de búsqueda vectorial para corpus turcos, aprovechando su rendimiento estado del arte en TabiBench.
- Análisis de sentimiento y moderación de contenido en redes sociales turcas: su preentrenamiento incluye texto de redes sociales, lo que lo hace adecuado para clasificar opiniones y detectar contenido tóxico en turco.
- Respuesta a preguntas extractiva sobre documentación: se puede afinar para extraer respuestas de pasajes largos en contextos de atención al cliente o soporte técnico en turco.
- Recuperación de código en repositorios: su capacidad de representación de código con comentarios en inglés permite construir sistemas de búsqueda de fragmentos de código o documentación técnica.
- Inferencia de lenguaje natural (NLI) para validación de hechos: se puede afinar para determinar si una premisa implica una hipótesis, útil en pipelines de verificación de afirmaciones en turco.
- Filtrado y deduplicación de corpus: como modelo de representaciones, puede usarse para detectar documentos duplicados o casi duplicados en grandes colecciones de texto turco.

## Benchmarks y rendimiento

La información disponible indica que TabiBERT se evaluó en TabiBench, un conjunto de 28 datasets agrupados en 8 categorías de tareas, obteniendo una puntuación media total de 77,58, lo que supone un nuevo estado del arte entre modelos turcos y supera al mejor modelo anterior por 1,62 puntos. Sin embargo, no se proporcionan los resultados desglosados por tarea ni comparaciones numéricas con modelos concretos en la información disponible.

| Benchmark | Resultado |
|---|---|
| TabiBench (media total, 28 datasets) | 77,58 |
| Mejora sobre el mejor modelo turco anterior | +1,62 puntos |

No se han publicado resultados desglosados de benchmarks individuales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 149,5 millones de parámetros, en FP32 requiere aproximadamente 0,6 GB de pesos; en FP16 alrededor de 0,3 GB. Con overhead de activaciones y contexto de 8.192 tokens, se recomienda al menos 2-4 GB de VRAM para lotes pequeños.
- GPU recomendadas: cualquier GPU moderna con soporte para Flash Attention 2 (A100, H100, RTX 4090, RTX 3090, etc.) para máximo rendimiento. El modelo se entrenó en 8×H100.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4090 o incluso en CPU para inferencia básica.
- Opciones de despliegue: `transformers` (versión 4.48.0 o superior), con soporte para Flash Attention 2 mediante `pip install flash-attn`. No se mencionan integraciones específicas con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| TabiBERT | 149,5 M | 8.192 | tr, en | Apache 2.0 | Estado del arte en TabiBench (77,58) |
| ModernBERT-base | no disponible en la información | 8.192 | en (principalmente) | Apache 2.0 | Arquitectura base sobre la que se construye TabiBERT |
| BERT-base multilingual | 178 M (aproximado, no confirmado en la información) | 512 | multilingüe | Apache 2.0 | Modelo encoder clásico, sin contexto largo ni optimizaciones ModernBERT |

No se dispone de datos de rendimiento comparativo detallados con alternativas turcas específicas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo encoder-only: no genera texto libre ni mantiene conversaciones; su uso está limitado a tareas de comprensión y representación.
- Riesgo de alucinación: aunque no genera texto, en tareas de fill-mask puede producir predicciones plausibles pero incorrectas; no debe usarse como fuente de verdad.
- Sesgos: al entrenarse con corpus web (fineweb-2, textos turcos diversos), puede heredar sesgos sociales, culturales y de género presentes en los datos.
- Limitaciones de idioma: aunque soporta inglés, su optimización principal es para turco; el rendimiento en inglés puede ser inferior al de modelos específicamente ingleses.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar el aviso de licencia y la atribución correspondiente.
- Caveat de producción: la réplica de `veripazari` es un archivo traducido; para uso en producción se recomienda verificar el modelo original `boun-tabilab/TabiBERT` y validar que los pesos sean idénticos.
- No se han publicado datos sobre cuantización ni sobre latencia en producción, lo que requiere validación empírica antes de desplegar.

## Enlaces

- Modelo en Hugging Face (réplica): https://huggingface.co/veripazari/TabiBERT
- Modelo original: https://huggingface.co/boun-tabilab/TabiBERT
- Artículo (arXiv): https://arxiv.org/abs/2512.23065
- Repositorio GitHub: https://github.com/boun-tabi-LMG/TabiBERT
- Benchmark TabiBench: https://huggingface.co/collections/boun-tabilab/tabibench
- ModernBERT-base: https://huggingface.co/answerdotai/ModernBERT-base
- Laboratorio TABILAB: https://tabilab.cmpe.bogazici.edu.tr/
- VNGRS: https://vngrs.com/
- Plataforma VeriPazarı: https://veripazari.com.tr
