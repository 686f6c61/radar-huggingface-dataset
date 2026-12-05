# Taaaaa228888/ruri-v3-reranker-310m-rag-rr003

## Resumen

El modelo `Taaaaa228888/ruri-v3-reranker-310m-rag-rr003` es un ajuste fino completo (full fine-tune) del reranker japonés `cl-nagoya/ruri-v3-reranker-310m`, desarrollado por el usuario Taaaaa228888 en el contexto de la asignación final del curso "LLM講座2 2026". Se trata de un cross-encoder basado en la arquitectura ModernBERT con 315.203.329 parámetros (aproximadamente 310M), especializado en la reordenación de pasajes de Wikipedia en japonés para pipelines de generación aumentada por recuperación (RAG).

El modelo no genera texto de forma autónoma: su función es puntuar pares consulta-pasaje y devolver un orden de relevancia. Resuelve el problema clásico del reranking en la segunda etapa de un sistema RAG, donde un recuperador inicial (retrieval) devuelve candidatos ruidosos y se necesita un modelo más preciso para seleccionar los fragmentos que finalmente se inyectan en el contexto del generador. La licencia Apache-2.0 y su tamaño compacto lo hacen atractivo para despliegues con recursos limitados.

La relevancia actual del modelo radica en su técnica de entrenamiento: destilación listwise con etiquetas suaves generadas mecánicamente por un generador fine-tuneado (Qwen3.5-0.8B), lo que evita el etiquetado humano y permite escalar la supervisión. El repositorio tiene 87 descargas y 0 likes en el momento de la consulta, lo que indica un modelo de nicho, académico y de reciente publicación (creado el 16 de noviembre de 2026).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder para reranking) |
| Parámetros totales | 315.203.329 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantizaciones GGUF/ONNX no publicadas) |
| Idiomas soportados | Japonés (entrenado sobre pasajes de Wikipedia japonesa) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del modelo base `cl-nagoya/ruri-v3-reranker-310m`, sin modificaciones estructurales: "The architecture and configuration are identical to the base model". ModernBERT es un transformer encoder con mejoras de eficiencia (atención con RoPE, alternancia de atención local/global y fusión de capas), adecuado para tareas de clasificación y puntuación de pares. Al ser un reranker, la cabeza de salida produce una puntuación escalar de relevancia por par consulta-pasaje, no logits de vocabulario.

El entrenamiento consistió en un full fine-tune con destilación listwise. Las etiquetas de utilidad se calcularon mecánicamente: para cada pasaje candidato, se midió la probabilidad de que el generador fine-tuneado del propio autor (`Taaaaa228888/qwen3.5-0.8b-rag-sft006`, derivado de Qwen/Qwen3.5-0.8B) emitiera la respuesta dorada usando únicamente ese pasaje como contexto. Los objetivos suaves se construyeron como `(1 - 0.3) * softmax(utility / tau) + 0.3 * original reranker distribution`, con hasta 16 candidatos por grupo, `lr=5e-06`, 1 época y 2200 grupos. Los datos de entrenamiento combinan JEMHopQA, NIILC QA, `cl-nagoya/auto-wiki-qa` y JSQuAD/JGLUE, todos ellos con licencia CC BY-SA 4.0 y sometidos a filtrado, muestreo y reformateo; los pasajes provienen de los chunks de Wikipedia japonesa distribuidos en `bumbuboon/llm-course-final-2026`.

## Capacidades

- Puntuación de relevancia consulta-pasaje para reranking en pipelines RAG de dos etapas.
- Reordenación listwise de hasta 16 candidatos por grupo, tal como se empleó durante el entrenamiento.
- Manejo de consultas y pasajes en japonés, incluyendo preguntas de múltiples saltos (JEMHopQA) y QA sobre Wikipedia.
- Capacidad de destilación implícita: aprende a aproximar la distribución de utilidad de un generador pequeño, lo que puede mejorar la selección de pasajes que maximizan la probabilidad de respuesta correcta.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un modelo discriminativo, no generativo.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües: no documentadas; el entrenamiento es exclusivamente en japonés.

## Casos de uso

- Reranking en pipelines RAG sobre Wikipedia japonesa: el modelo recibe la consulta del usuario y los pasajes recuperados por un retriever inicial (por ejemplo, BM25 o un bi-encoder), y devuelve una puntuación que permite seleccionar los fragmentos más útiles para el generador. Es adecuado porque fue entrenado exactamente para esa distribución de datos.
- Segunda etapa de búsqueda empresarial en japonés: en un buscador interno con documentación en japonés, el reranker filtra los resultados del retriever y reduce el ruido antes de mostrar resultados al usuario, mejorando la precisión en las primeras posiciones.
- Sistemas de preguntas y respuestas sobre documentación técnica japonesa: el modelo puntúa pasajes de manuales o bases de conocimiento y permite construir respuestas extractivas o aumentadas con contexto controlado.
- Evaluación de calidad de recuperación: al ser un cross-encoder, puede usarse para medir la relevancia de un conjunto de pasajes candidatos y auditar la calidad de un índice o de un retriever existente.
- Filtrado de contexto para modelos generativos con ventana limitada: al seleccionar los pasajes más relevantes, reduce el número de tokens inyectados en el generador y baja el coste de inferencia.
- Prototipado académico y experimentación en cursos de LLM: su licencia Apache-2.0, tamaño de 310M y formato safetensors facilitan la reproducción de experimentos y la comparación con el modelo base en entornos con una sola GPU.
- Destilación de generadores pequeños: la metodología de etiquetas suaves basadas en la utilidad del generador puede reutilizarse para entrenar rerankers específicos de dominio sin etiquetado humano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,26 GB solo para pesos (315M × 4 bytes), más overhead de activaciones y batch.
- VRAM estimada en fp16/bf16: aproximadamente 0,63 GB para pesos; en int8, unos 0,32 GB; en int4, unos 0,16 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente. Una RTX 3060 (12 GB), RTX 4060 (8 GB) o RTX 4090 (24 GB) pueden ejecutar el modelo con batches amplios. Para producción de alto throughput, A100 o H100 permiten batches mayores y menor latencia por consulta.
- Cabe holgadamente en GPU consumer, incluidas GTX 1660 (6 GB) o RTX 3050 (8 GB) en precisión reducida.
- Opciones de despliegue: al ser un cross-encoder ModernBERT, es compatible con `transformers` (clase de reranker del modelo base), `sentence-transformers` con módulo CrossEncoder, `Text Embeddings Inference (TEI)` de Hugging Face y `vLLM` no aplica (no es generativo); `llama.cpp` y `Ollama` requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware, la longitud de los pares y el tamaño de batch.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma principal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Taaaaa228888/ruri-v3-reranker-310m-rag-rr003` | 315M | No disponible | Japonés | Apache-2.0 | Hugging Face |
| `cl-nagoya/ruri-v3-reranker-310m` (base) | ~310M | No disponible | Japonés | Apache-2.0 | Hugging Face |
| `BAAI/bge-reranker-v2-m3` | ~568M | 8192 tokens | Multilingüe | Apache-2.0 | Hugging Face |
| `jinaai/jina-reranker-v2-base-multilingual` | ~278M | 1024 tokens | Multilingüe | CC BY-NC 4.0 (no comercial) | Hugging Face |

El modelo aquí descrito se diferencia del base por el ajuste fino con destilación listwise sobre datos de QA japoneses; no se dispone de métricas comparativas publicadas. Frente a alternativas multilingües como `bge-reranker-v2-m3`, el modelo de ruri está especializado en japonés y es más pequeño, pero carece de soporte multilingüe documentado. Frente a `jina-reranker-v2-base-multilingual`, la licencia Apache-2.0 del modelo de ruri permite uso comercial sin restricciones adicionales.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre datos en japonés; su rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- No se han publicado benchmarks ni métricas de evaluación en la información disponible, por lo que no es posible verificar empíricamente su mejora frente al modelo base.
- Riesgo de sesgo heredado de los datasets de origen (JEMHopQA, NIILC QA, auto-wiki-qa, JSQuAD) y de la Wikipedia japonesa, incluyendo sesgos de cobertura y de representación.
- Las etiquetas de entrenamiento se generaron mecánicamente a partir de un generador pequeño (Qwen3.5-0.8B); los errores o sesgos de ese generador pueden propagarse al reranker.
- Al ser un cross-encoder, la latencia escala linealmente con el número de pares a puntuar; no es adecuado para recuperación sobre corpus completos sin una etapa previa de retrieval.
- No soporta generación de texto, tool calling ni razonamiento multi-step; usarlo fuera de su función de reranking producirá resultados sin sentido.
- La licencia Apache-2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencia CC BY-SA 4.0, lo que puede imponer obligaciones de atribución y compartir-igual sobre los datos derivados; conviene revisar la compatibilidad antes de un despliegue comercial.
- El repositorio tiene muy pocas descargas (87) y ningún like, lo que sugiere ausencia de validación comunitaria; no se recomienda para producción sin evaluación propia.
- La fecha de creación (2026-11-16) y la ausencia de pipeline declarado indican que es un artefacto académico, no un modelo mantenido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Taaaaa228888/ruri-v3-reranker-310m-rag-rr003
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Generador usado para las etiquetas: https://huggingface.co/Taaaaa228888/qwen3.5-0.8b-rag-sft006
- Dataset JEMHopQA: https://github.com/aiishii/JEMHopQA
- Dataset NIILC QA: https://github.com/mynlp/niilc-qa
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- Chunks de Wikipedia japonesa: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
