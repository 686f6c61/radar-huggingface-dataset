# nippipipi/ruri-v3-reranker-310m-llm2026-rr150ch

## Resumen

`nippipipi/ruri-v3-reranker-310m-llm2026-rr150ch` es un modelo de reranking (reordenación de documentos recuperados) para japonés, publicado en Hugging Face por el usuario nippipipi. Se trata de un fine-tuning del modelo `cl-nagoya/ruri-v3-reranker-310m`, un reranker de la familia Ruri v3 desarrollado por el grupo cl-nagoya, que a su vez se basa en la arquitectura ModernBERT. El modelo cuenta con 315.203.329 parámetros totales y está especializado en la tarea de asignar puntuaciones de relevancia a pares consulta-documento dentro de pipelines de recuperación de información (RAG).

La particularidad de esta variante es que es un modelo resultante de la fusión (merge) de dos fine-tunings previos del mismo autor: `rr132bcla050` (denominado "cl") y `rr134hardcla050` (denominado "hard"), combinados con coeficientes de 0,5 cada uno. Ambos linajes se entrenaron sobre datos japoneses de control de calidad: auto-wiki-qa, JEMHopQA, chunks de Wikipedia y una muestra del dataset ruri-v3-dataset-reranker. El modelo está pensado para integrarse como segunda etapa de un sistema de búsqueda o RAG en japonés, donde un retriever inicial recupera candidatos y este reranker los reordena por relevancia.

Es relevante por su tamaño contenido (310M de parámetros, ~1,3 GB en safetensors) que permite despliegue en hardware modesto, y por su licencia Apache-2.0, que facilita el uso comercial. No obstante, la información publicada es escasa: no hay benchmarks, no hay pipeline declarado y la model card está íntegramente en japonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer, base del reranker Ruri v3) |
| Parametros totales | 315.203.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura ModernBERT del reranker base `cl-nagoya/ruri-v3-reranker-310m`. ModernBERT es un encoder transformer con mejoras de eficiencia (atención con RoPE, alternancia de capas de atención global y local, y kernels optimizados) diseñado para tareas de comprensión y clasificación de texto. En el caso de un reranker, la salida típica es una puntuación escalar de relevancia para el par (consulta, documento).

El entrenamiento de esta variante concreta es una fusión de pesos: combina al 50 % el modelo `cl` (commit `31f6740537657cb6652f7c65546abb4b9ceb2ecb`) y el modelo `hard` (commit original `8b9a2f52af5aeef4044b9f1ddc0954fe04c69d39`, posteriormente re-registrado como `367749bb7568e73c7c5b2fec3b32db8d7a36bae5` con los mismos pesos, SHA-256 `9715b2edc99e333b513dbe1c574aab39631f1f512fdeddea545abe37235567d9`). Los datos de entrenamiento de ambos linajes incluyen: `cl-nagoya/auto-wiki-qa` (pares de preguntas encadenadas mecánicamente, excluyendo las que tocan artículos del dev propio), JEMHopQA (todas las particiones, con pares generados por reglas mecánicas), chunks de Wikipedia distribuidos en `bumbuboon/llm-course-final-2026` (usados como documentos positivos y negativos), y 5.000 filas muestreadas mecánicamente del dataset `cl-nagoya/ruri-v3-dataset-reranker` (revision `6f7307a4643fa616d6ffb7ec256c6ad4836d57ff`), usando solo las cadenas de pregunta, positivo y negativo. La selección de preguntas siguió reglas mecánicas fijas y se excluyeron los pares generados por Qwen en el "plan 131". No se documenta el uso de RLHF, DPO ni datos sintéticos adicionales más allá de los indicados.

## Capacidades

- Reranking de pares consulta-documento en japonés: asigna una puntuación de relevancia que permite reordenar los resultados de un retriever inicial.
- Comprensión de texto japonés a nivel de encoder, adecuada para tareas de clasificación y emparejamiento semántico.
- Manejo de consultas multi-hop: parte de los datos de entrenamiento (JEMHopQA y pares encadenados de auto-wiki-qa) incluyen preguntas que requieren combinar información de varios documentos.
- Integración en pipelines RAG como etapa de reordenación tras la recuperación vectorial o léxica.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; es un modelo discriminativo, no generativo.

## Casos de uso

- Reordenación en pipelines RAG en japonés: tras recuperar los N candidatos con un retriever (por ejemplo, `ruri-v3` como embedder), este reranker puntúa cada par consulta-documento y permite seleccionar los top-k más relevantes antes de pasarlos al LLM generador.
- Búsqueda empresarial interna sobre documentación en japonés: reordenar resultados de un buscador léxico o vectorial para mejorar la precisión de las respuestas en portales de conocimiento corporativo.
- Atención al cliente con base de conocimiento: dado que el modelo maneja preguntas encadenadas y multi-hop, puede reordenar artículos de FAQ o manuales cuando la consulta del usuario combina varias condiciones.
- Sistemas de preguntas y respuestas sobre Wikipedia o corpus enciclopédicos: el entrenamiento con auto-wiki-qa y JEMHopQA lo hace adecuado para reordenar pasajes de artículos enciclopédicos en japonés.
- Filtrado de candidatos en motores de búsqueda vertical: reducir falsos positivos de un retriever de primera etapa antes de la presentación de resultados al usuario.
- Evaluación y mejora de datasets de recuperación: usar las puntuaciones del modelo para auditar la calidad de pares positivos y negativos en la construcción de datasets de entrenamiento para retrievers.
- Despliegue en entornos con recursos limitados: con ~315M de parámetros y 1,3 GB en safetensors, puede servirse en una sola GPU consumer o incluso en CPU para volúmenes moderados de consultas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~1,3 GB de pesos más overhead de activaciones; en la práctica, menos de 2 GB para lotes pequeños.
- En fp16/bf16: ~0,7 GB de pesos; en cuantización de 8 bits: ~0,4 GB; en 4 bits: ~0,2 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050 en adelante); para alto throughput, A10G, L4, RTX 4090 o A100.
- Cabe holgadamente en GPU consumer: RTX 3060, RTX 4060, RTX 4090, etc.
- Opciones de despliegue: al ser un encoder tipo ModernBERT, es compatible con librerías de inferencia de transformers (PyTorch), Text Embeddings Inference (TEI) de Hugging Face para rerankers, y ONNX Runtime; llama.cpp y Ollama no son la vía natural para un encoder de reranking, aunque pueden soportar arquitecturas compatibles con conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Notas |
|---|---|---|---|---|---|
| nippipipi/ruri-v3-reranker-310m-llm2026-rr150ch | 315M | no disponible | ja | Apache-2.0 | Merge de dos fine-tunings; sin benchmarks publicados |
| cl-nagoya/ruri-v3-reranker-310m | ~310M | no disponible | ja | Apache-2.0 | Modelo base; referencia directa de esta variante |
| cl-nagoya/ruri-v3-reranker-310m (variantes rr132bcla050 / rr134hardcla050) | ~310M | no disponible | ja | Apache-2.0 | Componentes del merge; el segundo fue re-registrado con nuevos commits |
| BAAI/bge-reranker-v2-m3 | ~568M | 8.192 tokens | multilingüe | Apache-2.0 | Alternativa multilingüe ampliamente usada; mayor tamaño y cobertura de idiomas |

## Limitaciones y advertencias

- Modelo especializado exclusivamente en japonés: su rendimiento en otros idiomas, incluido el castellano, no está documentado y previsiblemente será deficiente.
- No es un modelo generativo: no produce texto, solo puntuaciones de relevancia; no debe usarse para generación, tool calling ni agentes.
- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de su calidad frente al modelo base ni frente a alternativas, lo que dificulta justificar su elección en producción.
- La model card está íntegramente en japonés y no documenta la longitud de contexto, los hiperparámetros de entrenamiento ni el proceso exacto de fusión de pesos.
- Riesgo de sesgos heredados de los datos de entrenamiento: auto-wiki-qa, JEMHopQA y chunks de Wikipedia pueden infrarrepresentar dominios especializados (legal, médico, técnico) y sobrerrepresentar contenido enciclopédico.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de puntuaciones poco calibradas en dominios alejados de los datos de entrenamiento.
- El historial del repositorio incluye la eliminación y re-registro de un repositorio padre (`rr134hardcla050`); aunque el autor afirma que los pesos son idénticos (verificado por SHA-256), conviene fijar commits concretos al desplegar para garantizar reproducibilidad.
- La licencia Apache-2.0 permite uso comercial, pero los datasets de entrenamiento tienen licencias mixtas (CC BY-SA 4.0, CC BY-SA 3.0, CC BY 3.0, Apache-2.0 y "license: other" para ruri-v3-dataset-reranker); conviene revisar la compatibilidad si se redistribuye el modelo o se usa en productos derivados.
- El modelo tiene muy poca tracción (46 descargas, 0 likes en el momento de la consulta), lo que reduce la probabilidad de validación comunitaria y soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nippipipi/ruri-v3-reranker-310m-llm2026-rr150ch
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Componente "cl": https://huggingface.co/nippipipi/ruri-v3-reranker-310m-llm2026-rr132bcla050
- Componente "hard" (re-registrado): https://huggingface.co/nippipipi/ruri-v3-reranker-310m-llm2026-rr134hardcla050
- Dataset auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset ruri-v3-dataset-reranker: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-reranker
- Dataset de chunks de Wikipedia: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- Organización cl-nagoya: https://huggingface.co/cl-nagoya
