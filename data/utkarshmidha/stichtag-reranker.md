# UtkarshMidha/stichtag-reranker

## Resumen
Stichtag-reranker es un modelo de reordenación (cross-encoder) especializado en texto jurídico de la Unión Europea en alemán, publicado por UtkarshMidha. Su función es ordenar párrafos normativos según su relevancia para responder a una pregunta, actuando como etapa de reordenación dentro de una canalización de búsqueda híbrida. Deriva de `BAAI/bge-reranker-v2-m3`, un cross-encoder basado en la arquitectura XLM-RoBERTa, y no se entrena desde cero: el ajuste fino se realizó sobre 18 133 preguntas sintéticas referidas a los reglamentos CRR, REACH y DSGVO, durante tres épocas con una tasa de aprendizaje de 1e-5.

El problema que aborda es la recuperación precisa sobre normativa europea alemana, donde los términos jurídicos y las referencias cruzadas entre artículos dificultan el ranking puramente léxico o denso. El modelo se usa con la librería `sentence-transformers` mediante la clase `CrossEncoder` con `max_length=768`, recibe pares (pregunta, párrafo) y devuelve una puntuación de relevancia. Con 567,7 millones de parámetros y licencia Apache 2.0, es relevante para quien construya asistentes de cumplimiento normativo o buscadores jurídicos en alemán, aunque su validación se limita a cinco leyes de la UE y a preguntas generadas sintéticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (derivado de BAAI/bge-reranker-v2-m3) |
| Parametros totales | 567.755.777 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 768 tokens (configurado con `max_length=768`) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repositorio: 2,3 GB) |

## Arquitectura y entrenamiento
El modelo es un cross-encoder sobre XLM-RoBERTa, reutilizado a partir de `BAAI/bge-reranker-v2-m3` mediante ajuste fino supervisado. Procesa conjuntamente la consulta y el párrafo candidato y produce una puntuación escalar de relevancia, en lugar de representaciones independientes como un bi-encoder. Se emplea la librería `sentence-transformers` con `CrossEncoder` y una longitud máxima de 768 tokens, lo que restringe las entradas a pasajes de extensión media.

El conjunto de entrenamiento se compone de 18 133 preguntas sintéticas sobre los reglamentos CRR, REACH y DSGVO, cada una acompañada de cuatro párrafos similares pero incorrectos, extraídos de EUR-Lex (© Unión Europea, licencia CC BY 4.0) y divididos en párrafos. El ajuste se realizó durante tres épocas con tasa de aprendizaje 1e-5. La model card no documenta el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades
- Reordenación de párrafos jurídicos en alemán por relevancia frente a una consulta.
- Puntuación de pares (pregunta, párrafo) mediante `CrossEncoder.predict`.
- Integración con la librería `sentence-transformers` y compatibilidad declarada con text-embeddings-inference y endpoints compatibles.
- Aplicable como etapa de reordenación en canalizaciones de búsqueda híbrida (recuperación densa o léxica seguida de reordenación).
- Orientado a normativa de la UE en alemán; no se documentan capacidades generativas, de tool calling, de agentes, multimodales o multilingües más allá del alemán.

## Casos de uso
- Asistente de cumplimiento del RGPD/DSGVO: reordenar los artículos candidatos antes de mostrar la respuesta al usuario, gracias a la longitud de 768 tokens que permite incluir párrafos completos.
- Búsqueda jurídica interna en despachos: combinar BM25 o embeddings densos con este reordenador para mejorar la precisión en consultas sobre reglamentos financieros (CRR) o químicos (REACH).
- Sistemas de preguntas y respuestas sobre normativa europea: filtrar los párrafos recuperados por un bi-encoder y puntuar los candidatos con el cross-encoder.
- Generación de documentación de cumplimiento: localizar los artículos aplicables a una obligación concreta y pasar los párrafos de mayor puntuación a un generador de texto.
- Chatbots de atención legal de primer nivel: escalar al abogado solo cuando el reordenador no encuentre párrafos con puntuación alta.
- Evaluación y auditoría de corpus normativos: ordenar y priorizar pasajes de EUR-Lex respecto a conjuntos de preguntas de control.

## Benchmarks y rendimiento
Resultados publicados en la model card sobre 1413 preguntas referidas a dos leyes (MDR y LMIV) no presentes en el entrenamiento. La métrica es Recall@1, es decir, el párrafo correcto en primera posición.

| Busqueda | Recall@1 |
|---|---|
| BM25 | 49% |
| multilingual-e5-large, sin entrenar | 74% |
| Qwen3-Embedding-8B, sin entrenar | 79% |
| Stichtag e5-large | 81% |
| Stichtag e5-large + Stichtag reranker | 90% |

## Requisitos de hardware
- VRAM estimada en FP16: aproximadamente 1,1 GB solo para los pesos (567,7 M de parámetros), más los estados de activación para secuencias de hasta 768 tokens; el repositorio completo ocupa 2,3 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM puede ejecutar el modelo; una RTX 4090, A100 o H100 lo ejecuta con holgura y permite procesar lotes mayores.
- Cabe en GPU de consumo: sí, en tarjetas desde una gama media (por ejemplo, RTX 3060 en adelante), dado el tamaño reducido del modelo.
- Opciones de despliegue: `sentence-transformers`, text-embeddings-inference (compatibilidad declarada con endpoints compatibles perfilados); no se documentan otros motores.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Recall@1 en el banco del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stichtag reranker | 567,8 M | 768 tokens | 90% en combinación con Stichtag e5-large | Apache 2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | No disponible en la información | No disponible en la información | No disponible | No disponible en la información | Modelo base |
| multilingual-e5-large (bi-encoder) | No disponible en la información | No disponible en la información | 74% sin entrenar | No disponible en la información | Hugging Face |
| Qwen3-Embedding-8B (bi-encoder) | No disponible en la información | No disponible en la información | 79% sin entrenar | No disponible en la información | Hugging Face |

El reordenador no se compara directamente con los bi-encoders en igualdad de condiciones: en el banco del autor se evalúa la combinación de un bi-encoder ajustado (Stichtag e5-large) con este reordenador, que sube del 81% al 90%.

## Limitaciones y advertencias
- Las preguntas de entrenamiento y de prueba fueron generadas por el mismo modelo de IA (Qwen3.8-27B, con verificación de Gemma 4 31B), por lo que el rendimiento con preguntas reales de usuarios puede ser inferior.
- Solo se ha evaluado sobre cinco leyes de la UE en alemán (CRR, REACH, DSGVO en entrenamiento; MDR y LMIV en prueba); la generalización a otros ordenamientos, leyes o idiomas no está comprobada.
- El modelo está especializado en alemán; los tags indican únicamente `de`.
- Riesgo de alucinación y de respuestas erróneas en materia legal: la model card indica explícitamente que no constituye asesoramiento jurídico.
- El texto de entrenamiento procede de EUR-Lex (© Unión Europea, CC BY 4.0); conviene revisar las obligaciones de atribución al redistribuir el modelo.
- Licencia Apache 2.0, con permisos amplios para uso comercial, pero sin garantías asociadas.
- Con 30 descargas y 0 "likes" en el momento de la consulta, el modelo tiene un historial de uso muy limitado y no cuenta con validación independiente.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/UtkarshMidha/stichtag-reranker
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Código y aplicación en GitHub: https://github.com/UtkarshMidha/stichtag
- Vídeo de demostración: https://huggingface.co/UtkarshMidha/stichtag-app
- EUR-Lex (fuente del texto de entrenamiento): no se proporciona URL en la información disponible.
