# UtkarshMidha/stichtag-e5-large

## Resumen

Stichtag e5-large es un modelo de embeddings de frases (sentence-transformers) especializado en recuperación de párrafos de derecho de la Unión Europea en alemán. Lo desarrolla UtkarshMidha como un fine-tuning de `intfloat/multilingual-e5-large` (arquitectura XLM-RoBERTa), orientado a la tarea de búsqueda semántica sobre textos legales: dado un enunciado en alemán, localizar el párrafo normativo relevante.

El modelo se entrenó sobre 18.133 preguntas sintéticas generadas a partir de tres reglamentos y directivas (CRR, REACH y DSGVO), durante 3 épocas con una tasa de aprendizaje de 5e-5. Su relevancia radica en que mejora la recuperación sobre el modelo base sin entrenar (74% de Recall@1 frente a 81% del modelo ajustado) en un dominio donde los sistemas genéricos fallan por la terminología técnica y la estructura fragmentada de los textos legales.

Con 559,9 millones de parámetros, ventana máxima de 512 tokens y licencia MIT, es un modelo ligero y de uso libre pensado para integrarse en pipelines de búsqueda documental jurídica en alemán, no para generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer), empaquetado con sentence-transformers |
| Parametros totales | 559.890.432 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | alemán (de) |
| Licencia | MIT |
| Formato de pesos | safetensors (tamaño del repo: 2,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-large`, un encoder XLM-RoBERTa de 559,9 millones de parámetros entrenado originalmente para embeddings multilingües. Sobre esa base se realizó un fine-tuning de similitud de frases (sentence-similarity) específico para el dominio jurídico alemán, manteniendo la convención E5 de prefijos obligatorios `query: ` y `passage: ` en las entradas.

Los datos de entrenamiento proceden de EUR-Lex (© Unión Europea, CC BY 4.0), dividido en párrafos, y de 18.133 preguntas sintéticas sobre los reglamentos CRR, REACH y DSGVO. El entrenamiento duró 3 épocas con learning rate 5e-5. No se documenta el uso de RLHF, DPO ni técnicas de decodificación especulativa; al ser un modelo de embeddings, no genera texto. La innovación principal es la especialización por dominio: el ajuste con pares pregunta-párrafo legales desplaza la representación hacia la terminología normativa alemana.

## Capacidades

- Generación de embeddings de frases y párrafos para similitud semántica y recuperación (retrieval).
- Búsqueda de párrafos de derecho de la UE en alemán a partir de preguntas en lenguaje natural.
- Recuperación de pasajes (passage retrieval) con prefijos `query: ` y `passage: ` obligatorios.
- Integración con la librería `sentence-transformers` y con text-embeddings-inference (endpoints compatibles).
- Compatible con pipelines de búsqueda híbrida combinada con BM25.
- Capacidad de combinarse con un reranker del mismo autor (Stichtag reranker) para mejorar el ranking.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda normativa para despachos jurídicos: el modelo indexa párrafos de normativa alemana de la UE y devuelve el fragmento más relevante ante una consulta como "¿en cuánto tiempo debo notificar una brecha de datos?", usando los prefijos E5 y la ventana de 512 tokens.
- Asistentes de cumplimiento (compliance) en alemán: integrado en un sistema RAG, permite localizar artículos de DSGVO o REACH antes de que un LLM redacte la respuesta, reduciendo alucinaciones al anclar la respuesta en párrafos recuperados.
- Recuperación híbrida en portales regulatorios: combinado con BM25 sobre el mismo corpus, mejora el Recall@1 del 49% (BM25 solo) al 81% en el conjunto de evaluación del autor.
- Sistemas de soporte a la revisión documental: dado un borrador contractual o una descripción de proceso químico, recupera los requisitos aplicables de REACH o CRR para su verificación manual.
- Búsqueda interna en bases de conocimiento jurídico: indexación de miles de párrafos de EUR-Lex con embeddings de 1024 dimensiones (heredadas de multilingual-e5-large) para búsqueda semántica en intranet.
- Filtrado previo en pipelines de clasificación regulatoria: el modelo puntúa la similitud entre una consulta y candidatos normativos para descartar los irrelevantes antes de un reranker o de un LLM.
- Evaluación de cobertura normativa: comparar preguntas frecuentes de usuarios con el corpus de párrafos para detectar lagunas en la base de conocimiento.

## Benchmarks y rendimiento

Resultados publicados por el autor en 1.413 preguntas sobre dos leyes no vistas en entrenamiento (MDR y LMIV), métrica Recall@1 (párrafo correcto en primera posición):

| Sistema | Recall@1 |
|---|---|
| BM25 | 49% |
| multilingual-e5-large, sin entrenar | 74% |
| Qwen3-Embedding-8B, sin entrenar | 79% |
| Stichtag e5-large | 81% |
| Stichtag e5-large + Stichtag reranker | 90% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, MTEB) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 2,2 GB solo para pesos (559,9 M de parámetros); el repo ocupa 2,3 GB.
- En fp16/bf16: aproximadamente 1,1 GB de pesos, más overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090); en servidor, A100, H100 o L4 son suficientes y quedan sobredimensionadas para el tamaño del modelo.
- Cabe en GPU consumer y también en CPU para cargas por lotes moderadas.
- Opciones de despliegue: `sentence-transformers`, text-embeddings-inference (endpoints compatibles), integración vía Hugging Face Inference Endpoints. No se documenta soporte GGUF ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recall@1 (test del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stichtag e5-large | 559,9 M | 512 tokens | 81% (90% con reranker) | MIT | Hugging Face |
| multilingual-e5-large (base) | 559,9 M | 512 tokens | 74% | MIT | Hugging Face |
| Qwen3-Embedding-8B (sin entrenar) | ~8 B | no disponible | 79% | no disponible | Hugging Face |
| BM25 (línea base léxica) | no aplica | no aplica | 49% | no aplica | no aplica |

La comparativa se limita al conjunto de evaluación del propio autor (1.413 preguntas sobre MDR y LMIV); no hay datos de terceros ni evaluación en MTEB.

## Limitaciones y advertencias

- Las preguntas de entrenamiento y de test fueron generadas por el mismo modelo de IA (Qwen3.8-27B, revisadas por Gemma 4 31B), por lo que el rendimiento con preguntas reales de usuarios puede ser inferior al 81% reportado.
- Solo se ha evaluado en cinco leyes de la UE en alemán (CRR, REACH, DSGVO en entrenamiento; MDR y LMIV en test); la generalización a otros dominios jurídicos o a otros idiomas no está verificada.
- El modelo solo declara soporte de alemán, pese a derivar de un base multilingüe.
- Ventana máxima de 512 tokens: los artículos o considerandos largos deben dividirse en párrafos, lo que puede fragmentar el contexto normativo.
- Los prefijos `query: ` y `passage: ` son obligatorios; omitirlos degrada la calidad de la recuperación.
- No es asesoramiento jurídico; los resultados deben validarse por un profesional.
- Riesgo de sesgo derivado del corpus EUR-Lex y de las preguntas sintéticas; no se documenta análisis de sesgos.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero el texto fuente EUR-Lex está bajo CC BY 4.0 y requiere atribución.
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta; no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UtkarshMidha/stichtag-e5-large
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-large
- Corpus fuente: EUR-Lex (© Unión Europea, CC BY 4.0), https://eur-lex.europa.eu
- Librería sentence-transformers: https://www.sbert.net
